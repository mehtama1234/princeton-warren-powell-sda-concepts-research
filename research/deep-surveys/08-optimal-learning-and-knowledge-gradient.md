# Deep Survey 08: Optimal Learning & The Knowledge Gradient (KG)

## 1. Evidence Pinning & Inspected Local Sources
- **Primary Book Source:** `raw-material/auto-ingested/powell-optimallearningwileymarch112018.txt`
  - `sha256`: `1a976164d0536fab3861c9ccc88c78318ef9ae97b30ca0edd755d9cd6458bba6`
  - `inspection_scope`: `selected_sections_read` (Table of Contents, Chapter 4 Sections 4.1–4.2.1, Pages 108–112)
- **Frontier Synthesis Anchor:** `raw-material/frontier-sources/optimal-learning-and-knowledge-gradient.md`
  - `sha256`: `b26110b8618e5c665b1ce48e4dbc7ed21b3d03c65619fd40ff81c50ad7f67a00`
  - `inspection_scope`: `complete_source_read`

---

## 2. Offline vs. Online Learning & The Knowledge Gradient
In sequential information collection, Powell and Ryzhov distinguish two core objectives (`optimal-learning-and-knowledge-gradient.md`; `powell-optimallearningwileymarch112018.txt`, Chapters 3–5):
- **Offline learning (Ranking & Selection):** Maximize the quality of the *final* design selected after a budget of $N$ experiments, without paying for intermediate trial rewards (e.g., lab material discovery, clinical trial design).
- **Online learning (Multi-Armed Bandits):** Maximize *cumulative* reward earned across all $N$ trials (e.g., ad-click ranking, live dynamic pricing).

The **Knowledge Gradient (KG)** (`powell-optimallearningwileymarch112018.txt`, Pages 108–112) is a one-step lookahead value-of-information policy. Given belief state $S^n = (\bar{\mu}_x^n, \beta_x^n)_{x \in \mathcal{X}}$ where $\beta_x^n = 1 / (\bar{\sigma}_x^{2,n})$ is precision:
- Current stopping value: $V^n(S^n) = \max_{x \in \mathcal{X}} \bar{\mu}_x^n$.
- Knowledge Gradient of measuring alternative $x$:
  $$\nu_x^{\text{KG}, n} = \mathbb{E}_\mu \mathbb{E}_{W \mid \mu} \left\{ V^{n+1}(S^{n+1}(x)) - V^n(S^n) \mid S^n \right\}$$
- The KG policy selects $X^{\text{KG}, n} = \arg\max_{x \in \mathcal{X}} \nu_x^{\text{KG}, n}$.

---

## 3. Closed-Form Independent KG & Extensions
For independent normal beliefs with measurement variance $\sigma_W^2$ (Pages 110–112):
1. **Predictive variance of the mean change:**
   $$\tilde{\sigma}_x^{2,n} = \bar{\sigma}_x^{2,n} - \bar{\sigma}_x^{2,n+1} = \frac{\bar{\sigma}_x^{2,n}}{1 + \sigma_W^2 / \bar{\sigma}_x^{2,n}}$$
2. **Normalized influence** (distance to the best *other* alternative):
   $$\zeta_x^n = -\left| \frac{\bar{\mu}_x^n - \max_{x' \neq x} \bar{\mu}_{x'}^n}{\tilde{\sigma}_x^n} \right|$$
3. **Closed-form KG value:**
   $$\nu_x^{\text{KG}, n} = \tilde{\sigma}_x^n \left( \zeta_x^n \Phi(\zeta_x^n) + \phi(\zeta_x^n) \right)$$
   where $\Phi$ and $\phi$ are the standard normal CDF and PDF.

For **online** problems with remaining horizon $N - n$, Ryzhov's online KG adds immediate expected reward to the value of information (`optimal-learning-and-knowledge-gradient.md`):
$$\nu_x^{\text{online}, n} = \bar{\mu}_x^n + (N - n)\nu_x^{\text{offline}, n}$$
And when beliefs are **correlated** (Section 4.5, `optimal-learning-and-knowledge-gradient.md`), a single experiment updates beliefs across all correlated alternatives, allowing KG to identify top candidates in ~50 experiments out of 10,000 choices.

---

## 4. 3-Lens Triangulation & Fundamental Limit
- **Academia:** KG maximizes the single-step expected value of information with **zero tunable exploration hyperparameters**, unlike UCB ($\theta_{\text{UCB}}$) or Interval Estimation ($\theta_{\text{IE}}$).
- **Industrial Lab:** Correlated KG and Bayesian optimization accelerate materials/drug discovery under tight experimental budgets.
- **Industry Production:** Tunable UCB/IE policies dominate cheap, high-volume digital ranking (ads), whereas KG shines in expensive physical or clinical experiments where offline hyperparameter tuning is infeasible.
- **Fundamental Limit (`information`):** Every experiment trades limited budget for **information** about unknown true means $\mu_x$. Information only has value if it can *change the final decision* (`powell-optimallearningwileymarch112018.txt`, Page 111)—which is why $\zeta_x^n$ measures the gap to the best *other* option.
