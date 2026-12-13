# Princeton Warren Powell — Sequential Decision Analytics (`warrenpowell.org`)

First-principles **Signal-Desk OS** research repository synthesizing all five courses and seminars on [warrenpowell.org/teaching-courses/](https://warrenpowell.org/teaching-courses/) (Framing Decision Problems, SDAM / ORF 411, RLSO / ORF 544, Optimal Learning, and MATO), triangulated across **Academia**, **Industrial Research Labs**, and **Industry Production**.

- **GitHub Repository:** https://github.com/mehtama1234/princeton-warren-powell-sda-concepts-research
- **NotebookLM Google Drive Folder:** https://drive.google.com/drive/folders/1ombTRnwr6FwAHoxILgpO-Dp77a2Vx11y
- **Primary Sources Ingested:** 17 course/textbook PDFs (~3,280 pages, SHA-256 pinned in `raw-material/auto-ingested/index.json`) + 6 frontier scan briefs (`raw-material/frontier-sources/index.json`)
- **Active Learning Workbench:** `site/learn.html`
- **NotebookLM Kit:** 36 files in `data/exports/notebooklm/` (12 clean writeups, 12 NotebookLM sources, 12 podcast prompts)

---

## 12 Thematic Pillars & Verification Status

| # | Theme | Fundamental Limit | MML Gate | Zero-GPU Lab |
|---|---|---|---|---|
| 01 | Problem Framing & Expertise Filtering | `information` | `draft_awaiting_meaning_review` (Validated) | `labs/lab01_problem_framing_and_expertise_filtering.py` (PASS) |
| 02 | Universal Modeling Framework (5 Elements) | `boundary_constraint` | `draft_awaiting_meaning_review` (Validated) | `labs/lab02_universal_modeling_framework_five_elements.py` (PASS) |
| 03 | Twelve Uncertainty Classes & Exogenous Info | `sample_support` | `draft_awaiting_meaning_review` (Validated) | `labs/lab03_twelve_uncertainty_classes_and_exogenous_info.py` (PASS) |
| 04 | Policy Function Approximations (PFAs) & Search | `feedback_or_delay` | `draft_awaiting_meaning_review` (Validated) | `labs/lab04_policy_function_approximations_and_policy_search.py` (PASS) |
| 05 | Parametric Cost Function Approximations (CFAs) | `incentive_or_proxy_gap` | `draft_awaiting_meaning_review` (Validated) | `labs/lab05_parametric_cost_function_approximations.py` (PASS) |
| 06 | Value Function Approximations (VFAs) & ADP | `waiting_or_movement` | `draft_awaiting_meaning_review` (Validated) | `labs/lab06_value_function_approximations_and_adp.py` (PASS) |
| 07 | Direct Lookahead Approximations (DLAs) & MPC | `boundary_constraint` | `draft_awaiting_meaning_review` (Validated) | `labs/lab07_direct_lookahead_and_rolling_forecasts.py` (PASS) |
| 08 | Optimal Learning & Knowledge Gradient | `information` | `draft_awaiting_meaning_review` (Validated) | `labs/lab08_optimal_learning_and_knowledge_gradient.py` (PASS) |
| 09 | Hybrid Policies & 5-Regime Benchmark | `incentive_or_proxy_gap` | `draft_awaiting_meaning_review` (Validated) | `labs/lab09_hybrid_policies_and_five_regime_benchmark.py` (PASS) |
| 10 | Multiagent UMF & Partial Observability (vs. POMDPs) | `information` | `draft_awaiting_meaning_review` (Validated) | `labs/lab10_multiagent_umf_and_partial_observability.py` (PASS) |
| 11 | Vector Resource Allocation & Piecewise-Linear VFAs | `waiting_or_movement` | `draft_awaiting_meaning_review` (Validated) | `labs/lab11_vector_resource_allocation_and_piecewise_vfas.py` (PASS) |
| 12 | Stepsizes & Nonconvex Policy Tuning | `feedback_or_delay` | `draft_awaiting_meaning_review` (Validated) | `labs/lab12_stepsizes_and_nonconvex_policy_tuning.py` (PASS) |

## Local Verification
```bash
for f in mml/*.json; do python3 ../frontier-signal-atlas/engine/why_ladder.py validate "$f"; done
python3 labs/run_all_labs.py
```
