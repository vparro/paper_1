# 7. Survival recovered from the series by deconvolution (naive reference)

Used only as a naive forecasting reference in the temporal validation; it does not enter the estimation.

Monthly deaths are the convolution of entries with the death density. The monthly hazard $h_i(\tau)$ is recovered by deconvolution, with piecewise-constant hazard on time bands (limits at 0, 3, 6, 12, 18, 24, 36, 48, 60, 84, 120 and 180 months) and Poisson maximum likelihood penalised by the difference between neighbouring bands. Survival is $S(\tau)=\prod_{k<\tau}[1-h(k)]$.

**Notebook.** `N07_deconvolution.ipynb`: recover a known survival curve from synthetic series.
