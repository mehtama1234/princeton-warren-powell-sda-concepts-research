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
