# Sequential Decision Analytics from First Principles: Unifying 15 Fields Under Five Elements and Four Policy Classes

**Signal-Desk Research Monograph** | **Source Anchor:** Warren Powell's 5 Courses (`warrenpowell.org`: Framing, SDAM/ORF 411, RLSO/ORF 544, Optimal Learning, MATO) | **Verification:** 12 deterministic Zero-GPU labs (`data/exports/lab-verification-results.json`)

---

## Abstract

Real-world decisions under uncertainty—from dispatching grid batteries and hospital ambulances to allocating expiring O-negative blood and running materials-discovery experiments—are routinely broken by "expertise filtering": picking a favorite mathematical solver before framing what is actually known, what is controlled, and what arrives as a surprise.

Warren Powell's **Universal Modeling Framework (UMF)** shows that more than fifteen academic and industrial communities (MDPs, optimal control, stochastic programming, multi-armed bandits, simulation optimization, and reinforcement learning) are all special cases of **five universal elements** and **four universal policy classes** (`PFA`, `CFA`, `VFA`, `DLA`). This monograph traces the complete causal chain across all 12 pillars of Sequential Decision Analytics, grounding every mechanism in everyday language and pinning every quantitative claim to our 12 deterministic Zero-GPU labs and the six fundamental limits: `information`, `boundary_constraint`, `sample_support`, `feedback_or_delay`, `incentive_or_proxy_gap`, and `waiting_or_movement`.

---

## 1. Framing Reality Before Picking a Solver

### 1.1 Problem Framing & Expertise Filtering
When an analyst picks a linear program or Q-learning agent before interviewing the operator in plain English, timing lags and hard constraints get silently deleted to fit the solver's input format. In `lab01_problem_framing_and_expertise_filtering` (200 episodes), forcing a static LP onto a sequential inventory problem dropped mean profit from **629.01** to **541.77** (**-87.25/episode**) and nearly doubled shortages from **848** to **1,574** units.

**Fundamental Limit (`information`):** Every decision is bounded by what information is actually available at the exact moment you commit.

### 1.2 The Five Universal Elements
Separating the *problem model* from the *solution policy* reduces every sequential problem to five pieces:
1. **State `S_t = (R_t, I_t, B_t)`** — physical resources, known facts/forecasts, and uncertain beliefs.
2. **Decision `x_t = X^pi(S_t | theta)`** — constrained inside explicit feasibility bounds `X_t(S_t)`.
3. **Exogenous Information `W_{t+1}(S_t, x_t)`** — surprises arriving *after* `x_t` is locked in.
4. **Transition Function `S_{t+1} = S^M(S_t, x_t, W_{t+1})`** — exact physical, informational, and belief updates.
5. **Objective** — maximizing expected cumulative contribution over the horizon.

In `lab02_universal_modeling_framework_five_elements` (150 episodes), an incomplete heuristic suffered **1,602** boundary violations and **224.46** reward, whereas the 5-element UMF formulation achieved **0** boundary violations and **471.44** reward.

**Fundamental Limit (`boundary_constraint`):** Explicit `X_t(S_t)` and conservation laws keep policies inside feasible reality.

---

## 2. Twelve Uncertainty Classes & The Static Replay Trap

Outside events `W_{t+1}` span **12 distinct uncertainty classes**, including observation noise, prognostic forecast evolution, control/fulfillment gaps, rare tail shocks, and decision-dependent arrivals. Backtesting on static historical traces silently assumes exogenous independence—meaning customers and markets never react to new prices or policies.

In `lab03_twelve_uncertainty_classes_and_exogenous_info` (500 steps), static historical replay predicted **898.12** profit while closed-loop live deployment yielded **368.01**—an optimism bias of **530.11** (**144.0%** of live profit).

**Fundamental Limit (`sample_support`):** Static logs lack sample support for untested actions and rare tails; only structural closed-loop simulators bridge the gap.

---

## 3. The Four Universal Policy Classes & The 5-Regime Benchmark

Every conceivable decision rule falls into one of two families—**Policy Search** (`PFA`, `CFA`) or **Lookahead** (`VFA`, `DLA`)—with no fifth class:

### 3.1 Policy Function Approximations (PFAs) & Offline Policy Search
A **PFA** maps state directly to action (such as battery charge/discharge price cutoffs) in microseconds with zero embedded optimization. In `lab04_policy_function_approximations_and_policy_search` (60 iterations), offline **SPSA** with Common Random Numbers tuned `(45.0, 55.0)` to `(40.78, 54.97)` using only **2 simulator calls per step**, raising mean profit from **360.52** to **361.89** (`+1.37`).

**Fundamental Limit (`feedback_or_delay`):** Offline paired trials absorb delayed episode payoffs before millisecond online execution.

### 3.2 Parametric Cost Function Approximations (CFAs)
A **CFA** keeps a fast deterministic LP/MILP intact and injects tunable reserve buffers or cost penalties `theta`, tuned in an outer simulator. In `lab05_parametric_cost_function_approximations`, tuning a single reserve buffer to `theta = 3.0` cut average cost by **11.0%** (**744.526** to **662.605**) and slashed shortage rate from **0.494** to **0.1565** without slowing the inner solver.

**Fundamental Limit (`incentive_or_proxy_gap`):** Outer-loop tuning closes the gap between a deterministic proxy model and true stochastic cost.

### 3.3 Value Function Approximations (VFAs) & Piecewise-Linear Scaling
Evaluating a VFA at the **post-decision state** `S_t^x` removes the random-outcome loop from the decision step, while **monotonicity** shares updates across neighboring states. In `lab06_value_function_approximations_and_adp`, monotonic ADP raised profit from **50.117** (myopic) to **92.667** (**+42.55/episode**), whereas unguided Q-learning on a zero-mean roulette game hallucinated **+3.4333** max-operator bias.

For high-dimensional vector resources (`R_t`), **Separable Piecewise-Linear Concave VFAs (SPWL)** embed decreasing marginal slopes directly inside fast LPs. In `lab11_vector_resource_allocation_and_piecewise_vfas`, SPWL learned concave O-negative blood slopes (**20.54** for unit 1 down to **4.0** for unit 4), cutting shortage cost from **146.95** (myopic) to **133.0** and total cost from **155.31** to **148.96**.

**Fundamental Limit (`waiting_or_movement`):** Concave post-decision slopes price the exact opportunity cost of holding vs. moving each marginal unit.

### 3.4 Direct Lookahead Approximations (DLAs) & The 5-Regime Winner Map
Rolling **DLAs** re-solve an explicit horizon `t .. t+H` every step as fresh forecasts arrive. In `lab07_direct_lookahead_and_rolling_forecasts`, rolling re-planning cut feeder boundary misses from **7.263** (open-loop, cost **2,184.72**) to **2.7** (cost **1,887.56**), and adding a horizon-cutoff reserve lowered cost further to **1,876.12** (misses **2.85**).

Crucially, `lab09_hybrid_policies_and_five_regime_benchmark` proves that **no single pure policy wins all five energy-storage regimes**:
- **Heavy-tailed Regime 1:** Threshold PFA leads (**69.91** vs **64.07** Det-DLA, **51.93** Hybrid).
- **Low-noise Regime 4:** Det-DLA dominates (**287.93** vs **-51.84** PFA, **33.12** Hybrid).
- **Nonstationary noisy Regime 5:** **Hybrid DLA+CFA wins (54.15)**, beating both PFA (**51.74**) and Det-DLA (**19.19**).

---

## 4. Optimal Learning, Multiagent UMF & Adaptive Stepsizes

### 4.1 Optimal Learning & Knowledge Gradient (KG)
When tests are expensive, **Knowledge Gradient** maximizes the one-step expected gain in the best final `argmax` with **zero tunable parameters**. In `lab08_optimal_learning_and_knowledge_gradient` (12-test budget over 8 options), KG achieved **0.61** correct selection (**0.3935** opportunity cost), beating uniform (**0.525**, **0.6365**) and greedy (**0.375**, **0.9853**).

**Fundamental Limit (`information`):** KG concentrates scarce budget strictly where beliefs can still overturn the winner.

### 4.2 Multiagent UMF & Partial Observability
Separating the environment (`q = 0`) from each controlling agent (`q`) with explicit belief states `B_t^q` and message biases replaces intractable joint POMDPs. In `lab10_multiagent_umf_and_partial_observability`, tracking field reporting bias (**4.104**) cut central Newsvendor cost from **21.786** to **6.638** (**3.28x** reduction), while uncoordinated Beer Game ordering amplified demand variance by **5.663x**.

### 4.3 Adaptive Stepsizes & Nonconvex Policy Tuning
A stepsize `alpha_n` is itself a sequential policy. In `lab12_stepsizes_and_nonconvex_policy_tuning`, after a mid-run regime shift, deterministic harmonic `a/(a+n)` froze at **25.736** MSE, whereas **Kesten** reached **8.727** and **BAKF** (Bias-Adjusted Kalman Filter) tracked the shift at **2.694** MSE (**9.55x** lower). Pairing with **2-RSG** multi-seed selection improved nonconvex policy tuning from **2.387** to **-1.463**.

**Fundamental Limit (`feedback_or_delay`):** Separating bias from noise lets adaptation speed up during shifts and smooth out during steady noise.
