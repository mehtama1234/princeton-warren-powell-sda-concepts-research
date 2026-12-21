# princeton-warren-powell-sda-concepts-research — Why does picking your math tool first break real-world decisions?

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
- **Fundamental Limit (`information`):** Every choice is limited by the **information** available at the exact moment you act. Picking a math tool before mapping what is known now versus what arrives later throws away critical timing information (such as forecast error, shipping lags, or hard stock limits).
- **How Failure Happens:** When a team skips plain-English framing and forces a fixed-schedule planner onto a changing daily problem, the planner treats future demand as already known. In `lab01_problem_framing_and_expertise_filtering` (200 test runs), that mistake dropped average profit from **629.01** (step-by-step framed rule) to **541.77** (fixed-schedule planner)—a loss of **87.25** per run—and nearly doubled shortages from **848** to **1,574** units.

---

# Why does picking your math tool first break real-world decisions?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** goal, choice, surprise, rule, tool

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** A warehouse manager needs to decide how many trucks to book each morning, so why does starting with a favorite math tool often produce bad plans?

Picking a tool before writing down the goal, the choices, and each daily surprise forces the problem to fit the tool instead of reality. You must first list what you control, what surprises arrive later, and what rule updates tomorrow. If every tomorrow were fixed and known today, then picking a single static tool right away would not hurt.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** Replacing solver-first problem modeling (expertise filtering) with a plain-English framing checklist that separates goals, decisions, and unknown arrivals before choosing an algorithm.
2. **Why it helps:** Listing what is controlled, what arrives later, and how state carries forward preserves decision lags, hard limits, and uncertainty instead of silently dropping them to fit a pre-selected solver.
3. **Why that matters:** Removes the information loss caused when an analyst's preferred tool hides key timing, constraint, or uncertainty facts about the real operation.
4. **Simple picture:** A carpenter who only owns a hammer treats a leaky pipe like a nail; writing down what is actually broken first lets you pick the right wrench.
5. **What would disprove it:** Compare a static deterministic plan built from a pre-chosen solver against a sequentially framed policy on a dispatch problem with random arrivals; if the static plan matches both service level and constraint feasibility without re-framing, expertise filtering caused no harm.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Packing a suitcase for a trip: if you pick a small backpack first because you like traveling light, you leave out rain gear and medicine even if the forecast calls for storms.
- **Where the analogy breaks:** A suitcase is packed once before departure, whereas operational decisions repeat over time as new weather, prices, and demands keep arriving.
- **Boundary / counterexample:** When a problem is purely one-shot and deterministic with no new information arriving after the choice, expertise filtering to a standard static LP causes no structural distortion.
- **Transfer puzzle:** A hospital scheduling team buys an off-the-shelf route optimizer built for fixed package deliveries and uses it to assign emergency nurses to trauma rooms. *What will go wrong during a sudden ambulance surge, and what framing step was skipped?*
  - *Strong answer:* Predicts that the fixed-route solver will fail to reserve slack for sudden arrivals because it was chosen before mapping unknown arrivals (surprises) and shifting room needs.
  - *Common misconception:* Assumes a faster computer or larger route solver will fix the schedule without changing the problem framing.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Expertise filtering** (picking a favorite tool first and bending the problem to match it), **Exogenous information (W_{t+1})** (a surprise that arrives only after today's choice is locked in), **Transition function (S^M)** (the rule that turns today's starting point, choice, and surprise into tomorrow's starting point)
- **Source:** `research/deep-surveys/01-problem-framing-and-expertise-filtering.md` (SHA-256: `c50b5b012b6e3d38…`)
- **What proof does not establish:** Plain-English framing prevents structural omissions, but it does not by itself compute optimal policy parameters or prove convergence for a chosen solver.
