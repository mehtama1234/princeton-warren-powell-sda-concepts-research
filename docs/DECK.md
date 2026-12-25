---

<!-- Slide 1 -->

Slide 01 · Core Thesis

# Map Choices, Bounds, and Timing *Before Picking Any Math Tool*

Make a choice today, wait for outside events, see tomorrow's stock, and count your score. Without mapping this loop first, teams pick the wrong planner and lose profit before code even runs.

### 5 Courses Unified by One Loop

Framing, Sequential Decision Analytics (ORF 411), RL & Optimization Under Uncertainty (ORF 544), Optimal Learning, and Multi-Agent Systems (`warrenpowell.org`).

### 12 Reproducible Case Studies

Every benchmark number is verified by deterministic simulations across inventory, grid storage, blood banks, and fleet operations.

### 6 Physical & Information Walls

Every rule bottoms out in one of six limits: information, physical bounds, data coverage, delay, proxy gap, or holding vs. moving.

---

<!-- Slide 2 -->

Slide 02 · Four-Step Loop & Four Rule Families

## Separate World Rules from Your Decision Rule Before Coding

Blurring what you control with what arrives later breaks every warehouse, battery, or hospital planner.

### Four Daily Steps Keep Timing Honest

**Today's snapshot (`S_t`):** What you have and know right now. **Your allowed choice (`x_t`):** Your move inside hard physical limits. **New surprises later (`W_{t+1}`):** Demand or weather arriving *after* you act. **The update rule (`S^M`):** How snapshot, choice, and surprise set tomorrow.

### Four Plain-Language Rule Families

**Instant price cutoff:** Acts in microseconds on today's price trigger. **Safety-buffer planner:** Adds a tuned reserve cushion to a fast schedule. **Future-value score:** Scores your landing spot to value holding stock. **Rolling look-ahead:** Plans ahead, takes step 1, and re-plans hourly.

---

<!-- Slide 3 -->

Slide 03 · Root-Cause Diagnosis

## Every Decision Failure Bottoms Out in One of Six Real-World Limits

Every rule fails when it hits one of six physical, data, or timing walls.

### `information` (3/12)

Labs 01, 08, 10 — What you know when acting, which test informs best, and team reporting bias.

### `boundary_constraint` (2/12)

Labs 02, 07 — Hard physical move limits and rolling power-line bounds that break naive scripts.

### `sample_support` (1/12)

Lab 03 — Saved logs miss live customer reactions and rare extreme spikes.

### `feedback_or_delay` (2/12)

Labs 04, 12 — Delayed full-run scores and step sizes that freeze when averages shift.

### `incentive_or_proxy_gap` (2/12)

Labs 05, 09 — Simplified planners miss real risk until you add safety buffers or blend rules.

### `waiting_or_movement` (2/12)

Labs 06, 11 — Future value of holding energy or O-negative blood instead of spending it early.

---

<!-- Slide 4 -->

Slide 04 · Case 01 · Limit: information

## Picking a Planner Before Mapping Timing Loses +87.25 Per Run

Fixed schedules assume future demand is known in advance; framing choices and surprises first cuts shortages nearly in half.

### Fixed-Schedule Planner (Picked Too Early)

Average profit across 200 runs; causes **1,574** shortage units by ignoring demand swings.

### Step-by-Step Framed Rule (Updated Daily)

Average profit (**+87.25 gain**); cuts shortages nearly in half to **848** units.

---

<!-- Slide 5 -->

Slide 05 · Case 02 · Limit: boundary_constraint

## Separating Five World Parts Cuts Boundary Violations to Zero

Separating the **5 world parts** from your **decision rule** cuts physical boundary violations from **1,602 to 0** and lifts reward from **224.46 to 471.44**.

---

<!-- Slide 6 -->

Slide 06 · Case 03 · Limit: sample_support

## Saved Logs Overstate Live Profit by 144.0% When Customers React

Past logs only record old choices, missing price-driven demand drops and rare extreme spikes.

### Replaying Saved Logs (No Customer Reaction)

Predicted profit across 500 steps — an overstatement of **+530.11** (**144.0%** of live profit).

### Live Day-by-Day Test (With Reactions & Shortfalls)

Real profit when demand reacts to price and delivery shortfalls happen.

---

<!-- Slide 7 -->

Slide 07 · Case 04 · Limit: feedback_or_delay

## Paired Simulator Runs Tune Microsecond Cutoffs Without Slow Planners

Instant cutoffs act in microseconds online; offline paired runs test two nudged settings on the exact same random price path to cancel luck.

### Starting Cutoffs (45.0 / 55.0)

Starting profit; running a heavy planner online instead misses millisecond deadlines.

### Tuned Cutoffs (40.78 / 54.97)

**+1.37** gain in 60 steps using only **2 simulator calls/step** despite delayed full-run scores.

---

<!-- Slide 8 -->

Slide 08 · Case 05 · Limit: incentive_or_proxy_gap

## Adding a 3.0-Unit Safety Reserve Cuts Shortage Rates 3.16x

Keep the fast average-forecast planner intact and tune a safety reserve in a simulator.

### Plain Average-Forecast Planner (Zero Reserve)

Treats average forecasts as 100% certain, causing a **0.494** (49.4%) shortage rate.

### Tuned Safety-Buffer Planner (3.0 Reserve)

**-11.0% cost drop** and shortage rate cut 3.16x to **0.1565** (15.65%) with zero slowdown.

---

<!-- Slide 9 -->

Slide 09 · Case 06 · Limit: waiting_or_movement

## Shape-Guided Future Scores Add +42.55 Profit and Block Table Error

Score the position right after your move; shape rules (more stock is worth at least as much as less) share learning across levels.

### Short-Sighted Rule (Ignores Future)

Average profit per run when ignoring future holding value and selling cheap too early.

### Shape-Guided Future Value

**+42.55 profit per run** by valuing stored energy for peak hours.

### Unguided Table Error (Roulette Trap)

Picking the top noisy estimate favors lucky errors, falsely predicting gain on zero-average roulette.

---

<!-- Slide 10 -->

Slide 10 · Case 07 · Limit: boundary_constraint

## Hourly Re-Planning Cuts Power-Line Misses 62.8% Over Fixed Schedules

Re-solve a future window every hour as fresh forecasts arrive, apply only the first move, and guard the window end.

### Fixed Start-to-Finish Plan

**7.263** power-line misses because stale starting forecasts drift out of bounds.

### Rolling Lookahead Plan

Cuts boundary misses 62.8% down to **2.70** by re-anchoring every hour.

### Rolling + End Reserve

Lowest average cost (**2.85** misses) by stopping end-of-window stock drain.

---

<!-- Slide 11 -->

Slide 11 · Case 08 · Limit: information

## Best-Next-Test Selection Picks the Winner Without Tuning Knobs

With 0 tuning knobs, a Best-Next-Test rule (Knowledge Gradient) picks the best option out of 8 in just 12 tests by focusing only on contenders that can beat the leader.

### Best-Next-Test (Knowledge Gradient)

Chance of best pick with **0.3935** missed value (0 tuning knobs).

### Equal Testing (Wastes Runs)

Chance of best pick with **0.6365** missed value (wastes tests on clear losers).

### Greedy Testing (Quits Too Early)

Chance of best pick with **0.9853** missed value (stops testing too early).

---

<!-- Slide 12 -->

Slide 12 · Case 09 · Limit: incentive_or_proxy_gap

## No Pure Rule Wins Everywhere; Blended Rules Lead Noisy Shifts

Forcing one rule onto every market condition causes heavy losses; matching the rule to spikes, clean forecasts, or noisy shifts decides profit.

### Regime 1: Extreme Spikes

**Instant Cutoff wins** vs Plain Lookahead (64.07) and Blend (51.93).

### Regime 4: Clean Forecasts

**Plain Lookahead wins** while Instant Cutoff drops to **-51.84** (Blend 33.12).

### Regime 5: Noisy Shift

**Blended Lookahead+Buffer wins** vs Instant Cutoff (51.74) and Plain Lookahead (19.19).

---

<!-- Slide 13 -->

Slide 13 · Case 10 · Limit: information

## Tracking Team Reporting Bias Cuts Central Cost 3.28x

Tracking each team's reporting bias (**4.104** units) cuts central cost **3.28x** (**21.786 → 6.638**), while uncoordinated ordering amplifies demand swings **5.663x**.

---

<!-- Slide 14 -->

Slide 14 · Case 11 · Limit: waiting_or_movement

## Step-Down Unit Values Protect Scarce Blood Inside Fast Planners

Step-down unit values (**20.54 → 4.0**) protect scarce O-negative blood inside fast planners, cutting shortage cost from **146.95 to 133.0**.

---

<!-- Slide 15 -->

Slide 15 · Case 12 · Limit: feedback_or_delay

## Shift-Aware Step Sizes Cut Tracking Error 9.55x After a Mid-Run Shift

Fixed shrinking step sizes freeze when averages shift (**25.736** error); a shift-aware step rule tracks the change (**2.694** error, **9.55x** lower) and multi-start tuning improves bumpy scores (**2.387 → -1.463**, lower is better).

---

<!-- Slide 16 -->

Slide 16 · System Architecture Plates

## Four Mechanisms That Stop Violations, Saved-Log Bias, and Shortages

Each diagram pairs a concrete failure mode with the structural fix that eliminates it.

### 01 · Separating World Rules from Decision Rules

Eliminates 1,602 boundary violations and maps which rule wins across 5 operating conditions (Labs 02, 09).

### 02 · Reserve Buffers vs. Step-Down Value Curves

Reserve buffer of 3.0 cuts cost 11.0%; step-down blood values (20.54 → 4.0) prevent premature use (Labs 05, 06, 11).

### 03 · Saved-Log Bias & Multi-Team Drift

Exposes 144.0% saved-log bias, cuts rolling boundary misses 62.8%, and drops multi-team cost 3.28x (Labs 03, 07, 10).

### 04 · Best-Next-Test & Shift-Aware Step Sizes

Parameter-free test selection reaches 0.61 best pick; shift-aware tracking cuts error from 25.736 to 2.694 (Labs 08, 12).

---

<!-- Slide 17 -->

Slide 17 · Engineering Checklist

## Four Steps That Prevent Premature Tools, Bounds Violations, and Saved-Log Traps

Follow this order before writing optimizer code or deploying a rule to live operations.

### 1. Map Timing in Plain English First

List goals, choices, and unknown events before picking a planner (Lab 01).

### 2. Separate World Rules from Decision Rule

Write snapshot, move limits, outside events, update rule, and score clearly (Lab 02).

### 3. Test Live Reactions & Rare Spikes

Never trust saved-log replay when choices change future demand (Lab 03).

### 4. Match Rule Family to Operating Conditions

Pick instant cutoff, safety buffer, step-down curve, rolling lookahead, or a blend (Labs 04–12).

---

<!-- Slide 18 -->

Slide 18 · 2027–2030 Outlook

## Better Forecasts Still Break Without Five-Part Physical Guardrails

Forecasting software and text-reading assistants will sit inside the five-part loop—gathering cleaner snapshots while physical rules guard every move.

### 1. Assistants Inside Five-Part Guardrails

Automated assistants read emails, delay alerts, and sensor logs to update today's snapshot, while a separate decision layer blocks impossible physical moves (`boundary_constraint`).

### 2. Pre-Trained Forecasts Feed Safety Buffers

Pre-trained weather, traffic, and price forecasts plug directly into safety-buffer planners and rolling lookaheads instead of acting as certain truth.

### 3. Two-Speed Grid & Fleet Control

Edge controllers run microsecond price-cutoff rules during sudden spikes, while hourly planners update step-down future-value scores and safety reserves.

### 4. Automated Rule-Family Switching

Platforms watch live error rates and switch between instant cutoffs, safety buffers, future-value scores, rolling lookaheads, or blended rules when patterns shift (Lab 09).

---

<!-- Slide 19 -->

Slide 19 · Market Map & Failure Modes

## Four Commercial Products—and Why Simple AI Wrappers Break

Durable products pair the four rule families with live reaction simulators—avoiding the proxy traps and rare extreme spikes that break simple wrappers.

### Grid & Battery Dispatch Software

Combine microsecond price cutoffs with rolling lookaheads and shape-guided future values so commercial batteries buy low, sell peaks, and obey line bounds.

### Supply-Chain Safety-Buffer Tuning

Keep existing fast planning software intact and tune safety reserves in a simulator—cutting cost **11.0%** and shortages from **49.4% to 15.65%** (Lab 05).

### Clinical & Materials Test-Selection Labs

Use parameter-free best-next-test rules (Lab 08) to pick the most informative drug or materials experiment under tight budgets.

### Multi-Team Fleet Coordination

Track each team's reporting bias (**3.28x** cost drop) and tame **5.663x** order swings (Lab 10) across trucks, warehouses, and blood banks.

**Where Simple AI Wrappers Break:** Optimizing an easy stand-in score (**proxy trap**, such as saved-log replay that overstated profit by **144.0%** in Lab 03) or ignoring **rare extreme events** (freezes, port closures, or mid-run shifts where fixed steps stall at **25.736** error vs. **2.694** in Lab 12) causes stockouts and losses when chat-based wrappers touch live operations without physical guardrails.
