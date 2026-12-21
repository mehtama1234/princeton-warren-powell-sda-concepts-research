# Why does picking your math tool first break real-world decisions? — Clean Companion Writeup

> **Domain:** `princeton-warren-powell-sda-concepts-research` · **Fundamental Limit:** `information` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** A warehouse manager needs to decide how many trucks to book each morning, so why does starting with a favorite math tool often produce bad plans?

Picking a tool before writing down the goal, the choices, and each daily surprise forces the problem to fit the tool instead of reality. You must first list what you control, what surprises arrive later, and what rule updates tomorrow. If every tomorrow were fixed and known today, then picking a single static tool right away would not hurt.

## 2. 5-Rung Why-Ladder
1. **What changed:** Replacing solver-first problem modeling (expertise filtering) with a plain-English framing checklist that separates goals, decisions, and unknown arrivals before choosing an algorithm.
2. **Why it helps:** Listing what is controlled, what arrives later, and how state carries forward preserves decision lags, hard limits, and uncertainty instead of silently dropping them to fit a pre-selected solver.
3. **Why that matters:** Removes the information loss caused when an analyst's preferred tool hides key timing, constraint, or uncertainty facts about the real operation.
4. **Simple picture:** A carpenter who only owns a hammer treats a leaky pipe like a nail; writing down what is actually broken first lets you pick the right wrench.
5. **What would disprove it:** Compare a static deterministic plan built from a pre-chosen solver against a sequentially framed policy on a dispatch problem with random arrivals; if the static plan matches both service level and constraint feasibility without re-framing, expertise filtering caused no harm.

## 3. Analogy & Where It Breaks
- **Familiar example:** Packing a suitcase for a trip: if you pick a small backpack first because you like traveling light, you leave out rain gear and medicine even if the forecast calls for storms.
- **Where it breaks:** A suitcase is packed once before departure, whereas operational decisions repeat over time as new weather, prices, and demands keep arriving.

## 4. Active-Recall Transfer Check
- **Scenario:** A hospital scheduling team buys an off-the-shelf route optimizer built for fixed package deliveries and uses it to assign emergency nurses to trauma rooms.
- **Question:** *What will go wrong during a sudden ambulance surge, and what framing step was skipped?*
- **Strong answer:** Predicts that the fixed-route solver will fail to reserve slack for sudden arrivals because it was chosen before mapping unknown arrivals (surprises) and shifting room needs.
- **Common misconception:** Assumes a faster computer or larger route solver will fix the schedule without changing the problem framing.
