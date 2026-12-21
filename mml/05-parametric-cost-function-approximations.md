# Why do planners add fake costs or safety buffers to simple math models instead of modeling every future storm?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** cushion, guess, penalty, schedule, tune

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** A warehouse manager knows daily orders bounce up and down, yet her scheduling software only takes one average guess for tomorrow. Why does adding a tunable safety cushion to that simple schedule often beat building a giant tree of every possible future?

A simple schedule solves fast because it treats one guess as if it were certain. Adding a tunable safety cushion or delay penalty shifts that schedule away from risky edges without slowing the solver down. However, if the hidden surprises shift in a brand-new direction, a fixed cushion on the wrong number will miss the danger.

## 5-Rung Why-Ladder (Fundamental Limit: `incentive_or_proxy_gap`)
1. **What changed:** Instead of building an exponential scenario tree or solving Bellman equations, a deterministic optimization model is kept intact and modified with a small vector of tunable parameters (buffer stock in constraints or delay penalties in the objective) that are tuned in an outer simulator.
2. **Why it helps:** The solver still executes a fast deterministic linear or mixed-integer program in high-dimensional action spaces, while the tuned parameters steer decisions away from fragile boundary solutions that fail when real demand or arrivals deviate from point forecasts.
3. **Why that matters:** Closes the gap between a simplified deterministic proxy model and true long-run stochastic costs without paying exponential compute.
4. **Simple picture:** Leaving fifteen minutes early for the airport: you still use a simple route map instead of calculating every possible traffic jam, because a small time buffer absorbs normal delays.
5. **What would disprove it:** If a deterministic optimization with tuned reserve buffers or objective penalties performs worse in out-of-sample simulation than the untuned deterministic baseline (or if optimal parameters fail to beat naive point-forecast planning across noise levels), the safety-buffer (CFA) parameterization fails.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A bakery uses a simple daily recipe plan based on average foot traffic, then adds a small extra batch of loaves and a higher priority score for unfilled pre-orders so afternoon walk-ins do not wipe out morning commitments.
- **Where the analogy breaks:** A baker adjusts extra loaves by gut feel on one product, whereas a parametric cost function approximation tunes mathematical multipliers across coupled multi-period constraints using a formal stochastic simulator.
- **Boundary / counterexample:** CFAs cannot adapt to structural uncertainties that have no corresponding parameter in the deterministic model; placing the parameter in the wrong constraint or cost term leaves the proxy gap open.
- **Transfer puzzle:** A city ambulance dispatcher uses a shortest-travel-time solver to assign units to current calls. During rush hour, assigning the closest ambulance to a low-priority call leaves a busy downtown district uncovered for the next ten minutes. *How would you modify the simple shortest-time solver without building a giant future scenario tree, and when would that fix break down?*
  - *Strong answer:* Adds a tunable zone-coverage penalty or minimum-standby cushion for downtown in the deterministic assignment solver and tunes it in simulation; notes it breaks if demand shifts to a new neighborhood not covered by the parameter.
  - *Common misconception:* Claims you must enumerate every future 911 call in a giant decision tree or abandon the fast assignment solver altogether.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Parametric Cost Function Approximation (CFA)** (A fast deterministic schedule modified with tunable cushions or penalties), **Policy Search** (Using a simulator to tune the cushion and penalty numbers), **Hybrid Lookahead-CFA** (Adding tunable forecast multipliers or reserve targets inside a rolling-horizon schedule)
- **Source:** `research/deep-surveys/05-parametric-cost-function-approximations.md` (SHA-256: `8136556a9fc1945b…`)
- **What proof does not establish:** Does not prove that any single CFA parameterization is globally optimal; performance depends on human skill in choosing where parameters enter the deterministic model.
