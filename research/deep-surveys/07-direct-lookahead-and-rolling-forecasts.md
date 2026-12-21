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
- **Fundamental Limit (`boundary_constraint`):** Every lookahead must cut off time ($H < T$), simplify future surprises, and respect physical limits across the window. A plain lookahead that trusts average forecasts hits hard physical limits (empty batteries, stockouts, missed power bounds) whenever real events differ from the forecast, unless an end-of-window reserve is kept. In `lab07_direct_lookahead_and_rolling_forecasts`, a fixed start-to-finish plan caused **2,184.72** cost and **7.263** boundary misses; rolling hourly re-planning cut misses to **2.7** (cost **1,887.56**), and adding an end reserve lowered cost further to **1,876.12** (misses **2.85**).
