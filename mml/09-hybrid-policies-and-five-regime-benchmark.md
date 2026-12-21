# Why does no single decision rule win in all five energy-storage regimes, and when does a blend beat every pure rule?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** rule, forecast, buffer, shift, blend

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** A town battery operator faces wild electricity prices one month and steady weather forecasts the next. Why does a single fixed rule lose money when the weather or price pattern shifts?

Each simple rule relies on one shortcut, such as trusting a price cutoff or trusting a weather forecast. When prices swing wildly or a forecast turns noisy, that shortcut breaks down. Adding a tunable buffer to a planned rule creates a blend that absorbs forecast errors during a shift. However, if the shift happens faster than you can tune the buffer, even a blend falls behind.

## 5-Rung Why-Ladder (Fundamental Limit: `incentive_or_proxy_gap`)
1. **What changed:** Powell and Meisel benchmarked all four pure rule classes (direct cutoff rules, safety-buffer planners, future-value tables, and deterministic rolling lookaheads) and blended hybrids (lookahead-plus-buffer, value-plus-cutoff, buffer-plus-cutoff) across five distinct test conditions of the same energy storage problem.
2. **Why it helps:** Each pure rule relies on a different structural proxy—price cutoffs ignore time-varying load, deterministic lookaheads trust point forecasts, and static value tables lag shifting conditions—whereas a hybrid pairs a forward plan or value table with a tunable reserve parameter tuned directly in a simulator.
3. **Why that matters:** Closes the mismatch between a simplified planning proxy and the true stochastic payoff when volatility and forecast accuracy change across regimes.
4. **Simple picture:** Driving with both a weather map and a spare gas can: the map plans your route for tomorrow's hills, while the spare can protects you when the forecast misses a headwind.
5. **What would disprove it:** If a single pure rule class (such as pure deterministic lookahead or pure threshold cutoff) achieves the highest fraction of hindsight-optimal profit across all five energy-storage conditions without blending or switching, the multi-condition hybrid advantage is falsified.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A baker uses a weekly sales forecast to order flour, but keeps a tuned extra sack on the shelf whenever weekend foot traffic becomes unpredictable.
- **Where the analogy breaks:** A baker adjusts flour stock by intuition once a week, whereas a blended lookahead-plus-buffer (DLA+CFA) storage controller solves a multi-period linear program every hour with reserve bounds tuned over simulated sample paths.
- **Boundary / counterexample:** Hybrid policies add tuning overhead and require a simulator that reflects true nonstationary dynamics; in low-noise regimes with accurate forecasts, a pure deterministic lookahead already suffices.
- **Transfer puzzle:** A cloud computing team allocates servers using a 24-hour traffic forecast. During calm weeks the forecast is 98% accurate, but during product launches traffic spikes unpredictably and forecast errors double. *Why should the team switch from a pure forecast-driven planner to a hybrid planner with a tuned capacity buffer during launch weeks?*
  - *Strong answer:* Explains that during calm weeks a pure forward plan matches reality, but during launch weeks forecast errors create a proxy gap so pairing the planner with a simulator-tuned reserve buffer prevents under-provisioning.
  - *Common misconception:* Claims the pure forecast planner will fix itself simply by re-running more frequently, or claims a static cutoff rule can replace forecasting altogether.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Five-Regime Energy Storage Benchmark** (Five test worlds built from one battery model where each of the four pure rules and a blend wins in its matching world), **DLA+CFA Hybrid** (A rolling forward plan paired with tunable reserve bounds that protect against bad forecasts), **VFA+PFA Hybrid** (A learned future-value table paired with fast price-cutoff rules for sudden spikes)
- **Source:** `research/deep-surveys/09-hybrid-policies-and-five-regime-benchmark.md` (SHA-256: `dd09bb529a623a42…`)
- **What proof does not establish:** Does not provide a closed-form theorem predicting exact regime boundaries without running simulator evaluations on the specific cost and noise distributions.
