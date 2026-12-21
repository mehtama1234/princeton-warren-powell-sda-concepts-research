# Why do rolling schedules keep re-planning every hour instead of trusting one long forecast to the end? — Clean Companion Writeup

> **Domain:** `princeton-warren-powell-sda-concepts-research` · **Fundamental Limit:** `boundary_constraint` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** A microgrid controller plans battery charging for the next 24 hours, executes only the first hour, and then throws away the rest of the plan to re-solve from scratch an hour later. Why do operators keep re-planning instead of trusting one long schedule?

A forecast cannot predict every surprise, so a long plan quickly drifts off course. By planning over a short moving window and only taking the first step, the controller can adjust as fresh weather and price news arrive while respecting hard physical limits. However, if the window cutoff ignores what happens right after the horizon ends, the plan may drain the battery dry.

## 2. 5-Rung Why-Ladder
1. **What changed:** Direct Lookahead Approximations (DLAs) solve a simplified, finite-horizon lookahead model (cutting the planning window short, grouping future outcomes, or using Monte Carlo tree search rollouts) at each step, implement only the immediate decision, and re-solve on a rolling horizon as new information arrives.
2. **Why it helps:** Solving an explicit multi-period model enforces coupled physical and operational boundary constraints across time, while rolling re-planning incorporates fresh observations without needing a full-horizon stochastic tree.
3. **Why that matters:** Prevents violating hard physical boundaries (battery capacity, grid limits, crew schedules) while keeping lookahead computation tractable over a truncated window.
4. **Simple picture:** Driving at night with headlights: you plan your steering using the road lit up ahead, keep updating as new curves appear, and leave enough braking room at the edge of the beam.
5. **What would disprove it:** If a rolling-horizon lookahead with horizon truncation and point forecasts incurs fewer boundary violations and lower cost than both an open-loop static plan and a reserve-adjusted lookahead under forecast errors, the point-forecast warning is falsified.

## 3. Analogy & Where It Breaks
- **Familiar example:** A road-trip GPS maps the whole drive, but only tells you the next turn and recalculates the route whenever live traffic slows down ahead.
- **Where it breaks:** A GPS recalculates a single shortest path without storing energy or hitting capacity limits across hours, whereas a rolling lookahead solver must guard coupled physical boundaries like battery state of charge at the horizon cutoff.

## 4. Active-Recall Transfer Check
- **Scenario:** A hospital schedules surgical nurses for the next 12 hours using expected ER arrivals, and re-solves every 2 hours as actual patients walk in.
- **Question:** *Why does the hospital only lock in the next 2 hours of shifts, and what mistake happens if the 12-hour window ends with zero penalty for leaving nurses exhausted?*
- **Strong answer:** Explains that locking only the immediate step lets the schedule adjust to real ER arrivals, and warns that a hard 12-hour cutoff without terminal fatigue/reserve rules will overwork nurses at hour 12.
- **Common misconception:** Claims a 12-hour rolling window is pointless because it ignores hours 13 to 24 completely, or assumes one static 12-hour plan is just as good.
