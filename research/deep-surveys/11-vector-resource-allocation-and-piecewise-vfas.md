# Deep Survey 11: Multi-Unit Allocation and Step-Down Value Curves

**Why do lookup tables fail when managing blood banks or truck fleets—and how do step-down value curves scale to thousands of asset categories?**

Every allocation choice trades today's immediate use against **holding or moving** a scarce unit for tomorrow (`waiting_or_movement`). When managing blood bags across 8 types and 42 days of shelf life, or freight trucks across cities, tracking every combination of counts creates too many states for a lookup table to store or compute. Because the first emergency reserve unit prevents a severe shortage while each additional unit adds less value, breaking future value into a sum of step-down unit slopes lets a standard fast linear solver weigh thousands of categories in seconds.

## Why Multi-Category Stock Counts Explode Beyond Lookup Tables

In **Blood Management** (`orf-411-lecture-notes-fall-2018-second-half.txt`, Pages 186–203) and **Freight or Electric-Vehicle Fleet Allocation** (`orf-544-week-11-approximate-dynamic-prograrmming-monotonicity-an.txt`, Pages 72–77), your stock $R_t = (R_{ta})_{a \in \mathcal{A}}$ is a long list of counts across many categories $a$:
- For blood: 8 blood types, hospital location, age (up to a **42-day shelf life**), and frozen status, matched to surgery needs with one-way substitution rules (for example, O-negative can go to any patient, but infants cannot receive older or substituted blood).
- For fleets: vehicles spread across cities with different battery charge levels.

A plain lookup table over every combination of counts is impossible because the number of combinations explodes as soon as you track more than a few categories.

## How Step-Down Value Curves and Anchored Cutting Planes Work

Powell's method (`rlso-20-chapter-architecture-and-convex-adp.md`, Claim 1; `orf-544-week-11-approximate-dynamic-prograrmming-monotonicity-an.txt`, Pages 60–77 & 174–185) uses a simple physical fact: **the first saved unit is worth more than the second, which is worth more than the third** (diminishing marginal value):
1. **Step-Down Value Curves (called *Separable Piecewise-Linear Concave VFAs*):** Approximate total future value as a sum across categories $\sum_{a \in \mathcal{A}} \bar{V}_{ta}(R_{ta}^x)$, where each category curve has step-down unit slopes $v_{ta}(0) \ge v_{ta}(1) \ge \dots$. Because step-down curves are built from straight segments, they plug directly into a fast **Linear Program** solved at every time step.
2. **Keeping Slopes Stepping Down:** Raw simulation updates can accidentally make the 3rd unit look worth more than the 2nd. Powell compares three clean-up rules—**CAVE** (shrinking-range slope updates), **Leveling** (parameter-free slope flattening), and **SPAR** (nearest valid curve)—finding CAVE and Leveling fast and reliable in practice (Page 66).
3. **Cutting-Plane Bounds with Anchoring (Pages 174–185):** Multi-stage cutting-plane planning (Stochastic Dual Dynamic Programming, Pereira 1991) builds joint value bounds across all categories using forward runs and backward dual passes. Adding **Asamov-Powell anchoring** (penalizing jumps far from the previous stock level) tightens the lower bound at almost no extra cost, while step-down curves often converge faster on large multi-battery and fleet problems (Pages 184–185).

## Why Railroads, Blood Banks, and Power Grids Run Step-Down Linear Solvers

- **Theory:** Using diminishing marginal value turns an exploding backward table over multi-unit stocks into a fast sequence of standard linear solvers.
- **Research Labs:** Step-down curves and anchored cutting planes scale to hundreds of time steps and thousands of stock categories on ordinary CPUs, without needing GPU hardware.
- **Real Operations:** Freight railroads (Norfolk Southern), blood banks, and hydro-thermal power grids use linear-solver step-down curves because every move must obey strict flow-conservation rules.
- **Verified Outcome (`waiting_or_movement`):** In `lab11_vector_resource_allocation_and_piecewise_vfas`, step-down curves learned O-negative unit values from **20.54** (1st unit) down to **4.0** (4th unit), cutting blood shortage cost from **146.95** to **133.0** and total cost from **155.31** to **148.96**.

## Verified Sources for Multi-Unit Allocation and Step-Down Value Curves
- **Primary Course Source 1 (Blood Management):** `raw-material/auto-ingested/orf-411-lecture-notes-fall-2018-second-half.txt`
  - `sha256`: `ae49dcc0d08a79f77a19cc8e221b4b139e160125fd3d05a1598a2e6c83c4d902`
  - `inspection_scope`: `selected_sections_read` (Pages 182–208 / Lines 2398–2600, Blood Management Problem)
- **Primary Course Source 2 (Convex ADP & SDDP):** `raw-material/auto-ingested/orf-544-week-11-approximate-dynamic-prograrmming-monotonicity-an.txt`
  - `sha256`: `5f5601774b6572332fdd5cd0067a584f4da8c1e74e7dcd43e26222635e2f9fc2`
  - `inspection_scope`: `selected_sections_read` (Pages 60–77 & 174–185 / Lines 740–950 & 2436–2565, Step-Down Value Curves & Cutting-Plane Bounds)
- **Frontier Synthesis Anchor:** `raw-material/frontier-sources/rlso-20-chapter-architecture-and-convex-adp.md`
  - `sha256`: `199b073eb66072e137a278a1ead41df0cb6f047e2c8feaada73751fff9130ae4`
  - `inspection_scope`: `complete_source_read`
