# Why do central planners get fooled by field requests and blind-state puzzles, and how do we model what each side actually sees?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** view, belief, request, bias, mismatch

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** A regional warehouse asks headquarters for extra supplies because running out hurts the field team more than headquarters. How should a planner model what each side actually knows and why classic belief-tree methods break?

Every side in a system holds a different view of the world and builds its own belief from partial clues. When a field team faces higher penalties for running short, it pads its request with upward bias. A central planner who ignores that bias or assumes a perfect model of the world suffers from a structural mismatch. However, if both sides share honest costs and direct measurements, the bias disappears.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** Powell's multi-team Universal Modeling Framework (UMF) separates the physical environment from each controlling team, giving each side its own state (resources, known facts, and beliefs) and explicit message lags and reporting biases, replacing intractable blind-state belief-tree (POMDP) equations.
2. **Why it helps:** Instead of forcing exact Bayesian updates over a high-dimensional hidden state under an assumed-exact model, this multi-team framework explicitly tracks what each agent observes, its belief state, structural specification error, and strategic reporting bias so policies can filter or hedge against distorted signals.
3. **Why that matters:** Prevents information bottlenecks, reporting delays, and strategic signal distortion from cascading into upstream over-ordering or misallocation.
4. **Simple picture:** A restaurant kitchen and a waiter: the waiter sees hungry customers and exaggerates the rush to get plates faster, so the chef learns to discount the waiter's panic by twenty percent.
5. **What would disprove it:** If a central planner using raw, unadjusted field requests achieves identical total cost to a planner that estimates and corrects for field-agent request bias in the Two-Agent Newsvendor game, modeling inter-agent bias is unnecessary.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A store manager pads holiday inventory orders because an empty shelf costs a lost bonus, while headquarters pays the storage bill for unsold boxes.
- **Where the analogy breaks:** Human managers negotiate informally, whereas Powell's Universal Modeling Framework (UMF) formalizes separate agent state vectors, travel lags, communication energy, and numerical bias parameters.
- **Boundary / counterexample:** UMF does not automatically solve equilibrium behavior in adversarial games; it provides the modeling language to capture partial observability, specification error, and bias so simulator-tuned policies can be tested.
- **Transfer puzzle:** A hospital ER director requests ICU beds from a central bed-control team. The ER director faces severe penalties for holding patients in hallways, while bed control faces penalties for leaving staffed beds idle. *Why will bed control over-allocate beds if it treats ER requests as unbiased ground truth, and what should bed control track in its belief state?*
  - *Strong answer:* Identifies that asymmetric shortage penalties cause the ER director to inflate requests, and explains that bed control must track a belief over the ER's reporting bias and actual post-event patient arrivals.
  - *Common misconception:* Assumes the ER is simply bad at forecasting and that giving the ER a better statistical model will eliminate the inflation.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Multiagent UMF (S_t^q)** (Tracking what each separate side owns, sees, and believes instead of one giant shared state), **POMDP Intractability** (Why updating exact probabilities over every hidden world state fails to scale in real problems), **Specification Error** (A structural mismatch between the planner's simplified equations and the environment's true physics)
- **Source:** `research/deep-surveys/10-multiagent-umf-and-partial-observability.md` (SHA-256: `221dd0127e3f5141…`)
- **What proof does not establish:** Does not prove that any single bias-correction heuristic converges to a Nash equilibrium across arbitrary multi-echelon supply networks.
