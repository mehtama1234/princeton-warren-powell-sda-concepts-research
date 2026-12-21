# princeton-warren-powell-sda-concepts-research — Collection: research-deep-surveys

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-21`) | Files: 12

## Source: `research/deep-surveys/01-problem-framing-and-expertise-filtering.md`

# Deep Survey 01: Framing the Problem Before Picking a Tool

## Evidence Pinning & Verified Local Sources
- `raw-material/auto-ingested/orf-411-2018-syllabus.txt` (ORF 411: Sequential Decision Analytics and Modeling, Fall 2018, pages 1–4)
- `raw-material/auto-ingested/orf-411-lecture-notes-fall-2018-first-half.txt` (Pages 55–57, 71–73: plain-English problem description, domain-expert conversation, and five core parts)
- `raw-material/auto-ingested/orf-544-week-1-introduction-and-overview.txt` (ORF 544: Stochastic Optimization and Learning, Spring 2019, pages 4–23: real applications across energy, drug discovery, materials, online retail, battery storage, and vehicle fleets)
- `raw-material/frontier-sources/industrial-production-milp-mpc-vs-rl.md` (Tool-first bias, plain-English framing checklist, and production fixed-schedule planners vs. cutoff rules vs. trial-and-error learning)

---

## 1. Core Concept: What Is Tool-First Bias?
A step-by-step decision problem happens whenever you make a choice today, wait for outside events you do not control (such as customer demand or weather), see what is left tomorrow, and count your score.

**Tool-first bias** (called *expertise filtering* in Warren Powell's notes) happens when an analyst forces a real-world problem into their favorite math tool before understanding how the problem actually works. For example, an analyst who knows fixed-schedule linear planning, step-by-step state tables, decision trees, or trial-and-error learning software may start writing equations for that tool right away.

As documented in `raw-material/frontier-sources/industrial-production-milp-mpc-vs-rl.md`, starting with a favorite solver makes the analyst ask only the questions that solver can answer. Important real-world details—such as uncertain future demand, shipping delays, or hard limits—get left out. Powell's fix in `raw-material/auto-ingested/orf-411-lecture-notes-fall-2018-first-half.txt` (Pages 71–72) is a **plain-English conversation** with the person who runs the operation *before* picking any math tool:
1. **Plain-English Story:** Describe what happens day by day in ordinary words, with zero math terms.
2. **Scorecard (Goal):** What are you trying to raise (such as profit) or lower (such as cost or shortages), and how do you weigh competing goals?
3. **Choices (Decisions):** What do you actually control right now—a single number (like how much to order) or a whole list (like where to send 100 trucks), and do choices take effect right away or after a delay?
4. **Outside Events:** What new facts do you learn *after* you make your choice (such as actual customer orders, electricity prices, weather, or machine breakdowns)?
5. **Starting Snapshot & Next-Day Rule:** What exact facts do you need at the moment you decide, and how does today's choice plus today's outside events create tomorrow's snapshot?

---

## 2. Three-Lens View (Theory, Research Labs, Real Operations)
- **Theory:** Separating the real-world problem description from the tool used to solve it prevents early bias. Locking into a fixed-schedule solver or a state-table tool too early hides which facts are known when you act (`raw-material/auto-ingested/orf-411-lecture-notes-fall-2018-first-half.txt`, Page 55).
- **Research Labs:** Strong engineering teams write down a plain-English checklist—scorecard, choices, and outside events—before choosing between a simulator, a rolling planner, or a learned rule (`raw-material/frontier-sources/industrial-production-milp-mpc-vs-rl.md`).
- **Real Operations:** Company systems fail when tool-first bias forces a one-shot fixed schedule onto a daily dispatch problem where demand changes unexpectedly. They also fail when teams force slow trial-and-error learning onto a power grid where a rolling planner or a simple cutoff rule already works well (`raw-material/frontier-sources/industrial-production-milp-mpc-vs-rl.md`).
- **The Gap:** Most university classes start by teaching solver algorithms (such as linear solvers or step-by-step value tables) instead of teaching how to turn messy everyday operations into clear goals, choices, and outside events (`raw-material/auto-ingested/orf-411-2018-syllabus.txt`, Pages 1–2).

---

## 3. Cause, Effect, and the Fundamental Limit
- **Fundamental Limit (`information`):** Every choice is limited by the **information** available at the exact moment you act. Picking a math tool before mapping what is known now versus what arrives later throws away critical timi

## Source: `research/deep-surveys/02-universal-modeling-framework-five-elements.md`

# Deep Survey 02: Five Universal Parts of Every Decision Problem

## Evidence Pinning & Verified Local Sources
- `raw-material/auto-ingested/orf-544-week-6-modeling-the-unified-framework-1.txt` (ORF 544 Week 6, Pages 42–43, 62–66: the five parts, snapshot $S_t = (R_t, I_t, B_t)$, choice notations $a_t, u_t, x_t$, and belief tracking)
- `raw-material/auto-ingested/orf-411-lecture-notes-fall-2018-first-half.txt` (Pages 55–57, 71–72: five core parts of changing systems and the plain-English modeling steps)
- `raw-material/auto-ingested/orf-411-2018-syllabus.txt` (Page 1: five major parts—snapshots, choices, outside events, update rule, and scorecard)
- `raw-material/frontier-sources/universal-modeling-framework-and-4-policy-classes.md` (Five-part model, model-first rule, and four universal families of decision rules)

---

## 1. Core Concept: One Shared Map Across 15+ Fields
As shown in `raw-material/auto-ingested/orf-544-week-6-modeling-the-unified-framework-1.txt` (Pages 42–43) and `raw-material/frontier-sources/universal-modeling-framework-and-4-policy-classes.md`, more than fifteen research fields—including operations research, control engineering, trial-and-error learning, bandit testing, and simulation—all study the **exact same five parts** under different names and letter symbols ($a_t$, $u_t$, or $x_t$):

1. **Current Snapshot ($S_t$):** Everything you need to know at step $t$ (and *only* what you need) to make your choice, count your score, and compute tomorrow's snapshot. It has three pieces:
   - **Physical Stock ($R_t$):** Concrete counts such as trucks at each depot, energy in a battery, or items on a shelf.
   - **Known Facts ($I_t$):** Prices, weather readings, and current forecasts needed right now.
   - **Uncertain Guesses ($B_t$, called a *belief state*):** Numbers that track what you currently believe about an unknown quantity (such as your best average guess and how uncertain you still are).
2. **Your Choice ($x_t$):** What you control at step $t$, picked by a decision rule within hard physical limits (you cannot sell stock you do not have or charge a battery past full).
3. **Outside Events ($W_{t+1}$):** New facts that arrive for the first time *after* you make your choice and before the next step (such as customer demand, market prices, travel times, or lab test results).
4. **Update Rule ($S_{t+1}$):** The exact bookkeeping equations that turn today's snapshot, your choice, and today's outside events into tomorrow's snapshot.
5. **Goal (Scorecard):** Picking a decision rule and tuning its settings to earn the highest expected total score (or lowest total cost) across all steps from start to finish:
   $$\max_{\text{rule, settings}} \; \mathbb{E}\left\{ \sum_{t=0}^T \text{Score}(\text{Snapshot}_t, \text{Choice}_t) \,\middle|\, \text{Start}_0 \right\}$$

---

## 2. Build the World Map First, Then Pick the Decision Rule
A core rule in `raw-material/frontier-sources/universal-modeling-framework-and-4-policy-classes.md` is keeping the **world model** (the five parts above) completely separate from the **decision rule** (the method that chooses $x_t$). A one-shot planner looks for a single fixed list of numbers. A step-by-step decision problem looks for a **decision rule**—a repeatable method that reads today's snapshot and outputs a valid choice every day.

---

## 3. Three-Lens View (Theory, Research Labs, Real Operations)
- **Theory:** Putting physical stock, known facts, uncertain guesses, choices, outside events, the update rule, and the scorecard into one shared map connects physical dispatch, planning under uncertainty, and active lab testing (`raw-material/auto-ingested/orf-544-week-6-modeling-the-unified-framework-1.txt`, Pages 42, 65–66).
- **Research Labs:** Keeping physical stock, known facts, and uncertain guesses in one simulator layout lets teams combine daily dispatch with live learning without rewriting the problem from scratch.
- **Real Operations:** Production systems break when teams leave forecast metadata out of the snapshot or hide physical limits inside ad-hoc code instead of writing explicit move limits and update rules (`raw-material/frontier-sources/universal-modeling-framework-and-4-policy-classes.md`).
- **The Gap:** Academic papers often skip writing down the exact update rule or confuse the problem itself with one specific solver tool.

---

## 4. Cause, Effect, and the Fundamental Limit
- **Fundamental Limit (`boundary_constraint`):** Every real operation is bounded by h

## Source: `research/deep-surveys/03-twelve-uncertainty-classes-and-exogenous-info.md`

# Deep Survey 03: Twelve Uncertainty Patterns and Outside Events

## Evidence Pinning & Verified Local Sources
- `raw-material/auto-ingested/orf-544-week-7-uncertainty-and-designing-policies.txt` (ORF 544 Week 7, Pages 4–17: starting snapshot $S_0$ vs. outside events $W_t$, passive vs. active information, and the distinct patterns of uncertainty)
- `raw-material/auto-ingested/orf-544-week-3-derivative-based-stochastic-optimization.txt` (Pages 28–38: model uncertainty $S_0$, training-sample uncertainty $W_1, \dots, W_N$, and live-test uncertainty $\widehat{W}$)
- `raw-material/auto-ingested/orf-411-2018-syllabus.txt` (Page 3: modeling uncertainty—past data counts, time series, drifting averages, sudden jumps, and hidden state switches)

---

## 1. Core Concept: Why "Randomness" Is Not One Simple Thing
In `raw-material/auto-ingested/orf-544-week-7-uncertainty-and-designing-policies.txt` (Pages 4–17), Powell shows that lumping all unpredictability into one generic "noise" term hides how outside facts actually enter a decision system. Every system is driven by two sides:
- **Your own choices ($x_t$):** What you control.
- **Outside events ($S_0$ and $W_{t+1}$):** What comes from outside your direct control. Some outside events are **passive** (such as rainfall, or customer demand that drops when you raise prices). Other outside events are **active** (information you only learn by paying to run a lab test or medical scan).

Across Weeks 3 and 7 of ORF 544, Powell lists **12 distinct patterns of uncertainty**:
1. **Measurement error:** Mistakes in reading the current state (such as a noisy sensor or an uncertain patient count).
2. **Outside arrivals:** New external events combining a steady trend, everyday ups and downs, and rare sudden shifts.
3. **Forecast error:** Mistakes in a forecast made today about an event that will happen later.
4. **Hidden-state uncertainty:** Uncertainty in numbers estimated from past data (such as how worn a power transformer is, or a patient's true health).
5. **Test-to-test variation:** Different results when you repeat the exact same lab or field trial.
6. **Model-number uncertainty:** Not knowing the exact fixed numbers inside your world equations (such as true price sensitivity).
7. **Model-shape uncertainty:** Using simplified equations (such as a straight line) when the real world bends or curves.
8. **Transition shocks:** Known physical rules bumped off course by sudden outside shocks.
9. **Execution error:** Asking for one move and getting another (such as ordering 10 boxes and receiving only 8 because the supplier ran short, or a driver turning down a job).
10. **Solver variation:** Small differences caused by random numbers or early stopping inside the computer solver itself.
11. **Goal uncertainty:** Disagreement or uncertainty about how to weigh competing goals (such as cost versus customer wait time).
12. **Training vs. live-run uncertainty (Week 3 Page 28):** Errors in a rule tuned on a limited batch of past samples ($W_1, \dots, W_N$), which differ from the fresh events ($\widehat{W}$) seen after launch.

---

## 2. Three-Lens View (Theory, Research Labs, Real Operations)
- **Theory:** Outside events span 12 distinct patterns, including measurement error, shifting forecasts, rare extreme spikes, and customer demand that reacts to your choices (`raw-material/auto-ingested/orf-544-week-7-uncertainty-and-designing-policies.txt`, Pages 6–17).
- **Research Labs:** Replaying saved historical logs fails whenever outside events depend on your past choices (such as price-driven demand, traffic jams, or clinical trial sign-ups) or when forecasts update step by step. Teams need a reaction simulator instead of static replay.
- **Real Operations:** Supply chains and power grids fail when teams plan around a single average forecast, ignore partial deliveries, or trim rare extreme spikes out of their test data (`raw-material/auto-ingested/orf-544-week-7-uncertainty-and-designing-policies.txt`, Page 17).
- **The Gap:** Testing a new rule on saved historical logs silently assumes customers never react to your new choices and that rare spikes will not happen, making the rule look far better on paper than in real life.

---

## 3. Cause, Effect, and the Fundamental Limit
- **Fundamental Limit (`sample_support`):** A finite saved log cannot provide real examples for choices you never tried before, rare extreme spikes, or demand that shifts in response to your price. Without representative data cov

## Source: `research/deep-surveys/04-policy-function-approximations-and-policy-search.md`

# Deep Survey 04: Direct Cutoff Rules and Offline Policy Search

## Evidence Pinning & Verified Local Sources
- `raw-material/auto-ingested/orf-544-week-8-pfas-and-policy-search.txt` (ORF 544 Week 8, Pages 4–44: battery price-cutoff rule, straight-line rules, neural rules, coordinate nudging, paired two-call search, step-size sensitivity, and noisy one-variable search)
- `raw-material/auto-ingested/orf-544-week-3-derivative-based-stochastic-optimization.txt` (Pages 71–77: noisy slope estimates, paired runs on the same random path $\omega$, two-evaluation simultaneous search, and scaling/step-size issues)
- `raw-material/frontier-sources/universal-modeling-framework-and-4-policy-classes.md` (Direct cutoff and formula rules with no optimization solver running at decision time)

---

## 1. Core Concept: Direct Snapshot-to-Move Rules Tuned in a Simulator
A **direct cutoff rule** (called a *Policy Function Approximation* in Powell's notes) is any simple formula or table that turns today's snapshot straight into a move **without running an optimization solver at decision time** (`raw-material/frontier-sources/universal-modeling-framework-and-4-policy-classes.md`). Common forms in `raw-material/auto-ingested/orf-544-week-8-pfas-and-policy-search.txt` (Pages 6–14) include:
- **Lookup tables:** A list mapping each situation to a preset move.
- **Cutoff / target-level rules:** For example, in battery trading (`orf-544-week-8`, Page 6), charge ($+1$) when the electricity price $p_t$ is below a low cutoff $\theta^{\text{charge}}$, hold ($0$) between the two cutoffs, and sell ($-1$) when the price is above a high cutoff $\theta^{\text{discharge}}$.
- **Weighted formulas and neural nets:** Direct equations controlled by a list of tunable numbers $\theta$.

Because you cannot solve multi-day randomness with pen and paper, **offline policy search** tunes those settings $\theta$ by running many simulated episodes:
$$\max_\theta \; \mathbb{E}\left\{ \sum_{t=0}^T \gamma^t \, \text{Score}(\text{Snapshot}_t, \text{Rule}(\text{Snapshot}_t \mid \theta)) \right\}$$

When smooth calculus slopes are missing (such as sharp if-then cutoffs or black-box simulators), `orf-544-week-8` (Pages 22–40) and `orf-544-week-3` (Pages 72–77) give three practical ways to tune $\theta$:
1. **Nudge One Setting at a Time (with Paired Random Paths $\omega$):** Nudge each setting slightly up and down using the *exact same* sequence of random outside events $\omega$ so luck cancels out (`orf-544-week-3`, Page 72).
2. **Nudge All Settings Together (Simultaneous Two-Run Search):** Nudge every setting at once with a random $+1/-1$ pattern. Each slope estimate needs only **two** simulator runs, no matter how many settings you are tuning (`orf-544-week-8`, Page 28; `orf-544-week-3`, Pages 75–76).
3. **Careful Step Sizes & Noisy Interval Search:** Update steps $\theta_{n+1} = \theta_n + \alpha_n \times \text{slope}$ are sensitive to step size and starting guess (`orf-544-week-8`, Pages 30–37). For a single setting with one peak, noisy interval shrinking (noisy Fibonacci search) finds the peak without any slopes (`orf-544-week-8`, Pages 38–44).

---

## 2. Three-Lens View (Theory, Research Labs, Real Operations)
- **Theory:** Direct rules map snapshots straight to moves and are tuned offline using noisy slope search or slope-free interval search (`raw-material/auto-ingested/orf-544-week-8-pfas-and-policy-search.txt`, Pages 18–28).
- **Research Labs:** Simultaneous two-run nudging lets teams tune cutoff rules even when the simulator is a black box with sharp if-then jumps.
- **Real Operations:** Simple cutoff rules dominate fast embedded hardware and factory controllers because they run in microseconds and operators can read and audit them (`raw-material/frontier-sources/industrial-production-milp-mpc-vs-rl.md`).
- **The Gap:** Direct rules are fast once deployed, but tuning their cutoffs offline struggles when feedback arrives only at the end of a long run, and fixed cutoffs break when many coupled limits shift after launch.

---

## 3. Cause, Effect, and the Fundamental Limit
- **Fundamental Limit (`feedback_or_delay`):** In step-by-step policy search, you only see the total episode profit *after* a long chain of choices and delayed outside events. Noisy scores and poorly chosen step sizes can stall tuning or miss the best cutoffs (`orf-544-week-8`, Pages 30–37).
- **How It Works in Practice:** In `lab04_policy_function_approximations_and_policy_search`, simultaneous t

## Source: `research/deep-surveys/05-parametric-cost-function-approximations.md`

# Deep Survey 05: Safety-Buffer Planners (Parametric Cost Function Approximations)

## 1. Evidence Pinning & Inspected Local Sources
- **Primary Course Source:** `raw-material/auto-ingested/orf-544-week-9-cfas-and-intro-to-mdp.txt`
  - `sha256`: `0510fea80d95e33e19861d891db21f17b9d8a6e3d85b4a08bd65ed6c6d1b6e71`
  - `inspection_scope`: `selected_sections_read` (Pages 1–15, 40–51)
- **Frontier Synthesis Anchor:** `raw-material/frontier-sources/parametric-cost-function-approximations.md`
  - `sha256`: `c4289a8808952393ad6228158039c7c84b20566320d284b9da2ff6adcd128712`
  - `inspection_scope`: `complete_source_read`

---

## 2. Core Problem & Mechanism
When a decision problem has hundreds or thousands of moving parts—such as power grid storage, factory ordering, or truckload dispatching—building giant future-value tables or branching scenario trees becomes far too slow to compute. On the other hand, running a fast average-forecast planner that plugs in a single expected demand $\hat{D}_t$ ignores surprises. That leaves warehouses short when demand spikes and leaves delayed shipments stranded.

**Safety-buffer planners** (called *Parametric Cost Function Approximations* in Powell's notes) solve this by keeping the fast average-forecast planner intact and adding a small list of tunable numbers $\theta$ inside its cost numbers or limits:
$$\text{Choice}(S_t \mid \theta) = \arg\max_{x \in \mathcal{X}_t(\theta)} \text{ApproxScore}(S_t, x \mid \theta)$$
where $\theta$ adjusts either the planner's constraint limits (such as extra reserve stock) or its cost numbers (such as extra rewards for serving delayed jobs). Those few numbers $\theta$ are then tuned in an outer simulator loop:
$$\min_\theta \; \mathbb{E}\left\{ \sum_{t=0}^T \text{TrueCost}(S_t, \text{Choice}(S_t \mid \theta)) \right\}$$
using simulator policy search (`orf-544-week-9-cfas-and-intro-to-mdp.txt`, Pages 3–5).

---

## 3. Concrete Examples from Inspected Sources
1. **Supplier Ordering with Safety Reserves (Pages 7–9):**
   - A plain average-forecast planner orders $\sum_p x_{tp} \ge \hat{D}_t$ to match expected demand $\hat{D}_t$.
   - A safety-buffer planner changes that rule to $\sum_p x_{tp} \ge \hat{D}_t + \theta$, adding a tunable safety reserve $\theta$ to protect against demand spikes, shipping delays, and supplier shortfalls.
2. **Truckload Driver Dispatching (Pages 10–15):**
   - A short-sighted dispatch planner minimizes only today's cost $\sum c_{tdl} x_{tdl}$, which ignores loads that have already waited and must eventually be moved.
   - A safety-buffer planner adds a tunable bonus or late penalty parameterized by $\theta$ so delayed loads get picked up before service breaks down.
3. **Battery Storage Planning (Pages 40–51 & Frontier Source):**
   - A rolling planner schedules battery charging and selling over future hours using average forecasts.
   - A safety-buffer planner multiplies future forecasts by tunable weights $\theta_\tau$ or adds reserve limits inside the planner. When forecasts are 100% accurate, the best weights equal $\theta_i^* = 1$ (Page 46); when forecasts are noisy, tuning $\theta$ in a simulator protects against forecast errors without building slow branching trees.

---

## 4. Three-Lens View & Fundamental Limit
- **Theory:** Safety-buffer planners turn everyday industry habits—such as safety stock, late-job penalties, and exploration bonuses—into a formal family of decision rules tuned against true simulated cost (`parametric-cost-function-approximations.md`).
- **Research Labs:** Adding tunable buffers to rolling planners achieves near-best results on large battery and truck-dispatch problems while keeping fast linear-solver runtimes.
- **Real Operations:** Parameterized linear planners already run airlines, freight networks, and power grids, though teams often pick buffer numbers by guesswork instead of tuning them in a simulator.
- **Fundamental Limit (`incentive_or_proxy_gap`):** An average-forecast planner solves a **stand-in** problem using average numbers rather than true uncertain future costs. When $\theta$ is left at zero or guessed badly, the planner's stand-in incentives drift away from true long-run cost. Tuning $\theta$ in a simulator closes that gap while keeping the solver fast. In `lab05_parametric_cost_function_approximations`, tuning a reserve of **3.0** units cut average cost by **11.0%** (**744.526** down to **662.605**) and cut the shortage rate from **0.494** (49.4%) to **0.1565** (15.65%).

## Source: `research/deep-surveys/06-value-function-approximations-and-adp.md`

# Deep Survey 06: Future-Value Scores and Shape Rules

## 1. Evidence Pinning & Inspected Local Sources
- **Primary Course Sources:**
  - `raw-material/auto-ingested/orf-544-week-10-approximate-dynamic-prograrmming-and-q-learning.txt`
    - `sha256`: `e46cf6a1e55e244ee767f21e9e94aa00267e7d7fafc204cb827f66c850eeb4c1`
    - `inspection_scope`: `selected_sections_read` (Pages 1–8, 41–57)
  - `raw-material/auto-ingested/orf-544-week-11-approximate-dynamic-prograrmming-monotonicity-an.txt`
    - `sha256`: `5f5601774b6572332fdd5cd0067a584f4da8c1e74e7dcd43e26222635e2f9fc2`
    - `inspection_scope`: `selected_sections_read` (Pages 1–27)

---

## 2. Core Problem: Why Exact Backward Tables Explode
In theory, the best choice today maximizes today's reward plus the expected future value of tomorrow's snapshot:
$$V_t(S_t) = \max_{x_t \in \mathcal{X}_t} \left( \text{Score}(S_t, x_t) + \gamma \, \mathbb{E}[V_{t+1}(S_{t+1}) \mid S_t, x_t] \right)$$
In practice, computing this exact table backward from the end is blocked by **three explosions in size** (`orf-544-week-10-approximate-dynamic-prograrmming-and-q-learning.txt`, Pages 5–8):
1. **Snapshot size ($S_t$):** Listing every combination of wind, price, demand, and battery level grows exponentially with each added variable.
2. **Outside-event size ($W_{t+1}$):** Averaging over all combinations of tomorrow's random prices, wind, and demand takes nested sums that explode in size.
3. **Choice size ($x_t$):** Checking every combination of multi-part moves (such as five or more power-flow settings) inside every snapshot is too slow to finish.

---

## 3. Three Fixes: Post-Move Position, Table Limits, and Common-Sense Shape Rules
To break these three explosions, Powell's future-value scoring methods (called *Approximate Dynamic Programming* and *Value Function Approximations*) use three mechanisms:
1. **Score the Post-Move Position ($S_t^x$, `week-10` Page 56; `week-11` Page 27):**
   - Instead of running an average over tomorrow's random events inside the decision step, score the **post-move position** $S_t^x$—the snapshot right *after* your move $x_t$ and *before* tomorrow's outside events $W_{t+1}$ arrive.
   - That turns the choice step into a fast, non-random search:
     $$\text{Choice}(S_t^n) = \arg\max_{x_t} \left( \text{Score}(S_t^n, x_t) + \bar{V}_t^{n-1}(S_t^x) \right)$$
2. **Forward Simulation & Why Unguided Table Learning Fails (`week-10` Pages 41–56):**
   - **Forward Value Updates:** Step forward through simulated episodes, observe a sample future value $\hat{v}_t^n$, and blend it into the saved score for the post-move position: $\bar{V}_{t-1}^n(S_{t-1}^{x,n}) = (1 - \alpha_{n-1}) \bar{V}_{t-1}^{n-1}(S_{t-1}^{x,n}) + \alpha_{n-1} \hat{v}_t^n$.
   - **Unguided Action-Value Tables (`Q-learning`, `week-10` Pages 41–53):** Learning a separate score $\bar{Q}_n(s, a)$ for every state-action pair without an update model hits two hard limits. First, lookup tables stop scaling past about **3 dimensions** (Page 47). Second, taking the maximum over noisy estimates ($\max_{a'} \bar{Q}_n(s', a')$) creates **upward bias**—proven on a zero-average roulette game where true value is `0` yet table learning falsely predicts positive values across 10,000 runs (Pages 48–52).
3. **Common-Sense Shape Rules (`week-11` Pages 3–17):**
   - In many real operations—such as battery storage, queues, machine replacement, clinical trials, and cash reserves—having more stock or better health is never worth less than having less.
   - Enforcing this shape rule (more stock means higher or equal future value) shares learning across neighboring levels. On a clinical trial problem, an exact backward table took **268–485 hours**, whereas shape-guided forward scoring reached within **1.2%** of optimal in **20 minutes to 18–30 hours** (Page 17). Even with shape rules, plain lookup tables still hit a practical ceiling around **7 dimensions** (Page 16).

---

## 4. Three-Lens View & Fundamental Limit
- **Theory:** Scoring the post-move position and enforcing shape rules make future-value scoring workable where exact backward tables explode.
- **Research Labs:** Neural-network value tables work in fast game or physics simulators where millions of trial runs are cheap.
- **Real Operations:** Unguided trial-and-error tables struggle in changing industrial settings (such as driverless electric-car dispatch, `week-11` Pages 18–26) where trial budgets are small and hard limits cannot be broken.
- **Fundamental Limit (`wa

## Source: `research/deep-surveys/07-direct-lookahead-and-rolling-forecasts.md`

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
- **Fundamental Limit (`boundary_constraint`):** Every lookahead must cut off time ($H < T$), simplify future surprises, and respect physical limits across the window. A plain lookahead that trusts average forecasts hits hard physical limits (empty batteries, stockouts, missed power bounds) whenever real events differ from the forecast, unless an end-of-window reserve is kept. In `lab07_direct_lookahead_and_rolling_forecasts`, a fixed start-to-finish plan caused **2,184.72** cost and **7.263** boundary misses; rolling hourly re-planning cut misses to **2.7** (cost **1,887.56**), and addin

## Source: `research/deep-surveys/08-optimal-learning-and-knowledge-gradient.md`

# Deep Survey 08: Optimal Learning and Picking the Most Informative Test

## 1. Evidence Pinning & Inspected Local Sources
- **Primary Book Source:** `raw-material/auto-ingested/powell-optimallearningwileymarch112018.txt`
  - `sha256`: `1a976164d0536fab3861c9ccc88c78318ef9ae97b30ca0edd755d9cd6458bba6`
  - `inspection_scope`: `selected_sections_read` (Table of Contents, Chapter 4 Sections 4.1–4.2.1, Pages 108–112)
- **Frontier Synthesis Anchor:** `raw-material/frontier-sources/optimal-learning-and-knowledge-gradient.md`
  - `sha256`: `b26110b8618e5c665b1ce48e4dbc7ed21b3d03c65619fd40ff81c50ad7f67a00`
  - `inspection_scope`: `complete_source_read`

---

## 2. Offline vs. Online Testing & The Knowledge Gradient Rule
When you have a limited budget of $N$ noisy tests to figure out which option is best, Powell and Ryzhov separate two goals (`optimal-learning-and-knowledge-gradient.md`; `powell-optimallearningwileymarch112018.txt`, Chapters 3–5):
- **Offline testing (find the best final design):** Only the **final** choice after all $N$ tests counts—you do not earn money during the lab trials (such as testing new battery materials or medical treatments).
- **Online testing (earn while you learn):** Every single trial counts toward your total score (such as picking website headlines or setting live prices).

The **Knowledge Gradient** (`powell-optimallearningwileymarch112018.txt`, Pages 108–112) is a one-step lookahead rule that asks: *If I run one more test on option $x$, how much do I expect my best final pick to improve?* For each option $x$, you track your current average guess $\bar{\mu}_x^n$ and your uncertainty $\bar{\sigma}_x^{2,n}$ (or precision $\beta_x^n = 1 / \bar{\sigma}_x^{2,n}$):
- Value if you stopped testing right now: $V^n(S^n) = \max_{x \in \mathcal{X}} \bar{\mu}_x^n$.
- Expected gain from testing option $x$ one more time:
  $$\nu_x^{\text{KG}, n} = \mathbb{E} \left\{ V^{n+1}(S^{n+1}(x)) - V^n(S^n) \,\middle|\, S^n \right\}$$
- The rule always picks the option with the largest expected gain: $\arg\max_{x \in \mathcal{X}} \nu_x^{\text{KG}, n}$.

---

## 3. Exact Formula for Independent & Correlated Options
When each option has independent bell-curve uncertainty and test noise $\sigma_W^2$ (Pages 110–112):
1. **How much one test shrinks uncertainty ($\tilde{\sigma}_x^{2,n}$):**
   $$\tilde{\sigma}_x^{2,n} = \bar{\sigma}_x^{2,n} - \bar{\sigma}_x^{2,n+1} = \frac{\bar{\sigma}_x^{2,n}}{1 + \sigma_W^2 / \bar{\sigma}_x^{2,n}}$$
2. **How many standard steps option $x$ is from the best *other* option ($\zeta_x^n$):**
   $$\zeta_x^n = -\left| \frac{\bar{\mu}_x^n - \max_{x' \neq x} \bar{\mu}_{x'}^n}{\tilde{\sigma}_x^n} \right|$$
3. **Exact one-step value of testing $x$:**
   $$\nu_x^{\text{KG}, n} = \tilde{\sigma}_x^n \left( \zeta_x^n \Phi(\zeta_x^n) + \phi(\zeta_x^n) \right)$$
   where $\Phi$ and $\phi$ are the standard bell-curve cumulative and density functions.

For **online** testing with $N - n$ trials left, Ryzhov's online version adds today's expected reward to the future value of information (`optimal-learning-and-knowledge-gradient.md`):
$$\nu_x^{\text{online}, n} = \bar{\mu}_x^n + (N - n)\nu_x^{\text{offline}, n}$$
When options share traits (**correlated beliefs**, Section 4.5), testing one candidate updates your guesses for similar candidates too, letting this rule spot top winners in about **50 experiments out of 10,000 choices**.

---

## 4. Three-Lens View & Fundamental Limit
- **Theory:** Knowledge Gradient picks the most informative next test with **zero tunable exploration knobs**, unlike upper-confidence rules that require hand-tuning an exploration weight.
- **Research Labs:** Correlated Knowledge Gradient and Bayesian search speed up materials and drug discovery when each lab test is expensive.
- **Real Operations:** Hand-tuned confidence rules work well for cheap, high-volume digital tests (like web ads), whereas Knowledge Gradient fits expensive physical or clinical trials where you cannot afford to waste runs tuning exploration knobs.
- **Fundamental Limit (`information`):** Every test spends scarce budget to buy **information** about unknown true values. Information is only worth buying if it can **change your final choice** (`powell-optimallearningwileymarch112018.txt`, Page 111)—which is why $\zeta_x^n$ measures the gap to the best *other* option. In `lab08_optimal_learning_and_knowledge_gradient` (12 tests over 8 options), Knowledge Gradient picked the true winner **0.61** of the time (**0.3
