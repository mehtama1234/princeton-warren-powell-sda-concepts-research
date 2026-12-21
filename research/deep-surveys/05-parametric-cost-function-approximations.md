# Deep Survey 05: Safety-Buffer Planners (Parametric Cost Function Approximations)

## 1. Evidence Pinning & Inspected Local Sources
- **Primary Course Source:** `raw-material/auto-ingested/orf-544-week-9-cfas-and-intro-to-mdp.txt`
  - `sha256`: `0510fea80d95e33e19861d891db21f17b9d8a6e3d85b4a08bd65ed6c6d1b6e71`
  - `inspection_scope`: `selected_sections_read` (Pages 1–15, 40–51)
- **Frontier Synthesis Anchor:** `raw-material/frontier-sources/parametric-cost-function-approximations.md`
  - `sha256`: `c4289a8808952393ad6228158039c7c84b20566320d284b9da2ff6adcd128712`
  - `inspection_scope`: `complete_source_read`

---

## 2. Core Problem & Mechanism
When a decision problem has hundreds or thousands of moving parts—such as power grid storage, factory ordering, or truckload dispatching—building giant future-value tables or branching scenario trees becomes far too slow to compute. On the other hand, running a fast average-forecast planner that plugs in a single expected demand $\hat{D}_t$ ignores surprises. That leaves warehouses short when demand spikes and leaves delayed shipments stranded.

**Safety-buffer planners** (called *Parametric Cost Function Approximations* in Powell's notes) solve this by keeping the fast average-forecast planner intact and adding a small list of tunable numbers $\theta$ inside its cost numbers or limits:
$$\text{Choice}(S_t \mid \theta) = \arg\max_{x \in \mathcal{X}_t(\theta)} \text{ApproxScore}(S_t, x \mid \theta)$$
where $\theta$ adjusts either the planner's constraint limits (such as extra reserve stock) or its cost numbers (such as extra rewards for serving delayed jobs). Those few numbers $\theta$ are then tuned in an outer simulator loop:
$$\min_\theta \; \mathbb{E}\left\{ \sum_{t=0}^T \text{TrueCost}(S_t, \text{Choice}(S_t \mid \theta)) \right\}$$
using simulator policy search (`orf-544-week-9-cfas-and-intro-to-mdp.txt`, Pages 3–5).

---

## 3. Concrete Examples from Inspected Sources
1. **Supplier Ordering with Safety Reserves (Pages 7–9):**
   - A plain average-forecast planner orders $\sum_p x_{tp} \ge \hat{D}_t$ to match expected demand $\hat{D}_t$.
   - A safety-buffer planner changes that rule to $\sum_p x_{tp} \ge \hat{D}_t + \theta$, adding a tunable safety reserve $\theta$ to protect against demand spikes, shipping delays, and supplier shortfalls.
2. **Truckload Driver Dispatching (Pages 10–15):**
   - A short-sighted dispatch planner minimizes only today's cost $\sum c_{tdl} x_{tdl}$, which ignores loads that have already waited and must eventually be moved.
   - A safety-buffer planner adds a tunable bonus or late penalty parameterized by $\theta$ so delayed loads get picked up before service breaks down.
3. **Battery Storage Planning (Pages 40–51 & Frontier Source):**
   - A rolling planner schedules battery charging and selling over future hours using average forecasts.
   - A safety-buffer planner multiplies future forecasts by tunable weights $\theta_\tau$ or adds reserve limits inside the planner. When forecasts are 100% accurate, the best weights equal $\theta_i^* = 1$ (Page 46); when forecasts are noisy, tuning $\theta$ in a simulator protects against forecast errors without building slow branching trees.

---

## 4. Three-Lens View & Fundamental Limit
- **Theory:** Safety-buffer planners turn everyday industry habits—such as safety stock, late-job penalties, and exploration bonuses—into a formal family of decision rules tuned against true simulated cost (`parametric-cost-function-approximations.md`).
- **Research Labs:** Adding tunable buffers to rolling planners achieves near-best results on large battery and truck-dispatch problems while keeping fast linear-solver runtimes.
- **Real Operations:** Parameterized linear planners already run airlines, freight networks, and power grids, though teams often pick buffer numbers by guesswork instead of tuning them in a simulator.
- **Fundamental Limit (`incentive_or_proxy_gap`):** An average-forecast planner solves a **stand-in** problem using average numbers rather than true uncertain future costs. When $\theta$ is left at zero or guessed badly, the planner's stand-in incentives drift away from true long-run cost. Tuning $\theta$ in a simulator closes that gap while keeping the solver fast. In `lab05_parametric_cost_function_approximations`, tuning a reserve of **3.0** units cut average cost by **11.0%** (**744.526** down to **662.605**) and cut the shortage rate from **0.494** (49.4%) to **0.1565** (15.65%).
