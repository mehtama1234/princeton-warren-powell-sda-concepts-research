Research Monograph · First-Principles Decision Analytics

# Sequential Decision Analytics from First Principles: *Five Universal Parts and Four Rule Classes*

A clear, first-principles synthesis of Warren Powell's five Princeton courses (Framing, Sequential Decision Analytics / ORF 411, RL & Stochastic Optimization / ORF 544, Optimal Learning, and Multi-Agent Team Optimization).

## 0. Blurring World Rules with Decision Rules Breaks Every Sequential Planner

Every operational loop—dispatching trucks, charging a grid battery, or managing hospital blood bags—runs on the same four daily steps. Confusing what you know now with what arrives later causes impossible moves and hidden losses:
- **Today's snapshot (`S_t`) — What you know before acting:** Physical stock on hand, current prices, and your best estimates about uncertain trends.
- **Your allowed choice (`x_t`) — Your move inside hard physical bounds:** How many units to order, charge, or hold without breaking capacity, weight, or line limits.
- **New surprises later (`W_{t+1}`) — Outside events after you act:** Customer demand, weather spikes, or delivery shortfalls that arrive *after* your choice is locked in.
- **The update rule (`S^M`) — Tomorrow's starting snapshot:** The exact step that combines today's snapshot, your choice, and the surprise to set tomorrow's inventory and beliefs.

Every decision rule in operations research and AI falls into one of four plain-language families, each suited to a different operating condition:
- **Instant price cutoff:** Reads today's snapshot and fires on a tuned trigger (buy power below \$40.78, sell above \$54.97) in microseconds.
- **Safety-buffer planner:** Keeps a fast average-forecast schedule intact and adds a tuned reserve cushion (such as 3.0 extra units) so routine surprises do not cause shortages.
- **Future-value score:** Attaches a learned score to your landing spot right after your move so you know when holding stock for peak hours beats selling now.
- **Rolling look-ahead:** Plans several steps ahead using fresh forecasts, applies only the first move, and re-plans at the next step as new data arrives.

## 1. Picking a Planner Before Mapping Timing Loses +87.25 Per Run; Separating Five Parts Cuts Violations to Zero

In a store, a grid battery, or a hospital blood bank, you make a choice each day, wait for outside demand or weather, see what is left tomorrow, and count your profit or cost. Real-world systems often fail before any code runs because an analyst picks a favorite math tool first, before mapping what is known when you act versus what arrives later.

In `lab01_problem_framing_and_expertise_filtering` (200 test runs), forcing a fixed-schedule planner onto a daily stock problem dropped average profit from **629.01** to **541.77**. That lost **87.25** per run and nearly doubled shortages from **848** to **1,574** units—because a fixed schedule orders as if future demand were known in advance instead of updating after each day's sales arrive.

Warren Powell's five-part map (the Universal Modeling Framework) shows that 15+ decision fields share five exact parts: your **Current Snapshot** (stock on hand, known facts, and uncertain guesses), your **Move** kept inside hard physical limits, **Outside Events** that arrive after you act, the **Update Rule** for tomorrow's snapshot, and your **Goal**. In `lab02` (150 test runs), enforcing explicit five-part limits cut physical boundary violations from **1,602** to **0** and raised reward from **224.46** to **471.44**.

## 2. Saved Logs Overstate Live Profit by 144.0% Because Past Records Miss Customer Reactions and Rare Spikes

Outside events that arrive after you act are not one simple coin flip. They follow 12 distinct patterns, including measurement error, shifting forecasts, delivery shortfalls, rare extreme spikes, and customer demand that drops when you raise prices.

Testing a new rule on saved past logs silently assumes customers never react to your new prices. In `lab03_twelve_uncertainty_classes_and_exogenous_info` (500 steps), replaying a saved log predicted **898.12** profit while live day-by-day operation earned only **368.01**—an overstatement of **530.11** (**144.0%** of live profit).

## 3. Paired Cutoff Tuning and a 3.0-Unit Safety Buffer Cut Shortages 3.16x Without Slowing Planners

Powell proves that every decision rule belongs to either **Rule Search** (instant cutoffs and safety-buffer planners) or **Lookahead** (future-value scores and rolling lookahead plans).
- **Instant Price Cutoffs & Paired Offline Tuning (Lab 04):** Direct rules turn what you see right now straight into a move (charging a battery below a low price, selling above a high price) in microseconds, with no planner running. Tuning battery price cutoffs offline by nudging all knobs together in two opposite settings on the exact same random price path (to cancel luck) took only **2** simulator calls per step over 60 steps. It shifted cutoffs from `(45.0, 55.0)` to `(40.78, 54.97)` and lifted profit from **360.52** to **361.89** (`feedback_or_delay`).
- **Safety-Buffer Planners (Lab 05):** An untuned average-forecast planner treats its forecast as 100% certain, scheduling with zero margin. Keeping that fast planner intact and tuning one safety reserve of **3.0** units in a simulator cut average cost by **11.0%** (**744.526 → 662.605**) and cut the shortage rate from **0.494** (49.4%) to **0.1565** (15.65%) (`incentive_or_proxy_gap`).

## 4. Shape-Guided Future Scores and Step-Down Curves Beat Unguided Tables That Chase Lucky Noise

Scoring future value at the **post-decision position** (right after your move and before tomorrow's news arrives) removes the random-outcome loop from the choice step, because your landing spot is known right after you act. Enforcing common-sense shape rules (more stored energy is always worth at least as much as less) shares updates across nearby stock levels. In `lab06_value_function_approximations_and_adp`, shape-guided future-value scoring raised average profit from **50.117** (short-sighted) to **92.667** (**+42.55 per run**). Unguided table learning on a zero-average roulette game falsely showed a **+3.4333** upward error because picking the highest noisy estimate always selects lucky positive errors.

When stock counts have many types and ages (like hospital blood bags), **step-down value curves** place declining unit values directly inside fast planners: the first emergency reserve unit prevents a severe shortage, while each extra unit adds less value. In `lab11_vector_resource_allocation_and_piecewise_vfas`, step-down curves learned unit values from **20.54** (unit 1) down to **4.0** (unit 4). That cut blood shortage cost from **146.95** to **133.0** and total cost from **155.31** to **148.96** (`waiting_or_movement`).

## 5. Hourly Re-Planning Cuts Boundary Misses 62.8%; Bias Tracking Cuts Multi-Team Cost 3.28x

In `lab07_direct_lookahead_and_rolling_forecasts`, a fixed start-to-finish plan caused **2,184.72** average cost and **7.263** power-line boundary misses because stale starting forecasts drifted out of bounds. Rolling re-planning (re-solving every hour as fresh forecasts arrive) cut misses to **2.7** (cost **1,887.56**). Adding an end-of-window reserve lowered cost further to **1,876.12** (misses **2.85**, `boundary_constraint`) by stopping the planner from draining stock right before the window cutoff.

Across multiple teams, Powell avoids huge joint hidden-state equations by separating the physical world from each decision-maker. Each team tracks its own beliefs and reporting biases. In `lab10_multiagent_umf_and_partial_observability`, learning the field team's **4.104** upward reporting bias cut central stock-game cost from **21.786** to **6.638** (**3.28x** drop). In a four-stage supply chain, each tier reacted only to delayed local orders without seeing true customer demand or stock in transit, amplifying customer demand swings by **5.663x** (`information`).

## 6. Best-Next-Test Selection Needs Zero Knobs; Shift-Aware Step Sizes Cut Error 9.55x

When test budgets are tight, a **Best-Next-Test rule (Knowledge Gradient)** picks the test with the biggest expected one-step gain in the best final choice, with **zero tunable knobs** because it measures information gain directly in units of expected final choice improvement. In `lab08_optimal_learning_and_knowledge_gradient` (12-test budget over 8 options), this rule reached **0.61** chance of picking the true best option (**0.3935** missed value). It beat equal testing (**0.525**, missed value **0.6365**) and greedy testing (**0.375**, missed value **0.9853**).

Finally, how much you trust each new noisy observation—your **step size**—is itself a step-by-step decision rule. In `lab12_stepsizes_and_nonconvex_policy_tuning`, after a mid-run shift, a fixed shrinking schedule stalled at **25.736** average squared error. A sign-flip rule (Kesten's rule) dropped to **8.727** and a shift-aware step rule (**BAKF**) tracked the shift at **2.694** average squared error (**9.55x** lower). Pairing with a multi-start selector (running multiple starting seeds and picking the lowest-error candidate on fresh test runs) improved bumpy rule tuning from **2.387** to **-1.463** (lower is better).

### Reproducible Verification Ledger Across All 12 Decision Labs

| Lab | Topic | Fundamental Limit | Verified Key Metric |
| --- | --- | --- | --- |
| 01 | Framing Before Picking a Tool | `information` | 629.01 step-by-step vs 541.77 fixed-schedule (+87.25) |
| 02 | Five Universal Parts | `boundary_constraint` | 0 violations (471.44) vs 1,602 (224.46) |
| 03 | 12 Uncertainty Patterns & Saved-Log Bias | `sample_support` | 898.12 saved log vs 368.01 live (144.0% bias) |
| 04 | Direct Cutoff Rules & Offline Tuning | `feedback_or_delay` | 361.89 tuned vs 360.52 start (2 calls/step) |
| 05 | Safety-Buffer Planners | `incentive_or_proxy_gap` | -11.0% cost (744.526 → 662.605), shortage 0.1565 |
| 06 | Shape-Guided Future-Value Scoring | `waiting_or_movement` | +42.55 profit (92.667 vs 50.117); +3.4333 table error |
| 07 | Rolling Lookahead & Fresh Forecasts | `boundary_constraint` | 2184.72 → 1876.12 cost; misses 7.263 → 2.7/2.85 |
| 08 | Best-Next-Test Learning (Knowledge Gradient) | `information` | 0.61 correct pick vs 0.525 equal / 0.375 greedy |
| 09 | Blended Rules & 5-Condition Test | `incentive_or_proxy_gap` | Cutoff R1 (69.91), Lookahead R4 (287.93), Blend R5 (54.15) |
| 10 | Multi-Team Systems & Hidden Info | `information` | 21.786 → 6.638 cost (4.104 bias); 5.663x order swing |
| 11 | Multi-Unit Allocation & Step-Down Curves | `waiting_or_movement` | Shortage 146.95 → 133.0 (values 20.54 → 4.0) |
| 12 | Adaptive Step Sizes & Multi-Start Tuning | `feedback_or_delay` | BAKF 2.694 error vs 25.736 fixed; 2-RSG 2.387 → -1.463 (lower is better) |

## 7. 2027–2030 Outlook: Better Forecasts Still Break Without Five-Part Physical Guardrails

Over the next three to five years, step-by-step decision analytics is merging with software tools that read messy text, predict weather and demand, and control physical machines in real time. Forecasting software and text-reading assistants will no longer make final operational moves on their own. Instead, they will sit inside the five-part loop from Section 1, feeding cleaner snapshots and forecasts into rules that obey physical limits.
- **Software Assistants Inside Five-Part Guardrails:** Automated assistants that read emails, shipping delays, and sensor alerts will gather Today's Snapshot (`S_t`) and update beliefs about what is missing. A separate decision layer will then check every proposed move against hard physical bounds—such as truck weight, battery charge, and power-line capacity—so an assistant cannot order an impossible move (`boundary_constraint`).
- **Pre-Trained Forecasts Feeding Buffers and Lookaheads:** Pre-trained forecasting models (trained on years of weather, traffic, and price histories across many regions) will replace narrow single-site spreadsheets. Rather than treating a forecast as 100% certain, operators will plug those forecasts directly into safety-buffer planners and rolling lookahead windows that re-plan every hour as new weather or demand arrives.
- **Real-Time Grid and Fleet Control at Two Speeds:** Power grids, battery yards, and delivery fleets will split decisions by clock speed. Fast edge controllers will run microsecond price-cutoff rules when prices jump suddenly, while cloud planners will update step-down future-value scores and safety reserves every hour as wind, solar, and traffic conditions shift.
- **Automated Switching Across the Four Rule Families:** As Lab 09 proved, no single pure rule wins in steady, spike-heavy, and shifting operations at the same time. Over 2027–2030, decision platforms will watch live error rates and switch between instant cutoffs, safety-buffer planners, future-value scores, rolling lookaheads, or blended rules whenever the outside pattern shifts.

## 8. Four Commercial Products Built on Live Simulators—and Why Simple AI Wrappers Break

Because every physical business runs a daily loop of choices, surprises, and leftover stock, teams that build around the four rule families and live simulators can ship practical software without asking customers to rip out existing databases.
- **Grid and Battery Dispatch Software:** Vendors can pair instant price-cutoff rules for sudden spikes with rolling lookahead plans and shape-guided future-value scores so commercial batteries buy cheap power, sell during peak hours, and stay inside power-line limits.
- **Supply-Chain Safety-Buffer Tuning:** Instead of replacing a factory's existing planning software, a focused product can keep the customer's fast average-forecast planner intact and tune safety reserves in a live reaction simulator—cutting total cost by **11.0%** and shortages from **49.4%** to **15.65%** as shown in Lab 05.
- **Clinical and Materials Test-Selection Labs:** Drug-screening, battery-chemistry, and clinical-trial teams face tight time and money budgets across many candidate tests. Software built on parameter-free best-next-test rules (Lab 08) picks the single experiment with the highest expected gain in the final choice, with zero tuning knobs for lab scientists to guess.
- **Multi-Team Fleet Coordination:** Delivery networks, hospital blood banks, and regional warehouses lose money when each team reacts only to delayed local orders (amplifying demand swings **5.663x** in Lab 10). Coordination platforms that separate shared physical inventory from each team's local beliefs and track reporting biases (cutting central cost **3.28x** in Lab 10) turn hidden local friction into measurable savings.

### Proxy Traps and Unmodeled Tail Risks Break Simple AI Wrappers

Many early software products fail in production because they put a simple text-generating model (an AI wrapper) in front of a company spreadsheet without modeling physical limits or tomorrow's reactions. Two failure patterns appear repeatedly:
- **Proxy Traps (`incentive_or_proxy_gap`):** A proxy trap happens when software optimizes an easy-to-measure stand-in score—such as average daily cost, saved-log replay profit, or single-step click rate—instead of the real operational goal. In Lab 03, replaying saved logs predicted **898.12** profit while live operation earned only **368.01** (a **144.0%** overstatement), because saved logs missed how customers react to new prices.
- **Unmodeled Tail Risks (`sample_support` & `feedback_or_delay`):** Rare extreme events—such as a once-in-ten-years freeze, a port closure, or a sudden shift in supplier lead times—rarely appear in routine training logs. A simple wrapper trained only on normal weeks has no example of those extremes, freezes when averages shift mid-run (as fixed step sizes did in Lab 12 at **25.736** error vs. **2.694** for shift-aware step sizes), and drains safety stock right when emergencies hit.
