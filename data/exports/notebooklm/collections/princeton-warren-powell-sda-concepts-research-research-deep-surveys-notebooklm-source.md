# princeton-warren-powell-sda-concepts-research — Collection: research-deep-surveys

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-14`) | Files: 12

## Source: `research/deep-surveys/01-problem-framing-and-expertise-filtering.md`

# Deep Survey 01: Problem Framing and Expertise Filtering

## Evidence Pinning & Verified Local Sources
- `raw-material/auto-ingested/orf-411-2018-syllabus.txt` (ORF 411: Sequential Decision Analytics and Modeling, Fall 2018, pages 1–4)
- `raw-material/auto-ingested/orf-411-lecture-notes-fall-2018-first-half.txt` (Pages 55–57, 71–73: plain-English problem description, domain-expert conversation, and five core components)
- `raw-material/auto-ingested/orf-544-week-1-introduction-and-overview.txt` (ORF 544: Stochastic Optimization and Learning, Spring 2019, pages 4–23: diverse domain applications across energy, drug discovery, materials, e-commerce, battery arbitrage, and fleet management)
- `raw-material/frontier-sources/industrial-production-milp-mpc-vs-rl.md` (Expertise filtering, plain-English framing checklist, and production MILP/MPC vs. rule-based PFAs vs. RL)

---

## 1. Core Concept: What Is Expertise Filtering?
In sequential decision analytics, **expertise filtering** occurs when an analyst frames a real-world operational problem through the lens of their favorite mathematical tool—such as linear/integer programming, Markov decision processes (MDPs), decision trees, or model-free reinforcement learning—before understanding the underlying decision problem.

As documented in `raw-material/frontier-sources/industrial-production-milp-mpc-vs-rl.md`, traditional modeling asks questions shaped by the solver the analyst already knows how to run, distorting the problem before its actual structure is captured. Powell's antidote in `raw-material/auto-ingested/orf-411-lecture-notes-fall-2018-first-half.txt` (Pages 71–72) is a **non-linear, plain-English modeling conversation** with the domain expert *before* any solver is chosen:
1. **Plain-English Narrative:** A short description of the problem giving the operational context without solver jargon.
2. **Performance Metrics (Objective Function):** What are we minimizing or maximizing, and how do we trade off competing goals or risk?
3. **Decision Variables:** What do we actually control (scalar vs. vector, static vs. lagged)?
4. **Exogenous Information:** What do we learn for the first time *after* making a decision (prices, demands, weather, equipment status)?
5. **State & Transition:** What do we need to know at time $t$ (and *only* what we need) to make the decision and compute how the system evolves from $t$ to $t+1$?

## 2. Three-Lens Triangulation
- **Academia Signal:** Formal decision theory separates problem formulation from solution policy. Prematurely locking into an MDP or MILP formalism biases what state variables and uncertainties get represented (`raw-material/auto-ingested/orf-411-lecture-notes-fall-2018-first-half.txt`, Page 55).
- **Industrial Lab Signal:** Frontier engineering and operations teams use structured plain-English framing checklists (metrics, decision types, uncertainty sources) before choosing between simulators, planners, or learned policies (`raw-material/frontier-sources/industrial-production-milp-mpc-vs-rl.md`).
- **Industry Production Signal:** Production systems fail when expertise filtering forces a static deterministic LP onto a dynamic dispatch problem with uncertain arrivals, or forces sample-hungry model-free RL onto a constrained grid/microgrid where deterministic MILP + rolling-horizon MPC or simple threshold rules suffice (`raw-material/frontier-sources/industrial-production-milp-mpc-vs-rl.md`).
- **Gap Diagnosis:** Most optimization curricula begin with the simplex algorithm, integer programming, or Bellman equations rather than teaching how to translate messy English operations into metrics, decisions, and uncertainties (`raw-material/auto-ingested/orf-411-2018-syllabus.txt`, Pages 1–2).

## 3. Fundamental Limit & Failure Modes
- **Fundamental Limit (`information`):** Choosing a solver before gathering the right structural information about what is known, what is controlled, and what arrives unpredictably discards critical operational information (such as forecast uncertainty, decision lags, or hard constraints).
- **Observable Failure Mode:** If a team replaces a plain-English framing step with a pre-selected solver template (e.g., static deterministic LP vs. sequential policy), the resulting decisions either violate real-time constraints when uncertainty arrives or leave value on the table by ignoring future information arrival.

## Source: `research/deep-surveys/02-universal-modeling-framework-five-elements.md`

# Deep Survey 02: Universal Modeling Framework — Five Elements

## Evidence Pinning & Verified Local Sources
- `raw-material/auto-ingested/orf-544-week-6-modeling-the-unified-framework-1.txt` (ORF 544 Week 6, Pages 42–43, 62–66: the five elements, $S_t = (R_t, I_t, B_t)$, decision notations $a_t, u_t, x_t$, and belief states)
- `raw-material/auto-ingested/orf-411-lecture-notes-fall-2018-first-half.txt` (Pages 55–57, 71–72: five core components of dynamic systems and the non-linear modeling process)
- `raw-material/auto-ingested/orf-411-2018-syllabus.txt` (Page 1: five major components—states, decisions, exogenous information, transition function, objective function)
- `raw-material/frontier-sources/universal-modeling-framework-and-4-policy-classes.md` (UMF 5 elements, model-first principle, and 4 universal meta-classes of policies)

---

## 1. Core Concept: One Canonical Model Across 15+ Communities
As shown in `raw-material/auto-ingested/orf-544-week-6-modeling-the-unified-framework-1.txt` (Pages 42–43) and `raw-material/frontier-sources/universal-modeling-framework-and-4-policy-classes.md`, more than fifteen stochastic optimization communities—including Markov decision processes (discrete action $a_t$), optimal control (low-dimensional continuous vector $u_t$), operations research (high-dimensional vector $x_t$), stochastic programming, bandits, and simulation optimization—all study the **exact same five mathematical elements**:

1. **State Variable $S_t = (R_t, I_t, B_t)$:** Everything needed at time $t$ (and *only* what is needed) to make decisions, compute costs/contributions, and evolve the system forward:
   - **Physical / Resource State ($R_t$):** Location/status of trucks, energy in a battery, inventory on hand.
   - **Other Information State ($I_t$):** Prices, weather, deterministic forecasts, and non-physical parameters needed right now.
   - **Belief State ($B_t$):** Probability distribution parameters representing the "state of knowledge" about unknown quantities (e.g., $\bar{\mu}_n, \Sigma_n$ for correlated beliefs, or posterior weights $p_k^n = \Pr(\theta = \theta_k)$).
2. **Decision Variable $x_t = X^\pi(S_t \mid \theta)$:** What we control at time $t$, governed by a policy $\pi$ within feasible boundary constraints $x_t \in \mathcal{X}_t(S_t)$.
3. **Exogenous Information $W_{t+1}(S_t, x_t)$:** New information arriving for the first time between $t$ and $t+1$ (demands, spot prices, travel times, experimental outcomes).
4. **Transition Function $S_{t+1} = S^M(S_t, x_t, W_{t+1})$:** The exact equations updating physical resources, information, and beliefs from $t$ to $t+1$.
5. **Objective Function:** Searching over policy families $f \in \mathcal{F}$ and tunable parameters $\theta \in \Theta^f$ to maximize expected cumulative contribution:
   $$\max_{f \in \mathcal{F}} \max_{\theta \in \Theta^f} \mathbb{E}_W \left\{ \sum_{t=0}^T C\big(S_t, X^\pi(S_t \mid \theta)\big) \,\middle|\, S_0 \right\}$$

## 2. Model First, Then Solve
A central discipline in `raw-material/frontier-sources/universal-modeling-framework-and-4-policy-classes.md` is separating the **problem model** (the 5 elements) from the **solution policy** ($X^\pi(S_t \mid \theta)$). Deterministic optimization searches for a single decision vector $x$; sequential decision optimization searches for a *function* (policy) that maps evolving states $S_t$ into feasible decisions $x_t$.

## 3. Three-Lens Triangulation
- **Academia Signal:** Separating $S_t = (R_t, I_t, B_t)$, $x_t$, $W_{t+1}$, $S^M$, and $\max_\pi \mathbb{E}\sum C$ unifies physical control, stochastic programming, and Bayesian active learning (`raw-material/auto-ingested/orf-544-week-6-modeling-the-unified-framework-1.txt`, Pages 42, 65–66).
- **Industrial Lab Signal:** Explicitly tracking $R_t$, $I_t$, and $B_t$ in one simulator interface lets teams combine physical dispatch with online parameter learning without rewriting the problem definition.
- **Industry Production Signal:** Production systems break when state variables omit forecast/belief metadata or hide implicit constraints inside ad-hoc heuristics instead of explicit $x_t \in \mathcal{X}_t(S_t)$ and $S^M$ (`raw-material/frontier-sources/universal-modeling-framework-and-4-policy-classes.md`).
- **Gap Diagnosis:** Academic papers frequently omit the explicit transition function $S^M$ or conflate the problem model with a specific solution algorithm (e.g., calling a problem an "MDP" when it is actually a state-dependent sequentia

## Source: `research/deep-surveys/03-twelve-uncertainty-classes-and-exogenous-info.md`

# Deep Survey 03: Twelve Uncertainty Classes and Exogenous Information

## Evidence Pinning & Verified Local Sources
- `raw-material/auto-ingested/orf-544-week-7-uncertainty-and-designing-policies.txt` (ORF 544 Week 7, Pages 4–17: initial state $S_0$ vs. exogenous information $W_t$, passive vs. active information, and the distinct classes of uncertainty)
- `raw-material/auto-ingested/orf-544-week-3-derivative-based-stochastic-optimization.txt` (Pages 28–38: model uncertainty $S_0$, learning uncertainty $W_1, \dots, W_N$, and implementation uncertainty $\widehat{W}$)
- `raw-material/auto-ingested/orf-411-2018-syllabus.txt` (Page 3: modeling uncertainty—empirical distributions, time series, mean reversion, jump diffusion, hidden semi-Markov models)

---

## 1. Core Concept: Why "Randomness" Is Not One Thing
In `raw-material/auto-ingested/orf-544-week-7-uncertainty-and-designing-policies.txt` (Pages 4–17), Powell shows that treating all uncertainty as a single generic noise term obscures how information actually enters a sequential decision system. Two information processes drive any system:
- **Endogenous decisions ($x_t$):** What we control.
- **Exogenous information ($S_0$ and $W_{t+1}$):** What arrives from outside our direct control—either **passive** (purely exogenous like rainfall, or state/action-dependent like congestion or price-responsive demand) or **active** (information we deliberately collect via a lab experiment or diagnostic test).

Across Weeks 3 and 7 of ORF 544, Powell catalogs **12 distinct classes of uncertainty**:
1. **Observational uncertainty:** Errors in measuring the current state (e.g., noisy sensors, uncertain infection counts).
2. **Exogenous uncertainty:** Arrival of new external information $W_t = \mu_t + \epsilon_t + \psi_t$ spanning base forecasts, high-frequency noise, and low-frequency regime shifts/scenarios.
3. **Prognostic uncertainty:** Uncertainty in a forecast $W_{t,t'}$ of a future event $W_{t'}$ given what is known at $t$ (forecast evolution).
4. **Inferential (diagnostic) uncertainty:** Uncertainty in parameters estimated from data or hidden states (e.g., transformer age, patient disease state).
5. **Experimental noise:** Variability across repeated lab or field trials.
6. **Model uncertainty (parameters):** Uncertainty in the parameters characterizing the system model ($S_0$).
7. **Model uncertainty (structure):** Uncertainty in the equations themselves (e.g., linear approximation of a nonlinear system).
8. **Transitional uncertainty:** Known physics/transition structure $S_{t+1} = S^M(S_t, x_t) + \varepsilon_{t+1}$ perturbed by exogenous shocks.
9. **Control (implementation) uncertainty:** Asking for $x_t$ but receiving $x_t + \varepsilon_t$ (e.g., ordering 10 items and receiving 8 due to a stockout, or a driver declining a dispatch).
10. **Algorithmic uncertainty:** Non-determinism or truncation/approximation error in the solver or compute environment.
11. **Goal uncertainty:** Ambiguity in how decision-makers weight competing objectives (cost vs. risk vs. service).
12. **Learning & implementation uncertainty (offline vs. online, Week 3 Page 28):** Variability in the learned policy $x^{\pi,N}$ from finite training samples $W_1, \dots, W_N$, distinct from the fresh implementation draws $\widehat{W}$ seen after deployment.

## 2. Three-Lens Triangulation
- **Academia Signal:** Exogenous information $W_{t+1}(S_t, x_t)$ spans 12 distinct uncertainty classes, including observation noise, forecast evolution, rare tails, and decision-dependent arrivals (`raw-material/auto-ingested/orf-544-week-7-uncertainty-and-designing-policies.txt`, Pages 6–17).
- **Industrial Lab Signal:** Static historical replay fails whenever $W_{t+1}$ depends on prior decisions $x_t$ (price elasticity, traffic congestion, clinical trial enrollment) or when forecast updates evolve sequentially, requiring generative/structural simulators.
- **Industry Production Signal:** Supply chains and power grids fail when point forecasts replace full uncertainty distributions, when control uncertainty (partial fulfillment) is ignored, or when rare tail events are clipped out of backtests (`raw-material/auto-ingested/orf-544-week-7-uncertainty-and-designing-policies.txt`, Page 17).
- **Gap Diagnosis:** Backtesting on static historical traces silently assumes exogenous independence and zero tail/control risk, overstating policy performance when deployed closed-loop.

## 3. Fundamental Limit & Failure Modes
- **Fundament

## Source: `research/deep-surveys/04-policy-function-approximations-and-policy-search.md`

# Deep Survey 04: Policy Function Approximations (PFAs) and Policy Search

## Evidence Pinning & Verified Local Sources
- `raw-material/auto-ingested/orf-544-week-8-pfas-and-policy-search.txt` (ORF 544 Week 8, Pages 4–44: battery arbitrage threshold PFA, linear decision rules, neural network policies, finite differences, SPSA, stepsize sensitivity, and noisy Fibonacci search)
- `raw-material/auto-ingested/orf-544-week-3-derivative-based-stochastic-optimization.txt` (Pages 71–77: stochastic numerical derivatives, common random numbers $\omega$, SPSA with two function evaluations, and empirical scaling/stepsize issues)
- `raw-material/frontier-sources/universal-modeling-framework-and-4-policy-classes.md` (PFAs as direct analytical/tabular/neural mappings without embedded optimization)

---

## 1. Core Concept: Direct State-to-Action Rules Tuned by Simulation
A **Policy Function Approximation (PFA)** is any function $X^\pi(S_t \mid \theta)$ that maps the state $S_t$ directly to a decision $x_t$ **without solving an embedded optimization problem** (`raw-material/frontier-sources/universal-modeling-framework-and-4-policy-classes.md`). Common forms in `raw-material/auto-ingested/orf-544-week-8-pfas-and-policy-search.txt` (Pages 6–14) include:
- **Lookup tables** (e.g., discrete state-to-action rules).
- **Parametric threshold / order-up-to rules:** For example, in battery arbitrage (`orf-544-week-8`, Page 6), charge ($+1$) when electricity price $p_t < \theta^{\text{charge}}$, hold ($0$) when $\theta^{\text{charge}} < p_t < \theta^{\text{discharge}}$, and discharge ($-1$) when $p_t > \theta^{\text{discharge}}$.
- **Linear decision rules** and **neural network policies** parameterized by weight vector $\theta$.

Because expectations over multi-period uncertainty cannot be computed analytically, **policy search** optimizes $\theta$ via simulation:
$$\max_\theta \; \mathbb{E} \left\{ \sum_{t=0}^T \gamma^t C\big(S_t, X^\pi(S_t \mid \theta)\big) \right\}$$

When analytical gradients are unavailable (such as discontinuous threshold policies or black-box simulators), `orf-544-week-8` (Pages 22–40) and `orf-544-week-3` (Pages 72–77) detail three practical search mechanisms:
1. **Finite Differences (with Common Random Numbers $\omega$):** Perturb each coordinate by $\delta$ using the *same* sample path $\omega$ to cut variance (`orf-544-week-3`, Page 72).
2. **Simultaneous Perturbation Stochastic Approximation (SPSA):** Perturb all $p$ dimensions at once with a random vector $Z_n$ so each gradient estimate requires only **two** simulator evaluations regardless of dimension $p$ (`orf-544-week-8`, Page 28; `orf-544-week-3`, Pages 75–76).
3. **Stepsize Rules & Noisy Derivative-Free Search:** Stochastic gradient steps $\theta_{n+1} = \theta_n + \alpha_n \nabla_\theta F$ depend heavily on stepsize tuning and starting point (`orf-544-week-8`, Pages 30–37); for low-dimensional unimodular functions, noisy Fibonacci search provides a derivative-free alternative (`orf-544-week-8`, Pages 38–44).

## 2. Three-Lens Triangulation
- **Academia Signal:** PFAs map $S_t \to x_t$ directly and are tuned via stochastic gradient (finite difference / SPSA) or derivative-free search (`raw-material/auto-ingested/orf-544-week-8-pfas-and-policy-search.txt`, Pages 18–28).
- **Industrial Lab Signal:** SPSA and policy-gradient/stepsize rules enable tuning smooth or threshold parametric policies even when analytical gradients through a simulator are unavailable.
- **Industry Production Signal:** Rule-based and threshold PFAs dominate low-latency edge and embedded control because they execute in microseconds and are auditable by human operators (`raw-material/frontier-sources/industrial-production-milp-mpc-vs-rl.md`).
- **Gap Diagnosis:** Simple PFAs are fast to execute at runtime, but tuning $\theta$ suffers from noisy delayed feedback across long episodes and breaks when constraints couple many variables or shift after deployment.

## 3. Fundamental Limit & Failure Modes
- **Fundamental Limit (`feedback_or_delay`):** In sequential policy search, you only observe the cumulative episode payoff *after* a chain of decisions and delayed exogenous shocks; noisy gradients and poorly tuned stepsize schedules can stall or miss the optimum completely (`orf-544-week-8`, Pages 30–37).

## Source: `research/deep-surveys/05-parametric-cost-function-approximations.md`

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

## Source: `research/deep-surveys/06-value-function-approximations-and-adp.md`

# Deep Survey 06: Value Function Approximations (VFAs) & Approximate Dynamic Programming

## 1. Evidence Pinning & Inspected Local Sources
- **Primary Course Sources:**
  - `raw-material/auto-ingested/orf-544-week-10-approximate-dynamic-prograrmming-and-q-learning.txt`
    - `sha256`: `e46cf6a1e55e244ee767f21e9e94aa00267e7d7fafc204cb827f66c850eeb4c1`
    - `inspection_scope`: `selected_sections_read` (Pages 1–8, 41–57)
  - `raw-material/auto-ingested/orf-544-week-11-approximate-dynamic-prograrmming-monotonicity-an.txt`
    - `sha256`: `5f5601774b6572332fdd5cd0067a584f4da8c1e74e7dcd43e26222635e2f9fc2`
    - `inspection_scope`: `selected_sections_read` (Pages 1–27)

---

## 2. Core Problem: The Three Curses of Dimensionality
Bellman's optimality equation expresses the optimal decision as maximizing immediate contribution plus expected future value:
$$V_t(S_t) = \max_{x_t \in \mathcal{X}_t} \left( C(S_t, x_t) + \gamma \mathbb{E}[V_{t+1}(S_{t+1}) \mid S_t, x_t] \right)$$
However, solving this backward exactly is blocked by the **three curses of dimensionality** (`orf-544-week-10-approximate-dynamic-prograrmming-and-q-learning.txt`, Pages 5–8):
1. **State space $S_t$:** Enumerating multi-dimensional states (e.g., wind $E_t^{\text{wind}}$, price $P_t^{\text{grid}}$, demand $D_t^{\text{load}}$, battery $R_t^{\text{battery}}$) grows exponentially.
2. **Outcome space $W_{t+1}$:** Computing expectations over multi-dimensional random variables requires nested integration or summation.
3. **Action space $x_t$:** Enumerating vector decisions (e.g., 5+ power flow variables) inside every state loop is intractable.

---

## 3. Post-Decision State, Q-Learning, and Structural ADP
To break these curses, Approximate Dynamic Programming (ADP) and Value Function Approximations (VFAs) use three key mechanisms:
1. **Post-Decision State $S_t^x$ (`week-10` Page 56; `week-11` Page 27):**
   - Instead of computing $\mathbb{E}[V_{t+1}(S_{t+1}) \mid S_t, x_t]$ inside the optimization, ADP approximates the value around the **post-decision state** $S_t^x = S^{M,x}(S_t, x_t)$ (the state immediately after decision $x_t$ and before exogenous information $W_{t+1}$ arrives).
   - The decision step becomes a deterministic optimization:
     $$X^{\text{VFA}}(S_t^n) = \arg\max_{x_t} \left( C(S_t^n, x_t) + \bar{V}_t^{n-1}(S^{M,x}(S_t^n, x_t)) \right)$$
     avoiding the expectation inside the `argmax`.
2. **Forward Simulation & Recursive Updating (`week-10` Pages 41–56):**
   - **Approximate Value Iteration (AVI / TD(0)):** Steps forward along simulated trajectories, computes a sample value $\hat{v}_t^n$, and updates $\bar{V}_{t-1}^n(S_{t-1}^{x,n}) = (1 - \alpha_{n-1}) \bar{V}_{t-1}^{n-1}(S_{t-1}^{x,n}) + \alpha_{n-1} \hat{v}_t^n$.
   - **Q-Learning (`week-10` Pages 41–53):** Learns state-action values $\bar{Q}_n(s, a)$ directly from observed transitions without an explicit transition model. However, Powell notes two severe limits: lookup-table Q-learning does not scale past ~3 dimensions (Page 47), and taking $\max_{a'} \bar{Q}_n(s', a')$ over noisy estimates introduces **max-operator bias**—demonstrated on roulette where optimal $Q=0$ yet Q-learning overestimates action values across 10,000 iterations (Pages 48–52).
3. **Exploiting Monotonicity & Structure (`week-11` Pages 3–17):**
   - Many operational value functions (equipment replacement, queues, energy storage, clinical trials, mutual fund cash) are monotonic in state variables.
   - Enforcing monotonicity in forward ADP (M-ADP) dramatically cuts sample and compute requirements: on a clinical trial problem, backward MDP took 268–485 hours, whereas backward/forward ADP exploiting structure reached within 1.2% of optimal in 20 minutes to 18–30 hours (Page 17). However, lookup tables with monotonicity still hit a practical ceiling around 7 dimensions (Page 16).

---

## 4. 3-Lens Triangulation & Fundamental Limit
- **Academia:** Post-decision states and structural properties (monotonicity, convexity) make backward/forward ADP tractable where exact Bellman recursion explodes.
- **Industrial Lab:** Deep Q-learning and actor-critic VFAs succeed in stationary simulators where millions of rollouts are cheap.
- **Industry Production:** Pure model-free VFAs struggle in non-stationary industrial settings (such as driverless EV dispatching, `week-11` Pages 18–26) when sample budgets are small and hard constraints must be guaranteed.
- **Fundamental Limit (`waiting_or_movement`):** Value functions quantify the *f

## Source: `research/deep-surveys/07-direct-lookahead-and-rolling-forecasts.md`

# Deep Survey 07: Direct Lookahead Approximations (DLAs) & Rolling Forecasts

## 1. Evidence Pinning & Inspected Local Sources
- **Primary Course Source:** `raw-material/auto-ingested/orf-544-week-12-lookahead-policies.txt`
  - `sha256`: `7ff3b7f0437f153880589fc908e9e59c6c36ae9e4e0af62f73e71380c92301fb`
  - `inspection_scope`: `selected_sections_read` (Pages 1–13, 62–77)
- **Frontier Synthesis Anchor:** `raw-material/frontier-sources/industrial-production-milp-mpc-vs-rl.md`
  - `sha256`: `ca6634b64da3722b1ce70a70b6e43fa4caeab2921f28c456a4b28e2568f400a6`
  - `inspection_scope`: `complete_source_read`

---

## 2. Base Model vs. Lookahead Model
Powell draws a sharp distinction between two models (`orf-544-week-12-lookahead-policies.txt`, Pages 3–6):
- **Base model:** The true problem (simulator or real world) evaluated over $t = 0, \dots, T$, seeking $\max_\pi \mathbb{E} \sum_{t=0}^T C(S_t, X^\pi(S_t \mid \theta))$.
- **Lookahead model:** A simplified, temporary approximation of the future constructed at time $t$ over a limited horizon $t' = t, \dots, t+H$, using "tilde variables" ($\tilde{S}_{t,t'}, \tilde{x}_{t,t'}, \tilde{W}_{t,t'}$):
  $$X_t^{\text{DLA}}(S_t) = \arg\max_{x_t} \left( C(S_t, x_t) + \max_{\tilde{\pi}} \mathbb{E} \left\{ \sum_{t'=t+1}^{t+H} \tilde{C}(\tilde{S}_{t,t'}, \tilde{X}^{\tilde{\pi}}(\tilde{S}_{t,t'})) \mid S_t, x_t \right\} \right)$$
Only the immediate decision $x_t$ is implemented; at $t+1$, new exogenous information arrives and the lookahead is re-solved on a rolling horizon.

---

## 3. Five Classes of Lookahead Approximations & MCTS
Because solving the full stochastic lookahead is intractable, DLAs use five classes of approximations (Page 12):
1. **Horizon truncation:** Optimizing over $t, \dots, t+H$ instead of $T$.
2. **Stage aggregation:** Collapsing multistage uncertainty into a two-stage approximation.
3. **Outcome aggregation / sampling:** Using a deterministic point forecast (Det-DLA / Model Predictive Control) or a sampled scenario tree.
4. **Discretization:** Coarsening time, state, or decision grids.
5. **Dimensionality reduction:** Dropping variables (such as evolving forecast states) from the lookahead model, making them latent variables.

For discrete action spaces with huge state/belief spaces, **Monte Carlo Tree Search (MCTS)** (`week-12`, Pages 62–77) builds a selective lookahead tree using:
- **Expansion & UCB selection:** Balancing immediate contribution + downstream rollout value + exploration bonus $\theta \sqrt{\log N(s_t) / N(s_t, x_t)}$.
- **Simulation (Rollout policy):** Using a fast default policy to peek into the future.
- **Backpropagation:** Updating upstream node values.
Powell illustrates MCTS on **Hurricane Sandy emergency storm response** (Pages 71–77), where the belief state tracks unknown network outages vs. known outage calls. MCTS is immune to large state/belief spaces, but breaks down when action sets are large (Page 66).

---

## 4. 3-Lens Triangulation & Fundamental Limit
- **Academia:** Formalizes Det-DLA (MPC), Stoch-DLA, and MCTS as approximations of the exact future lookahead using tilde variables and 5 structural simplifications.
- **Industrial Lab:** Combines rolling-horizon deterministic lookaheads with parameterized forecasts or terminal VFA/CFA tail corrections.
- **Industry Production:** Rolling-horizon MILP/MPC with ML forecasts is the dominant commercial standard for microgrids, routing, and inventory (`industrial-production-milp-mpc-vs-rl.md`) because it enforces hard constraints and provides explainable schedules.
- **Fundamental Limit (`boundary_constraint`):** Every lookahead must truncate time ($H < T$), simplify future uncertainty, and enforce coupled physical/operational boundaries across the horizon. A naive deterministic lookahead using point forecasts hits boundary constraints (stockouts, empty batteries, violated schedules) whenever real outcomes deviate from the forecast, unless reserves or terminal conditions are properly structured.

## Source: `research/deep-surveys/08-optimal-learning-and-knowledge-gradient.md`

# Deep Survey 08: Optimal Learning & The Knowledge Gradient (KG)

## 1. Evidence Pinning & Inspected Local Sources
- **Primary Book Source:** `raw-material/auto-ingested/powell-optimallearningwileymarch112018.txt`
  - `sha256`: `1a976164d0536fab3861c9ccc88c78318ef9ae97b30ca0edd755d9cd6458bba6`
  - `inspection_scope`: `selected_sections_read` (Table of Contents, Chapter 4 Sections 4.1–4.2.1, Pages 108–112)
- **Frontier Synthesis Anchor:** `raw-material/frontier-sources/optimal-learning-and-knowledge-gradient.md`
  - `sha256`: `b26110b8618e5c665b1ce48e4dbc7ed21b3d03c65619fd40ff81c50ad7f67a00`
  - `inspection_scope`: `complete_source_read`

---

## 2. Offline vs. Online Learning & The Knowledge Gradient
In sequential information collection, Powell and Ryzhov distinguish two core objectives (`optimal-learning-and-knowledge-gradient.md`; `powell-optimallearningwileymarch112018.txt`, Chapters 3–5):
- **Offline learning (Ranking & Selection):** Maximize the quality of the *final* design selected after a budget of $N$ experiments, without paying for intermediate trial rewards (e.g., lab material discovery, clinical trial design).
- **Online learning (Multi-Armed Bandits):** Maximize *cumulative* reward earned across all $N$ trials (e.g., ad-click ranking, live dynamic pricing).

The **Knowledge Gradient (KG)** (`powell-optimallearningwileymarch112018.txt`, Pages 108–112) is a one-step lookahead value-of-information policy. Given belief state $S^n = (\bar{\mu}_x^n, \beta_x^n)_{x \in \mathcal{X}}$ where $\beta_x^n = 1 / (\bar{\sigma}_x^{2,n})$ is precision:
- Current stopping value: $V^n(S^n) = \max_{x \in \mathcal{X}} \bar{\mu}_x^n$.
- Knowledge Gradient of measuring alternative $x$:
  $$\nu_x^{\text{KG}, n} = \mathbb{E}_\mu \mathbb{E}_{W \mid \mu} \left\{ V^{n+1}(S^{n+1}(x)) - V^n(S^n) \mid S^n \right\}$$
- The KG policy selects $X^{\text{KG}, n} = \arg\max_{x \in \mathcal{X}} \nu_x^{\text{KG}, n}$.

---

## 3. Closed-Form Independent KG & Extensions
For independent normal beliefs with measurement variance $\sigma_W^2$ (Pages 110–112):
1. **Predictive variance of the mean change:**
   $$\tilde{\sigma}_x^{2,n} = \bar{\sigma}_x^{2,n} - \bar{\sigma}_x^{2,n+1} = \frac{\bar{\sigma}_x^{2,n}}{1 + \sigma_W^2 / \bar{\sigma}_x^{2,n}}$$
2. **Normalized influence** (distance to the best *other* alternative):
   $$\zeta_x^n = -\left| \frac{\bar{\mu}_x^n - \max_{x' \neq x} \bar{\mu}_{x'}^n}{\tilde{\sigma}_x^n} \right|$$
3. **Closed-form KG value:**
   $$\nu_x^{\text{KG}, n} = \tilde{\sigma}_x^n \left( \zeta_x^n \Phi(\zeta_x^n) + \phi(\zeta_x^n) \right)$$
   where $\Phi$ and $\phi$ are the standard normal CDF and PDF.

For **online** problems with remaining horizon $N - n$, Ryzhov's online KG adds immediate expected reward to the value of information (`optimal-learning-and-knowledge-gradient.md`):
$$\nu_x^{\text{online}, n} = \bar{\mu}_x^n + (N - n)\nu_x^{\text{offline}, n}$$
And when beliefs are **correlated** (Section 4.5, `optimal-learning-and-knowledge-gradient.md`), a single experiment updates beliefs across all correlated alternatives, allowing KG to identify top candidates in ~50 experiments out of 10,000 choices.

---

## 4. 3-Lens Triangulation & Fundamental Limit
- **Academia:** KG maximizes the single-step expected value of information with **zero tunable exploration hyperparameters**, unlike UCB ($\theta_{\text{UCB}}$) or Interval Estimation ($\theta_{\text{IE}}$).
- **Industrial Lab:** Correlated KG and Bayesian optimization accelerate materials/drug discovery under tight experimental budgets.
- **Industry Production:** Tunable UCB/IE policies dominate cheap, high-volume digital ranking (ads), whereas KG shines in expensive physical or clinical experiments where offline hyperparameter tuning is infeasible.
- **Fundamental Limit (`information`):** Every experiment trades limited budget for **information** about unknown true means $\mu_x$. Information only has value if it can *change the final decision* (`powell-optimallearningwileymarch112018.txt`, Page 111)—which is why $\zeta_x^n$ measures the gap to the best *other* option.
