# princeton-warren-powell-sda-concepts-research — Why does picking your math tool first break real-world decisions?

# Deep Survey 01: Problem Framing and Expertise Filtering

## Evidence Pinning & Verified Local Sources
- `raw-material/auto-ingested/orf-411-2018-syllabus.txt` (ORF 411: Sequential Decision Analytics and Modeling, Fall 2018, pages 1–4)
- `raw-material/auto-ingested/orf-411-lecture-notes-fall-2018-first-half.txt` (Pages 55–57, 71–73: plain-English problem description, domain-expert conversation, and five core components)
- `raw-material/auto-ingested/orf-544-week-1-introduction-and-overview.txt` (ORF 544: Stochastic Optimization and Learning, Spring 2019, pages 4–23: diverse domain applications across energy, drug discovery, materials, e-commerce, battery arbitrage, and fleet management)
- `raw-material/frontier-sources/industrial-production-milp-mpc-vs-rl.md` (Expertise filtering, plain-English framing checklist, and production MILP/MPC vs. rule-based PFAs vs. RL)

---

## 1. Core Concept: What Is Expertise Filtering?
In sequential decision analytics, **expertise filtering** occurs when an analyst frames a real-world operational problem through the lens of their favorite mathematical tool—such as linear/integer programming, Markov decision processes (MDPs), decision trees, or model-free reinforcement learning—before understanding the underlying decision problem.

As documented in `raw-material/frontier-sources/industrial-production-milp-mpc-vs-rl.md`, traditional modeling asks questions shaped by the solver the analyst already knows how to run, distorting the problem before its actual structure is captured. Powell's antidote in `raw-material/auto-ingested/orf-411-lecture-notes-fall-2018-first-half.txt` (Pages 71–72) is a **non-linear, plain-English modeling conversation** with the domain expert *before* any solver is chosen:
1. **Plain-English Narrative:** A short description of the problem giving the operational context without solver jargon.
2. **Performance Metrics (Objective Function):** What are we minimizing or maximizing, and how do we trade off competing goals or risk?
3. **Decision Variables:** What do we actually control (scalar vs. vector, static vs. lagged)?
4. **Exogenous Information:** What do we learn for the first time *after* making a decision (prices, demands, weather, equipment status)?
5. **State & Transition:** What do we need to know at time $t$ (and *only* what we need) to make the decision and compute how the system evolves from $t$ to $t+1$?

## 2. Three-Lens Triangulation
- **Academia Signal:** Formal decision theory separates problem formulation from solution policy. Prematurely locking into an MDP or MILP formalism biases what state variables and uncertainties get represented (`raw-material/auto-ingested/orf-411-lecture-notes-fall-2018-first-half.txt`, Page 55).
- **Industrial Lab Signal:** Frontier engineering and operations teams use structured plain-English framing checklists (metrics, decision types, uncertainty sources) before choosing between simulators, planners, or learned policies (`raw-material/frontier-sources/industrial-production-milp-mpc-vs-rl.md`).
- **Industry Production Signal:** Production systems fail when expertise filtering forces a static deterministic LP onto a dynamic dispatch problem with uncertain arrivals, or forces sample-hungry model-free RL onto a constrained grid/microgrid where deterministic MILP + rolling-horizon MPC or simple threshold rules suffice (`raw-material/frontier-sources/industrial-production-milp-mpc-vs-rl.md`).
- **Gap Diagnosis:** Most optimization curricula begin with the simplex algorithm, integer programming, or Bellman equations rather than teaching how to translate messy English operations into metrics, decisions, and uncertainties (`raw-material/auto-ingested/orf-411-2018-syllabus.txt`, Pages 1–2).

## 3. Fundamental Limit & Failure Modes
- **Fundamental Limit (`information`):** Choosing a solver before gathering the right structural information about what is known, what is controlled, and what arrives unpredictably discards critical operational information (such as forecast uncertainty, decision lags, or hard constraints).
- **Observable Failure Mode:** If a team replaces a plain-English framing step with a pre-selected solver template (e.g., static deterministic LP vs. sequential policy), the resulting decisions either violate real-time constraints when uncertainty arrives or leave value on the table by ignoring future information arrival.

---

# Why does picking your math tool first break real-world decisions?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** goal, choice, surprise, rule, tool

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** A warehouse manager needs to decide how many trucks to book each morning, so why does starting with a favorite math tool often produce bad plans?

Picking a tool before writing down the goal, the choices, and each daily surprise forces the problem to fit the tool instead of reality. You must first list what you control, what you learn late, and what rule updates tomorrow. If every tomorrow were fixed and known today, then picking a single static tool right away would not hurt.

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
