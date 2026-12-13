# Universal Modeling Framework (UMF) & Four Meta-Classes of Policies

- **Primary Sources:**
  - https://warrenpowell.org/universal-modeling-framework/ (Accessed 2026-12-13)
  - https://warrenpowell.org/policies/ (Accessed 2026-12-13)
  - https://warrenpowell.org/what-is-rl/ (Accessed 2026-12-13)
- **Local Course Anchors:**
  - `raw-material/auto-ingested/orf-544-week-6-modeling-the-unified-framework-1.txt`
  - `raw-material/auto-ingested/orf-411-lecture-notes-fall-2018-first-half.txt`

## Verified Claims & Structure
1. **Model First, Then Solve:** Deterministic optimization searches for an optimal decision vector $x$; sequential decision optimization searches for the best *policy* $X^\pi(S_t \mid \theta)$ under evolving information.
2. **Five UMF Elements:**
   - State variable $S_t = (R_t, I_t, B_t)$ (physical resources $R_t$, other information $I_t$, beliefs $B_t$).
   - Decision variable $x_t = X^\pi(S_t \mid \theta)$.
   - Exogenous information $W_{t+1, i}(S_t, x_t)$ arriving between $t$ and $t+1$.
   - State transition function $S_{t+1} = S^M(S_t, x_t, W_{t+1})$.
   - Objective function $\max_{f \in \mathcal{F}} \max_{\theta \in \Theta^f} \mathbb{E}_W \{ \sum_{t=0}^T C(S_t, X^\pi(S_t \mid \theta)) \mid S_0 \}$.
3. **Four Universal Meta-Classes of Policies:**
   - **Policy Search:** (1) Policy Function Approximations (PFAs) — direct analytical/tabular/neural mappings with no embedded optimization; (2) Cost Function Approximations (CFAs) — parameterized deterministic optimization problems.
   - **Lookahead Approximations:** (3) Value Function Approximations (VFAs) — Bellman/Hamilton-Jacobi downstream value estimates; (4) Direct Lookahead Approximations (DLAs) — deterministic (MPC) or stochastic (decision trees, MCTS, two/multi-stage SP) lookahead models.
4. **Practice vs. Academia Gap:** Powell notes that PFAs, CFAs, and deterministic DLAs cover ~97% of real-world decisions, whereas academic RL/ADP literature disproportionately concentrates on VFAs and stochastic programming.
