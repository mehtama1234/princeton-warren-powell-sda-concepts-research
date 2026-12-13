"""Deterministic Zero-GPU Lab 06: Value Function Approximations (VFAs) & ADP.

Demonstrates two core results from Powell ORF 544 Weeks 10-11:
1. Forward ADP using post-decision state values + monotonicity outperforms a
   myopic policy on a stochastic energy storage arbitrage problem.
2. Tabular Q-learning with noisy zero-mean rewards suffers from max-operator
   upward bias (the roulette example from Week 10), even when true value is 0.
"""
from __future__ import annotations

import random
from typing import Dict, List


def _enforce_monotone(vals: List[float]) -> List[float]:
    out = list(vals)
    for i in range(1, len(out)):
        if out[i] < out[i - 1]:
            out[i] = out[i - 1]
    return out


def _run_storage_adp(n_train: int = 300, n_eval: int = 100, seed: int = 7) -> Dict[str, float]:
    rng = random.Random(seed)
    cap = 10
    horizon = 20
    # Post-decision state value V_bar[r_post] for r_post in 0..cap
    v_bar = [0.0 for _ in range(cap + 1)]

    def eval_policy(use_vfa: bool, episodes: int, train: bool) -> float:
        total_profit = 0.0
        for ep in range(episodes):
            r = 5
            alpha = 5.0 / (5.0 + ep) if train else 0.0
            for _ in range(horizon):
                price = max(1.0, 10.0 + rng.gauss(0.0, 4.0))
                best_act = 0
                best_score = -1e9
                for x in (-2, -1, 0, 1, 2):  # +x = buy/charge, -x = sell/discharge
                    r_post = r + x
                    if 0 <= r_post <= cap:
                        imm = -price * x
                        score = imm + (v_bar[r_post] if use_vfa else 0.0)
                        if score > best_score:
                            best_score = score
                            best_act = x
                r_post = r + best_act
                total_profit += -price * best_act
                if train:
                    # Sample next-step marginal value estimate
                    next_price = max(1.0, 10.0 + rng.gauss(0.0, 4.0))
                    best_next = -1e9
                    for nx in (-2, -1, 0, 1, 2):
                        if 0 <= r_post + nx <= cap:
                            cand = -next_price * nx + v_bar[r_post + nx]
                            if cand > best_next:
                                best_next = cand
                    v_bar[r_post] = (1.0 - alpha) * v_bar[r_post] + alpha * best_next
                r = r_post
            if train:
                v_bar[:] = _enforce_monotone(v_bar)
        return total_profit / episodes

    myopic_profit = eval_policy(use_vfa=False, episodes=n_eval, train=False)
    _ = eval_policy(use_vfa=True, episodes=n_train, train=True)
    adp_profit = eval_policy(use_vfa=True, episodes=n_eval, train=False)

    return {
        "myopic_avg_profit": round(myopic_profit, 3),
        "monotonic_adp_avg_profit": round(adp_profit, 3),
    }


def _run_roulette_max_bias(n_steps: int = 2000, n_arms: int = 8, seed: int = 11) -> float:
    rng = random.Random(seed)
    q = [0.0 for _ in range(n_arms)]
    counts = [0 for _ in range(n_arms)]
    gamma = 0.9
    for _ in range(n_steps):
        a = rng.randrange(n_arms)
        counts[a] += 1
        alpha = 1.0 / (1.0 + 0.1 * counts[a])
        reward = rng.gauss(0.0, 1.0)  # true mean = 0
        target = reward + gamma * max(q)
        q[a] = (1.0 - alpha) * q[a] + alpha * target
    return round(max(q), 4)


def simulate() -> Dict[str, object]:
    storage = _run_storage_adp()
    max_q_bias = _run_roulette_max_bias()
    profit_gain = round(storage["monotonic_adp_avg_profit"] - storage["myopic_avg_profit"], 3)

    return {
        "lab_id": "lab06_value_function_approximations_and_adp",
        "topic": "Value Function Approximations (VFAs) & Approximate Dynamic Programming",
        "fundamental_limit": "waiting_or_movement",
        "metrics": {
            "myopic_avg_profit": storage["myopic_avg_profit"],
            "monotonic_adp_avg_profit": storage["monotonic_adp_avg_profit"],
            "adp_profit_gain": profit_gain,
            "roulette_max_q_bias_true_zero": max_q_bias,
        },
        "takeaway": (
            f"Post-decision monotonic ADP learns the value of holding energy (+{profit_gain} profit/episode "
            f"over myopic), while unguided Q-learning on a zero-mean game exhibits +{max_q_bias} max-operator bias."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
