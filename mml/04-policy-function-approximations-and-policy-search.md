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
