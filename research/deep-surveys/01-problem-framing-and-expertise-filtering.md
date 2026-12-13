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
