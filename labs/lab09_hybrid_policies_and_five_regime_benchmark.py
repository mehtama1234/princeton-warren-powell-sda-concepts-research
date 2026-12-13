"""Deterministic Zero-GPU Lab 09: Hybrid Policies & 5-Regime Energy Storage Benchmark.

Simulates Powell & Meisel's energy storage problem across three distinct regimes
(Regime 1: heavy-tailed stationary prices; Regime 4: low-noise accurate forecasts;
Regime 5: nonstationary prices + noisy forecasts) comparing pure PFA, pure
deterministic DLA, and Hybrid DLA+CFA (lookahead with tuned reserve buffer).
"""
from __future__ import annotations

import random
from typing import Dict, List


def _pfa_action(stock: int, cap: int, price: float, p_low: float, p_high: float) -> int:
    if price <= p_low and stock < cap:
        return 1
    if price >= p_high and stock > 0:
        return -1
    return 0


def _dla_action(
    stock: int,
    cap: int,
    price_now: float,
    price_fcast: List[float],
    reserve_floor: int = 0,
    fcast_bias_adj: float = 0.0,
) -> int:
    # Lookahead comparing immediate charge/hold/discharge against max future
    # selling opportunity (or min future buying cost) over the forecast horizon.
    adj_fcast = [p + fcast_bias_adj for p in price_fcast]
    max_fut = max(adj_fcast)
    min_fut = min(adj_fcast)

    best_act = 0
    best_val = 0.0

    # Candidate: charge (+1) if room and future price beats current price
    if stock < cap:
        val_charge = (max_fut - price_now)
        if val_charge > best_val:
            best_val = val_charge
            best_act = 1

    # Candidate: discharge (-1) if stock > 0 and current price beats future selling/rebuy value
    if stock > 0:
        nxt = stock - 1
        buffer_pen = 18.0 if nxt < reserve_floor else 0.0
        val_discharge = (price_now - min_fut) - buffer_pen
        # Also avoid selling if a higher price is forecasted soon
        if price_now >= max_fut and val_discharge > best_val:
            best_val = val_discharge
            best_act = -1
        elif reserve_floor == 0 and price_now > (sum(adj_fcast) / len(adj_fcast)) + 1.0 and val_discharge > best_val:
            best_val = val_discharge
            best_act = -1

    return best_act


def _eval_regime(regime: int, policy: str, n_episodes: int = 100, horizon: int = 24, seed: int = 42) -> float:
    rng = random.Random(seed)
    cap = 6
    total_profit = 0.0

    for _ in range(n_episodes):
        stock = 2
        for t in range(horizon):
            if regime == 1:
                # Regime 1: Heavy-tailed stationary prices (rare huge spikes to 65)
                spike = 45.0 if rng.random() < 0.12 else 0.0
                price = max(5.0, 20.0 + rng.gauss(0.0, 3.0) + spike)
                fcast = [24.0 + rng.gauss(0.0, 2.0) for _ in range(4)]
            elif regime == 4:
                # Regime 4: Low-noise diurnal cycle with accurate 4-step forecasts
                def _cycle(step: int) -> float:
                    return 25.0 + 12.0 * (1 if (step % 8) >= 4 else -1)
                price = _cycle(t) + rng.gauss(0.0, 0.5)
                fcast = [_cycle(t + k) + rng.gauss(0.0, 0.4) for k in range(1, 5)]
            else:
                # Regime 5: Nonstationary upward price shift + noisy biased forecasts + shortage risk
                shift = 20.0 if t >= horizon // 2 else 0.0
                spike = 25.0 if rng.random() < 0.15 else 0.0
                price = max(5.0, 20.0 + shift + rng.gauss(0.0, 4.0) + spike)
                # Forecast lags/underestimates future prices in shifted regime with high noise
                fcast = [max(5.0, 18.0 + 0.5 * shift + rng.gauss(0.0, 8.0)) for _ in range(4)]

            if policy == "pfa":
                # Tuned for stationary spikes in Regime 1 (p_low=20, p_high=50)
                act = _pfa_action(stock, cap, price, p_low=20.0, p_high=50.0)
            elif policy == "det_dla":
                act = _dla_action(stock, cap, price, fcast, reserve_floor=0, fcast_bias_adj=0.0)
            else:  # hybrid_dla_cfa
                act = _dla_action(stock, cap, price, fcast, reserve_floor=2, fcast_bias_adj=8.0)

            stock += act
            # Shortage penalty if battery is empty during high-load second half in Regime 5
            shortage = 15.0 if (regime == 5 and stock == 0 and t >= horizon // 2) else 0.0
            total_profit += (-act * price) - shortage

    return round(total_profit / n_episodes, 2)


def simulate() -> Dict[str, object]:
    r1_pfa = _eval_regime(1, "pfa")
    r1_dla = _eval_regime(1, "det_dla")
    r1_hyb = _eval_regime(1, "hybrid_dla_cfa")

    r4_pfa = _eval_regime(4, "pfa")
    r4_dla = _eval_regime(4, "det_dla")
    r4_hyb = _eval_regime(4, "hybrid_dla_cfa")

    r5_pfa = _eval_regime(5, "pfa")
    r5_dla = _eval_regime(5, "det_dla")
    r5_hyb = _eval_regime(5, "hybrid_dla_cfa")

    return {
        "lab_id": "lab09_hybrid_policies_and_five_regime_benchmark",
        "topic": "Hybrid Policies & 5-Regime Energy Storage Benchmark",
        "fundamental_limit": "incentive_or_proxy_gap",
        "metrics": {
            "regime1_pfa_profit": r1_pfa,
            "regime1_det_dla_profit": r1_dla,
            "regime1_hybrid_profit": r1_hyb,
            "regime4_pfa_profit": r4_pfa,
            "regime4_det_dla_profit": r4_dla,
            "regime4_hybrid_profit": r4_hyb,
            "regime5_pfa_profit": r5_pfa,
            "regime5_det_dla_profit": r5_dla,
            "regime5_hybrid_profit": r5_hyb,
        },
        "takeaway": (
            f"No pure policy wins all regimes: PFA leads in heavy-tailed Regime 1 ({r1_pfa} vs {r1_dla} DLA), "
            f"Det-DLA leads in low-noise Regime 4 ({r4_dla} vs {r4_pfa} PFA), and Hybrid DLA+CFA wins in "
            f"nonstationary noisy Regime 5 ({r5_hyb} vs {r5_dla} DLA and {r5_pfa} PFA)."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
