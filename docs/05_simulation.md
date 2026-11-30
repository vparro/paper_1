# 5. Simulation study (ADEMP)

Following Morris, White and Crowther (2019):

| | |
|---|---|
| **Aims** | Bias and precision of the estimates; coverage of the bootstrap intervals |
| **Data generation** | Series simulated by the cohort model with $\theta$ equal to the estimate from the data, the observed entries, and noise as in the bootstrap; Kaplan-Meier of each series = true model survival with Greenwood noise |
| **Estimands** | $S_i(12)$, $S_i(60)$, $S_i(120)$, the rates $\theta$, the fractions $g_i$ |
| **Methods** | The full estimation procedure from 3 random starting points, never the true value |
| **Performance** | Bias and RMSE in 50 series per cancer; coverage in 100 series per cancer, each with its own bootstrap (200 replicates) |

Two alternative noise generators are sensitivity analyses: z-score residuals rescaled by the natural deviation, and parametric Monte Carlo (negative binomial deaths, normal stock increments).

**In the paper.** Sections 5.3 and 6.
**Notebook.** `N05_simulation.ipynb`: bias on 10 synthetic series; full results read from `results/`.
