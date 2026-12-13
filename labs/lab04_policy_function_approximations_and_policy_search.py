#!/usr/bin/env python3
"""Lab 04: Policy Function Approximations & Policy Search via SPSA (Feedback/Delay Limit)."""
from __future__ import annotations

import random


def _eval_battery_pfa(theta_charge: float, theta_discharge: float, seed: int, horizon: int = 48) -> float:
    """Simulate battery arbitrage PFA from ORF 544 Week 8 (charge if p < th_c, discharge if p > th_d)."""
    rng = random.Random(seed)
    soc = 2.0  # state of charge in [0, 5]
    max_soc = 5.0
    total_profit = 0.0
    price = 50.0
    for t in range(horizon):
        # Mean-reverting + diurnal price process
        diurnal = 18.0 * (1.0 if (t % 24) >= 12 else -1.0)
        price = 0.7 * price + 0.3 * (50.0 + diurnal) + rng.gauss(0.0, 8.0)
        if price < theta_charge and soc < max_soc:
            soc += 1.0
            total_profit -= price
        elif price > theta_discharge and soc > 0.0:
            soc -= 1.0
            total_profit += price
    return total_profit


def simulate(seed: int = 54404, iterations: int = 60) -> dict:
    rng = random.Random(seed)
    # Initial untuned thresholds
    th_c, th_d = 45.0, 55.0
    eval_seeds = [1000 + i for i in range(25)]

    initial_profit = sum(_eval_battery_pfa(th_c, th_d, s) for s in eval_seeds) / len(eval_seeds)

    # SPSA policy search with common random numbers (2 simulator calls per iteration)
    delta = 2.0
    for k in range(iterations):
        alpha = 0.25 / ((k + 1) ** 0.5)
        ep_seed = rng.randint(10000, 99999)
        z_c = 1.0 if rng.random() < 0.5 else -1.0
        z_d = 1.0 if rng.random() < 0.5 else -1.0

        f_plus = _eval_battery_pfa(th_c + delta * z_c, th_d + delta * z_d, ep_seed)
        f_minus = _eval_battery_pfa(th_c - delta * z_c, th_d - delta * z_d, ep_seed)
        grad_c = (f_plus - f_minus) / (2.0 * delta * z_c)
        grad_d = (f_plus - f_minus) / (2.0 * delta * z_d)

        th_c = max(15.0, min(65.0, th_c + alpha * grad_c))
        th_d = max(th_c + 5.0, min(90.0, th_d + alpha * grad_d))

    tuned_profit = sum(_eval_battery_pfa(th_c, th_d, s) for s in eval_seeds) / len(eval_seeds)
    return {
        "lab_id": "lab04_policy_function_approximations_and_policy_search",
        "topic": "Policy Function Approximations (PFAs) & Policy Search",
        "fundamental_limit": "feedback_or_delay",
        "metrics": {
            "spsa_iterations": iterations,
            "initial_theta_charge": 45.0,
            "initial_theta_discharge": 55.0,
            "tuned_theta_charge": round(th_c, 2),
            "tuned_theta_discharge": round(th_d, 2),
            "initial_mean_profit": round(initial_profit, 2),
            "tuned_mean_profit": round(tuned_profit, 2),
            "profit_improvement": round(tuned_profit - initial_profit, 2),
        },
        "takeaway": (
            "Offline SPSA with common random numbers learns better battery arbitrage cutoffs "
            "from delayed episode payoffs using only 2 simulator calls per step."
        ),
    }


if __name__ == "__main__":
    import json

    print(json.dumps(simulate(), indent=2))
