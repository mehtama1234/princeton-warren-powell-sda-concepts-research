# How can a dispatcher learn the future value of waiting or moving without checking every possible tomorrow?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** value, waiting, moving, pattern, score

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** A ride-hail dispatcher must decide right now whether to send a driver to a distant rider or hold the driver in a busy downtown area. How can a system estimate the value of waiting or moving without checking every possible tomorrow?

Instead of checking every possible tomorrow, the system learns a simple score for each landing spot right after a choice is made. That score estimates the future value of waiting or moving from that spot. When the score respects natural patterns—like more battery charge always being worth more—it learns fast, though too many variables still overwhelm lookup tables.

## 5-Rung Why-Ladder (Fundamental Limit: `waiting_or_movement`)
1. **What changed:** Approximate Dynamic Programming (ADP) replaces exact backward expectation over all future states with a value function approximation (VFA) evaluated at the post-decision state, updated forward along simulated paths and often constrained to be monotonic.
2. **Why it helps:** Evaluating the approximation at the post-decision landing spot eliminates the expectation over random outcomes inside the decision optimization, while monotonicity (enforcing that more resource is never worth less) shares information across neighboring states instead of learning every cell from scratch.
3. **Why that matters:** Quantifies the future opportunity cost of waiting or moving (holding energy or positioning a vehicle) without paying exponential compute across states, outcomes, and actions.
4. **Simple picture:** A chess player scoring the board position right after her move, before seeing the opponent's reply, using a simple rule that having more pieces is worth more.
5. **What would disprove it:** If enforcing post-decision state evaluation and monotonicity fails to reduce runtime or sample error compared to unguided lookup-table Q-learning on a multi-period storage or dispatch problem, the structured future-value (VFA) claim is falsified.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A delivery driver learns over many weeks that ending a morning shift near the highway hub scores higher for afternoon routes than ending in a dead-end suburb, even before seeing afternoon orders.
- **Where the analogy breaks:** A human driver remembers rough neighborhood vibes, whereas Approximate Dynamic Programming (ADP) stores an explicit mathematical value function over post-decision state coordinates and updates it with recursive stepsizes.
- **Boundary / counterexample:** Lookup-table Q-learning stalls above ~3 dimensions and suffers from max-operator upward bias under noisy rewards; even monotonic lookup tables hit a practical ceiling around 7 dimensions.
- **Transfer puzzle:** A hydro-dam operator must decide how much water to release today versus keep in the reservoir for next month's peak power prices, with uncertain rainfall each week. *How does scoring the reservoir level right after today's release help the operator, and what happens if they use noisy Q-learning without structure?*
  - *Strong answer:* Scores the post-release reservoir level (post-decision state) and enforces that more stored water is worth at least as much as less (monotonicity); warns that unguided Q-learning needs huge samples and overestimates noisy peaks.
  - *Common misconception:* Claims the operator must simulate every possible rainfall sequence backward from the end of the year before releasing water today.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Value Function Approximation (VFA)** (A learned score estimating the future value of being in a position), **Post-Decision State** (The exact landing spot right after your move, before tomorrow's surprise arrives), **Max-Operator Bias** (Overestimating the best score when picking the maximum of noisy guesses)
- **Source:** `research/deep-surveys/06-value-function-approximations-and-adp.md` (SHA-256: `eef2f736bf58aee5…`)
- **What proof does not establish:** Does not establish that model-free VFAs work well in high-dimensional non-stationary industrial settings with tight constraint guarantees.
