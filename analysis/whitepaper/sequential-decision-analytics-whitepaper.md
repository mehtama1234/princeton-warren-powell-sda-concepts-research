# Sequential Decision Analytics from First Principles: Unifying 15 Fields Under Five Elements and Four Rule Classes

**Signal-Desk Research Report** | **Source Anchor:** Warren Powell's 5 Courses (`warrenpowell.org`: Framing, SDAM/ORF 411, RLSO/ORF 544, Optimal Learning, MATO) | **Verification:** 12 deterministic Zero-GPU labs (`data/exports/lab-verification-results.json`)

---

## Summary

Real-world decisions under uncertainty—from dispatching grid batteries and ambulances to allocating expiring O-negative blood and running lab tests—often fail before any code runs. They fail when an analyst picks a favorite math solver first, before mapping what is known, what is controlled, and what surprises arrive later.

Warren Powell's **Universal Modeling Framework (UMF)** shows that more than fifteen research fields (MDPs, control, stochastic programming, bandits, simulation search, and reinforcement learning) are special cases of **five universal elements** and **four universal rule classes** (`PFA`, `CFA`, `VFA`, `DLA`). This report traces all 12 pillars of Sequential Decision Analytics in plain everyday language. Every number is pinned to our 12 deterministic Python labs and six fundamental limits: `information`, `boundary_constraint`, `sample_support`, `feedback_or_delay`, `incentive_or_proxy_gap`, and `waiting_or_movement`.

---

## 1. Mapping Reality Before Picking a Solver

### 1.1 Problem Framing & Picking a Tool Too Early
When an analyst picks a fixed-schedule solver or Q-learning before interviewing the operator in plain English, timing lags and hard limits get dropped to fit the solver's input format. In `lab01_problem_framing_and_expertise_filtering` (200 episodes), forcing a fixed-schedule solver onto a daily stock problem dropped average profit from **629.01** to **541.77** (**-87.25/episode**) and nearly doubled shortages from **848** to **1,574** units.

**Fundamental Limit (`information`):** Every choice is bounded by what information exists at the exact moment you act.

### 1.2 The Five Universal Elements
Separating the *problem model* from the *decision rule* reduces every step-by-step problem to five parts:
1. **Snapshot `S_t = (R_t, I_t, B_t)`** — physical stock, known facts/forecasts, and uncertain guesses.
2. **Decision `x_t = X^pi(S_t | theta)`** — constrained inside explicit move limits `X_t(S_t)`.
3. **Outside Information `W_{t+1}(S_t, x_t)`** — new facts arriving *after* `x_t` is locked in.
4. **Update Rule `S_{t+1} = S^M(S_t, x_t, W_{t+1})`** — exact physical, informational, and belief updates.
5. **Goal** — maximizing expected total reward over time.

In `lab02_universal_modeling_framework_five_elements` (150 episodes), an incomplete rule suffered **1,602** boundary violations and **224.46** reward. The 5-element model achieved **0** boundary violations and **471.44** reward.

**Fundamental Limit (`boundary_constraint`):** Explicit `X_t(S_t)` limits and stock conservation keep rules inside feasible reality.

---

## 2. Twelve Uncertainty Classes & The Static Replay Trap

Outside events `W_{t+1}` follow **12 distinct patterns**. These include measurement noise, shifting forecasts, delivery shortfalls, rare extreme spikes, and demand that reacts to your choices. Testing on saved past logs silently assumes customers never react to new prices or policies.

In `lab03_twelve_uncertainty_classes_and_exogenous_info` (500 steps), static log replay predicted **898.12** profit while live closed-loop operation yielded **368.01**. That is an overstatement of **530.11** (**144.0%** of live profit).

**Fundamental Limit (`sample_support`):** Saved logs lack examples for untested choices and rare spikes; only closed-loop simulators bridge the gap.

---

## 3. The Four Universal Rule Classes & The 5-Regime Test

Every possible decision rule belongs to one of two families—**Rule Search** (`PFA`, `CFA`) or **Lookahead** (`VFA`, `DLA`)—with no fifth class:

### 3.1 Direct Cutoff Rules (PFAs) & Offline Search
A **PFA** maps what you see right now straight to a move (such as battery charge/sell price cutoffs) with no solver at runtime. In `lab04_policy_function_approximations_and_policy_search` (60 steps), offline **SPSA** with Common Random Numbers tuned `(45.0, 55.0)` to `(40.78, 54.97)` using only **2 simulator calls per step**, raising average profit from **360.52** to **361.89** (`+1.37`).

**Fundamental Limit (`feedback_or_delay`):** Offline paired trials absorb delayed episode scores before fast live execution.

### 3.2 Tunable Cost Solvers (CFAs)
A **CFA** keeps a fast fixed-number math solver intact and adds tunable reserve buffers or cost penalties `theta`, tuned in an outer simulator. In `lab05_parametric_cost_function_approximations`, tuning a single reserve buffer to `theta = 3.0` cut average cost by **11.0%** (**744.526** to **662.605**) and cut shortage rate from **0.494** to **0.1565** without slowing the solver.

**Fundamental Limit (`incentive_or_proxy_gap`):** Outer-loop tuning closes the gap between a simplified solver and true uncertain cost.

### 3.3 Future-Value Scores (VFAs) & Step-Down Resource Curves
Scoring a VFA at the **post-decision state** `S_t^x` removes the random-outcome loop from the choice step, while **monotonicity** shares updates across nearby states. In `lab06_value_function_approximations_and_adp`, monotonic ADP raised profit from **50.117** (short-sighted) to **92.667** (**+42.55/episode**). Unguided Q-learning on a zero-mean roulette game falsely showed a **+3.4333** upward bias.

For multi-unit resources (`R_t`), **Separable Piecewise-Linear Concave VFAs (SPWL)** place step-down unit values directly inside fast solvers. In `lab11_vector_resource_allocation_and_piecewise_vfas`, SPWL learned step-down O-negative blood values (**20.54** for unit 1 down to **4.0** for unit 4), cutting shortage cost from **146.95** (short-sighted) to **133.0** and total cost from **155.31** to **148.96**.

**Fundamental Limit (`waiting_or_movement`):** Step-down post-decision slopes price the exact future value of holding vs. moving each unit.

### 3.4 Rolling Lookahead Plans (DLAs) & The 5-Regime Winner Map
Rolling **DLAs** re-solve an explicit window `t .. t+H` every step as fresh forecasts arrive. In `lab07_direct_lookahead_and_rolling_forecasts`, rolling re-planning cut power-line boundary misses from **7.263** (open-loop, cost **2,184.72**) to **2.7** (cost **1,887.56**). Adding an end-of-window reserve lowered cost further to **1,876.12** (misses **2.85**).

`lab09_hybrid_policies_and_five_regime_benchmark` proves that **no single pure rule wins all five energy-storage regimes**:
- **Heavy-tailed Regime 1 (extreme spikes):** Threshold PFA leads (**69.91** vs **64.07** Det-DLA, **51.93** Hybrid).
- **Low-noise Regime 4 (clean forecasts):** Det-DLA leads (**287.93** vs **-51.84** PFA, **33.12** Hybrid).
- **Noisy shifting Regime 5:** **Hybrid DLA+CFA wins (54.15)**, beating both PFA (**51.74**) and Det-DLA (**19.19**).

---

## 4. Optimal Learning, Multiagent Modeling & Adaptive Step Sizes

### 4.1 Optimal Learning & Knowledge Gradient (KG)
When tests are costly, **Knowledge Gradient** picks the test with the biggest one-step expected gain in the best final choice, with **zero tunable knobs**. In `lab08_optimal_learning_and_knowledge_gradient` (12-test budget over 8 options), KG achieved **0.61** correct selection (**0.3935** opportunity cost), beating equal testing (**0.525**, **0.6365**) and greedy testing (**0.375**, **0.9853**).

**Fundamental Limit (`information`):** KG focuses scarce budget strictly where uncertainty can still flip the winner.

### 4.2 Multiagent Modeling & Partial Information
Separating the physical world (`q = 0`) from each controlling agent (`q`) with explicit beliefs `B_t^q` and message biases replaces huge joint hidden-state equations. In `lab10_multiagent_umf_and_partial_observability`, tracking field reporting bias (**4.104**) cut central Newsvendor cost from **21.786** to **6.638** (**3.28x** drop). Uncoordinated Beer Game ordering amplified demand swings by **5.663x**.

### 4.3 Adaptive Step Sizes & Multi-Start Tuning
A step size `alpha_n` is itself a step-by-step decision rule. In `lab12_stepsizes_and_nonconvex_policy_tuning`, after a mid-run shift, fixed `a/(a+n)` froze at **25.736** average squared error (`MSE`), while **Kesten** reached **8.727** and **BAKF** tracked the shift at **2.694** `MSE` (**9.55x** lower). Pairing with **2-RSG** multi-seed selection improved bumpy rule tuning from **2.387** to **-1.463**.

**Fundamental Limit (`feedback_or_delay`):** Separating bias from noise lets step sizes speed up during shifts and smooth out during steady noise.
