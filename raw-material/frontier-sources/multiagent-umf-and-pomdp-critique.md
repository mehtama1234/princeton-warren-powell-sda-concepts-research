# Multiagent UMF & Why Powell Replaces POMDPs (RLSO Chapter 20)

- **Primary Source:** https://warrenpowell.org/multiagent-modeling/ (Accessed 2026-12-13)
- **Local Course Anchors:**
  - `raw-material/auto-ingested/orf-411-lecture-notes-fall-2018-second-half.txt`
  - `raw-material/auto-ingested/orf-544-week-6-modeling-the-unified-framework-1.txt`

## Verified Claims & Models
1. **Two-Agent View of Single-Agent Problems:** Every sequential decision problem is naturally two agents: `q = 0` (the Environment holding true dynamics and exogenous generators) and `q` (the Controlling Agent holding only observations and beliefs $B_t^q$).
2. **Why POMDPs Fail in Practice (Section 20.3):** Classical POMDPs require exact Bayesian belief updates over high-dimensional state spaces paired with Bellman's equation — computationally intractable and reliant on unrealistic exact-model assumptions.
3. **Specification Error (Flu Mitigation, Section 20.2):** The environment's true infection dynamics differ structurally from the controller's simplified regression model; assuming only parameter uncertainty ignores model-structure mismatch.
4. **Information & Bias Flows ($z_t^{q q' i}, \beta^{q q' i}, \delta^{q q' i}$):** Multiagent systems must model physical travel lags, communication energy $\eta$, and strategic bias/precision between agents (e.g., Two-Agent Newsvendor request inflation, Beer Game anchor-and-adjustment).
