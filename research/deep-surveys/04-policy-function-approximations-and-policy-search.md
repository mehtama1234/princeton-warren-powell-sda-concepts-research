# Deep Survey 04: Direct Cutoff Rules and Offline Policy Search

**Why do fast hardware controllers use simple price or stock cutoffs instead of multi-step planners—and how do you tune them when episode scores arrive late and noisy?**

Running a multi-step solver takes too long for microsecond hardware deadlines. A direct rule skips the solver at decision time and turns today's snapshot straight into a move. Yet you cannot tell whether charging a battery at 2 PM paid off until hours later at peak price; because scores arrive delayed and noisy (`feedback_or_delay`), you must tune those cutoffs offline in a simulator using paired random paths that cancel luck.

## How Direct Snapshot-to-Move Rules Are Tuned Offline

A **direct cutoff rule** (called a *Policy Function Approximation* in Powell's notes) is any simple formula or table that turns today's snapshot straight into a move **without running an optimization solver at decision time** (`raw-material/frontier-sources/universal-modeling-framework-and-4-policy-classes.md`). Common forms in `raw-material/auto-ingested/orf-544-week-8-pfas-and-policy-search.txt` (Pages 6–14) include:
- **Lookup tables:** A list mapping each situation to a preset move.
- **Cutoff / target-level rules:** For example, in battery trading (`orf-544-week-8`, Page 6), charge ($+1$) when the electricity price $p_t$ is below a low cutoff $\theta^{\text{charge}}$, hold ($0$) between the two cutoffs, and sell ($-1$) when the price is above a high cutoff $\theta^{\text{discharge}}$.
- **Weighted formulas and neural nets:** Direct equations controlled by a list of tunable numbers $\theta$.

Because you cannot solve multi-day randomness with pen and paper, **offline policy search** tunes those settings $\theta$ by running many simulated episodes:
$$\max_\theta \; \mathbb{E}\left\{ \sum_{t=0}^T \gamma^t \, \text{Score}(\text{Snapshot}_t, \text{Rule}(\text{Snapshot}_t \mid \theta)) \right\}$$

When smooth calculus slopes are missing (such as sharp if-then cutoffs or black-box simulators), `orf-544-week-8` (Pages 22–40) and `orf-544-week-3` (Pages 72–77) give three practical ways to tune $\theta$:
1. **Nudge One Setting at a Time (with Paired Random Paths $\omega$):** Nudge each setting slightly up and down using the *exact same* sequence of random outside events $\omega$ so luck cancels out (`orf-544-week-3`, Page 72).
2. **Nudge All Settings Together (Simultaneous Two-Run Search):** Nudge every setting at once with a random $+1/-1$ pattern. Each slope estimate needs only **two** simulator runs, no matter how many settings you are tuning (`orf-544-week-8`, Page 28; `orf-544-week-3`, Pages 75–76).
3. **Careful Step Sizes and Noisy Interval Search:** Update steps $\theta_{n+1} = \theta_n + \alpha_n \times \text{slope}$ are sensitive to step size and starting guess (`orf-544-week-8`, Pages 30–37). For a single setting with one peak, noisy interval shrinking (noisy Fibonacci search) finds the peak without any slopes (`orf-544-week-8`, Pages 38–44).

## Why Paired Simulator Tuning Beats Guesswork Under Delayed Feedback

- **Theory:** Direct rules map snapshots straight to moves and are tuned offline using noisy slope search or slope-free interval search (`raw-material/auto-ingested/orf-544-week-8-pfas-and-policy-search.txt`, Pages 18–28).
- **Research Labs:** Simultaneous two-run nudging lets teams tune cutoff rules even when the simulator is a black box with sharp if-then jumps.
- **Real Operations:** Simple cutoff rules dominate fast embedded hardware and factory controllers because they run in microseconds and operators can read and audit them (`raw-material/frontier-sources/industrial-production-milp-mpc-vs-rl.md`).
- **The Gap:** Direct rules are fast once deployed, but tuning their cutoffs offline struggles when feedback arrives only at the end of a long run, and fixed cutoffs break when many coupled limits shift after launch.
- **Verified Outcome (`feedback_or_delay`):** In `lab04_policy_function_approximations_and_policy_search`, simultaneous two-run search with paired random paths used only **2 simulator calls per iteration** across 60 iterations. It moved battery price cutoffs from `(45.0, 55.0)` to `(40.78, 54.97)` and lifted average profit from **360.52** to **361.89** (**+1.37** gain).

## Verified Sources for Direct Cutoff Rules and Offline Search
- `raw-material/auto-ingested/orf-544-week-8-pfas-and-policy-search.txt` (ORF 544 Week 8, Pages 4–44: battery price-cutoff rule, straight-line rules, neural rules, coordinate nudging, paired two-call search, step-size sensitivity, and noisy one-variable search)
- ORF 544 Week 3 Lecture Notes (`sha256: beec5b421a1992d0a91a9c9f09fa29911888cae6273414de067fa619174abcfd`) (Pages 71–77: noisy slope estimates, paired runs on the same random path $\omega$, two-evaluation simultaneous search, and scaling/step-size issues)
- `raw-material/frontier-sources/universal-modeling-framework-and-4-policy-classes.md` (Direct cutoff and formula rules with no optimization solver running at decision time)
