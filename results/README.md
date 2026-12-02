# Results (aggregated only)

Pre-computed outputs of the cluster runs behind the tables of the paper. No patient-level data and no registry series are included.


| Folder | Content |
|---|---|
| `B7/analiseB7.json` | B7 (P1b, λ_KM = 0, 0.1, 1): S(60), distance to KM, temporal validation (median WAPE over windows). Bootstrap, bias and coverage of B7 are NOT valid (wrong KM in the replicas, fixed in B8). |
| `B8/anaB8_<variant>.json`, `B8/tabelas_B8.md` | B8: S(60) with 95% percentile CI (500 replicas), bias (50 synthetic series), coverage (100 series), sensitivities, validation. |
| `R14/` | ME/MG vs MC per cancer (λ_KM = 0 and 0.1). |
| `B8_bootstrap_check/` | Logs of the 30/11 check of the cervix bootstrap shift. |

