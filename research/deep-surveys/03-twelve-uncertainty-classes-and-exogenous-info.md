# Deep Survey 03: Twelve Uncertainty Patterns and Outside Events

**Why does replaying last year's sales log overstate live profit—and why is "randomness" not one simple coin flip?**

Saved past logs only record what happened under *old* choices, never how customers react when you change prices or how rare extreme spikes pile up with delivery shortfalls. Because a finite historical log has zero data for untested choices or rare tail events (`sample_support`), treating saved logs as a complete testbed hides losses that appear immediately in live operations.

## Twelve Distinct Ways Outside Events Enter a Decision System

In `raw-material/auto-ingested/orf-544-week-7-uncertainty-and-designing-policies.txt` (Pages 4–17), Powell shows that lumping all unpredictability into one generic "noise" term hides how outside facts actually enter a decision system. Every system has two sides: **your own choices ($x_t$)** that you control, and **outside events ($S_0$ and $W_{t+1}$)** outside your direct control. Some outside events are **passive** (such as rainfall, or customer demand that drops when you raise prices), while others are **active** (information you only learn by paying to run a lab test or medical scan).

Across Weeks 3 and 7 of ORF 544, Powell lists **12 distinct patterns of uncertainty**:
1. **Measurement error:** Mistakes in reading the current state (such as a noisy sensor or an uncertain patient count).
2. **Outside arrivals:** New external events combining a steady trend, everyday ups and downs, and rare sudden shifts.
3. **Forecast error:** Mistakes in a forecast made today about an event that will happen later.
4. **Hidden-state uncertainty:** Uncertainty in numbers estimated from past data (such as how worn a power-grid substation unit is, or a patient's true health).
5. **Test-to-test variation:** Different results when you repeat the exact same lab or field trial.
6. **Model-number uncertainty:** Not knowing the exact fixed numbers inside your world equations (such as true price sensitivity).
7. **Model-shape uncertainty:** Using simplified equations (such as a straight line) when the real world bends or curves.
8. **Transition shocks:** Known physical rules bumped off course by sudden outside shocks.
9. **Execution error:** Asking for one move and getting another (such as ordering 10 boxes and receiving only 8 because the supplier ran short, or a driver turning down a job).
10. **Solver variation:** Small differences caused by random numbers or early stopping inside the computer solver itself.
11. **Goal uncertainty:** Disagreement or uncertainty about how to weigh competing goals (such as cost versus customer wait time).
12. **Training vs. live-run uncertainty (Week 3, Page 28):** Errors in a rule tuned on a limited batch of past samples ($W_1, \dots, W_N$), which differ from the fresh events ($\widehat{W}$) seen after launch.

## Why Static Historical Replay Breaks Under Live Reactions and Tail Spikes

- **Theory:** Outside events span 12 distinct patterns, including measurement error, shifting forecasts, rare extreme spikes, and customer demand that reacts to your choices (`raw-material/auto-ingested/orf-544-week-7-uncertainty-and-designing-policies.txt`, Pages 6–17).
- **Research Labs:** Replaying saved historical logs fails whenever outside events depend on your past choices (such as price-driven demand, traffic jams, or clinical trial sign-ups) or when forecasts update step by step. Teams need a reaction simulator instead of static replay.
- **Real Operations:** Supply chains and power grids fail when teams plan around a single average forecast, ignore partial deliveries, or trim rare extreme spikes out of their test data (`raw-material/auto-ingested/orf-544-week-7-uncertainty-and-designing-policies.txt`, Page 17).
- **The Gap:** Testing a new rule on saved historical logs silently assumes customers never react to your new choices and that rare spikes will not happen, making the rule look far better on paper than in real life.
- **Verified Outcome (`sample_support`):** In `lab03_twelve_uncertainty_classes_and_exogenous_info` (500 steps), replaying a saved historical log predicted **898.12** profit, while running the exact same rule live with price-reactive demand and partial deliveries earned only **368.01**. That is an overstatement of **530.11**—**144.0%** of live profit.

## Verified Sources for the Twelve Uncertainty Classes
- `raw-material/auto-ingested/orf-544-week-7-uncertainty-and-designing-policies.txt` (ORF 544 Week 7, Pages 4–17: starting snapshot $S_0$ vs. outside events $W_t$, passive vs. active information, and the distinct patterns of uncertainty)
- ORF 544 Week 3 Lecture Notes (`sha256: beec5b421a1992d0a91a9c9f09fa29911888cae6273414de067fa619174abcfd`) (Pages 28–38: model uncertainty $S_0$, training-sample uncertainty $W_1, \dots, W_N$, and live-test uncertainty $\widehat{W}$)
- `raw-material/auto-ingested/orf-411-2018-syllabus.txt` (Page 3: modeling uncertainty—past data counts, time series, drifting averages, sudden jumps, and hidden state switches)
