# Deep Survey 07: Rolling Lookaheads and Fresh Forecasts

**Why do fixed start-to-finish schedules break physical limits over time—and why do rolling plans still drain stock unless they keep an end-of-window reserve?**

Every multi-step operation—such as running a power grid, scheduling trucks, or managing a warehouse—must obey hard physical limits across time (`boundary_constraint`). A single fixed schedule built at the start locks in stale forecasts, so small forecast errors pile up and push the system into empty batteries or overloaded lines. Solving a fresh short-term plan every hour over a rolling future window re-anchors your plan to true current stock, yet a cut-off window still sees zero value in leaving stock at the end unless you add a reserve buffer.

## Separating the True World Model from the Temporary Planning Window

Powell draws a sharp line between two models (`orf-544-week-12-lookahead-policies.txt`, Pages 3–6):
- **Real-world model (Base model):** The true operation or simulator evaluated over all steps $t = 0, \dots, T$, trying to earn the highest expected total score across the whole run.
- **Temporary planning model (Lookahead model):** A simplified short-term plan built right now at step $t$ over a limited future window $t' = t, \dots, t+H$, using temporary future variables ($\tilde{S}_{t,t'}, \tilde{x}_{t,t'}, \tilde{W}_{t,t'}$):
  $$\text{Choice}^{\text{Lookahead}}(S_t) = \arg\max_{x_t} \left( \text{Score}(S_t, x_t) + \max_{\tilde{\pi}} \mathbb{E} \left\{ \sum_{t'=t+1}^{t+H} \text{TempScore}(\tilde{S}_{t,t'}, \tilde{x}_{t,t'}) \,\middle|\, S_t, x_t \right\} \right)$$
You carry out **only** today's immediate move $x_t$. At step $t+1$, fresh outside events and updated forecasts arrive, and you throw away the old plan and re-solve over the next shifted window.

## Five Ways to Simplify a Lookahead and Selective Tree Search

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

## Why Rolling Re-Planning with End Reserves Cuts Both Misses and Cost

- **Theory:** Rolling lookaheads—whether single-forecast planners, scenario trees, or selective search trees—are all approximations of the exact future plan built from those five simplifications.
- **Research Labs:** Teams pair rolling average-forecast planners with tuned safety parameters or end-of-window value curves.
- **Real Operations:** Rolling-horizon linear and integer planners fed by fresh forecasts run most commercial microgrids, delivery routes, and warehouses (`industrial-production-milp-mpc-vs-rl.md`) because they obey hard physical limits and produce clear schedules.
- **Verified Outcome (`boundary_constraint`):** In `lab07_direct_lookahead_and_rolling_forecasts`, a fixed start-to-finish plan caused **2,184.72** cost and **7.263** boundary misses; rolling hourly re-planning cut misses to **2.7** (cost **1,887.56**), and adding an end reserve lowered cost further to **1,876.12** (misses **2.85**).

## Verified Sources for Rolling Lookaheads and Fresh Forecasts
- **Primary Course Source:** `raw-material/auto-ingested/orf-544-week-12-lookahead-policies.txt`
  - `sha256`: `7ff3b7f0437f153880589fc908e9e59c6c36ae9e4e0af62f73e71380c92301fb`
  - `inspection_scope`: `selected_sections_read` (Pages 1–13, 62–77)
- **Frontier Synthesis Anchor:** `raw-material/frontier-sources/industrial-production-milp-mpc-vs-rl.md`
  - `sha256`: `ca6634b64da3722b1ce70a70b6e43fa4caeab2921f28c456a4b28e2568f400a6`
  - `inspection_scope`: `complete_source_read`
