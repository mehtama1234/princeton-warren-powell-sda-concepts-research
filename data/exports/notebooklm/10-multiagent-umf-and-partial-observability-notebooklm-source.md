# princeton-warren-powell-sda-concepts-research — Why do central planners get fooled by field requests and blind-state puzzles, and how do we model what each side actually sees?

# Deep Survey 10: Multi-Team Systems, Hidden Information, and Model Mismatch

## 1. Evidence Pinning & Inspected Local Sources
- **Frontier Synthesis Anchor:** `raw-material/frontier-sources/multiagent-umf-and-pomdp-critique.md`
  - `sha256`: `9b62a1d34f4cabda09eed781588e4bac7f760cb61a6c6b91b4ba7eb8e4f10554`
  - `inspection_scope`: `complete_source_read`
- **Primary Course Source:** `raw-material/auto-ingested/orf-411-lecture-notes-fall-2018-second-half.txt`
  - `sha256`: `ae49dcc0d08a79f77a19cc8e221b4b139e160125fd3d05a1598a2e6c83c4d902`
  - `inspection_scope`: `selected_sections_read` (Pages 115–136 / Lines 1075–1275, Two-Agent Newsvendor & Beer Game)

---

## 2. Two-Part View of Hidden Information & Why Classical Belief-Tree Tools Fail
In Powell's RLSO Chapter 20 (`multiagent-umf-and-pomdp-critique.md`), even a problem with one decision-maker and hidden facts is modeled as **two separate actors**:
- **Actor $q = 0$ (The Physical World):** Holds the true physical state, true transition rules, and outside event generators.
- **Actor $q$ (The Decision-Maker):** Sees only partial measurements and holds an **uncertain guess** $B_t^q$ inside its own snapshot $S_t^q = (R_t^q, I_t^q, B_t^q)$.

Classical partial-observability solvers (called *POMDPs*, or Partially Observable Markov Decision Processes) try to track an exact probability map over every possible hidden state and solve backward value tables over that belief map. As documented in `multiagent-umf-and-pomdp-critique.md` (Claim 2, Section 20.3), that fails for two reasons:
1. **Too Slow to Compute:** Updating exact probability maps over many continuous hidden variables inside backward tables breaks down on anything larger than tiny toy problems.
2. **Model Mismatch (Section 20.2):** In real problems such as **Flu Mitigation**, the real world's infection dynamics differ structurally from the decision-maker's simplified formula. Classical belief-tree solvers assume your equations match reality perfectly except for unknown numbers, ignoring structural mismatch.

---

## 3. Multi-Team Information Flows, Reporting Bias & Supply-Chain Swings
When multiple teams make decisions together (`orf-411-lecture-notes-fall-2018-second-half.txt`, Pages 115–136; `multiagent-umf-and-pomdp-critique.md`, Claim 4), Powell's five-part map tracks shipping delays, communication limits, and messages passed between teams:
- **Two-Team Stock Game (Pages 115–124):** A field manager sees a local demand estimate and sends a stock request to headquarters, which decides how much to ship. Because running short hurts the field manager much more ($c^u = 10, c^o = 2$) than headquarters ($c^u = 5, c^o = 5$), the field manager **pads the request upward**—creating a predictable reporting bias $\delta$ that headquarters must learn to subtract.
- **The Beer Game & Upstream Order Swings (Pages 134–136):** Across a four-stage supply chain (retailer, wholesaler, distributor, factory) with order and shipping delays and local rules of thumb, small customer demand wobbles grow into huge upstream order swings.

---

## 4. Three-Lens View & Fundamental Limit
- **Theory:** Giving each actor its own snapshot $S_t^q = (R_t^q, I_t^q, B_t^q)$ separates *modeling* hidden facts and model mismatch from *choosing* a workable decision rule (cutoff, safety buffer, future-value curve, or rolling lookahead).
- **Research Labs:** Multi-agent learning tests struggle when teams see different facts, partners change rules over time, and messages arrive late.
- **Real Operations:** Supply chains, hospital bed allocation, and vehicle fleets fail when central planners treat field requests as unbiased truth instead of modeling incentive-driven padding and reporting delays.
- **Fundamental Limit (`information`):** Each team cannot directly see the physical world's true state or other teams' private costs. Decisions are limited by **incomplete, delayed, and biased information** crossing between teams. In `lab10_multiagent_umf_and_partial_observability`, learning the field team's **4.104** upward reporting bias cut central stock-game cost from **21.786** to **6.638** (**3.28x** drop), while uncoordinated supply-chain ordering amplified demand swings by **5.663x**.

---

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
