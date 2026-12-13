# Deep Survey 10: Multiagent UMF, Partial Observability & Specification Error

## 1. Evidence Pinning & Inspected Local Sources
- **Frontier Synthesis Anchor:** `raw-material/frontier-sources/multiagent-umf-and-pomdp-critique.md`
  - `sha256`: `9b62a1d34f4cabda09eed781588e4bac7f760cb61a6c6b91b4ba7eb8e4f10554`
  - `inspection_scope`: `complete_source_read`
- **Primary Course Source:** `raw-material/auto-ingested/orf-411-lecture-notes-fall-2018-second-half.txt`
  - `sha256`: `ae49dcc0d08a79f77a19cc8e221b4b139e160125fd3d05a1598a2e6c83c4d902`
  - `inspection_scope`: `selected_sections_read` (Pages 115–136 / Lines 1075–1275, Two-Agent Newsvendor & Beer Game)

---

## 2. Two-Agent View of Single-Agent Problems & Why POMDPs Fail
In Powell's RLSO Chapter 20 (`multiagent-umf-and-pomdp-critique.md`), even a "single-agent" partially observable problem is modeled as **two agents**:
- **Agent $q = 0$ (The Environment):** Holds the true physical state, true transition dynamics, and exogenous information generators.
- **Agent $q$ (The Controlling Agent):** Holds only partial observations and a **belief state** $B_t^q$ inside its state variable $S_t^q = (R_t^q, I_t^q, B_t^q)$.

Classical **POMDPs** (Partially Observable MDPs) attempt to solve this by maintaining an exact Bayesian posterior over the full latent state space and solving Bellman's equation over belief space. As documented in `multiagent-umf-and-pomdp-critique.md` (Claim 2, Section 20.3):
1. **Computational Intractability:** Exact Bayesian belief updates over high-dimensional continuous or combinatorial states paired with dynamic programming do not scale beyond tiny toy problems.
2. **Specification Error (Section 20.2):** In real problems like **Flu Mitigation**, the environment's true infection dynamics differ structurally from the controller's simplified regression model. Classical POMDPs assume only parameter uncertainty within a known exact model, ignoring structural model mismatch.

---

## 3. Multiagent Information Flows, Bias & Supply-Chain Amplification
When multiple decision-making agents interact (`orf-411-lecture-notes-fall-2018-second-half.txt`, Pages 115–136; `multiagent-umf-and-pomdp-critique.md`, Claim 4), UMF explicitly models physical travel lags, communication energy $\eta$, and strategic information flows $(z_t^{q q' i}, \beta^{q q' i}, \delta^{q q' i})$:
- **Two-Agent Newsvendor Game (Pages 115–124):** A field agent observes a private demand estimate and sends a request $z_t^{q,\text{central}}$ to central command, which chooses the actual allocation. Because the field agent faces higher underage cost ($c^u = 10, c^o = 2$) than central command ($c^u = 5, c^o = 5$), the field agent **inflates requests**—introducing strategic bias $\delta$ that central command must learn to filter out.
- **The Beer Game & Bullwhip Effect (Pages 134–136):** Across a multi-echelon supply chain (retailer, wholesaler, distributor, factory) with physical order/shipment delays and local "anchor-and-adjustment" heuristics, small retail demand fluctuations amplify into massive upstream order oscillations.

---

## 4. 3-Lens Triangulation & Fundamental Limit
- **Academia:** Replacing POMDP belief-space Bellman equations with UMF's agent-indexed state $S_t^q = (R_t^q, I_t^q, B_t^q)$ separates *modeling* partial observability and structural specification error from *designing* scalable policies (PFA, CFA, VFA, DLA).
- **Industrial Lab:** Multiagent RL and LLM-agent benchmarks struggle when agents have asymmetric observability, non-stationary partner policies, and communication bottlenecks.
- **Industry Production:** Supply-chain planning, hospital capacity allocation, and fleet dispatch fail when central planners treat field requests as unbiased ground truth instead of modeling incentive-driven bias and reporting lags.
- **Fundamental Limit (`information`):** Agent $q$ cannot observe the environment's true state or other agents' private costs directly; decisions are bottlenecked by **incomplete, delayed, and strategically biased information** flowing across agent boundaries.
