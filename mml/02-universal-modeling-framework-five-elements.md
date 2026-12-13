# Why do fifteen different decision fields actually share five simple building blocks?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** snapshot, move, news, step, score

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** A battery operator, a delivery dispatcher, and a medical researcher use completely different math terms, so how can one small checklist describe all three?

Every ongoing decision problem boils down to five pieces: your current snapshot, your allowed move, the fresh news that arrives next, the step that updates the snapshot, and the final score. Different fields just rename these same five pieces. If a decision happens only once with no follow-up step, then you do not need the update piece.

## 5-Rung Why-Ladder (Fundamental Limit: `boundary_constraint`)
1. **What changed:** Separating the problem model (five universal elements: state S_t, decision x_t, exogenous info W_{t+1}, transition S^M, and objective) from the solution policy X^pi(S_t | theta).
2. **Why it helps:** Factoring state S_t into physical resources R_t, information I_t, and beliefs B_t while enforcing explicit feasibility bounds x_t in X_t(S_t) keeps physical limits, forecasts, and learning in one consistent boundary contract.
3. **Why that matters:** Prevents teams from violating hard boundary constraints or dropping belief and forecast metadata when switching between rules, planners, and learning algorithms.
4. **Simple picture:** In any board game, you look at the board (snapshot), play a card within the rules (move), draw a random card (news), move your piece (step), and count your points (score).
5. **What would disprove it:** Find a sequential decision problem under uncertainty that cannot be written using (S_t, x_t, W_{t+1}, S^M, objective) or show a production failure where explicit state and feasibility boundaries were satisfied yet impossible actions still occurred.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Cooking dinner from a fridge: your snapshot is what ingredients and timers are active, your move is turning a burner up or down, fresh news is a guest arriving early, the step is how food cooks over the next minute, and the score is a warm meal on time.
- **Where the analogy breaks:** In a kitchen you can improvise outside a fixed recipe, whereas industrial software requires exact mathematical bounds on every allowed move.
- **Boundary / counterexample:** If a problem is static and single-stage with no state evolution across time, the transition function S^M collapses and the five-element loop reduces to single-period optimization.
- **Transfer puzzle:** A cloud team builds an autoscaler that reads current CPU load (R_t) and request price (I_t), but never tracks its belief (B_t) about whether a sudden traffic spike is a brief burst or a sustained outage. *Which of the five elements is incomplete, and how will the autoscaler misbehave during a burst?*
  - *Strong answer:* Identifies the missing belief state B_t inside the snapshot S_t and explains that without updating its belief over burst duration, the policy over-provisions or under-provisions servers.
  - *Common misconception:* Thinks adding more historical CPU logs to the policy removes the need to distinguish physical state from belief state.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **State variable S_t = (R_t, I_t, B_t)** (the current snapshot split into physical resources, known facts, and uncertain beliefs), **Feasible region X_t(S_t)** (the hard boundary rules on what moves are allowed from the current snapshot), **Policy X^pi(S_t | theta)** (any rule or planner that turns the current snapshot into an allowed move)
- **Source:** `research/deep-surveys/02-universal-modeling-framework-five-elements.md` (SHA-256: `36c5c76e7c803804…`)
- **What proof does not establish:** Unifying the five elements guarantees a clean problem specification, but it does not identify which of the four policy classes will solve a given instance fastest.
