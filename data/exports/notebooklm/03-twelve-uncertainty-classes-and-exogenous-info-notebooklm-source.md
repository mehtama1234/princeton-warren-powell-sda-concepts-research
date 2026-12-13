# princeton-warren-powell-sda-concepts-research — Why do past records mislead you when your choices change what happens next?

# Deep Survey 03: Twelve Uncertainty Classes and Exogenous Information

## Evidence Pinning & Verified Local Sources
- `raw-material/auto-ingested/orf-544-week-7-uncertainty-and-designing-policies.txt` (ORF 544 Week 7, Pages 4–17: initial state $S_0$ vs. exogenous information $W_t$, passive vs. active information, and the distinct classes of uncertainty)
- `raw-material/auto-ingested/orf-544-week-3-derivative-based-stochastic-optimization.txt` (Pages 28–38: model uncertainty $S_0$, learning uncertainty $W_1, \dots, W_N$, and implementation uncertainty $\widehat{W}$)
- `raw-material/auto-ingested/orf-411-2018-syllabus.txt` (Page 3: modeling uncertainty—empirical distributions, time series, mean reversion, jump diffusion, hidden semi-Markov models)

---

## 1. Core Concept: Why "Randomness" Is Not One Thing
In `raw-material/auto-ingested/orf-544-week-7-uncertainty-and-designing-policies.txt` (Pages 4–17), Powell shows that treating all uncertainty as a single generic noise term obscures how information actually enters a sequential decision system. Two information processes drive any system:
- **Endogenous decisions ($x_t$):** What we control.
- **Exogenous information ($S_0$ and $W_{t+1}$):** What arrives from outside our direct control—either **passive** (purely exogenous like rainfall, or state/action-dependent like congestion or price-responsive demand) or **active** (information we deliberately collect via a lab experiment or diagnostic test).

Across Weeks 3 and 7 of ORF 544, Powell catalogs **12 distinct classes of uncertainty**:
1. **Observational uncertainty:** Errors in measuring the current state (e.g., noisy sensors, uncertain infection counts).
2. **Exogenous uncertainty:** Arrival of new external information $W_t = \mu_t + \epsilon_t + \psi_t$ spanning base forecasts, high-frequency noise, and low-frequency regime shifts/scenarios.
3. **Prognostic uncertainty:** Uncertainty in a forecast $W_{t,t'}$ of a future event $W_{t'}$ given what is known at $t$ (forecast evolution).
4. **Inferential (diagnostic) uncertainty:** Uncertainty in parameters estimated from data or hidden states (e.g., transformer age, patient disease state).
5. **Experimental noise:** Variability across repeated lab or field trials.
6. **Model uncertainty (parameters):** Uncertainty in the parameters characterizing the system model ($S_0$).
7. **Model uncertainty (structure):** Uncertainty in the equations themselves (e.g., linear approximation of a nonlinear system).
8. **Transitional uncertainty:** Known physics/transition structure $S_{t+1} = S^M(S_t, x_t) + \varepsilon_{t+1}$ perturbed by exogenous shocks.
9. **Control (implementation) uncertainty:** Asking for $x_t$ but receiving $x_t + \varepsilon_t$ (e.g., ordering 10 items and receiving 8 due to a stockout, or a driver declining a dispatch).
10. **Algorithmic uncertainty:** Non-determinism or truncation/approximation error in the solver or compute environment.
11. **Goal uncertainty:** Ambiguity in how decision-makers weight competing objectives (cost vs. risk vs. service).
12. **Learning & implementation uncertainty (offline vs. online, Week 3 Page 28):** Variability in the learned policy $x^{\pi,N}$ from finite training samples $W_1, \dots, W_N$, distinct from the fresh implementation draws $\widehat{W}$ seen after deployment.

## 2. Three-Lens Triangulation
- **Academia Signal:** Exogenous information $W_{t+1}(S_t, x_t)$ spans 12 distinct uncertainty classes, including observation noise, forecast evolution, rare tails, and decision-dependent arrivals (`raw-material/auto-ingested/orf-544-week-7-uncertainty-and-designing-policies.txt`, Pages 6–17).
- **Industrial Lab Signal:** Static historical replay fails whenever $W_{t+1}$ depends on prior decisions $x_t$ (price elasticity, traffic congestion, clinical trial enrollment) or when forecast updates evolve sequentially, requiring generative/structural simulators.
- **Industry Production Signal:** Supply chains and power grids fail when point forecasts replace full uncertainty distributions, when control uncertainty (partial fulfillment) is ignored, or when rare tail events are clipped out of backtests (`raw-material/auto-ingested/orf-544-week-7-uncertainty-and-designing-policies.txt`, Page 17).
- **Gap Diagnosis:** Backtesting on static historical traces silently assumes exogenous independence and zero tail/control risk, overstating policy performance when deployed closed-loop.

## 3. Fundamental Limit & Failure Modes
- **Fundamental Limit (`sample_support`):** Finite historical traces cannot support closed-loop evaluation when uncertainty is decision-dependent, heavy-tailed, or spans multiple time scales; without representative sample support covering tails and feedback, a policy tuned on historical averages breaks in live operations.

---

# Why do past records mislead you when your choices change what happens next?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** record, guess, shock, limit, test

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** A store tests a new discount rule using last year's sales log and sees huge profits on paper, so why does the rule flop when launched live?

A past record only shows what happened under old choices, not how customers or rare shocks react to a new guess. When your own choice shifts demand or when rare spikes matter, a replay test lacks real examples of those new outcomes. If outside events never reacted to your choices and never held rare spikes, then a plain past record test would be enough.

## 5-Rung Why-Ladder (Fundamental Limit: `sample_support`)
1. **What changed:** Classifying uncertainty into twelve distinct mechanisms (including observation noise, forecast evolution, control errors, rare tails, and decision-dependent arrivals) rather than treating randomness as one static historical trace.
2. **Why it helps:** Separating purely passive shocks from state-dependent arrivals and rare tails forces evaluation simulators to generate missing closed-loop outcomes and tail scenarios instead of replaying fixed logs.
3. **Why that matters:** Exposes where finite historical records lack sample support for new policies, preventing over-optimistic backtests from shipping into live operations.
4. **Simple picture:** Testing a new umbrella design only on sunny-day photos from last summer tells you nothing about how it holds up in a real windstorm.
5. **What would disprove it:** Run a policy tuned on static historical replay in a closed-loop simulator where demand responds to price or where rare tail shocks occur; if static replay predicts the same live payoff within sampling error, sample support gaps did not matter.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Checking traffic times on a map app: if everyone sees a 'fast side street' and turns onto it at once, the old travel-time log for that empty street is immediately wrong.
- **Where the analogy breaks:** Traffic congestion builds within minutes from many drivers, whereas supply chains also face forecast updates, partial order fulfillment, and model-structure errors over weeks.
- **Boundary / counterexample:** When exogenous arrivals are strictly independent of state and action, stationary, and densely observed in historical logs, historical replay provides valid sample support.
- **Transfer puzzle:** A ride-share team tunes a driver bonus rule using last month's completed-trip logs, assuming drivers accept every dispatch request. *Which uncertainty class did they miss, and why will live wait times exceed the backtest?*
  - *Strong answer:* Identifies control/implementation uncertainty (drivers can decline requests) and decision-dependent acceptance, predicting that unfulfilled dispatches will raise live wait times.
  - *Common misconception:* Assumes averaging more months of historical trip logs fixes the bias without modeling driver declines.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Exogenous information W_{t+1}(S_t, x_t)** (new outside events that can still depend on your current state and choice), **Control (implementation) uncertainty** (the gap between the amount you ordered and what actually arrived), **Prognostic uncertainty** (how much a guess about tomorrow shifts as new facts come in)
- **Source:** `research/deep-surveys/03-twelve-uncertainty-classes-and-exogenous-info.md` (SHA-256: `0dd5cda391ec0e80…`)
- **What proof does not establish:** Cataloging the 12 uncertainty classes identifies what a simulator must model, but it does not by itself specify the exact parametric distribution for an unmeasured tail event.
