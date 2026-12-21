# princeton-warren-powell-sda-concepts-research — Why do rolling schedules keep re-planning every hour instead of trusting one long forecast to the end?

# Deep Survey 07: Rolling Lookaheads and Fresh Forecasts

## 1. Evidence Pinning & Inspected Local Sources
- **Primary Course Source:** `raw-material/auto-ingested/orf-544-week-12-lookahead-policies.txt`
  - `sha256`: `7ff3b7f0437f153880589fc908e9e59c6c36ae9e4e0af62f73e71380c92301fb`
  - `inspection_scope`: `selected_sections_read` (Pages 1–13, 62–77)
- **Frontier Synthesis Anchor:** `raw-material/frontier-sources/industrial-production-milp-mpc-vs-rl.md`
  - `sha256`: `ca6634b64da3722b1ce70a70b6e43fa4caeab2921f28c456a4b28e2568f400a6`
  - `inspection_scope`: `complete_source_read`

---

## 2. Real World vs. Temporary Planning Window
Powell draws a sharp line between two models (`orf-544-week-12-lookahead-policies.txt`, Pages 3–6):
- **Real-world model (Base model):** The true operation or simulator evaluated over all steps $t = 0, \dots, T$, trying to earn the highest expected total score across the whole run.
- **Temporary planning model (Lookahead model):** A simplified short-term plan built right now at step $t$ over a limited future window $t' = t, \dots, t+H$, using temporary future variables ($\tilde{S}_{t,t'}, \tilde{x}_{t,t'}, \tilde{W}_{t,t'}$):
  $$\text{Choice}^{\text{Lookahead}}(S_t) = \arg\max_{x_t} \left( \text{Score}(S_t, x_t) + \max_{\tilde{\pi}} \mathbb{E} \left\{ \sum_{t'=t+1}^{t+H} \text{TempScore}(\tilde{S}_{t,t'}, \tilde{x}_{t,t'}) \,\middle|\, S_t, x_t \right\} \right)$$
You carry out **only** today's immediate move $x_t$. At step $t+1$, fresh outside events and updated forecasts arrive, and you throw away the old plan and re-solve over the next shifted window.

---

## 3. Five Ways to Simplify a Lookahead & Selective Tree Search
Because solving every possible future path over a long window is too slow, rolling lookahead planners use five simplifications (Page 12):
1. **Shorter window:** Plan only $H$ steps ahead instead of all the way to $T$.
2. **Two-stage collapse:** Treat all future uncertainty as one big reveal instead of step-by-step reveals.
3. **Single average forecast or sample paths:** Replace all possible futures with one average forecast (often called *Model Predictive Control*) or a small set of sampled scenarios.
4. **Coarser steps:** Group hours into blocks or round stock levels to a coarser grid.
5. **Dropping extra state details:** Leave out secondary variables (such as how forecasts evolve) inside the temporary plan.

When choices are discrete (such as picking which road crew to send) and snapshots are huge, **selective tree search** (called *Monte Carlo Tree Search*, `week-12`, Pages 62–77) builds only the most promising branches of the future:
- **Branch picking:** Pick branches using current score + simulated future score + an exploration bonus $\theta \sqrt{\log N(s_t) / N(s_t, x_t)}$.
- **Fast rollouts:** Use a quick default rule to estimate what happens from a branch to the end of the window.
- **Score pass-back:** Send those rollout scores back up the tree to guide the next branch check.
Powell shows this on **Hurricane Sandy storm response** (Pages 71–77), where the crew knows confirmed outage calls while other damage stays hidden. Selective tree search handles huge hidden-state spaces, but breaks down when too many different moves are possible at once (Page 66).

---

## 4. Three-Lens View & Fundamental Limit
- **Theory:** Rolling lookaheads—whether single-forecast planners, scenario trees, or selective search trees—are all approximations of the exact future plan built from those five simplifications.
- **Research Labs:** Teams pair rolling average-forecast planners with tuned safety parameters or end-of-window value curves.
- **Real Operations:** Rolling-horizon linear and integer planners fed by fresh forecasts run most commercial microgrids, delivery routes, and warehouses (`industrial-production-milp-mpc-vs-rl.md`) because they obey hard physical limits and produce clear schedules.
- **Fundamental Limit (`boundary_constraint`):** Every lookahead must cut off time ($H < T$), simplify future surprises, and respect physical limits across the window. A plain lookahead that trusts average forecasts hits hard physical limits (empty batteries, stockouts, missed power bounds) whenever real events differ from the forecast, unless an end-of-window reserve is kept. In `lab07_direct_lookahead_and_rolling_forecasts`, a fixed start-to-finish plan caused **2,184.72** cost and **7.263** boundary misses; rolling hourly re-planning cut misses to **2.7** (cost **1,887.56**), and adding an end reserve lowered cost further to **1,876.12** (misses **2.85**).

---

# Why do rolling schedules keep re-planning every hour instead of trusting one long forecast to the end?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** window, limits, forecast, adjust, cutoff

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** A microgrid controller plans battery charging for the next 24 hours, executes only the first hour, and then throws away the rest of the plan to re-solve from scratch an hour later. Why do operators keep re-planning instead of trusting one long schedule?

A forecast cannot predict every surprise, so a long plan quickly drifts off course. By planning over a short moving window and only taking the first step, the controller can adjust as fresh weather and price news arrive while respecting hard physical limits. However, if the window cutoff ignores what happens right after the horizon ends, the plan may drain the battery dry.

## 5-Rung Why-Ladder (Fundamental Limit: `boundary_constraint`)
1. **What changed:** Direct Lookahead Approximations (DLAs) solve a simplified, finite-horizon lookahead model (cutting the planning window short, grouping future outcomes, or using Monte Carlo tree search rollouts) at each step, implement only the immediate decision, and re-solve on a rolling horizon as new information arrives.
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
