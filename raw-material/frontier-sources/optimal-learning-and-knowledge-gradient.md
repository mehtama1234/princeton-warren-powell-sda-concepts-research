# Optimal Learning & Knowledge Gradient (KG)

- **Primary Sources:**
  - https://warrenpowell.org/optimal-learning/ (Accessed 2026-12-13)
  - https://optimallearning.princeton.edu/Papers/FrazierPowellDayanik_KnowledgeGradientSICON.pdf (Frazier, Powell, Dayanik — SICON)
  - https://proceedings.mlr.press/v162/li22f/li22f.pdf (Li et al., ALT/ICML 2022 — Finite-Time Performance of Knowledge Gradient)
- **Local Course Anchor:**
  - `raw-material/auto-ingested/powell-optimallearningwileymarch112018.txt`

## Verified Claims & Formulas
1. **Offline vs. Online Objectives:**
   - Offline (ranking & selection / lab experiments): optimize final-design quality after budget $N$ without paying for intermediate experiment quality.
   - Online (multi-armed bandits / field deployment): maximize cumulative reward across all $N$ trials.
2. **Knowledge Gradient (KG) Formula:**
   - $\nu_x^{\text{offline}, n} = \mathbb{E}_{\mu^n} \mathbb{E}_{W \mid \mu} \{ \max_{x'} \bar{\mu}_{x'}^{n+1}(x) \mid S^n \} - \max_{x'} \bar{\mu}_{x'}^n$.
   - Online extension (Ryzhov): $\nu_x^{\text{online}, n} = \bar{\mu}_x^n + (N - n) \nu_x^{\text{offline}, n}$.
3. **Correlated Beliefs & Parameter-Free Advantage:**
   - Correlated KG propagates a single experiment outcome across related alternatives (e.g., testing 50 compounds out of 10,000 candidates).
   - Unlike UCB ($\bar{\mu}_x^n + \theta_{\text{UCB}} \sqrt{\log n / N_x^n}$) or Interval Estimation ($\bar{\mu}_x^n + \theta_{\text{IE}} \bar{\sigma}_x^n$), KG has **zero tunable exploration hyperparameters**, avoiding expensive offline $\theta$-tuning when experiments are costly.
