# Industrial Production Reality: Rules, MILP/MPC, and RL

- **Primary Sources:**
  - https://avantpower.fi/en/from-milp-to-reinforcement-learning-comparing-microgrid-control-and-optimization-methods/ (Comparing Microgrid Control & Optimization Methods)
  - https://warrenpowell.org/teaching-courses/ (Framing Decision Problems & Expertise Filtering)
- **Local Course Anchors:**
  - `raw-material/auto-ingested/orf-544-week-1-introduction-and-overview.txt`
  - `raw-material/auto-ingested/orf-411-2018-syllabus.txt`

## Verified Claims
1. **Expertise Filtering:** Traditional modeling asks questions shaped by the analyst's favorite tool (ML, integer programming, decision trees, or RL), distorting the problem before it is understood. Framing in plain English first (metrics, decision types, uncertainty sources) prevents premature solver lock-in.
2. **Production Control Reality (Microgrids & Dispatch):**
   - Rule-based PFAs are simple, transparent, and widely deployed as baselines.
   - MILP + rolling-horizon MPC (Det-DLA) with ML forecasts dominates commercial/industrial dispatch due to constraint guarantees, explainability, and predictable solve times.
   - Pure model-free RL struggles in safety-critical production due to sample inefficiency, opaque failure modes, and hard constraint enforcement.
