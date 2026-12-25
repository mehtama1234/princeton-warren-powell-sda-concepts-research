# Deep Survey 08: Optimal Learning and Picking the Most Informative Test

**Why does picking the most informative next test require zero tunable exploration knobs—and why does greedy or equal testing waste scarce lab budgets?**

When physical tests are expensive and your test budget is fixed, every trial spends scarce budget to buy **information** about unknown true values (`information`). Information is only worth buying if it can **change your final choice**: greedy testing stops early on the first decent option, while equal testing wastes trials on clear losers. Measuring the exact expected one-step improvement in your best final pick allocates every test to options whose uncertainty is still large enough to beat the current leader, using zero tunable knobs.

## Offline vs. Online Testing and the Knowledge Gradient Rule

When you have a limited budget of $N$ noisy tests to figure out which option is best, Powell and Ryzhov separate two goals (`optimal-learning-and-knowledge-gradient.md`; `powell-optimallearningwileymarch112018.txt`, Chapters 3–5):
- **Offline testing (find the best final design):** Only the **final** choice after all $N$ tests counts—you do not earn money during the lab trials (such as testing new battery materials or medical treatments).
- **Online testing (earn while you learn):** Every single trial counts toward your total score (such as picking website headlines or setting live prices).

The **Knowledge Gradient** (`powell-optimallearningwileymarch112018.txt`, Pages 108–112) is a one-step lookahead rule that asks: *If I run one more test on option $x$, how much do I expect my best final pick to improve?* For each option $x$, you track your current average guess $\bar{\mu}_x^n$ and your uncertainty $\bar{\sigma}_x^{2,n}$ (or precision $\beta_x^n = 1 / \bar{\sigma}_x^{2,n}$):
- Value if you stopped testing right now: $V^n(S^n) = \max_{x \in \mathcal{X}} \bar{\mu}_x^n$.
- Expected gain from testing option $x$ one more time:
  $$\nu_x^{\text{KG}, n} = \mathbb{E} \left\{ V^{n+1}(S^{n+1}(x)) - V^n(S^n) \,\middle|\, S^n \right\}$$
- The rule always picks the option with the largest expected gain: $\arg\max_{x \in \mathcal{X}} \nu_x^{\text{KG}, n}$.

## Exact Formula for Independent and Correlated Options

When each option has independent bell-curve uncertainty and test noise $\sigma_W^2$ (Pages 110–112):
1. **How much one test shrinks uncertainty ($\tilde{\sigma}_x^{2,n}$):**
   $$\tilde{\sigma}_x^{2,n} = \bar{\sigma}_x^{2,n} - \bar{\sigma}_x^{2,n+1} = \frac{\bar{\sigma}_x^{2,n}}{1 + \sigma_W^2 / \bar{\sigma}_x^{2,n}}$$
2. **How many standard steps option $x$ is from the best *other* option ($\zeta_x^n$):**
   $$\zeta_x^n = -\left| \frac{\bar{\mu}_x^n - \max_{x' \neq x} \bar{\mu}_{x'}^n}{\tilde{\sigma}_x^n} \right|$$
3. **Exact one-step value of testing $x$:**
   $$\nu_x^{\text{KG}, n} = \tilde{\sigma}_x^n \left( \zeta_x^n \Phi(\zeta_x^n) + \phi(\zeta_x^n) \right)$$
   where $\Phi$ and $\phi$ are the standard bell-curve cumulative and density functions.

For **online** testing with $N - n$ trials left, Ryzhov's online version adds today's expected reward to the future value of information (`optimal-learning-and-knowledge-gradient.md`):
$$\nu_x^{\text{online}, n} = \bar{\mu}_x^n + (N - n)\nu_x^{\text{offline}, n}$$
When options share traits (**correlated beliefs**, Section 4.5), testing one candidate updates your guesses for similar candidates too, letting this rule spot top winners in about **50 experiments out of 10,000 choices**.

## Why Expensive Physical Trials Favor Zero-Knob Information Value

- **Theory:** Knowledge Gradient picks the most informative next test with **zero tunable exploration knobs**, unlike upper-confidence rules that require hand-tuning an exploration weight.
- **Research Labs:** Correlated Knowledge Gradient and Bayesian search speed up materials and drug discovery when each lab test is expensive.
- **Real Operations:** Hand-tuned confidence rules work well for cheap, high-volume digital tests (like web ads), whereas Knowledge Gradient fits expensive physical or clinical trials where you cannot afford to waste runs tuning exploration knobs.
- **Verified Outcome (`information`):** $\zeta_x^n$ measures the exact gap to the best *other* option (`powell-optimallearningwileymarch112018.txt`, Page 111). In `lab08_optimal_learning_and_knowledge_gradient` (12 tests over 8 options), Knowledge Gradient picked the true winner **0.61** of the time (**0.3935** missed value), beating equal testing (**0.525**, missed value **0.6365**) and greedy testing (**0.375**, missed value **0.9853**).

## Verified Sources for Optimal Learning and Knowledge Gradient
- **Primary Book Source:** `raw-material/auto-ingested/powell-optimallearningwileymarch112018.txt`
  - `sha256`: `1a976164d0536fab3861c9ccc88c78318ef9ae97b30ca0edd755d9cd6458bba6`
  - `inspection_scope`: `selected_sections_read` (Table of Contents, Chapter 4 Sections 4.1–4.2.1, Pages 108–112)
- **Frontier Synthesis Anchor:** `raw-material/frontier-sources/optimal-learning-and-knowledge-gradient.md`
  - `sha256`: `b26110b8618e5c665b1ce48e4dbc7ed21b3d03c65619fd40ff81c50ad7f67a00`
  - `inspection_scope`: `complete_source_read`
