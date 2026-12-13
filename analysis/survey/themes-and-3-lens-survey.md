# Unified Themes, Subthemes & 3-Lens Survey: Warren Powell's Sequential Decision Analytics (warrenpowell.org)

This survey synthesizes all five courses on `https://warrenpowell.org/teaching-courses/` — **Framing Decision Problems**, **Sequential Decision Analytics and Modeling (SDAM / ORF 411)**, **Reinforcement Learning and Stochastic Optimization (RLSO / ORF 544)**, **Optimal Learning**, and **A Modern Approach to Teaching an Introduction to Optimization (MATO)** — triangulated across **Academia**, **Industrial Research Labs**, and **Industry Production**.

---

## Wave 1 (Themes 1–4)

### 1. Problem Framing & Expertise Filtering (`01-problem-framing-and-expertise-filtering`)
- **Course / First-Principles Anchor:** `raw-material/auto-ingested/orf-411-2018-syllabus.txt`, `raw-material/frontier-sources/industrial-production-milp-mpc-vs-rl.md`
- **Academia Signal:** Formal decision theory separates problem formulation from solver choice; prematurely picking a mathematical formalism (MDP, MILP, bandit) biases what gets modeled.
- **Industrial Lab Signal:** Frontier agentic and operations teams use plain-English framing checklists (metrics, decision types, uncertainty sources) before selecting simulators or planners.
- **Industry Production Signal:** Operations teams fail when "expertise filtering" forces a static LP onto a dynamic dispatch problem or an RL agent onto a constrained grid where simple rules suffice.
- **Gap Diagnosis:** Most optimization curricula start with simplex/LP or Bellman equations rather than teaching how to translate messy English operations into metrics, decisions, and uncertainties.
- **Fundamental Limit:** `information`

### 2. Universal Modeling Framework: Five Elements (`02-universal-modeling-framework-five-elements`)
- **Course / First-Principles Anchor:** `raw-material/auto-ingested/orf-544-week-6-modeling-the-unified-framework-1.txt`, `raw-material/frontier-sources/universal-modeling-framework-and-4-policy-classes.md`
- **Academia Signal:** Fifteen+ stochastic optimization communities (MDP, optimal control, stochastic programming, bandits, simulation optimization) share the exact same 5 mathematical elements: $S_t = (R_t, I_t, B_t)$, $x_t$, $W_{t+1}$, $S^M$, and $\max_\pi \mathbb{E}\sum C$.
- **Industrial Lab Signal:** Separating physical state $R_t$, informational state $I_t$, and belief state $B_t$ unifies physical control with Bayesian active learning in one simulator interface.
- **Industry Production Signal:** Production systems break when state variables omit forecast/belief metadata or hide implicit constraints inside ad-hoc heuristics instead of $X^\pi(S_t \mid \theta)$.
- **Gap Diagnosis:** Academic papers often omit explicit state transition equations $S^M$ or conflate the problem model with the solution policy.
- **Fundamental Limit:** `boundary_constraint`

### 3. Twelve Uncertainty Classes & Exogenous Information (`03-twelve-uncertainty-classes-and-exogenous-info`)
- **Course / First-Principles Anchor:** `raw-material/auto-ingested/orf-544-week-7-uncertainty-and-designing-policies.txt`, `raw-material/auto-ingested/orf-411-lecture-notes-fall-2018-first-half.txt`
- **Academia Signal:** Exogenous information $W_{t+1}(S_t, x_t)$ spans 12 distinct uncertainty classes, including observation noise, forecast errors, rare tails, and decision-dependent arrivals.
- **Industrial Lab Signal:** Historical replay fails whenever $W_{t+1}$ depends on prior decisions $x_t$ (price elasticity, congestion, clinical trial enrollment), requiring generative/structural simulators.
- **Industry Production Signal:** Supply chains and microgrids fail when point forecasts replace uncertainty distributions or when rare tail events are clipped out of backtests.
- **Gap Diagnosis:** Backtesting on static historical traces silently assumes exogenous independence, overstating policy performance when deployed closed-loop.
- **Fundamental Limit:** `sample_support`

### 4. Policy Function Approximations (PFAs) & Policy Search (`04-policy-function-approximations-and-policy-search`)
- **Course / First-Principles Anchor:** `raw-material/auto-ingested/orf-544-week-8-pfas-and-policy-search.txt`, `raw-material/auto-ingested/orf-544-week-3-derivative-based-stochastic-optimization.txt`
- **Academia Signal:** PFAs map state $S_t$ directly to action $x_t$ without solving an embedded optimization problem (lookup tables, order-up-to rules, linear/neural policies), tuned via stochastic gradient or derivative-free search.
- **Industrial Lab Signal:** Policy gradient and SPSA/stepsize rules enable tuning smooth parametric policies even when analytical gradients through the simulator are unavailable.
- **Industry Production Signal:** Rule-based and threshold PFAs dominate low-latency edge/embedded control because they execute in microseconds and are auditable by operators.
- **Gap Diagnosis:** Simple PFAs are easy to run but fragile when constraints change or when high-dimensional vector decisions must satisfy coupled linear/integer limits.
- **Fundamental Limit:** `feedback_or_delay`

---

## Wave 2 (Themes 5–8)

### 5. Parametric Cost Function Approximations (CFAs) (`05-parametric-cost-function-approximations`)
- **Course / First-Principles Anchor:** `raw-material/auto-ingested/orf-544-week-9-cfas-and-intro-to-mdp.txt`, `raw-material/frontier-sources/parametric-cost-function-approximations.md`
- **Academia Signal:** CFAs embed tunable parameters $\theta$ into a deterministic optimization problem (cost bonuses like UCB/IE or constraint buffers/slack) and optimize $\theta$ in an outer simulation loop.
- **Industrial Lab Signal:** Hybrid Lookahead-CFAs achieve near-optimal stochastic control on high-dimensional energy storage and fleet dispatch without scenario trees.
- **Industry Production Signal:** Industrial solvers (LP/MILP) with tunable reserve margins, risk penalties, and schedule slack are the workhorse of airline, freight, and grid operations.
- **Gap Diagnosis:** Academic literature largely ignores parameterized deterministic models despite their dominance in practice, leaving parameterization design mostly heuristic.
- **Fundamental Limit:** `incentive_or_proxy_gap`

### 6. Value Function Approximations (VFAs) & Approximate Dynamic Programming (`06-value-function-approximations-and-adp`)
- **Course / First-Principles Anchor:** `raw-material/auto-ingested/orf-544-week-10-approximate-dynamic-prograrmming-and-q-learning.txt`, `raw-material/auto-ingested/orf-544-week-11-approximate-dynamic-prograrmming-monotonicity-an.txt`
- **Academia Signal:** Exact Bellman equations suffer the three curses of dimensionality (state, outcome, action); post-decision state $S_t^x$ and structural properties (convexity, monotonicity) make ADP tractable.
- **Industrial Lab Signal:** Deep Q-learning and actor-critic VFAs excel in stationary game/physics simulators where millions of rollouts are cheap.
- **Industry Production Signal:** Pure model-free VFAs rarely survive non-stationary industrial operations where constraint violations are unacceptable and sample budgets are small.
- **Gap Diagnosis:** Conflating "reinforcement learning" with VFA/Q-learning leads teams to force Bellman approximations onto problems better solved by CFAs or Det-DLAs.
- **Fundamental Limit:** `waiting_or_movement`

### 7. Direct Lookahead Approximations (DLAs) & Rolling Forecasts (`07-direct-lookahead-and-rolling-forecasts`)
- **Course / First-Principles Anchor:** `raw-material/auto-ingested/orf-544-week-12-lookahead-policies.txt`, `raw-material/frontier-sources/industrial-production-milp-mpc-vs-rl.md`
- **Academia Signal:** DLAs optimize over an explicit future horizon $\tilde{t} = t, \dots, t+H$ using either deterministic forecasts (Det-DLA / MPC) or stochastic trees / MCTS (Stoch-DLA).
- **Industrial Lab Signal:** Parameterized deterministic lookaheads ($\theta$-quantile forecasts, terminal VFA/CFA tail corrections) bridge fast MPC and stochastic programming.
- **Industry Production Signal:** Rolling-horizon MILP/MPC with ML forecasts is the production standard for microgrids, routing, and inventory when constraints couple across time.
- **Gap Diagnosis:** Naive deterministic lookaheads using point forecasts under-provision reserves; stochastic lookaheads explode computationally with vector actions.
- **Fundamental Limit:** `boundary_constraint`

### 8. Optimal Learning & The Knowledge Gradient (`08-optimal-learning-and-knowledge-gradient`)
- **Course / First-Principles Anchor:** `raw-material/auto-ingested/powell-optimallearningwileymarch112018.txt`, `raw-material/frontier-sources/optimal-learning-and-knowledge-gradient.md`
- **Academia Signal:** Offline ranking & selection vs. online bandits require balancing belief updates against finite budgets; Knowledge Gradient (KG) maximizes the single-step expected value of information with zero tunable parameters.
- **Industrial Lab Signal:** Correlated KG and Bayesian optimization discover optimal molecules/materials in ~50 experiments out of 10,000 candidates by propagating updates across correlated beliefs.
- **Industry Production Signal:** UCB/IE policies dominate cheap high-volume ad-click ranking, whereas KG shines in expensive physical/clinical experiments where tuning $\theta_{\text{UCB}}$ is infeasible.
- **Gap Diagnosis:** Asymptotic regret bounds assume large $N$ and independent arms, whereas real industrial R&D faces tiny budgets $N$ and strong cross-arm correlations.
- **Fundamental Limit:** `information`
