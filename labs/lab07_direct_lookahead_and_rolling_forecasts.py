"""Deterministic Zero-GPU Lab 07: Direct Lookahead Approximations (DLAs) & Rolling Forecasts.

Compares three dispatch policies on a 48-hour microgrid battery problem under
correlated demand shocks (Powell ORF 544 Week 12):
1. Open-loop 48h static plan (solves exact DP once at t=0, never re-plans).
2. Rolling-horizon Det-DLA (H=8, re-solves exact DP every hour, terminal_reserve=0).
3. Rolling-horizon Det-DLA + terminal reserve (terminal_reserve=3 at horizon cutoff).
"""
from __future__ import annotations

import math
import random
from typing import Dict, List


def _solve_det_dla_dp(
    soc: int,
    forecasts: List[float],
    prices: List[float],
    terminal_reserve: int,
    cap: int = 10,
    feeder_cap: float = 6.5,
) -> int:
    """Exact deterministic lookahead DP over integer SoC 0..cap and horizon len(forecasts)."""
    h = len(forecasts)
    inf = 1e12
    # v[t][s] = min cost from step t..h-1 starting at SoC s
    v = [[inf] * (cap + 1) for _ in range(h + 1)]
    for s in range(cap + 1):
        v[h][s] = 0.0 if s >= terminal_reserve else 40.0 * (terminal_reserve - s)

    first_action = 0
    for t in range(h - 1, -1, -1):
        for s in range(cap + 1):
            if t == 0 and s != soc:
                continue
            best_c = inf
            best_a = 0
            for act in (-2, -1, 0, 1, 2):
                ns = s + act
                if not (0 <= ns <= cap):
                    continue
                grid_buy = max(0.0, forecasts[t] + act)
                overload = max(0.0, grid_buy - feeder_cap)
                step_c = prices[t] * grid_buy + 60.0 * overload + v[t + 1][ns]
                if step_c < best_c:
                    best_c = step_c
                    best_a = act
            v[t][s] = best_c
            if t == 0 and s == soc:
                first_action = best_a
    return first_action


def _eval_policy(mode: str, n_episodes: int = 80, seed: int = 19) -> Dict[str, float]:
    rng = random.Random(seed)
    horizon_total = 48
    lookahead_h = 8
    cap = 10
    feeder_cap = 6.5

    total_cost = 0.0
    boundary_misses = 0

    for _ in range(n_episodes):
        soc = 5
        prices = [10.0 + 6.0 * math.sin(2.0 * math.pi * t / 24.0) for t in range(horizon_total)]
        base_demands = [4.0 + 2.0 * math.cos(2.0 * math.pi * t / 24.0) for t in range(horizon_total)]

        # Correlated AR(1) weather/demand shock so forecast updates carry real signal
        shock = 0.0
        true_demands: List[float] = []
        for t in range(horizon_total):
            shock = 0.75 * shock + rng.gauss(0.0, 1.0)
            true_demands.append(max(1.0, base_demands[t] + shock))

        # Open-loop static schedule computed at t=0 using initial base forecast
        static_actions: List[int] = []
        if mode == "open_loop":
            s_sim = soc
            for t in range(horizon_total):
                a = _solve_det_dla_dp(
                    s_sim,
                    base_demands[t : min(horizon_total, t + lookahead_h)],
                    prices[t : min(horizon_total, t + lookahead_h)],
                    terminal_reserve=0,
                    cap=cap,
                    feeder_cap=feeder_cap,
                )
                static_actions.append(a)
                s_sim = max(0, min(cap, s_sim + a))

        for t in range(horizon_total):
            if mode == "open_loop":
                act = static_actions[t]
                if soc + act < 0 or soc + act > cap:
                    act = max(-soc, min(cap - soc, act))
            else:
                # Rolling forecast: current shock decays over lookahead window
                cur_shock = true_demands[t] - base_demands[t]
                f_win = [
                    max(1.0, base_demands[k] + (0.75 ** (k - t)) * cur_shock)
                    for k in range(t, min(horizon_total, t + lookahead_h))
                ]
                p_win = prices[t : min(horizon_total, t + lookahead_h)]
                reserve = 3 if mode == "rolling_with_reserve" else 0
                act = _solve_det_dla_dp(soc, f_win, p_win, terminal_reserve=reserve, cap=cap, feeder_cap=feeder_cap)

            grid_buy = max(0.0, true_demands[t] + act)
            overload = max(0.0, grid_buy - feeder_cap)
            if overload > 0.0:
                boundary_misses += 1
            total_cost += prices[t] * grid_buy + 60.0 * overload
            soc = max(0, min(cap, soc + act))

    return {
        "avg_cost": round(total_cost / n_episodes, 2),
        "boundary_misses": round(boundary_misses / n_episodes, 3),
    }


def simulate() -> Dict[str, object]:
    open_loop = _eval_policy("open_loop")
    rolling_naive = _eval_policy("rolling_naive")
    rolling_reserve = _eval_policy("rolling_with_reserve")

    return {
        "lab_id": "lab07_direct_lookahead_and_rolling_forecasts",
        "topic": "Direct Lookahead Approximations (DLAs) & Rolling Forecasts",
        "fundamental_limit": "boundary_constraint",
        "metrics": {
            "open_loop_avg_cost": open_loop["avg_cost"],
            "open_loop_boundary_misses": open_loop["boundary_misses"],
            "rolling_naive_avg_cost": rolling_naive["avg_cost"],
            "rolling_naive_boundary_misses": rolling_naive["boundary_misses"],
            "rolling_reserve_avg_cost": rolling_reserve["avg_cost"],
            "rolling_reserve_boundary_misses": rolling_reserve["boundary_misses"],
        },
        "takeaway": (
            f"Rolling re-planning cuts feeder boundary misses from {open_loop['boundary_misses']} "
            f"(open-loop, cost {open_loop['avg_cost']}) to {rolling_naive['boundary_misses']} "
            f"(cost {rolling_naive['avg_cost']}), and adding a horizon-cutoff reserve lowers "
            f"average cost further to {rolling_reserve['avg_cost']} (misses {rolling_reserve['boundary_misses']})."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
