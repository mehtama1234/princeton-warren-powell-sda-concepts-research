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
