# Deep Survey 09: Blended Rules and the 5-Condition Energy Storage Test

**Why does no single pure decision rule win across all operating conditions—and why do blended rules win when patterns shift and forecasts are noisy?**

Every pure rule class relies on a single **stand-in** (`incentive_or_proxy_gap`): a fixed price cutoff ignores predictable daily shifts, an average-forecast lookahead trusts noisy forecasts too much, and a steady-state value table breaks when prices shift over time. When volatility, forecast quality, and spike frequency change across conditions, a pure rule that wins in one setting fails in another. Blending a rolling lookahead with a tunable safety reserve lets each rule fix the blind spot of the other.

## How Five Conditions on the Same Battery Pick Different Winners

In Powell and Meisel's energy storage benchmark (`orf-544-week-7-uncertainty-and-designing-policies.txt`, Pages 82–84), a grid-scale battery operator decides every hour whether to charge, hold, or sell power under uncertain electricity prices, wind supply, and customer demand. Powell builds **five different operating conditions** using the exact same physical battery and tests all four fundamental rule families:

1. **Condition 1 — Direct Cutoff Rules Win:** Steady data with extreme, unpredictable price spikes. A simple price-cutoff rule (charge below price $p_1$, sell above price $p_2$) catches sudden spikes without relying on noisy forecasts.
2. **Condition 2 — Safety-Buffer Planners Win:** Steady data with normal (non-extreme) price and wind swings. A fast planner optimizing over future hours with tunable upper and lower reserve bounds $(u, l)$ protects against uncertainty inside a fast linear solver.
3. **Condition 3 — Future-Value Curves Win:** Daily shifting demand with inaccurate wind forecasts and moderate noise. A step-down future-value curve in battery energy $V_t(R_t)$ indexed by hour learns what stored power is worth from simulation instead of trusting bad forecasts.
4. **Condition 4 — Plain Rolling Lookaheads Win:** Clean, low-noise conditions with accurate forecasts. A plain rolling planner over future hours plans accurately without adding extra approximation bias.
5. **Condition 5 — Blended Rules Win:** Noisy prices and wind, patterns that shift over time, and inaccurate forecasts. No pure rule wins on its own; a **blended rule**—such as a **rolling lookahead plus a tunable safety buffer**, a **future-value curve plus a price cutoff**, or a **safety-buffer planner plus a price cutoff**—wins (`rlso-20-chapter-architecture-and-convex-adp.md`, Claim 3).

## How Blended Rules Pair Complementary Strengths

Blended rules pair two rule families so each one fixes the blind spot of the other (`orf-544-week-7-uncertainty-and-designing-policies.txt`, Page 83; `rlso-20-chapter-architecture-and-convex-adp.md`):
- **Rolling Lookahead + Safety Buffer:** Runs a rolling planner over $H$ future hours to follow predictable daily shifts, and adds tunable reserve bounds $(u, l)$ or forecast weights tuned in a simulator to protect against forecast errors.
- **Future-Value Curve + Price Cutoff:** Uses an hour-by-hour future-value curve to track normal daily storage value, paired with direct price cutoffs to react instantly to extreme price spikes.
- **Safety-Buffer Planner + Price Cutoff:** Uses a buffered short-window planner for normal dispatch while handing fast reactive switching to a simple cutoff rule.

## Why Industrial Dispatch Relies on Tuned Blends Over Pure Solvers

- **Theory:** Powell's five-condition test proves that **any** of the four rule families can win depending on whether patterns stay steady, how extreme the spikes are, and how accurate forecasts are ("any policy might be best depending on the data," Page 84).
- **Research Labs:** Combining lookahead search with learned value or cost settings (such as game tree search paired with learned value networks, or buffered rolling planners) is standard when environments shift over time and stay noisy.
- **Real Operations:** Grid operators and warehouse planners routinely run rolling linear planners and manually add safety stock or reserve margins—turning guesswork into a tested **Lookahead + Safety Buffer** blend once tuned in a simulator.
- **Verified Outcome (`incentive_or_proxy_gap`):** In `lab09_hybrid_policies_and_five_regime_benchmark`, direct cutoff led spike-heavy Regime 1 (**69.91**), plain lookahead led clean Regime 4 (**287.93** while cutoff collapsed to **-51.84**), and blended Lookahead + Buffer won noisy shifting Regime 5 (**54.15** vs **51.74** cutoff and **19.19** plain lookahead).

## Verified Sources for Blended Rules and the 5-Condition Test
- **Primary Course Source:** `raw-material/auto-ingested/orf-544-week-7-uncertainty-and-designing-policies.txt`
  - `sha256`: `be4a508cec4650818d68fdd83c8b97ce7ef9aca194b4c154c238f8ef6b4b8425`
  - `inspection_scope`: `selected_sections_read` (Pages 76–85 / Lines 1242–1332, Four Classes of Policies & Energy Storage 5-Problem-Class Benchmark)
- **Frontier Synthesis Anchor:** `raw-material/frontier-sources/rlso-20-chapter-architecture-and-convex-adp.md`
  - `sha256`: `199b073eb66072e137a278a1ead41df0cb6f047e2c8feaada73751fff9130ae4`
  - `inspection_scope`: `complete_source_read`
