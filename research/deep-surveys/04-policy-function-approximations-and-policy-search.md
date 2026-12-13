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
