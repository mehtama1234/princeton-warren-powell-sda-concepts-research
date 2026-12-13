# Parametric Cost Function Approximations (CFAs)

- **Primary Sources:**
  - https://arxiv.org/html/1703.04644v1 (Powell & Ghadimi — Stochastic Optimization with Parametric Cost Function Approximations)
  - https://warrenpowell.org/energystorage/ (Energy Storage Research)
  - https://community.fico.com/blog/fico-xpress-optimization-blog/building-a-cost-function-approximation-policy-using-fico-xpress-in-python/9395 (FICO Xpress CFA Implementation)
- **Local Course Anchors:**
  - `raw-material/auto-ingested/orf-544-week-9-cfas-and-intro-to-mdp.txt`
  - `raw-material/auto-ingested/orf-411-lecture-notes-fall-2018-second-half.txt`

## Verified Claims
1. **Core Mechanism:** Embed low-dimensional tunable parameters $\theta$ into a deterministic optimization model (modifying objective penalties or constraint buffers/slack), then tune $\theta$ via simulation-based stochastic search or policy gradients.
2. **Tractability vs. Scenario Trees:** Retains the speed and reliability of deterministic LP/MILP solvers in high-dimensional vector decision spaces (e.g., grid dispatch, fleet routing, energy storage) while avoiding exponential scenario trees or intractable Bellman value functions.
3. **Hybrid Lookahead-CFA:** Deterministic rolling-horizon lookahead models can be parameterized (e.g., $\theta$-percentile demand forecasts or terminal storage reserve targets) and tuned in a simulator to hedge against forecast error.
4. **Industry Tradeoff:** Parameterization structure matters — where $\theta$ is injected determines what structural uncertainty the policy can adapt to.
