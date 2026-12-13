# Deep Survey 12: Stepsize Policies & Nonconvex Stochastic Policy Tuning

## 1. Evidence Pinning & Inspected Local Sources
- **Primary Course Source 1 (Stepsize Policies):** `raw-material/auto-ingested/orf-544-week-3-derivative-based-stochastic-optimization.txt`
  - `sha256`: `beec5b421a1992d0a91a9c9f09fa29911888cae6273414de067fa619174abcfd`
  - `inspection_scope`: `selected_sections_read` (Pages 53–54 & 87–114 / Lines 600–655 & 1088–1219, Chapter 6 Stepsizes)
- **Primary Course Source 2 (Nonconvex Stochastic Optimization):** `raw-material/auto-ingested/ghadimi-stochastic-optimization-for-nonconvex-problems-feb-25.txt`
  - `sha256`: `822082e0863f78ef367a1871c746811fbf8fca22abd52318a3e98310f3fbc3b8`
  - `inspection_scope`: `complete_source_read` (Pages 1–15 / Lines 1–206)
- **Frontier Synthesis Anchor:** `raw-material/frontier-sources/rlso-20-chapter-architecture-and-convex-adp.md`
  - `sha256`: `199b073eb66072e137a278a1ead41df0cb6f047e2c8feaada73751fff9130ae4`
  - `inspection_scope`: `complete_source_read`

---

## 2. Stepsizes as a Sequential Decision Problem
In stochastic gradient and TD value-function updates $\bar{\mu}_{n+1} = (1 - \alpha_n)\bar{\mu}_n + \alpha_n W_{n+1}$, choosing the stepsize $\alpha_n$ is itself a sequential decision problem (`rlso-20-chapter-architecture-and-convex-adp.md`, Claim 2; `orf-544-week-3-derivative-based-stochastic-optimization.txt`, Pages 87–114):
- **Harmonic Stepsize $\alpha_n = a / (a + n)$ (and $1/n$):** Satisfies classical Robbins-Monro conditions ($\alpha_n > 0, \sum \alpha_n = \infty, \sum \alpha_n^2 < \infty$, Page 54). For estimating a **stationary** mean, $1/n$ is optimal. However, in ADP value-function iteration or changing environments, data is **inherently nonstationary** (Page 114): once $n$ grows large, $a/(a+n)$ shrinks toward zero and **stalls**, ignoring regime shifts.
- **State-Dependent / Adaptive Stepsizes (Pages 93–114):**
  - **Kesten's Rule:** Decreases the stepsize *only* when consecutive stochastic gradients change sign (indicating oscillation around a stationary optimum), and keeps $\alpha_n$ large when gradients point consistently in the same direction (indicating transient drift or regime shift).
  - **Bias-Adjusted Kalman Filter (BAKF, Page 114):** Uses a single scale-free parameter $\eta$ to estimate bias vs. noise variance, behaving close to $1$ in low-noise/transient regimes and close to $1/n$ in high-noise stationary regimes (never below $1/n$).
  - **AdaGrad (Pages 97–98):** Scales per-coordinate stepsizes inversely with cumulative squared gradients.

---

## 3. Nonconvex Policy Tuning (Ghadimi's RSG & 2-RSG)
When tuning policy parameters $\theta$ (e.g., CFA buffers, PFA thresholds, or neural policies) via simulation (`ghadimi-stochastic-optimization-for-nonconvex-problems-feb-25.txt`, Pages 6–15), the objective $f(x) = \mathbb{E}[F(x, \xi)]$ is **nonconvex**:
- **No $\epsilon$-Optimal Rate:** Unlike convex problems ($O(1/\epsilon^2)$ to $\epsilon$-optimality), no convergence rate can be guaranteed to find an $\epsilon$-optimal point $\mathbb{E}[f(\bar{x}) - f(x^*)] \le \epsilon$ when $f$ is nonconvex (Page 10).
- **$\epsilon$-Stationary Complexity:** Ghadimi's **Randomized Stochastic Gradient (RSG)** outputs a randomly stopped iterate $x_R$ and achieves $\mathbb{E}[\|\nabla f(\bar{x})\|] \le \epsilon$ in $O(1/\epsilon^4)$ stochastic first-order oracle calls.
- **Two-Phase RSG (2-RSG / 2-RSPG-V, Pages 11–15):** Runs $S = \lceil \log(2/\Lambda) \rceil$ trajectories (or chained warm-started runs in 2-RSPG-V) and selects the candidate with minimum empirical gradient norm, achieving high-probability $(\epsilon, \Lambda)$-stationarity in $O(\log(1/\Lambda)/\epsilon^4)$ calls.

---

## 4. 3-Lens Triangulation & Fundamental Limit
- **Academia:** Classical $O(1/n)$ stepsizes and convex $O(1/\epsilon^2)$ bounds break under nonstationary ADP targets and nonconvex policy landscapes, requiring adaptive stepsizes and stationary-point guarantees ($O(1/\epsilon^4)$).
- **Industrial Lab:** Adaptive optimizers (Adam/AdaGrad) and multi-start/warm-start tuning (analogous to 2-RSPG-V) are standard because fixed-schedule decay stalls before escaping flat saddles or tracking shifting distributions.
- **Industry Production:** Online pricing, ad bidding, and VFA-based dispatch systems fail silently when deployed with decaying harmonic stepsizes—once $n$ is large, the model stops adapting to seasonal or market shifts.
- **Fundamental Limit (`feedback_or_delay`):** Every update trades off **delayed adaptation** (shrinking $\alpha_n$ too fast ignores new regime feedback) against **noise amplification** (keeping $\alpha_n$ too large chases random noise); adaptive rules use observed gradient feedback to set that tradeoff dynamically.
