# Notebooks

One notebook per technique, in the order of the paper. All import `common.py`, which sets the paper's model settings (`CUSTO=P1b`, `LAMBDA_KM=0.1`, 264 months, Greenwood bootstrap) and generates the synthetic series on first use (`data/synthetic/`, seed 1, known rates).

| Notebook | Technique | Run time |
|---|---|---|
| [N01_model](N01_model.ipynb) | Cohort model and exact aggregation | seconds |
| [N02_estimation](N02_estimation.ipynb) | Cost P1b with Kaplan-Meier regularisation | ~20 s (first fit, then cached) |
| [N03_identifiability](N03_identifiability.ipynb) | Cost profiles of p1 and p3 | ~1 min |
| [N04_bootstrap](N04_bootstrap.ipynb) | Block bootstrap with Greenwood KM replicas (20 replicates) | ~1.5 min |
| [N05_simulation](N05_simulation.ipynb) | Simulation study: bias (5 series) | ~1.5 min |
| [N06_validation](N06_validation.ipynb) | Temporal validation, naive references, noise floor | ~4 min |
| [N07_deconvolution](N07_deconvolution.ipynb) | Survival by deconvolution (naive reference) | seconds |

Data source: `PAPER1_DATA=synthetic` (default) or `aggregated`; cancer: `PAPER1_CANCER=colo|colo_utero|mama|prost|pulm`. Each notebook ends, where relevant, with the pre-computed registry results from `results/`.
