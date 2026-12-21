# How do you value thousands of expiring blood bags or trucks without checking every possible combination?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** stock, slope, step, shelf, tradeoff

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** A blood bank manages eight blood types across forty-two days of shelf life and many hospitals. How can a planner decide which bags to ship or hold without enumerating astronomical inventory combinations?

Each extra bag on the shelf helps less than the one before it, so its value follows a gently flattening curve. Instead of scoring every possible combination of stock, the planner learns one simple slope per step for each blood type and age. Those slopes plug straight into a fast solver to weigh holding a bag against shipping it today. However, if two blood types interact strongly in ways separate curves miss, cutting planes are needed.

## 5-Rung Why-Ladder (Fundamental Limit: `waiting_or_movement`)
1. **What changed:** Powell replaces giant lookup tables over multi-type stock counts with step-down value curves (separable piecewise-linear concave curves, SPWL) maintained via slope-ordering rules (CAVE/Leveling), or linear ceiling cuts (regularized SDDP), embedded directly inside fast linear programs.
2. **Why it helps:** Diminishing marginal returns in physical resource pools make the post-decision value function concave in each attribute count, so learning ordered marginal slopes (or linear cutting planes) lets a standard LP solver evaluate all feasible allocations in fast linear-program time without enumerating every stock combination.
3. **Why that matters:** Quantifies the exact future opportunity cost of holding vs. moving each marginal unit of expiring blood or fleet capacity across large networks.
4. **Simple picture:** Pricing extra spare tires in a delivery van: the first spare is priceless, the second is nice backup, and the fifth just wastes trunk space—you only need a short list of diminishing values, not a giant table of every van load.
5. **What would disprove it:** If a step-down concave value curve (SPWL) fails to outperform a myopic (zero-future-value) linear program on a multi-period perishable blood or fleet allocation benchmark, the value of concave marginal slopes is falsified.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A grocery store values each extra crate of fresh strawberries less than the previous crate because excess crates will spoil before shoppers buy them.
- **Where the analogy breaks:** A grocer sets one markdown price by eye, whereas Powell's step-down value curves (SPWL) update integer slopes across dozens of blood-type and age buckets and enforce monotonicity so a linear program solver stays convex.
- **Boundary / counterexample:** Separable piecewise-linear VFAs ignore cross-attribute interactions unless coupled with non-separable Benders cuts (SDDP); non-convexities like fixed setup charges break LP dual slopes.
- **Transfer puzzle:** A bike-share operator redistributes bikes across 50 docking stations every night. A station with 0 bikes loses morning riders, while a station with 20 bikes is nearly full. *Why does a piecewise-linear concave curve per station capture the overnight value of each bike, and how does the slope guide the overnight truck route?*
  - *Strong answer:* Explains that each additional bike at a station adds decreasing marginal value (concave slopes), and the LP moves bikes from low-slope full stations to high-slope empty stations until marginal values balance.
  - *Common misconception:* Claims every bike at every station has the same linear value, or tries to build a lookup table over all combinations of 50 stations.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Separable Piecewise-Linear VFA (SPWL)** (Approximating future value as a sum of diminishing-slope curves, one per stock bucket), **CAVE / Leveling** (Rules that keep updated marginal slopes decreasing so the value curve stays concave), **Regularized SDDP (Benders Cuts)** (Building linear ceiling planes for future value while penalizing wild jumps from prior stock)
- **Source:** `research/deep-surveys/11-vector-resource-allocation-and-piecewise-vfas.md` (SHA-256: `728a236fa32faac7…`)
- **What proof does not establish:** Does not prove that separable VFAs match exact non-separable optimality when substitution across multiple blood types or multi-location coupling is tight.
