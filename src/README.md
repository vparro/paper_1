# Source code

Code that produced the B7 and B8 cluster runs of the paper. Code comments and variable names are in Portuguese, as run on the cluster; the model code is unchanged, only hard-coded paths in the analysis scripts were replaced by environment variables.

## Where each technique is

| Technique | File and function |
|---|---|
| Cohort model (MC), 4 stages, Q/R, registry rule at D months | `coorte.py`: `impulso`, `simula` |
| Cost P1b (increments, natural variance Σq(1−q), Pearson φ) + λ_KM · KM/Greenwood | `coorte.py`: `_res_p1b`, `_variancias`, `_pearson_phi`, `_estima_p1b` (`CUSTO=P1b LAMBDA_KM=0.1`) |
| Aggregate model (ME/MG: same model fitted to the 3 total series) vs MC (R14) | `analysis/r14.py` |
| Block bootstrap (12-month blocks, centred residuals) with Greenwood KM replicas | `coorte.py`: `residuos_bootstrap`, `blocos`, `serie_sintetica`, `reestima`, `bootstrap` (`KMREF=greenwood RESIDUO=centrado`) |
| Simulation study (ADEMP): bias and coverage | `coorte.py`: `cenarios`, `simulacao_vies`, `simulacao_cobertura` |
| Temporal validation, seasonal persistence and naive convolution | `coorte.py`: `validacao` |
| Survival recovered by deconvolution (naive reference) | `coorte.py`: `deconvolucao`, `recupera_sobrevida` |
| Noise floor of the deaths WAPE | `noise_floor.py` |
| Identifiability (W sweep, profiles) | `etapa_a.py` |
| Entry point, one task per call | `rodar.py` |
| Cluster submission (SLURM) and task lists for B8 | `cluster/` |
| Aggregation of the runs into tables | `analysis/analisaB7.py`, `analysis/anaB8.py` |
| Synthetic data with known rates | `synthetic.py` |

Main settings of the paper: `CUSTO=P1b LAMBDA_KM=0.1 REMISSAO=Q N_MESES=264 KEST=264 BLOCO_L=12 KMREF=greenwood RESIDUO=centrado`
(B8 variant `gw`). Variants: `RESIDUO=zscore` (`gw_z`), `RESIDUO=parametrico` (`gw_par`), `PROG=direto` (`dir`),
`KM_DIR=dados_km_ultinfo` (`ult`).

Known issues documented in the paper's review (see `results/B8_bootstrap_check/`):
- In `bootstrap()`, `dd.KMbase = None`, so the KM of each replica is centred on the observed KM while the series are
  centred on the fitted model. Where the model departs from the KM (cervix), the percentile interval is shifted;
  the bootstrap SD is not. Setting `dd.KMbase` to the model survival (as `simulacao_vies` does) removes the shift.
- The Greenwood KM replicas are clipped to [0, 1] but not projected to be non-increasing (no cumulative minimum).

## Quick test with synthetic data

```
cd src
N_MESES=264 python synthetic.py --cancer colo --out dados_sint --out_km dados_km_sint
KM_DIR=dados_km_sint CUSTO=P1b LAMBDA_KM=0.1 REMISSAO=Q N_MESES=264 KEST=264 \
  python rodar.py ajuste --cancer colo --dados dados_sint --saida res_sint --partidas 3
```

Check run on 02/12/2026: synthetic colorectal-like series (seed 1), `--partidas 3`, 25 s. S(60) recovered as
80.6 / 64.2 / 40.6 / 14.2% against the true 80.5 / 64.4 / 40.4 / 14.1%.

`results/B8_P24_km_replicas/`: count of non-monotone months in the Greenwood KM replicas of B8 and the cervix
sensitivity with a cumulative-minimum projection (no change in S(60) CI to 0.01 point).
