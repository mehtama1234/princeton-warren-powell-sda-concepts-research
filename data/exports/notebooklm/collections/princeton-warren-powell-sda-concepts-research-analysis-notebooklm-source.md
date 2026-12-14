# princeton-warren-powell-sda-concepts-research — Collection: analysis

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-14`) | Files: 1

## Source: `analysis/survey/themes-and-3-lens-survey.md`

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
- 
