# RLSO 20-Chapter Architecture, Convex ADP & Stepsize Policies

- **Primary Source:** https://warrenpowell.org/rlso/ (Accessed 2026-12-13)
- **Local Course Anchors:**
  - `raw-material/auto-ingested/orf-544-week-11-approximate-dynamic-prograrmming-monotonicity-an.txt`
  - `raw-material/auto-ingested/orf-544-week-3-derivative-based-stochastic-optimization.txt`
  - `raw-material/auto-ingested/ghadimi-stochastic-optimization-for-nonconvex-problems-feb-25.txt`

## Verified Claims
1. **Convex / Piecewise-Linear VFAs for Resource Allocation (Chapter 18):** High-dimensional fleet, blood, and freight allocation problems exhibit concavity/convexity in the post-decision resource vector $R_t^x$, enabling scalable Benders cuts and piecewise-linear separable VFAs.
2. **Stepsize Policies as a Sequential Decision Problem (Chapters 5–6):** Choosing a stepsize $\alpha_n$ in stochastic gradient or TD updates is itself a sequential decision problem; deterministic harmonic rules ($a/(a+n)$) stall on non-stationary targets, whereas adaptive/stochastic rules (Kesten, AdaGrad-style) track shifting regimes.
3. **Hybrid Policies & 5-Regime Energy Storage (Chapter 11):** Combining policy classes (e.g., Det-DLA + CFA, VFA + PFA) outperforms pure classes across shifting forecast-accuracy and volatility regimes.
