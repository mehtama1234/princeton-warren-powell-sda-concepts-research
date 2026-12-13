"""Deterministic Zero-GPU Lab 10: Multiagent UMF & Partial Observability.

Simulates Powell's Two-Agent Newsvendor Game (asymmetric underage/overage costs
causing field request inflation) and a 3-echelon Beer Game supply chain to
quantify bias correction via agent belief states and bullwhip amplification.
"""
from __future__ import annotations

import random
from typing import Dict, List


def _two_agent_newsvendor(bias_aware: bool, rounds: int = 250, seed: int = 77) -> Dict[str, float]:
    rng = random.Random(seed)
    # Field: c_u=10, c_o=2; Central: c_u=5, c_o=5
    true_bias_est = 0.0
    total_central_cost = 0.0
    total_field_cost = 0.0
    alpha = 0.15

    for _ in range(rounds):
        actual_demand = max(0.0, 20.0 + rng.gauss(0.0, 4.0))
        field_est = actual_demand + rng.gauss(0.0, 1.5)
        # Field agent pads request due to asymmetric c_u=10 vs c_o=2
        field_request = max(0.0, field_est + 4.5)

        if bias_aware:
            alloc = max(0.0, field_request - true_bias_est)
        else:
            alloc = field_request

        under = max(0.0, actual_demand - alloc)
        over = max(0.0, alloc - actual_demand)
        total_central_cost += 5.0 * under + 5.0 * over
        total_field_cost += 10.0 * under + 2.0 * over

        # Post-event: central observes actual demand and updates belief over field bias
        observed_bias = field_request - actual_demand
        true_bias_est = (1.0 - alpha) * true_bias_est + alpha * observed_bias

    return {
        "central_avg_cost": round(total_central_cost / rounds, 3),
        "field_avg_cost": round(total_field_cost / rounds, 3),
        "learned_bias": round(true_bias_est, 3),
    }


def _beer_game_bullwhip(steps: int = 60, seed: int = 99) -> float:
    rng = random.Random(seed)
    # 3 echelons using anchor-and-adjustment ordering with 1-step lag
    demands: List[float] = []
    factory_orders: List[float] = []
    inv = [12.0, 12.0, 12.0]
    backlog = [0.0, 0.0, 0.0]
    incoming = [4.0, 4.0, 4.0]
    target = 12.0

    for t in range(steps):
        cust_d = 4.0 + (2.0 if t >= 10 else 0.0) + rng.gauss(0.0, 0.5)
        demands.append(cust_d)
        downstream_order = cust_d

        for e in range(3):
            inv[e] += incoming[e]
            net = inv[e] - backlog[e] - downstream_order
            if net >= 0:
                inv[e] = net
                backlog[e] = 0.0
            else:
                inv[e] = 0.0
                backlog[e] = -net
            order = max(0.0, downstream_order + 0.55 * (target - (inv[e] - backlog[e])))
            incoming[e] = order
            downstream_order = order
        factory_orders.append(downstream_order)

    def _var(xs: List[float]) -> float:
        m = sum(xs) / len(xs)
        return sum((x - m) ** 2 for x in xs) / len(xs)

    return round(_var(factory_orders) / max(1e-9, _var(demands)), 3)


def simulate() -> Dict[str, object]:
    naive = _two_agent_newsvendor(bias_aware=False)
    aware = _two_agent_newsvendor(bias_aware=True)
    bullwhip_ratio = _beer_game_bullwhip()

    return {
        "lab_id": "lab10_multiagent_umf_and_partial_observability",
        "topic": "Multiagent UMF & Partial Observability",
        "fundamental_limit": "information",
        "metrics": {
            "naive_central_avg_cost": naive["central_avg_cost"],
            "bias_aware_central_avg_cost": aware["central_avg_cost"],
            "learned_field_bias": aware["learned_bias"],
            "beer_game_bullwhip_ratio": bullwhip_ratio,
        },
        "takeaway": (
            f"Tracking field reporting bias in central command's belief state cuts central average cost "
            f"from {naive['central_avg_cost']} to {aware['central_avg_cost']} (learned bias {aware['learned_bias']}), "
            f"while Beer Game anchor-and-adjustment amplifies demand variance by {bullwhip_ratio}x."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
