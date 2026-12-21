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
