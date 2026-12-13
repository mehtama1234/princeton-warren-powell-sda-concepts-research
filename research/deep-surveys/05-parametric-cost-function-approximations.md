# Deep Survey 05: Parametric Cost Function Approximations (CFAs)

## 1. Evidence Pinning & Inspected Local Sources
- **Primary Course Source:** `raw-material/auto-ingested/orf-544-week-9-cfas-and-intro-to-mdp.txt`
  - `sha256`: `0510fea80d95e33e19861d891db21f17b9d8a6e3d85b4a08bd65ed6c6d1b6e71`
  - `inspection_scope`: `selected_sections_read` (Pages 1–15, 40–51)
- **Frontier Synthesis Anchor:** `raw-material/frontier-sources/parametric-cost-function-approximations.md`
  - `sha256`: `c4289a8808952393ad6228158039c7c84b20566320d284b9da2ff6adcd128712`
  - `inspection_scope`: `complete_source_read`

---

## 2. Core Problem & Mechanism
In high-dimensional sequential decision problems (such as energy storage dispatch, supplier procurement, and truckload driver dispatching), exact dynamic programming and scenario-tree stochastic programming become computationally intractable. Meanwhile, a purely deterministic optimization model using point forecasts $\hat{D}_t$ ignores uncertainty—resulting in brittle plans that under-provision reserves or leave delayed loads stranded.

**Parametric Cost Function Approximations (CFAs)** resolve this by embedding a low-dimensional vector of tunable parameters $\theta$ directly inside a deterministic optimization problem:
$$X^\pi(S_t \mid \theta) = \arg\max_{x \in \mathcal{X}_t(\theta)} \bar{C}(S_t, x \mid \theta)$$
subject to parametrically modified constraints $A_t x = b_t(\theta)$ or parametrically modified objective terms $\bar{c}_t(\theta) x$. The parameters $\theta$ are then tuned in an outer simulation loop:
$$\min_\theta \mathbb{E} \sum_{t=0}^T C(S_t, X^\pi(S_t \mid \theta))$$
using derivative-based or derivative-free policy search (`orf-544-week-9-cfas-and-intro-to-mdp.txt`, Pages 3–5).

---

## 3. Concrete Examples from Inspected Sources
1. **Supplier Procurement with Reserve Buffers (Pages 7–9):**
   - A naive deterministic model orders $\sum_{p} x_{tp} \ge \hat{D}_t$ to meet forecasted demand $\hat{D}_t$.
   - A CFA replaces the demand constraint with $\sum_{p} x_{tp} \ge \hat{D}_t + \theta$ (adding a tunable reserve buffer stock $\theta$) to hedge against demand spikes, transit delays, and supplier uncertainty.
2. **Truckload Driver Dispatching (Pages 10–15):**
   - A myopic assignment minimizes immediate cost $\sum c_{tdl} x_{tdl}$, which ignores loads that have already been delayed and eventually must be served.
   - A CFA modifies the objective cost by adding a delay penalty or bonus term parameterized by $\theta$ so delayed loads are prioritized before service levels collapse.
3. **Energy Storage Optimization / Hybrid Lookahead-CFA (Pages 40–51 & Frontier Source):**
   - A deterministic lookahead model plans battery charge/discharge over a rolling horizon using point forecasts.
   - A CFA injects tunable forecast multipliers $\theta_\tau$ ($\tau = t' - t$) or reserve constraints into the lookahead model. When forecasts are perfect, $\theta_i^* = 1$ (Page 46); when forecasts are uncertain, tuning $\theta$ in a stochastic simulator hedges against forecast errors without building exponential scenario trees.

---

## 4. 3-Lens Triangulation & Fundamental Limit
- **Academia:** CFAs unify heuristic industrial practices (reserve margins, slack penalties, UCB/IE bonuses) under a formal policy class tuned via stochastic optimization (`parametric-cost-function-approximations.md`).
- **Industrial Lab:** Hybrid Lookahead-CFAs achieve near-optimal stochastic control on high-dimensional energy storage and fleet dispatch while preserving fast LP/MILP solve times.
- **Industry Production:** Parameterized deterministic LP/MILP solvers are the workhorse of airline, freight, and grid operations, though parameterization structure ($\theta$ placement) is often designed ad hoc.
- **Fundamental Limit (`incentive_or_proxy_gap`):** A deterministic optimization model solves a *proxy* objective over *proxy* point forecasts. When $\theta$ is untuned or misaligned, the proxy incentives diverge from true long-run stochastic cost; tuning $\theta$ in a simulator closes this proxy gap without abandoning deterministic solver speed.
