# princeton-warren-powell-sda-concepts-research — Why do simple cutoff rules beat heavy planners on fast decisions?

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

---

# Why do simple cutoff rules beat heavy planners on fast decisions?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** cutoff, nudge, trial, delay, rule

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** A grid battery must decide in milliseconds whether to buy or sell power, so why does a simple price cutoff rule beat a giant future planner?

A cutoff rule reads today's price and acts right away without solving a big math puzzle on the spot. You tune the cutoff offline through repeated trial runs that nudge the numbers up or down after seeing the delayed score. If you had plenty of time and many tangled limits to juggle at once, then a full planner would beat a simple rule.

## 5-Rung Why-Ladder (Fundamental Limit: `feedback_or_delay`)
1. **What changed:** Using Policy Function Approximations (direct state-to-action rules such as buy/sell price thresholds) tuned offline via simulation-based finite differences or SPSA instead of solving an embedded optimization at every step.
2. **Why it helps:** Direct lookup or threshold evaluation executes in microseconds at runtime while offline policy search absorbs the delayed episode feedback through common random numbers and two-point SPSA perturbations.
3. **Why that matters:** Bypasses runtime solver latency and handles delayed, noisy episode payoffs when tuning low-dimensional control rules.
4. **Simple picture:** A home thermostat does not solve a 24-hour weather equation every second; it just turns heat on below 68 degrees and off above 70.
5. **What would disprove it:** Compare a tuned threshold PFA against a multi-variable optimization solver on a fast low-dimensional battery arbitrage task; if the PFA cannot match runtime speed or if SPSA with tuned stepsizes fails to improve the cutoff over random guessing, the mechanism fails.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Adjusting a shower faucet: you do not calculate pipe fluid dynamics; you nudge the handle warmer or colder after feeling the delayed water temperature.
- **Where the analogy breaks:** A shower has one dial and immediate feedback within seconds, whereas multi-parameter PFAs face noisy multi-day episode scores and starting-point sensitivity.
- **Boundary / counterexample:** When decisions are high-dimensional vectors coupled by tight time-varying constraints (such as airline fleet routing), a simple PFA breaks down and requires an embedded optimizer (CFA or DLA).
- **Transfer puzzle:** An edge controller on a wind turbine must adjust blade pitch in 5 milliseconds using a 12-parameter rule, and engineers want to tune those 12 numbers using a noisy weather simulator. *Why should they use SPSA offline and a direct rule online instead of running a full horizon planner on the turbine chip?*
  - *Strong answer:* Explains that the direct rule meets the 5-millisecond runtime limit while offline SPSA estimates the 12-parameter gradient in just 2 simulator runs per step despite delayed noisy feedback.
  - *Common misconception:* Claims the turbine chip should run a full stochastic lookahead solver every 5 milliseconds to avoid tuning cutoffs.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Policy Function Approximation (PFA)** (a direct state-to-action rule with no embedded optimization solver), **Simultaneous Perturbation Stochastic Approximation (SPSA)** (nudging all rule parameters together in two opposite trials to estimate the slope), **Common Random Numbers (CRN)** (testing two nearby cutoffs against the exact same sequence of random prices)
- **Source:** `research/deep-surveys/04-policy-function-approximations-and-policy-search.md` (SHA-256: `d5a9b85854b95d93…`)
- **What proof does not establish:** Simulation-based policy search improves local parameters, but on nonconvex noisy surfaces it does not guarantee finding the global optimum without good starting points and stepsize tuning.
