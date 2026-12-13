"""Deterministic Zero-GPU Lab 11: Vector Resource Allocation & Piecewise-Linear VFAs.

Simulates perishable blood inventory allocation (O- universal donor vs. type A)
over a multi-day horizon, contrasting a myopic greedy policy against a separable
piecewise-linear concave VFA (SPWL) with monotonicity (Leveling) projection.
"""
from __future__ import annotations

import random
from typing import Dict, List


def _leveling_project(slopes: List[float], idx: int, target_val: float, alpha: float) -> None:
    updated = (1.0 - alpha) * slopes[idx] + alpha * target_val
    slopes[idx] = max(0.0, updated)
    # Enforce concave monotonicity: slopes[0] >= slopes[1] >= ... >= slopes[-1]
    for j in range(idx - 1, -1, -1):
        if slopes[j] < slopes[j + 1]:
            slopes[j] = slopes[j + 1]
    for j in range(idx + 1, len(slopes)):
        if slopes[j] > slopes[j - 1]:
            slopes[j] = slopes[j - 1]


def _run_blood_sim(use_vfa: bool, train_episodes: int = 150, eval_episodes: int = 100, seed: int = 55) -> Dict[str, float]:
    rng = random.Random(seed)
    max_stock = 8
    # Marginal value slopes for holding unit r of O- blood (index r = 0..max_stock-1)
    slopes_o = [18.0 - 2.0 * r for r in range(max_stock)] if use_vfa else [0.0] * max_stock

    def _run_episode(training: bool) -> Dict[str, float]:
        stock_o = 3
        stock_a = 2
        total_shortage = 0.0
        total_holding = 0.0

        for _day in range(14):
            # Exogenous arrivals and demands: O- arrivals steady (1/day), O- emergencies bursty (0 or 3)
            arr_o = 1
            arr_a = 1
            stock_o = min(max_stock, stock_o + arr_o)
            stock_a = min(max_stock, stock_a + arr_a)

            dem_a = 2
            dem_o = 3 if rng.random() < 0.30 else 0

            # 1. Serve O- demand with O- (priority shortage penalty 25)
            used_o_for_o = min(stock_o, dem_o)
            stock_o -= used_o_for_o
            short_o = dem_o - used_o_for_o

            # 2. Serve A demand with A first
            used_a_for_a = min(stock_a, dem_a)
            stock_a -= used_a_for_a
            rem_a = dem_a - used_a_for_a

            # 3. Substitute O- for remaining A demand ONLY if substitution value (10) > marginal VFA slope
            while rem_a > 0 and stock_o > 0:
                marg_val = slopes_o[stock_o - 1] if use_vfa else 0.0
                if 10.0 > marg_val:
                    stock_o -= 1
                    rem_a -= 1
                else:
                    break

            short_a = rem_a
            total_shortage += 25.0 * short_o + 10.0 * short_a
            total_holding += 0.5 * (stock_o + stock_a)

            if training and use_vfa and stock_o < max_stock:
                obs_marg = 25.0 if short_o > 0 else (14.0 if stock_o <= 2 else 4.0)
                _leveling_project(slopes_o, stock_o, obs_marg, alpha=0.15)

        return {"shortage_cost": total_shortage, "holding_cost": total_holding}

    if use_vfa:
        for _ in range(train_episodes):
            _run_episode(training=True)

    eval_short = 0.0
    eval_total = 0.0
    for _ in range(eval_episodes):
        res = _run_episode(training=False)
        eval_short += res["shortage_cost"]
        eval_total += res["shortage_cost"] + res["holding_cost"]

    return {
        "avg_shortage_cost": round(eval_short / eval_episodes, 2),
        "avg_total_cost": round(eval_total / eval_episodes, 2),
        "learned_slope_0": round(slopes_o[0], 2),
        "learned_slope_3": round(slopes_o[3], 2),
    }


def simulate() -> Dict[str, object]:
    myopic = _run_blood_sim(use_vfa=False)
    spwl = _run_blood_sim(use_vfa=True)

    return {
        "lab_id": "lab11_vector_resource_allocation_and_piecewise_vfas",
        "topic": "Vector Resource Allocation & Piecewise-Linear VFAs",
        "fundamental_limit": "waiting_or_movement",
        "metrics": {
            "myopic_shortage_cost": myopic["avg_shortage_cost"],
            "spwl_shortage_cost": spwl["avg_shortage_cost"],
            "myopic_total_cost": myopic["avg_total_cost"],
            "spwl_total_cost": spwl["avg_total_cost"],
            "spwl_slope_unit_1": spwl["learned_slope_0"],
            "spwl_slope_unit_4": spwl["learned_slope_3"],
        },
        "takeaway": (
            f"Learning concave marginal slopes (unit 1: {spwl['learned_slope_0']} -> unit 4: {spwl['learned_slope_3']}) "
            f"prevents wasting universal O- blood on non-urgent substitutions, cutting shortage cost from "
            f"{myopic['avg_shortage_cost']} (myopic) to {spwl['avg_shortage_cost']} (SPWL)."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
