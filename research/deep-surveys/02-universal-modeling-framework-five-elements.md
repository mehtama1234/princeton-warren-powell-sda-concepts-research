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
- **Fundamental Limit (`boundary_constraint`):** Every real operation is bounded by hard physical, timing, and feasibility limits—what is in the snapshot, what choices are physically allowed, and how the update rule conserves stock. Leaving out a snapshot detail or a hard limit lets a decision rule issue impossible or short-sighted moves.
- **How Failure Happens:** In `lab02_universal_modeling_framework_five_elements` (150 test runs), an incomplete rule of thumb that ignored explicit move limits caused **1,602** boundary violations and earned only **224.46** reward. Enforcing the five-part map with explicit physical limits cut violations to **0** and raised reward to **471.44**.
