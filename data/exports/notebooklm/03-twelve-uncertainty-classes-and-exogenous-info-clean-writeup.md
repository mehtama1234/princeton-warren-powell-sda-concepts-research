# Why do past records mislead you when your choices change what happens next? — Clean Companion Writeup

> **Domain:** `princeton-warren-powell-sda-concepts-research` · **Fundamental Limit:** `sample_support` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** A store tests a new discount rule using last year's sales log and sees huge profits on paper, so why does the rule flop when launched live?

A past record only shows what happened under old choices, not how customers or rare shocks react to a new guess. When your own choice shifts demand or when rare spikes matter, a replay test lacks real examples of those new outcomes. If outside events never reacted to your choices and never held rare spikes, then a plain past record test would be enough.

## 2. 5-Rung Why-Ladder
1. **What changed:** Classifying uncertainty into twelve distinct mechanisms (including observation noise, forecast evolution, control errors, rare tails, and decision-dependent arrivals) rather than treating randomness as one static historical trace.
2. **Why it helps:** Separating purely passive shocks from state-dependent arrivals and rare tails forces evaluation simulators to generate missing closed-loop outcomes and tail scenarios instead of replaying fixed logs.
3. **Why that matters:** Exposes where finite historical records lack sample support for new policies, preventing over-optimistic backtests from shipping into live operations.
4. **Simple picture:** Testing a new umbrella design only on sunny-day photos from last summer tells you nothing about how it holds up in a real windstorm.
5. **What would disprove it:** Run a policy tuned on static historical replay in a closed-loop simulator where demand responds to price or where rare tail shocks occur; if static replay predicts the same live payoff within sampling error, sample support gaps did not matter.

## 3. Analogy & Where It Breaks
- **Familiar example:** Checking traffic times on a map app: if everyone sees a 'fast side street' and turns onto it at once, the old travel-time log for that empty street is immediately wrong.
- **Where it breaks:** Traffic congestion builds within minutes from many drivers, whereas supply chains also face forecast updates, partial order fulfillment, and model-structure errors over weeks.

## 4. Active-Recall Transfer Check
- **Scenario:** A ride-share team tunes a driver bonus rule using last month's completed-trip logs, assuming drivers accept every dispatch request.
- **Question:** *Which uncertainty class did they miss, and why will live wait times exceed the backtest?*
- **Strong answer:** Identifies control/implementation uncertainty (drivers can decline requests) and decision-dependent acceptance, predicting that unfulfilled dispatches will raise live wait times.
- **Common misconception:** Assumes averaging more months of historical trip logs fixes the bias without modeling driver declines.
