# princeton-warren-powell-sda-concepts-research — Why do simple cutoff rules beat heavy planners on fast decisions?

# Deep Survey 04: Direct Cutoff Rules and Offline Policy Search

## Evidence Pinning & Verified Local Sources
- `raw-material/auto-ingested/orf-544-week-8-pfas-and-policy-search.txt` (ORF 544 Week 8, Pages 4–44: battery price-cutoff rule, straight-line rules, neural rules, coordinate nudging, paired two-call search, step-size sensitivity, and noisy one-variable search)
- `raw-material/auto-ingested/orf-544-week-3-derivative-based-stochastic-optimization.txt` (Pages 71–77: noisy slope estimates, paired runs on the same random path $\omega$, two-evaluation simultaneous search, and scaling/step-size issues)
- `raw-material/frontier-sources/universal-modeling-framework-and-4-policy-classes.md` (Direct cutoff and formula rules with no optimization solver running at decision time)

---

## 1. Core Concept: Direct Snapshot-to-Move Rules Tuned in a Simulator
A **direct cutoff rule** (called a *Policy Function Approximation* in Powell's notes) is any simple formula or table that turns today's snapshot straight into a move **without running an optimization solver at decision time** (`raw-material/frontier-sources/universal-modeling-framework-and-4-policy-classes.md`). Common forms in `raw-material/auto-ingested/orf-544-week-8-pfas-and-policy-search.txt` (Pages 6–14) include:
- **Lookup tables:** A list mapping each situation to a preset move.
- **Cutoff / target-level rules:** For example, in battery trading (`orf-544-week-8`, Page 6), charge ($+1$) when the electricity price $p_t$ is below a low cutoff $\theta^{\text{charge}}$, hold ($0$) between the two cutoffs, and sell ($-1$) when the price is above a high cutoff $\theta^{\text{discharge}}$.
- **Weighted formulas and neural nets:** Direct equations controlled by a list of tunable numbers $\theta$.

Because you cannot solve multi-day randomness with pen and paper, **offline policy search** tunes those settings $\theta$ by running many simulated episodes:
$$\max_\theta \; \mathbb{E}\left\{ \sum_{t=0}^T \gamma^t \, \text{Score}(\text{Snapshot}_t, \text{Rule}(\text{Snapshot}_t \mid \theta)) \right\}$$

When smooth calculus slopes are missing (such as sharp if-then cutoffs or black-box simulators), `orf-544-week-8` (Pages 22–40) and `orf-544-week-3` (Pages 72–77) give three practical ways to tune $\theta$:
1. **Nudge One Setting at a Time (with Paired Random Paths $\omega$):** Nudge each setting slightly up and down using the *exact same* sequence of random outside events $\omega$ so luck cancels out (`orf-544-week-3`, Page 72).
2. **Nudge All Settings Together (Simultaneous Two-Run Search):** Nudge every setting at once with a random $+1/-1$ pattern. Each slope estimate needs only **two** simulator runs, no matter how many settings you are tuning (`orf-544-week-8`, Page 28; `orf-544-week-3`, Pages 75–76).
3. **Careful Step Sizes & Noisy Interval Search:** Update steps $\theta_{n+1} = \theta_n + \alpha_n \times \text{slope}$ are sensitive to step size and starting guess (`orf-544-week-8`, Pages 30–37). For a single setting with one peak, noisy interval shrinking (noisy Fibonacci search) finds the peak without any slopes (`orf-544-week-8`, Pages 38–44).

---

## 2. Three-Lens View (Theory, Research Labs, Real Operations)
- **Theory:** Direct rules map snapshots straight to moves and are tuned offline using noisy slope search or slope-free interval search (`raw-material/auto-ingested/orf-544-week-8-pfas-and-policy-search.txt`, Pages 18–28).
- **Research Labs:** Simultaneous two-run nudging lets teams tune cutoff rules even when the simulator is a black box with sharp if-then jumps.
- **Real Operations:** Simple cutoff rules dominate fast embedded hardware and factory controllers because they run in microseconds and operators can read and audit them (`raw-material/frontier-sources/industrial-production-milp-mpc-vs-rl.md`).
- **The Gap:** Direct rules are fast once deployed, but tuning their cutoffs offline struggles when feedback arrives only at the end of a long run, and fixed cutoffs break when many coupled limits shift after launch.

---

## 3. Cause, Effect, and the Fundamental Limit
- **Fundamental Limit (`feedback_or_delay`):** In step-by-step policy search, you only see the total episode profit *after* a long chain of choices and delayed outside events. Noisy scores and poorly chosen step sizes can stall tuning or miss the best cutoffs (`orf-544-week-8`, Pages 30–37).
- **How It Works in Practice:** In `lab04_policy_function_approximations_and_policy_search`, simultaneous two-run search with paired random paths used only **2 simulator calls per iteration** across 60 iterations. It moved battery price cutoffs from `(45.0, 55.0)` to `(40.78, 54.97)` and lifted average profit from **360.52** to **361.89** (**+1.37** gain).

---

# Why do simple cutoff rules beat heavy planners on fast decisions?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** cutoff, nudge, trial, delay, rule

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** A grid battery must decide in milliseconds whether to buy or sell power, so why does a simple price cutoff rule beat a giant future planner?

A cutoff rule reads today's price and acts right away without solving a big math puzzle on the spot. You tune the cutoff offline through repeated trial runs that nudge the numbers up or down after seeing the delayed score. If you had plenty of time and many tangled limits to juggle at once, then a full planner would beat a simple rule.

## 5-Rung Why-Ladder (Fundamental Limit: `feedback_or_delay`)
1. **What changed:** Using direct state-to-action cutoff rules (Policy Function Approximations, PFAs) tuned offline via simulation-based finite differences or simultaneous random nudges (SPSA) instead of solving an embedded optimization at every step.
2. **Why it helps:** Direct lookup or threshold evaluation executes in microseconds at runtime while offline policy search absorbs the delayed episode feedback through paired random paths (common random numbers) and two-point simultaneous nudges (SPSA).
3. **Why that matters:** Bypasses runtime solver latency and handles delayed, noisy episode payoffs when tuning low-dimensional control rules.
4. **Simple picture:** A home thermostat does not solve a 24-hour weather equation every second; it just turns heat on below 68 degrees and off above 70.
5. **What would disprove it:** Compare a tuned threshold cutoff rule (PFA) against a multi-variable optimization solver on a fast low-dimensional battery arbitrage task; if the cutoff rule cannot match runtime speed or if simultaneous-nudge tuning fails to improve the cutoff over random guessing, the mechanism fails.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Adjusting a shower faucet: you do not calculate pipe fluid dynamics; you nudge the handle warmer or colder after feeling the delayed water temperature.
- **Where the analogy breaks:** A shower has one dial and immediate feedback within seconds, whereas multi-parameter cutoff rules (PFAs) face noisy multi-day episode scores and starting-point sensitivity.
- **Boundary / counterexample:** When decisions are high-dimensional vectors coupled by tight time-varying constraints (such as airline fleet routing), a simple PFA breaks down and requires an embedded optimizer (CFA or DLA).
- **Transfer puzzle:** An edge controller on a wind turbine must adjust blade pitch in 5 milliseconds using a 12-parameter rule, and engineers want to tune those 12 numbers using a noisy weather simulator. *Why should they use SPSA offline and a direct rule online instead of running a full horizon planner on the turbine chip?*
  - *Strong answer:* Explains that the direct rule meets the 5-millisecond runtime limit while offline SPSA estimates the 12-parameter gradient in just 2 simulator runs per step despite delayed noisy feedback.
  - *Common misconception:* Claims the turbine chip should run a full stochastic lookahead solver every 5 milliseconds to avoid tuning cutoffs.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Policy Function Approximation (PFA)** (a direct state-to-action rule with no embedded optimization solver), **Simultaneous Perturbation Stochastic Approximation (SPSA)** (nudging all rule parameters together in two opposite trials to estimate the slope), **Common Random Numbers (CRN)** (testing two nearby cutoffs against the exact same sequence of random prices)
- **Source:** `research/deep-surveys/04-policy-function-approximations-and-policy-search.md` (SHA-256: `d5a9b85854b95d93…`)
- **What proof does not establish:** Simulation-based policy search improves local parameters, but on nonconvex noisy surfaces it does not guarantee finding the global optimum without good starting points and stepsize tuning.
