# princeton-warren-powell-sda-concepts-research — Why do rolling schedules keep re-planning every hour instead of trusting one long forecast to the end?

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

---

# Why do rolling schedules keep re-planning every hour instead of trusting one long forecast to the end?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** window, limits, forecast, adjust, cutoff

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** A microgrid controller plans battery charging for the next 24 hours, executes only the first hour, and then throws away the rest of the plan to re-solve from scratch an hour later. Why do operators keep re-planning instead of trusting one long schedule?

A forecast cannot predict every surprise, so a long plan quickly drifts off course. By planning over a short moving window and only taking the first step, the controller can adjust as fresh weather and price news arrive while respecting hard physical limits. However, if the window cutoff ignores what happens right after the horizon ends, the plan may drain the battery dry.

## 5-Rung Why-Ladder (Fundamental Limit: `boundary_constraint`)
1. **What changed:** Direct Lookahead Approximations solve a simplified, finite-horizon lookahead model (via horizon truncation, stage/outcome aggregation, or MCTS rollouts) at each step, implement only the immediate decision, and re-solve on a rolling horizon as new information arrives.
2. **Why it helps:** Solving an explicit multi-period model enforces coupled physical and operational boundary constraints across time, while rolling re-planning incorporates fresh observations without needing a full-horizon stochastic tree.
3. **Why that matters:** Prevents violating hard physical boundaries (battery capacity, grid limits, crew schedules) while keeping lookahead computation tractable over a truncated window.
4. **Simple picture:** Driving at night with headlights: you plan your steering using the road lit up ahead, keep updating as new curves appear, and leave enough braking room at the edge of the beam.
5. **What would disprove it:** If a rolling-horizon lookahead with horizon truncation and point forecasts incurs fewer boundary violations and lower cost than both an open-loop static plan and a reserve-adjusted lookahead under forecast errors, the point-forecast warning is falsified.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A road-trip GPS maps the whole drive, but only tells you the next turn and recalculates the route whenever live traffic slows down ahead.
- **Where the analogy breaks:** A GPS recalculates a single shortest path without storing energy or hitting capacity limits across hours, whereas a rolling lookahead solver must guard coupled physical boundaries like battery state of charge at the horizon cutoff.
- **Boundary / counterexample:** Deterministic lookaheads using point forecasts under-provision reserves near boundaries unless paired with safety buffers or terminal value corrections; MCTS handles huge belief states but breaks down when action sets are large.
- **Transfer puzzle:** A hospital schedules surgical nurses for the next 12 hours using expected ER arrivals, and re-solves every 2 hours as actual patients walk in. *Why does the hospital only lock in the next 2 hours of shifts, and what mistake happens if the 12-hour window ends with zero penalty for leaving nurses exhausted?*
  - *Strong answer:* Explains that locking only the immediate step lets the schedule adjust to real ER arrivals, and warns that a hard 12-hour cutoff without terminal fatigue/reserve rules will overwork nurses at hour 12.
  - *Common misconception:* Claims a 12-hour rolling window is pointless because it ignores hours 13 to 24 completely, or assumes one static 12-hour plan is just as good.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Direct Lookahead Approximation (DLA)** (Solving a simplified model of a future window and taking only the first step), **Horizon Truncation** (Cutting off the planning window after a fixed number of hours), **Monte Carlo Tree Search (MCTS)** (Sampling promising branches of a discrete future tree using fast default rollouts)
- **Source:** `research/deep-surveys/07-direct-lookahead-and-rolling-forecasts.md` (SHA-256: `4356bb96f7bc4f73…`)
- **What proof does not establish:** Does not establish that deterministic rolling lookahead is optimal when forecast uncertainty is asymmetric or extreme tail events dominate.
