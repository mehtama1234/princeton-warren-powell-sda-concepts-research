# Sequential Decision Analytics from First Principles: Five Universal Parts and Four Rule Classes

**Signal-Desk Research Report** | **Source Anchor:** Warren Powell's 5 Courses (`warrenpowell.org`: Framing, Sequential Decision Analytics / ORF 411, RL & Stochastic Optimization / ORF 544, Optimal Learning, Multi-Agent Team Optimization) | **Verification:** 12 deterministic Python tests (`data/exports/lab-verification-results.json`)

---

## Summary

What is a step-by-step decision problem? Imagine running a store, a grid battery, or a hospital blood bank. Each day you make a choice, such as how much stock to order or how much power to store. Next, outside events you do not control happen, such as customer demand or weather. Then you see what is left tomorrow, count your profit or cost, and repeat the cycle.

Real-world decisions often fail before any computer code runs. They fail when an analyst picks a favorite math tool first, before mapping what is known when you act, what you control, and what surprises arrive later.

Warren Powell shows that more than fifteen research fields all reduce to **five universal parts** and **four ways to make decisions**: direct cutoff rules, safety-buffer planners, future-value scores, and rolling lookahead plans. This report explains all 12 pillars in plain everyday language with zero assumed math background. Every number is pinned to our 12 deterministic Python tests and six fundamental limits: `information`, `boundary_constraint`, `sample_support`, `feedback_or_delay`, `incentive_or_proxy_gap`, and `waiting_or_movement`.

---

## 1. Mapping Reality Before Picking a Tool

### 1.1 Framing the Problem Before Picking a Tool
When an analyst picks a fixed-schedule planner before talking to the people doing the daily work, timing lags and hard limits get dropped so the job fits the tool's input format. In `lab01_problem_framing_and_expertise_filtering` (200 test runs), forcing a fixed-schedule planner onto a daily stock problem dropped average profit from **629.01** to **541.77** (**-87.25 per run**) and nearly doubled shortages from **848** to **1,574** units—because it orders as if future demand were known in advance instead of updating after each day's sales arrive.

**Fundamental Limit (`information`):** Every choice is bounded by what information exists at the exact moment you act.

### 1.2 The Five Universal Parts
Keeping the **world's rules** separate from your **decision rule** reduces every step-by-step problem to five exact parts:
1. **Current Snapshot** — your physical stock on hand, the facts and forecasts you know, and your uncertain guesses about the future.
2. **Your Move** — the choice you make, kept strictly inside hard physical limits such as warehouse space or battery size.
3. **Outside Events** — new facts that arrive *after* your move is locked in, such as customer orders or weather.
4. **Update Rule** — the exact rule that turns today's snapshot, your move, and those outside events into tomorrow's snapshot.
5. **Goal** — earning the highest total reward (or lowest total cost) over time.

In `lab02_universal_modeling_framework_five_elements` (150 test runs), an incomplete rule suffered **1,602** physical boundary violations and **224.46** reward. The five-part model achieved **0** boundary violations and **471.44** reward.

**Fundamental Limit (`boundary_constraint`):** Explicit physical limits and stock conservation keep rules inside what is physically possible.

---

## 2. Twelve Uncertainty Patterns & The Saved-Log Trap

Outside events that arrive after you act are not one simple coin flip. They follow **12 distinct patterns**. These include measurement error, shifting forecasts, delivery shortfalls, rare extreme spikes, and customer demand that drops when you raise prices. Testing a new rule on saved past logs silently assumes customers never react to your new prices.

In `lab03_twelve_uncertainty_classes_and_exogenous_info` (500 steps), replaying a saved log predicted **898.12** profit while live day-by-day operation yielded **368.01**. That is an overstatement of **530.11** (**144.0%** of live profit).

**Fundamental Limit (`sample_support`):** Saved logs lack examples for untested choices and rare spikes; only live reaction simulators fill the missing data.

---

## 3. Four Ways to Make Decisions & The 5-Condition Test

Every possible decision rule belongs to one of two families—**Rule Search** (direct cutoff rules and safety-buffer planners) or **Lookahead** (future-value scores and rolling lookahead plans):

### 3.1 Direct Cutoff Rules & Offline Tuning
A **direct cutoff rule** (called a Policy Function Approximation) turns what you see right now straight into a move—such as charging a battery below a low price and selling above a high price—with no planning solver running at decision time. In `lab04_policy_function_approximations_and_policy_search` (60 tuning steps), offline simultaneous search nudged all knobs together in two opposite settings on the **exact same random price path** to cancel luck. It moved the price cutoffs from `(45.0, 55.0)` to `(40.78, 54.97)` using only **2 simulator calls per step**, raising average profit from **360.52** to **361.89** (`+1.37`).

**Fundamental Limit (`feedback_or_delay`):** Offline paired trials absorb delayed scores before fast live execution.

### 3.2 Safety-Buffer Planners
A **safety-buffer planner** (called a Cost Function Approximation) keeps a fast average-forecast planner intact and adds tunable reserve buffers, tuned in an outer simulator. Because an untuned average-forecast planner treats its forecast as 100% certain, it schedules right up against capacity with zero margin. In `lab05_parametric_cost_function_approximations`, tuning a single reserve buffer to **3.0** units cut average cost by **11.0%** (**744.526** to **662.605**) and cut the shortage rate from **0.494** (49.4%) to **0.1565** (15.65%) without slowing the planner.

**Fundamental Limit (`incentive_or_proxy_gap`):** Outer-loop tuning closes the gap between a simplified average-forecast planner and true uncertain cost.

### 3.3 Future-Value Scores & Step-Down Resource Curves
Scoring future value at the **post-decision position** (right after your move and before tomorrow's news arrives) removes the random-outcome loop from the choice step, because your landing spot is known right after you act. Enforcing common-sense shape rules (more stored energy is always worth at least as much as less) shares updates across nearby stock levels. In `lab06_value_function_approximations_and_adp`, shape-guided future-value scoring raised profit from **50.117** (short-sighted) to **92.667** (**+42.55 per run**). Unguided table learning (often called Q-learning) on a zero-average roulette game falsely showed a **+3.4333** upward error because picking the highest noisy estimate always selects lucky positive errors.

For multi-unit stock like hospital blood bags, **step-down value curves** (Separable Piecewise-Linear Concave VFAs) place step-down unit values directly inside fast planners: the first emergency reserve unit prevents a severe shortage, while each extra unit adds less value. In `lab11_vector_resource_allocation_and_piecewise_vfas`, step-down curves learned O-negative blood values (**20.54** for unit 1 down to **4.0** for unit 4), cutting shortage cost from **146.95** (short-sighted) to **133.0** and total cost from **155.31** to **148.96**.

**Fundamental Limit (`waiting_or_movement`):** Step-down post-decision slopes price the exact future value of holding versus moving each unit.

### 3.4 Rolling Lookahead Plans & The 5-Condition Winner Map
**Rolling lookahead plans** (called Direct Lookahead Approximations) re-solve a future window every hour as fresh forecasts arrive, apply only the first move, and repeat. In `lab07_direct_lookahead_and_rolling_forecasts`, rolling re-planning cut power-line boundary misses from **7.263** (fixed start-to-finish plan, cost **2,184.72**) to **2.7** (cost **1,887.56**). Adding an end-of-window reserve lowered cost further to **1,876.12** (misses **2.85**) by stopping the planner from draining stock right before the window cutoff.

`lab09_hybrid_policies_and_five_regime_benchmark` proves that **no single pure rule wins all five energy-storage conditions**:
- **Extreme-spike condition (Regime 1):** Direct price-cutoff rule leads (**69.91** vs **64.07** plain lookahead, **51.93** blend).
- **Clean-forecast condition (Regime 4):** Plain lookahead leads (**287.93** vs **-51.84** direct cutoff, **33.12** blend).
- **Noisy shifting condition (Regime 5):** **Blended Lookahead + Buffer wins (54.15)**, beating both direct cutoff (**51.74**) and plain lookahead (**19.19**).

---

## 4. Optimal Learning, Multi-Team Systems & Adaptive Step Sizes

### 4.1 Optimal Learning & Picking the Most Informative Test
When physical tests are costly, the **Knowledge Gradient** rule picks the test with the biggest one-step expected gain in the best final choice, with **zero tunable knobs** because it measures information gain directly in the units of expected final choice improvement. In `lab08_optimal_learning_and_knowledge_gradient` (12-test budget over 8 options), Knowledge Gradient achieved **0.61** chance of picking the true best option (**0.3935** missed value), beating equal testing (**0.525**, **0.6365**) and greedy testing (**0.375**, **0.9853**).

**Fundamental Limit (`information`):** Knowledge Gradient focuses scarce test budget strictly where uncertainty can still flip the winner.

### 4.2 Multi-Team Systems & Hidden Information
Separating the physical world from each decision-maker—with explicit per-team beliefs and message biases—replaces huge joint hidden-state equations. In `lab10_multiagent_umf_and_partial_observability`, tracking the field team's upward reporting bias (**4.104**) cut central stock-game cost from **21.786** to **6.638** (**3.28x** drop). In a four-stage supply chain (the classic Beer Game), each tier reacted only to delayed local orders without seeing true customer demand or stock in transit, amplifying customer demand swings by **5.663x**.

### 4.3 Adaptive Step Sizes & Multi-Start Tuning
When learning from noisy scores, how much you trust each new observation—your **step size**—is itself a step-by-step decision rule. In `lab12_stepsizes_and_nonconvex_policy_tuning`, after a mid-run shift, a fixed shrinking schedule froze at **25.736** average squared error, while **Kesten's sign-flip rule** reached **8.727** and the **shift-aware BAKF rule** tracked the shift at **2.694** average squared error (**9.55x** lower). Pairing with a **multi-start selector** (2-RSG, which runs multiple starting seeds and picks the lowest-error candidate on fresh test runs) improved bumpy rule tuning from **2.387** to **-1.463** (lower is better).

**Fundamental Limit (`feedback_or_delay`):** Separating one-sided shifts from random noise lets step sizes speed up during shifts and smooth out during steady noise.
