# Causal AI for Counterfactual Decision Intelligence

Estimate which subscribers renew **because of** a retention offer (uplift), then choose whom to contact under a 20% budget.

## Setup (Step 1)
```bash
mkdir causal-retention-decision && cd causal-retention-decision     # (already done if you unzipped)
python -m venv venv
source venv/bin/activate            # Windows: venv\Scripts\activate
pip install -r requirements.txt
python test_env.py                  # every import must say OK
```

## Run everything (fixed seed 42)
```bash
python run_all.py
```
Or step by step: `python -m src.generate_data`, `src.dag`, `src.eda_overlap`, `src.ate`, `src.hte`, `src.evaluate`, `src.make_report`.
Total run time is about 3 minutes.

## Layout
| path | what |
|---|---|
| `src/config.py` | seeds, column roles, margin / cost / budget, overlap thresholds |
| `src/generate_data.py` | simulator + data dictionary (`data/*.csv`, `docs/data_dictionary.md`) |
| `src/dag.py`, `docs/causal_assumptions.md` | causal diagram and assumptions |
| `src/eda_overlap.py` | raw comparison, propensity overlap, thin-cell flags |
| `src/ate.py` | cross-fitted doubly robust ATE vs unadjusted vs truth |
| `src/learners.py`, `src/hte.py` | T-learner, DR-learner, EconML causal forest (if installed); profiles |
| `src/policy.py` | expected value, 20% budget selection, manual-review routing |
| `src/evaluate.py` | policy comparison over 10 seeds + cost/budget sensitivity |
| `src/make_report.py` | builds `reports/final_report.md` |
| `outputs/decision_export.csv` | subscriber_id, estimated_uplift, expected_incremental_value, recommended_action, decision_reason |
| `outputs/figures`, `outputs/tables` | all charts and result tables |
| `notebooks/walkthrough.ipynb` | short interactive tour of the same modules |

## Notes
* Scenarios: `main` (good overlap) and `weak_overlap` (near-deterministic historical policy for some profiles).
* `gt_*` columns are simulator truth, used only for scoring. `offer_opened` / `offer_redeemed` are post-decision and never used as features.
* If `econml` is installed the causal forest is added to the comparison automatically; otherwise the pipeline uses T-learner vs DR-learner.
