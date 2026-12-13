"""Deterministic Zero-GPU Lab 12: Stepsize Policies & Nonconvex Stochastic Tuning.

Contrasts deterministic harmonic stepsizes a/(a+n) against adaptive Kesten
(sign-flip) and BAKF-style bias-variance stepsizes on a nonstationary target
with a mid-run regime shift, plus a 2-RSG multi-start nonconvex tuning check.
"""
from __future__ import annotations

import math
import random
from typing import Dict


def _track_regime_shift(rule: str, steps: int = 300, shift_at: int = 150, seed: int = 202) -> float:
    rng = random.Random(seed)
    mu_est = 10.0
    a_param = 5.0

    # Kesten state
    sign_flips = 0
    prev_err = 0.0

    # BAKF-style bias/variance state
    beta_hat = 0.0
    var_hat = 4.0
    eta = 0.2

    post_shift_sq_err = 0.0
    post_count = 0

    for n in range(1, steps + 1):
        true_mean = 25.0 if n > shift_at else 10.0
        obs = true_mean + rng.gauss(0.0, 2.0)
        err = obs - mu_est

        if rule == "harmonic":
            alpha = a_param / (a_param + n)
        elif rule == "kesten":
            if n > 1 and err * prev_err < 0.0:
                sign_flips += 1
            elif n > 1 and abs(err) > 4.0:
                # Reset flip counter on large persistent excursion
                sign_flips = max(0, sign_flips - 1)
            alpha = max(1.0 / n, a_param / (a_param + sign_flips))
            prev_err = err
        else:  # bakf
            beta_hat = (1.0 - eta) * beta_hat + eta * err
            var_hat = (1.0 - eta) * var_hat + eta * (err * err)
            bias_sq = beta_hat * beta_hat
            alpha = max(1.0 / n, bias_sq / max(1e-6, bias_sq + var_hat))

        mu_est = (1.0 - alpha) * mu_est + alpha * obs
        if n > shift_at:
            post_shift_sq_err += (mu_est - true_mean) ** 2
            post_count += 1

    return round(post_shift_sq_err / post_count, 3)


def _nonconvex_2rsg_demo(seed: int = 13) -> Dict[str, float]:
    # Nonconvex 1D landscape f(x) = 0.1*(x-2)^2 + 1.5*sin(1.8*x) with multiple local minima
    rng = random.Random(seed)

    def _grad(x: float) -> float:
        return 0.2 * (x - 2.0) + 2.7 * math.cos(1.8 * x) + rng.gauss(0.0, 0.3)

    def _obj(x: float) -> float:
        return 0.1 * (x - 2.0) ** 2 + 1.5 * math.sin(1.8 * x)

    candidates = []
    for start in (-3.0, 0.0, 3.0, 5.0):
        x = start
        stop_r = rng.randint(15, 35)
        for k in range(1, stop_r + 1):
            x -= 0.08 * _grad(x)
        est_grad = sum(_grad(x) for _ in range(10)) / 10.0
        candidates.append((abs(est_grad), x, _obj(x)))

    single_val = round(candidates[0][2], 3)
    best_2rsg = min(candidates, key=lambda item: item[0])
    return {
        "single_rsg_obj": single_val,
        "two_phase_rsg_obj": round(best_2rsg[2], 3),
    }


def simulate() -> Dict[str, object]:
    harm_mse = _track_regime_shift("harmonic")
    kest_mse = _track_regime_shift("kesten")
    bakf_mse = _track_regime_shift("bakf")
    rsg = _nonconvex_2rsg_demo()

    return {
        "lab_id": "lab12_stepsizes_and_nonconvex_policy_tuning",
        "topic": "Stepsizes & Nonconvex Stochastic Policy Tuning",
        "fundamental_limit": "feedback_or_delay",
        "metrics": {
            "harmonic_post_shift_mse": harm_mse,
            "kesten_post_shift_mse": kest_mse,
            "bakf_post_shift_mse": bakf_mse,
            "single_rsg_obj": rsg["single_rsg_obj"],
            "two_phase_rsg_obj": rsg["two_phase_rsg_obj"],
        },
        "takeaway": (
            f"After a mid-run regime shift, harmonic a/(a+n) stalls with {harm_mse} MSE, while "
            f"adaptive Kesten ({kest_mse}) and BAKF ({bakf_mse}) track the new regime; 2-RSG selection "
            f"improves nonconvex objective from {rsg['single_rsg_obj']} to {rsg['two_phase_rsg_obj']}."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
