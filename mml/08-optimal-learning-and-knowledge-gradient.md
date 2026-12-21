# When tests are expensive, how do you pick the next experiment that can actually change your final choice?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** budget, belief, experiment, shift, choice

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** A materials lab has budget for only twenty expensive battery tests across fifty candidate recipes. How should the lab pick which recipe to test next instead of wasting tests on hopeless options or tuning guesswork knobs?

An experiment only pays off if its result can shift which recipe looks best at the end. By scoring each candidate on how much one new test could raise the top belief within a tight budget, the lab targets close contenders and uncertain dark horses with zero tuning knobs. However, if initial beliefs are badly miscalibrated, early tests can still chase the wrong neighborhood.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** The Knowledge Gradient policy computes the exact one-step expected increase in the maximum posterior mean across all alternatives, with zero tunable exploration hyperparameters, and propagates updates across correlated beliefs.
2. **Why it helps:** Measuring an option whose mean is far below the current leader with low uncertainty cannot change which option wins (the final argmax), so the Knowledge Gradient (KG) automatically concentrates finite experimental budget on alternatives capable of overturning the current best choice.
3. **Why that matters:** Extracts the maximum decision-changing information per expensive trial under a finite budget.
4. **Simple picture:** Tasting one more chili pot before picking the contest winner: you do not taste the watery pot everyone already dislikes; you taste the close runner-up that might actually beat the leader.
5. **What would disprove it:** If Knowledge Gradient requires more trials than an untuned exploration heuristic (or pure random search) to identify the true best alternative in a finite-budget Bayesian ranking-and-selection benchmark, the value-of-information advantage is falsified.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A hiring manager has time for only one extra reference call among five finalists. She calls the promising candidate with a thin resume rather than the clear front-runner or the weakest applicant.
- **Where the analogy breaks:** A manager weighs qualitative impressions, whereas Knowledge Gradient computes an exact closed-form integral over the predictive normal distribution of how much the best expected mean can rise.
- **Boundary / counterexample:** Offline KG assumes you only care about the final choice (not intermediate trial rewards, which requires online KG); if the prior covariance or noise variance is wrong, KG can misallocate early tests.
- **Transfer puzzle:** A chef has time to test-bake only 3 out of 12 cake recipes before a wedding. Recipe A already has 5 great reviews (mean 9.0, low uncertainty); Recipe B has 1 review (mean 8.7, high uncertainty); Recipe C has 4 mediocre reviews (mean 6.2, low uncertainty). *Which recipe gives the highest information gain for one more test bake, and why would a chef skip Recipe C?*
  - *Strong answer:* Picks Recipe B because its high uncertainty near the top mean gives it a real chance to beat Recipe A and shift the final choice; skips Recipe C because even a lucky bake will not beat 9.0.
  - *Common misconception:* Picks Recipe C to 'make sure we didn't miss anything' or picks Recipe A just because it currently leads.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Knowledge Gradient (KG)** (The expected jump in your best final choice from running one more experiment), **Offline Ranking and Selection** (Using a fixed test budget to pick the best final option without paying for intermediate trial quality), **Correlated Beliefs** (Sharing what you learn from one test across similar untested options)
- **Source:** `research/deep-surveys/08-optimal-learning-and-knowledge-gradient.md` (SHA-256: `e2c37132a9c63e8a…`)
- **What proof does not establish:** Does not prove that one-step KG is globally optimal across multi-step correlated horizons in all cases (the S-curve effect can favor batching or lookahead KG when single measurements have tiny signal-to-noise).
