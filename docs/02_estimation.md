# 2. Estimation: variance-weighted least squares with Kaplan-Meier regularisation (cost P1b)

**What it does.** Estimates the 13 rates from the 12 monthly series of a cancer (3 per cohort) and the Kaplan-Meier curve of each cohort.

**Series in the cost.** Deaths enter as they are. The two stocks (under treatment, in remission) enter as monthly increments, so that an error made once is not charged again in every later month.

**Natural variance.** Each patient who entered cohort $i$ $a$ months ago is an independent Bernoulli draw in month $t$, with probabilities $q_{i,s}(a;\theta)$ from the model's impulse response:

$$V_{i,s}(t;\theta)=\sum_{a\ge0}u_i(t-a)\,q_{i,s}(a;\theta)\,[1-q_{i,s}(a;\theta)],\quad s\in\{O,A,R\}$$

bounded below by 1. Deaths, rare and well measured, weigh much more per unit than stocks.

**Cost.**

$$\hat\theta=\arg\min_{0\le\theta\le0.3}\sum_{i,s,t}\frac{[\hat{\tilde y}_{i,s}(t;\theta)-\tilde y_{i,s}(t)]^2}{\phi_s V_{i,s}(t;\tilde\theta)}+\lambda_{KM}\sum_{i=1}^4\sum_{\tau=1}^{60}\left[\frac{S_i(\tau;\theta)-\hat S^{KM}_i(\tau)}{\sigma^{GW}_i(\tau)}\right]^2$$

$\phi_s$ is the Pearson dispersion of each series type, common to the four cohorts. $\sigma^{GW}$ is Greenwood's standard error. With $\lambda_{KM}=1$ the Kaplan-Meier curve would count as independent data, counting the same patients twice; $\lambda_{KM}=0.1$ makes it a regulariser.

**Choice of $\lambda_{KM}$.** Compared 0, 0.1 and 1. The largest distance between model and Kaplan-Meier $S(60)$ across cohorts goes from 1.7–4.1 points ($\lambda_{KM}=0$) to 0.6–1.7 (0.1) and 0.4–1.1 (1), depending on the cancer; 0.1 does not worsen out-of-sample death forecasts.

**Algorithm.** Iteratively reweighted least squares: $V$ and $\phi$ fixed at the previous estimate, solve with a bounded trust-region-reflective method, update $V$ and $\phi$; 4 cycles. The first cycle starts from 20 random points uniform in [0.001, 0.05] per month and keeps the lowest cost.

**In the paper.** Section 4 (Estimation).
**Notebook.** `N02_estimation.ipynb`: fit synthetic series with known rates and compare; optionally fit the aggregated real series of one cancer.
