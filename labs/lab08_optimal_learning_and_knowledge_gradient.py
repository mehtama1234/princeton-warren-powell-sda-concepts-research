"""Deterministic Zero-GPU Lab 08: Optimal Learning & The Knowledge Gradient (KG).

Implements exact closed-form Knowledge Gradient (Powell & Ryzhov, Chapter 4)
using pure Python stdlib on an offline ranking-and-selection benchmark with
finite experimental budget N, comparing KG against Greedy and Uniform policies.
"""
from __future__ import annotations

import math
import random
from typing import Dict, List


def _norm_pdf(z: float) -> float:
    return math.exp(-0.5 * z * z) / math.sqrt(2.0 * math.pi)


def _norm_cdf(z: float) -> float:
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def _kg_scores(means: List[float], variances: List[float], meas_var: float) -> List[float]:
    k = len(means)
    scores: List[float] = []
    for x in range(k):
        best_other = max(means[j] for j in range(k) if j != x)
        sig_tilde_sq = variances[x] / (1.0 + meas_var / variances[x])
        sig_tilde = math.sqrt(sig_tilde_sq)
        zeta = -abs(means[x] - best_other) / sig_tilde
        f_zeta = zeta * _norm_cdf(zeta) + _norm_pdf(zeta)
        scores.append(sig_tilde * f_zeta)
    return scores


def _run_benchmark(policy: str, n_trials: int = 200, n_alts: int = 8, budget: int = 12, seed: int = 101) -> Dict[str, float]:
    rng = random.Random(seed)
    meas_var = 4.0
    meas_std = math.sqrt(meas_var)
    prior_var = 4.0

    correct_picks = 0
    total_opp_cost = 0.0

    for t in range(n_trials):
        true_means = [rng.gauss(0.0, math.sqrt(prior_var)) for _ in range(n_alts)]
        best_true_val = max(true_means)
        best_true_idx = true_means.index(best_true_val)

        mu_bar = [0.0 for _ in range(n_alts)]
        var_bar = [prior_var for _ in range(n_alts)]

        for step in range(budget):
            if policy == "kg":
                scores = _kg_scores(mu_bar, var_bar, meas_var)
                choice = scores.index(max(scores))
            elif policy == "greedy":
                choice = mu_bar.index(max(mu_bar))
            else:  # uniform
                choice = step % n_alts

            obs = true_means[choice] + rng.gauss(0.0, meas_std)
            prec_old = 1.0 / var_bar[choice]
            prec_w = 1.0 / meas_var
            prec_new = prec_old + prec_w
            mu_bar[choice] = (prec_old * mu_bar[choice] + prec_w * obs) / prec_new
            var_bar[choice] = 1.0 / prec_new

        final_pick = mu_bar.index(max(mu_bar))
        if final_pick == best_true_idx:
            correct_picks += 1
        total_opp_cost += best_true_val - true_means[final_pick]

    return {
        "p_correct_selection": round(correct_picks / n_trials, 4),
        "avg_opportunity_cost": round(total_opp_cost / n_trials, 4),
    }


def simulate() -> Dict[str, object]:
    kg = _run_benchmark("kg")
    greedy = _run_benchmark("greedy")
    uniform = _run_benchmark("uniform")

    return {
        "lab_id": "lab08_optimal_learning_and_knowledge_gradient",
        "topic": "Optimal Learning & The Knowledge Gradient (KG)",
        "fundamental_limit": "information",
        "metrics": {
            "kg_p_correct": kg["p_correct_selection"],
            "kg_opp_cost": kg["avg_opportunity_cost"],
            "greedy_p_correct": greedy["p_correct_selection"],
            "greedy_opp_cost": greedy["avg_opportunity_cost"],
            "uniform_p_correct": uniform["p_correct_selection"],
            "uniform_opp_cost": uniform["avg_opportunity_cost"],
        },
        "takeaway": (
            f"With zero tunable parameters and a tight 12-test budget over 8 options, "
            f"Knowledge Gradient achieves {kg['p_correct_selection']} correct selection "
            f"(opportunity cost {kg['avg_opportunity_cost']}) vs. {uniform['p_correct_selection']} uniform "
            f"and {greedy['p_correct_selection']} greedy."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
