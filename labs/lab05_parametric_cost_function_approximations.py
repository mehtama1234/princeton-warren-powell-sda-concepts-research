"""Deterministic Zero-GPU Lab 05: Parametric Cost Function Approximations (CFAs).

Simulates sequential procurement under uncertain demand (Powell ORF 544 Week 9):
compares a naive deterministic point-forecast policy (theta = 0) against a
CFA policy that adds a tunable reserve buffer theta to the forecast constraint
and tunes theta in an outer simulation loop.
"""
from __future__ import annotations

import random
from typing import Dict, List


def _eval_cfa(theta: float, n_episodes: int = 200, horizon: int = 24, seed: int = 42) -> Dict[str, float]:
    rng = random.Random(seed)
    holding_cost = 1.0
    shortage_penalty = 8.0
    order_cost = 2.0

    total_cost = 0.0
    shortages = 0
    total_steps = n_episodes * horizon

    for _ in range(n_episodes):
        inventory = 5.0
        for t in range(horizon):
            forecast = 10.0 + 3.0 * ((t % 6) / 5.0)
            target = forecast + theta
            order = max(0.0, target - inventory)
            demand = max(0.0, forecast + rng.gauss(0.0, 3.0))

            available = inventory + order
            served = min(available, demand)
            unmet = max(0.0, demand - available)
            leftover = max(0.0, available - served)

            if unmet > 0.0:
                shortages += 1

            step_cost = order_cost * order + holding_cost * leftover + shortage_penalty * unmet
            total_cost += step_cost
            inventory = leftover

    return {
        "avg_episode_cost": round(total_cost / n_episodes, 3),
        "shortage_rate": round(shortages / total_steps, 4),
    }


def simulate() -> Dict[str, object]:
    naive = _eval_cfa(theta=0.0)

    candidates: List[float] = [round(0.5 * i, 1) for i in range(0, 17)]
    best_theta = 0.0
    best_res = naive
    for th in candidates:
        res = _eval_cfa(theta=th)
        if res["avg_episode_cost"] < best_res["avg_episode_cost"]:
            best_theta = th
            best_res = res

    cost_reduction_pct = round(
        100.0 * (naive["avg_episode_cost"] - best_res["avg_episode_cost"]) / naive["avg_episode_cost"],
        2,
    )

    return {
        "lab_id": "lab05_parametric_cost_function_approximations",
        "topic": "Parametric Cost Function Approximations (CFAs)",
        "fundamental_limit": "incentive_or_proxy_gap",
        "metrics": {
            "naive_theta": 0.0,
            "naive_avg_cost": naive["avg_episode_cost"],
            "naive_shortage_rate": naive["shortage_rate"],
            "tuned_theta": best_theta,
            "cfa_avg_cost": best_res["avg_episode_cost"],
            "cfa_shortage_rate": best_res["shortage_rate"],
            "cost_reduction_pct": cost_reduction_pct,
        },
        "takeaway": (
            f"Tuning a 1D reserve buffer theta={best_theta} inside a deterministic "
            f"procurement model cuts average episode cost by {cost_reduction_pct}% "
            f"and drops shortage rate from {naive['shortage_rate']} to {best_res['shortage_rate']}."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
