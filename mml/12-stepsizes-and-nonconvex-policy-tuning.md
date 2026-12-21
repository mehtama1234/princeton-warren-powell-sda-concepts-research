# Why does a steady shrinking learning step freeze up when the world shifts, and how do you keep adapting without chasing noise?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** step, noise, stall, shift, flip

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** A pricing system updates its estimate every day using a shrinking step size 1/n. After a year, customer demand jumps, yet the estimate barely budges—why did it stall, and how can a smart step size adapt?

A fixed shrinking step treats every new clue as weaker than all past clues combined. After many days, the step becomes so tiny that the system will stall right through a real shift in demand. An adaptive rule watches whether errors keep pointing the same way or flip back and forth. It keeps the step large during a steady shift and shrinks it only when errors flip around noisy equilibrium. However, if random noise looks like a brief streak, the adaptive step can temporarily overreact.

## 5-Rung Why-Ladder (Fundamental Limit: `feedback_or_delay`)
1. **What changed:** Powell treats the stepsize alpha_n as a sequential decision policy—contrasting deterministic harmonic rules a/(a+n) with state-dependent adaptive rules (Kesten's sign-flip rule and the Bias-Adjusted Kalman Filter, BAKF)—while Ghadimi analyzes O(1/epsilon^4) stationary-point complexity and two-stage randomized search (2-RSG) selection for nonconvex policy tuning.
2. **Why it helps:** Harmonic stepsizes decay monotonically with iteration count n regardless of error structure, whereas Kesten and BAKF measure gradient sign persistence or bias-to-variance ratio so alpha_n stays near 1 during transient shifts and decays toward 1/n only under stationary noise.
3. **Why that matters:** Resolves the tension between delayed adaptation to new regime feedback and excessive noise amplification during stationary averaging.
4. **Simple picture:** Adjusting a shower faucet: when the water suddenly turns freezing, you turn the knob fast (big step); once it is warm and just wobbling slightly, you make tiny nudges (small step).
5. **What would disprove it:** If a deterministic harmonic stepsize a/(a+n) tracks a mid-run regime shift with lower mean-squared error than Kesten or BAKF adaptive stepsizes without manual resets, the adaptive tracking advantage is falsified.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A thermostat learns how much heat a room needs, but if it locks in its average over last winter, it will ignore a newly opened window in spring.
- **Where the analogy breaks:** A thermostat reacts to raw temperature directly, whereas Kesten and BAKF compute running sign-change counts or Kalman bias-variance ratios inside stochastic gradient and future-value (ADP) updates.
- **Boundary / counterexample:** Adaptive stepsizes still face a bias-variance tradeoff if regime shifts are smaller than observation noise; in nonconvex landscapes, RSG guarantees epsilon-stationarity (local flatness) rather than global optimality.
- **Transfer puzzle:** A ride-sharing app estimates average wait time at an airport using a running average with weight 1/n. After 10,000 rides, a new terminal opens and true wait times double. *Why will the 1/n estimator take thousands of rides to catch up, and how would a sign-flip stepsize rule react?*
  - *Strong answer:* Explains that at n=10,000 the harmonic weight is 0.0001 so new errors barely move the average (stalling), whereas a sign-flip rule sees consecutive positive errors with zero flips and keeps the stepsize large to track the new wait time.
  - *Common misconception:* Claims 1/n will adapt immediately because it satisfies Robbins-Monro, or claims setting alpha=1 permanently solves the problem without noise amplification.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Harmonic Stepsize a/(a+n)** (A fixed schedule that shrinks strictly with time n, guaranteeing convergence on stationary targets but stalling on shifts), **Kesten / BAKF Adaptive Stepsize** (State-dependent stepsize rules that stay large during consistent drift and shrink only when updates flip back and forth), **Randomized Stochastic Gradient (RSG / 2-RSG)** (Ghadimi's nonconvex tuning method that stops at a random step and picks the flattest candidate across runs)
- **Source:** `research/deep-surveys/12-stepsizes-and-nonconvex-policy-tuning.md` (SHA-256: `3f424cbc5ac1283c…`)
- **What proof does not establish:** Does not establish a finite-time global optimality rate for nonconvex policy search or guarantee zero false triggers under heavy-tailed outliers.
