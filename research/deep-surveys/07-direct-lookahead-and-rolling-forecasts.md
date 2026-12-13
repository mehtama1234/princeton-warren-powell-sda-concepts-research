# Deep Survey 07: Direct Lookahead Approximations (DLAs) & Rolling Forecasts

## 1. Evidence Pinning & Inspected Local Sources
- **Primary Course Source:** `raw-material/auto-ingested/orf-544-week-12-lookahead-policies.txt`
  - `sha256`: `7ff3b7f0437f153880589fc908e9e59c6c36ae9e4e0af62f73e71380c92301fb`
  - `inspection_scope`: `selected_sections_read` (Pages 1–13, 62–77)
- **Frontier Synthesis Anchor:** `raw-material/frontier-sources/industrial-production-milp-mpc-vs-rl.md`
  - `sha256`: `ca6634b64da3722b1ce70a70b6e43fa4caeab2921f28c456a4b28e2568f400a6`
  - `inspection_scope`: `complete_source_read`

---

## 2. Base Model vs. Lookahead Model
Powell draws a sharp distinction between two models (`orf-544-week-12-lookahead-policies.txt`, Pages 3–6):
- **Base model:** The true problem (simulator or real world) evaluated over $t = 0, \dots, T$, seeking $\max_\pi \mathbb{E} \sum_{t=0}^T C(S_t, X^\pi(S_t \mid \theta))$.
- **Lookahead model:** A simplified, temporary approximation of the future constructed at time $t$ over a limited horizon $t' = t, \dots, t+H$, using "tilde variables" ($\tilde{S}_{t,t'}, \tilde{x}_{t,t'}, \tilde{W}_{t,t'}$):
  $$X_t^{\text{DLA}}(S_t) = \arg\max_{x_t} \left( C(S_t, x_t) + \max_{\tilde{\pi}} \mathbb{E} \left\{ \sum_{t'=t+1}^{t+H} \tilde{C}(\tilde{S}_{t,t'}, \tilde{X}^{\tilde{\pi}}(\tilde{S}_{t,t'})) \mid S_t, x_t \right\} \right)$$
Only the immediate decision $x_t$ is implemented; at $t+1$, new exogenous information arrives and the lookahead is re-solved on a rolling horizon.

---

## 3. Five Classes of Lookahead Approximations & MCTS
Because solving the full stochastic lookahead is intractable, DLAs use five classes of approximations (Page 12):
1. **Horizon truncation:** Optimizing over $t, \dots, t+H$ instead of $T$.
2. **Stage aggregation:** Collapsing multistage uncertainty into a two-stage approximation.
3. **Outcome aggregation / sampling:** Using a deterministic point forecast (Det-DLA / Model Predictive Control) or a sampled scenario tree.
4. **Discretization:** Coarsening time, state, or decision grids.
5. **Dimensionality reduction:** Dropping variables (such as evolving forecast states) from the lookahead model, making them latent variables.

For discrete action spaces with huge state/belief spaces, **Monte Carlo Tree Search (MCTS)** (`week-12`, Pages 62–77) builds a selective lookahead tree using:
- **Expansion & UCB selection:** Balancing immediate contribution + downstream rollout value + exploration bonus $\theta \sqrt{\log N(s_t) / N(s_t, x_t)}$.
- **Simulation (Rollout policy):** Using a fast default policy to peek into the future.
- **Backpropagation:** Updating upstream node values.
Powell illustrates MCTS on **Hurricane Sandy emergency storm response** (Pages 71–77), where the belief state tracks unknown network outages vs. known outage calls. MCTS is immune to large state/belief spaces, but breaks down when action sets are large (Page 66).

---

## 4. 3-Lens Triangulation & Fundamental Limit
- **Academia:** Formalizes Det-DLA (MPC), Stoch-DLA, and MCTS as approximations of the exact future lookahead using tilde variables and 5 structural simplifications.
- **Industrial Lab:** Combines rolling-horizon deterministic lookaheads with parameterized forecasts or terminal VFA/CFA tail corrections.
- **Industry Production:** Rolling-horizon MILP/MPC with ML forecasts is the dominant commercial standard for microgrids, routing, and inventory (`industrial-production-milp-mpc-vs-rl.md`) because it enforces hard constraints and provides explainable schedules.
- **Fundamental Limit (`boundary_constraint`):** Every lookahead must truncate time ($H < T$), simplify future uncertainty, and enforce coupled physical/operational boundaries across the horizon. A naive deterministic lookahead using point forecasts hits boundary constraints (stockouts, empty batteries, violated schedules) whenever real outcomes deviate from the forecast, unless reserves or terminal conditions are properly structured.
