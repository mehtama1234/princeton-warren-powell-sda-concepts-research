#!/usr/bin/env python3
"""Lab 02: Universal Modeling Framework Five Elements (Boundary Constraint Limit)."""
from __future__ import annotations

import random


def simulate(seed: int = 54402, episodes: int = 150, horizon: int = 24) -> dict:
    rng = random.Random(seed)
    r_max = 10.0

    heuristic_rewards = []
    heuristic_violations = 0
    umf_rewards = []
    umf_violations = 0

    for _ in range(episodes):
        # True hidden demand regime: 0 = low (mean 2), 1 = high (mean 6)
        regime = rng.choice([0, 1])
        true_mean = 2.0 if regime == 0 else 6.0

        # 1. Incomplete heuristic: ignores belief B_t and does not clamp to X_t(S_t)
        r_h = 5.0
        rew_h = 0.0
        for _t in range(horizon):
            x_h = 4.0  # fixed heuristic replenishment ignoring bounds and belief
            if r_h + x_h > r_max or r_h + x_h < 0.0:
                heuristic_violations += 1
            r_post = min(r_max, max(0.0, r_h + x_h))
            w_demand = max(0.0, rng.gauss(true_mean, 1.2))
            sold = min(r_post, w_demand)
            missed = max(0.0, w_demand - r_post)
            rew_h += sold * 8.0 - x_h * 3.0 - missed * 4.0
            r_h = r_post - sold
        heuristic_rewards.append(rew_h)

        # 2. UMF 5-element policy: tracks S_t = (R_t, I_t, B_t), enforces x_t in X_t(S_t)
        r_u = 5.0
        b_mean = 4.0  # belief state B_t (Bayesian/recursive mean estimate)
        b_count = 1.0
        rew_u = 0.0
        for _t in range(horizon):
            # Feasible region X_t(S_t): 0 <= x_t <= r_max - r_u
            desired_target = min(r_max, b_mean + 1.5)
            x_u = max(0.0, min(r_max - r_u, desired_target - r_u))
            if r_u + x_u > r_max + 1e-9 or x_u < -1e-9:
                umf_violations += 1
            r_post = r_u + x_u
            w_demand = max(0.0, rng.gauss(true_mean, 1.2))
            sold = min(r_post, w_demand)
            missed = max(0.0, w_demand - r_post)
            rew_u += sold * 8.0 - x_u * 3.0 - missed * 4.0
            # Transition S^M updates both physical state R_t and belief state B_t
            r_u = r_post - sold
            b_count += 1.0
            b_mean = b_mean + (w_demand - b_mean) / b_count
        umf_rewards.append(rew_u)

    mean_h = sum(heuristic_rewards) / episodes
    mean_u = sum(umf_rewards) / episodes
    return {
        "lab_id": "lab02_universal_modeling_framework_five_elements",
        "topic": "Universal Modeling Framework: Five Elements",
        "fundamental_limit": "boundary_constraint",
        "metrics": {
            "episodes": episodes,
            "incomplete_heuristic_reward": round(mean_h, 2),
            "umf_five_element_reward": round(mean_u, 2),
            "incomplete_boundary_violations": heuristic_violations,
            "umf_boundary_violations": umf_violations,
        },
        "takeaway": (
            "Explicitly separating S_t = (R_t, I_t, B_t) and enforcing X_t(S_t) eliminates "
            "feasibility boundary violations while adapting decisions via belief transitions."
        ),
    }


if __name__ == "__main__":
    import json

    print(json.dumps(simulate(), indent=2))
