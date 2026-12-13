# Deep Survey 09: Hybrid Policies & The 5-Regime Energy Storage Benchmark

## 1. Evidence Pinning & Inspected Local Sources
- **Primary Course Source:** `raw-material/auto-ingested/orf-544-week-7-uncertainty-and-designing-policies.txt`
  - `sha256`: `be4a508cec4650818d68fdd83c8b97ce7ef9aca194b4c154c238f8ef6b4b8425`
  - `inspection_scope`: `selected_sections_read` (Pages 76–85 / Lines 1242–1332, Four Classes of Policies & Energy Storage 5-Problem-Class Benchmark)
- **Frontier Synthesis Anchor:** `raw-material/frontier-sources/rlso-20-chapter-architecture-and-convex-adp.md`
  - `sha256`: `199b073eb66072e137a278a1ead41df0cb6f047e2c8feaada73751fff9130ae4`
  - `inspection_scope`: `complete_source_read`

---

## 2. Why No Single Pure Policy Class Wins Everywhere
In Powell & Meisel's energy storage benchmark (`orf-544-week-7-uncertainty-and-designing-policies.txt`, Pages 82–84), a grid-scale battery operator must decide when to charge, discharge, or hold energy under uncertain electricity prices, wind supply, and demand. Powell constructs five distinct problem regimes from the exact same physical system and tests all four fundamental policy classes:

1. **Problem Class 1 — Best for PFAs:** Highly stochastic, heavy-tailed electricity prices with stationary data. A simple threshold Policy Function Approximation (charge below $p_1$, discharge above $p_2$) captures price spikes without relying on noisy forecasts.
2. **Problem Class 2 — Best for CFAs:** Stochastic prices and wind (not heavy-tailed) with stationary data. A Cost Function Approximation optimizing over a horizon $H$ with tunable upper/lower storage bounds $(u, l)$ hedges against uncertainty inside a tractable linear program.
3. **Problem Class 3 — Best for VFAs:** Time-varying loads with inaccurate wind forecasts and moderate noise. A piecewise-linear, concave Value Function Approximation in battery energy $V_t(R_t)$ indexed by time learns the marginal value of stored energy directly from simulation rather than trusting bad forecasts.
4. **Problem Class 4 — Best for Deterministic Lookaheads (DLAs):** Low-noise regime with accurate forecasts. A classical rolling-horizon deterministic optimization over horizon $H$ plans accurately without extra approximation bias.
5. **Problem Class 5 — Best for Hybrid Policies:** Stochastic prices and wind, nonstationary data, and noisy forecasts. No pure class dominates; a **hybrid policy** (such as **DLA+CFA** using a deterministic lookahead with tunable reserve/robustness parameters, **VFA+PFA**, or **CFA+PFA**) wins (`rlso-20-chapter-architecture-and-convex-adp.md`, Claim 3).

---

## 3. Anatomy of Hybrid Policies (DLA+CFA, VFA+PFA, CFA+PFA)
Hybrid policies combine the strengths of two policy classes while neutralizing each other's proxy errors (`orf-544-week-7-uncertainty-and-designing-policies.txt`, Page 83; `rlso-20-chapter-architecture-and-convex-adp.md`):
- **DLA + CFA (Parameterized Lookahead):** Uses a deterministic rolling-horizon optimization over $H$ periods (DLA) to handle time-varying forecasts, *augmented* with tunable parameters $\theta$ (e.g., upper/lower reserve bounds $(u, l)$ or forecast multipliers) tuned via simulator policy search (CFA) to hedge against forecast error.
- **VFA + PFA:** Uses a time-indexed Value Function Approximation to capture downstream storage value under diurnal load shifts, paired with price-threshold PFA rules for extreme real-time price spikes.
- **CFA + PFA:** Embeds a parameterized cost/constraint buffer inside a short-horizon optimization while delegating fast reactive switching to a threshold rule.

---

## 4. 3-Lens Triangulation & Fundamental Limit
- **Academia:** Powell's 5-regime benchmark proves that **any** of the four policy classes can be best depending on data stationarity, tail heaviness, and forecast accuracy ("any policy might be best depending on the data," Page 84).
- **Industrial Lab:** Combining lookahead planners with learned value/cost parameters (e.g., AlphaGo's MCTS + policy/value networks, or parameterized MPC) is the dominant pattern when environments are both nonstationary and noisy.
- **Industry Production:** Grid operators and supply-chain planners routinely run deterministic MILP/LP lookaheads (DLA) but manually add safety stock or reserve margins—turning an ad-hoc hack into a principled **DLA+CFA** hybrid once tuned in a simulator.
- **Fundamental Limit (`incentive_or_proxy_gap`):** Every pure policy relies on a simplified **proxy** (a static price threshold, a point forecast, or a stationary value table). When the world is nonstationary and forecasts are noisy, any single proxy misaligns the policy's objective from true long-run value; hybridization tunes a corrective buffer directly against the true simulator objective to close that proxy gap.
