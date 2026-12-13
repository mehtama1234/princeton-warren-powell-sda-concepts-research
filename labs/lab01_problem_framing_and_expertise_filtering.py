#!/usr/bin/env python3
"""Lab 01: Problem Framing & Expertise Filtering (Information Limit)."""
from __future__ import annotations

import random


def simulate(seed: int = 41101, episodes: int = 200, horizon: int = 20) -> dict:
    rng = random.Random(seed)
    capacity = 12
    order_cost = 4.0
    price = 10.0
    shortage_penalty = 5.0
    holding_cost = 1.0

    static_profits = []
    static_shortages = 0
    adaptive_profits = []
    adaptive_shortages = 0

    for _ in range(episodes):
        demands = [max(0, int(round(rng.gauss(6.0, 2.8)))) for _ in range(horizon)]

        # 1. Expertise-filtered static plan: pre-commits to fixed mean order = 6
        inv_s = 6
        prof_s = 0.0
        for d in demands:
            order = 6
            avail = min(capacity, inv_s + order)
            sold = min(avail, d)
            missed = max(0, d - avail)
            static_shortages += missed
            inv_s = avail - sold
            prof_s += sold * price - order * order_cost - missed * shortage_penalty - inv_s * holding_cost
        static_profits.append(prof_s)

        # 2. Sequentially framed adaptive policy: observes current inventory R_t before ordering
        inv_a = 6
        prof_a = 0.0
        target_level = 9
        for d in demands:
            order = max(0, min(capacity - inv_a, target_level - inv_a))
            avail = inv_a + order
            sold = min(avail, d)
            missed = max(0, d - avail)
            adaptive_shortages += missed
            inv_a = avail - sold
            prof_a += sold * price - order * order_cost - missed * shortage_penalty - inv_a * holding_cost
        adaptive_profits.append(prof_a)

    mean_static = sum(static_profits) / episodes
    mean_adaptive = sum(adaptive_profits) / episodes
    return {
        "lab_id": "lab01_problem_framing_and_expertise_filtering",
        "topic": "Problem Framing & Expertise Filtering",
        "fundamental_limit": "information",
        "metrics": {
            "episodes": episodes,
            "static_lp_mean_profit": round(mean_static, 2),
            "adaptive_framed_mean_profit": round(mean_adaptive, 2),
            "profit_gain": round(mean_adaptive - mean_static, 2),
            "static_shortage_units": static_shortages,
            "adaptive_shortage_units": adaptive_shortages,
        },
        "takeaway": (
            "Framing what is known before each decision (current stock R_t) vs. what arrives "
            "afterward (demand W_{t+1}) avoids the shortages and lost profit of a static solver."
        ),
    }


if __name__ == "__main__":
    import json

    print(json.dumps(simulate(), indent=2))
