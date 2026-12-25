# Deep Survey 12: Adaptive Step Sizes and Multi-Start Policy Tuning

**Why do fixed shrinking step sizes freeze when the world shifts—and why does single-run tuning get trapped on bumpy score surfaces?**

Every update balances **delayed adaptation** (shrinking your step size too fast ignores new shift feedback) against **noise chasing** (keeping your step size too large follows random noise) (`feedback_or_delay`). A fixed schedule that shrinks blindly with step count freezes up right when market averages shift, while a single tuning run on a bumpy score surface settles in a poor local valley. Watching whether errors keep pointing the same way separates real shifts from random jitter, and running multiple starting seeds escapes bad valleys.

## How Adaptive Rules Separate Real Shifts from Random Noise

Whenever you update a running estimate or value table with a new noisy observation—$\bar{\mu}_{n+1} = (1 - \alpha_n)\bar{\mu}_n + \alpha_n W_{n+1}$—choosing the **step size** $\alpha_n$ (how much weight to give the newest data point) is itself a step-by-step decision problem (`rlso-20-chapter-architecture-and-convex-adp.md`, Claim 2; `orf-544-week-3-derivative-based-stochastic-optimization.txt`, Pages 87–114):
- **Fixed Shrinking Schedules ($\alpha_n = a / (a + n)$ or $1/n$):** These satisfy classical averaging rules ($\alpha_n > 0, \sum \alpha_n = \infty, \sum \alpha_n^2 < \infty$, Page 54) and work best when the true average **never changes**. However, in real operations and future-value updates, targets **shift over time** (Page 114): once $n$ gets large, $a/(a+n)$ shrinks near zero and **freezes**, ignoring real regime shifts.
- **Feedback-Driven Adaptive Step Sizes (Pages 93–114):**
  - **Kesten's Rule:** Shrinks the step size *only* when consecutive updates flip sign (meaning you are bouncing around a steady target), and keeps $\alpha_n$ large when updates push in the same direction (meaning the target has shifted).
  - **Bias-Adjusted Kalman Filter (BAKF, Page 114):** Uses one scale-free setting $\eta$ to separate steady drift from random noise. It stays near $1$ when the target shifts and drops toward $1/n$ when the target is steady and noisy (never falling below $1/n$).
  - **Per-Setting Scaling (AdaGrad, Pages 97–98):** Scales each setting's step size inversely with its past squared update sizes.

## Tuning Bumpy Policy Surfaces with Randomized and Two-Phase Search

When tuning rule settings $\theta$ (such as safety buffers, price cutoffs, or neural weights) in a simulator (`ghadimi-stochastic-optimization-for-nonconvex-problems-feb-25.txt`, Pages 6–15), the score surface $f(x) = \mathbb{E}[F(x, \xi)]$ is **bumpy with many valleys** (nonconvex):
- **No Global-Best Guarantee:** In a smooth single-bowl problem, optimization reaches within $\epsilon$ of the global best in $O(1/\epsilon^2)$ steps; on a bumpy surface, no step count can guarantee finding the single best valley (Page 10).
- **Flat-Spot Guarantee (RSG):** Ghadimi's **Randomized Stochastic Gradient** stops at a randomly picked step $x_R$ and reaches a flat spot ($\mathbb{E}[\|\nabla f(\bar{x})\|] \le \epsilon$) in $O(1/\epsilon^4)$ noisy slope calls.
- **Two-Phase Multi-Start Selector (2-RSG / 2-RSPG-V, Pages 11–15):** Runs $S = \lceil \log(2/\Lambda) \rceil$ separate trajectories (or warm-started chained runs) and picks the candidate with the smallest measured slope, achieving high-probability $(\epsilon, \Lambda)$-flatness in $O(\log(1/\Lambda)/\epsilon^4)$ calls.

## Why Production Pricing and Dispatch Systems Need Adaptive Steps and Multi-Start Selection

- **Theory:** Classical $1/n$ step sizes and single-bowl speed bounds break when targets shift over time and score surfaces are bumpy, requiring feedback-driven step sizes and multi-start flat-spot guarantees ($O(1/\epsilon^4)$).
- **Research Labs:** Adaptive optimizers and multi-start warm-starting are standard because fixed shrinking schedules freeze before escaping flat spots or tracking shifting data.
- **Real Operations:** Online pricing, ad bidding, and dispatch value tables silently go stale when deployed with fixed shrinking step sizes—once $n$ grows large, the system stops adapting to seasonal or market shifts.
- **Verified Outcome (`feedback_or_delay`):** In `lab12_stepsizes_and_nonconvex_policy_tuning`, after a mid-run shift, a fixed shrinking schedule stalled at **25.736** average squared error, Kesten's rule dropped to **8.727**, and shift-aware **BAKF** tracked the shift at **2.694** (**9.55x** lower). Pairing with multi-start **2-RSG** improved bumpy rule tuning from **2.387** to **-1.463**.

## Verified Sources for Adaptive Step Sizes and Multi-Start Tuning
- **Primary Course Source 1 (Step-Size Rules):** `raw-material/auto-ingested/orf-544-week-3-derivative-based-stochastic-optimization.txt`
  - `sha256`: `beec5b421a1992d0a91a9c9f09fa29911888cae6273414de067fa619174abcfd`
  - `inspection_scope`: `selected_sections_read` (Pages 53–54 & 87–114 / Lines 600–655 & 1088–1219, Chapter 6 Stepsizes)
- **Primary Course Source 2 (Bumpy / Nonconvex Tuning):** `raw-material/auto-ingested/ghadimi-stochastic-optimization-for-nonconvex-problems-feb-25.txt`
  - `sha256`: `822082e0863f78ef367a1871c746811fbf8fca22abd52318a3e98310f3fbc3b8`
  - `inspection_scope`: `complete_source_read` (Pages 1–15 / Lines 1–206)
- **Frontier Synthesis Anchor:** `raw-material/frontier-sources/rlso-20-chapter-architecture-and-convex-adp.md`
  - `sha256`: `199b073eb66072e137a278a1ead41df0cb6f047e2c8feaada73751fff9130ae4`
  - `inspection_scope`: `complete_source_read`
