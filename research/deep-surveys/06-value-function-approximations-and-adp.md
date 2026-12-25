# Deep Survey 06: Future-Value Scores and Shape Rules

**Why do exact backward value tables explode—and why does unguided table learning falsely overestimate zero-value bets?**

Every storage choice trades today's immediate payoff against **waiting or moving resources** across time (`waiting_or_movement`). Computing an exact backward table over every possible stock level, price, wind speed, and move combination grows too large to store or finish. Yet unguided trial-and-error table learning fails too: picking the highest value over noisy estimates systematically selects lucky positive errors. Scoring the known landing spot right after your move and enforcing common-sense shape rules solves both problems for small and medium state spaces.

## Why Exact Backward Tables Explode Across Three Dimensions

In theory, the best choice today maximizes today's reward plus the expected future value of tomorrow's snapshot:
$$V_t(S_t) = \max_{x_t \in \mathcal{X}_t} \left( \text{Score}(S_t, x_t) + \gamma \, \mathbb{E}[V_{t+1}(S_{t+1}) \mid S_t, x_t] \right)$$
In practice, computing this exact table backward from the end is blocked by **three explosions in size** (`orf-544-week-10-approximate-dynamic-prograrmming-and-q-learning.txt`, Pages 5–8):
1. **Snapshot size ($S_t$):** Listing every combination of wind, price, demand, and battery level grows exponentially with each added variable.
2. **Outside-event size ($W_{t+1}$):** Averaging over all combinations of tomorrow's random prices, wind, and demand takes nested sums that explode in size.
3. **Choice size ($x_t$):** Checking every combination of multi-part moves (such as five or more power-flow settings) inside every snapshot is too slow to finish.

## How Post-Move Scoring and Shape Rules Break the Explosion

To break these three explosions, Powell's future-value scoring methods (called *Approximate Dynamic Programming* and *Value Function Approximations*) use three mechanisms:
1. **Score the Post-Move Position ($S_t^x$, `week-10` Page 56; `week-11` Page 27):** Instead of running an average over tomorrow's random events inside the decision step, score the **post-move position** $S_t^x$—the snapshot right *after* your move $x_t$ and *before* tomorrow's outside events $W_{t+1}$ arrive. That turns the choice step into a fast, non-random search:
   $$\text{Choice}(S_t^n) = \arg\max_{x_t} \left( \text{Score}(S_t^n, x_t) + \bar{V}_t^{n-1}(S_t^x) \right)$$
2. **Forward Simulation and Why Unguided Table Learning Fails (`week-10` Pages 41–56):**
   - **Forward Value Updates:** Step forward through simulated episodes, observe a sample future value $\hat{v}_t^n$, and blend it into the saved score for the post-move position: $\bar{V}_{t-1}^n(S_{t-1}^{x,n}) = (1 - \alpha_{n-1}) \bar{V}_{t-1}^{n-1}(S_{t-1}^{x,n}) + \alpha_{n-1} \hat{v}_t^n$.
   - **Unguided Action-Value Tables (`Q-learning`, `week-10` Pages 41–53):** Learning a separate score $\bar{Q}_n(s, a)$ for every state-action pair without an update model hits two hard limits. First, lookup tables stop scaling past about **3 dimensions** (Page 47). Second, taking the maximum over noisy estimates ($\max_{a'} \bar{Q}_n(s', a')$) creates **upward bias**—proven on a zero-average roulette game where true value is `0` yet table learning falsely predicts positive values across 10,000 runs (Pages 48–52).
3. **Common-Sense Shape Rules (`week-11` Pages 3–17):** In many real operations—such as battery storage, queues, machine replacement, clinical trials, and cash reserves—having more stock or better health is never worth less than having less. Enforcing this shape rule shares learning across neighboring levels. On a clinical trial problem, an exact backward table took **268–485 hours**, whereas shape-guided forward scoring reached within **1.2%** of optimal in **20 minutes to 18–30 hours** (Page 17). Even with shape rules, plain lookup tables still hit a practical ceiling around **7 dimensions** (Page 16).

## Where Post-Move Curves Excel and Where Table Learning Breaks

- **Theory:** Scoring the post-move position and enforcing shape rules make future-value scoring workable where exact backward tables explode.
- **Research Labs:** Neural-network value tables work in fast game or physics simulators where millions of trial runs are cheap.
- **Real Operations:** Unguided trial-and-error tables struggle in changing industrial settings (such as driverless electric-car dispatch, `week-11` Pages 18–26) where trial budgets are small and hard limits cannot be broken.
- **Verified Outcome (`waiting_or_movement`):** Future-value scores measure the future opportunity cost of waiting or moving—such as holding battery power for a later price spike, or sending a car away from a busy downtown zone and leaving another area short (`week-11` Page 20). In `lab06_value_function_approximations_and_adp`, shape-guided future-value scoring lifted average profit from **50.117** (short-sighted) to **92.667** (**+42.55** per run), while unguided table learning on zero-average roulette showed **+3.4333** false upward bias.

## Verified Sources for Future-Value Scores and Shape Rules
- **Primary Course Sources:**
  - `raw-material/auto-ingested/orf-544-week-10-approximate-dynamic-prograrmming-and-q-learning.txt`
    - `sha256`: `e46cf6a1e55e244ee767f21e9e94aa00267e7d7fafc204cb827f66c850eeb4c1`
    - `inspection_scope`: `selected_sections_read` (Pages 1–8, 41–57)
  - `raw-material/auto-ingested/orf-544-week-11-approximate-dynamic-prograrmming-monotonicity-an.txt`
    - `sha256`: `5f5601774b6572332fdd5cd0067a584f4da8c1e74e7dcd43e26222635e2f9fc2`
    - `inspection_scope`: `selected_sections_read` (Pages 1–27)
