# 4. Uncertainty: block bootstrap with Greenwood noise on Kaplan-Meier

**Question.** How precise are the estimates obtained with the real data? (Künsch 1989; Lahiri 2003)

**Residuals.** Deaths: observed minus fitted. Stocks: difference between observed and fitted monthly increments. Each residual series is centred.

**Resampling.** Blocks of 12 months, always starting at the same calendar month, drawn with replacement; the same draw for all series and cohorts, which keeps seasonality, autocorrelation and cross-correlation. Synthetic deaths are fitted plus resampled residual (floored at 0); synthetic stocks accumulate the resampled increments. Entries stay fixed: intervals are conditional on the number of patients who entered.

**Kaplan-Meier of each replicate.** Because Kaplan-Meier enters the cost, each replicate needs its own curve:

$$\hat S^{KM*}_i(\tau)=\hat S^{KM}_i(\tau)\exp\Big(\sum_{k\le\tau}\varepsilon_k\sqrt{\Delta G_i(k)}\Big),\quad G_i(\tau)=\big[\sigma^{GW}_i(\tau)/\hat S^{KM}_i(\tau)\big]^2,\quad \varepsilon_k\sim N(0,1)$$

bounded to [0, 1].

**Intervals.** Each replicate is re-estimated from the point estimate with 2 reweighting cycles; 500 replicates per cancer; 95% interval from the 2.5% and 97.5% percentiles.

**In the paper.** Sections 5.2 and 6.
**Notebook.** `N04_bootstrap.ipynb`: 20 replicates on one synthetic cancer; full 500-replicate results read from `results/`.
