#!/usr/bin/env python3
"""Lab 03: Twelve Uncertainty Classes & Exogenous Information (Sample Support Limit)."""
from __future__ import annotations

import random


def simulate(seed: int = 54403, steps: int = 500) -> dict:
    rng = random.Random(seed)
    base_price = 20.0
    unit_cost = 10.0

    # Historical log collected under baseline price = 20.0
    hist_demands = [max(0.0, rng.gauss(50.0, 6.0)) for _ in range(steps)]

    # Candidate aggressive policy raises price to 28.0
    new_price = 28.0

    # 1. Naive static historical replay: assumes W_{t+1} is independent of x_t and no control/tail shocks
    replay_profits = [d * (new_price - unit_cost) for d in hist_demands]
    mean_replay = sum(replay_profits) / steps

    # 2. Closed-loop structural simulator with:
    #    - decision-dependent demand elasticity: mean drops by 3.2 per dollar above 20
    #    - control uncertainty: fulfillment factor in [0.75, 1.0]
    #    - rare tail shock: 5% chance of demand drop of 20 units
    live_profits = []
    for _ in range(steps):
        elastic_mean = max(5.0, 50.0 - 3.2 * (new_price - base_price))
        raw_demand = max(0.0, rng.gauss(elastic_mean, 6.0))
        if rng.random() < 0.05:
            raw_demand = max(0.0, raw_demand - 20.0)
        fulfillment_ratio = rng.uniform(0.75, 1.0)
        realized_sales = raw_demand * fulfillment_ratio
        live_profits.append(realized_sales * (new_price - unit_cost))

    mean_live = sum(live_profits) / steps
    optimism_bias = mean_replay - mean_live
    return {
        "lab_id": "lab03_twelve_uncertainty_classes_and_exogenous_info",
        "topic": "Twelve Uncertainty Classes & Exogenous Information",
        "fundamental_limit": "sample_support",
        "metrics": {
            "steps": steps,
            "static_replay_predicted_profit": round(mean_replay, 2),
            "closed_loop_live_profit": round(mean_live, 2),
            "replay_optimism_bias": round(optimism_bias, 2),
            "bias_pct_of_live": round(100.0 * optimism_bias / max(1e-6, mean_live), 1),
        },
        "takeaway": (
            "Static historical replay lacks sample support for decision-dependent demand, "
            "control/fulfillment errors, and rare tail shocks, severely overstating live profit."
        ),
    }


if __name__ == "__main__":
    import json

    print(json.dumps(simulate(), indent=2))
