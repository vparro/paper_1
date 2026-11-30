# 6. Temporal validation with rolling origin

**Question.** Does the model forecast the following years? This is the main out-of-sample evidence, since Kaplan-Meier enters the cost and agreement with it is not independent validation.

**Design.** Fitting windows of 24, 36, 60, 96 and 120 months; forecast origins every 24 months; horizons of 12, 36 and 60 months. In each window, the Kaplan-Meier curve in the cost uses only information available up to the origin; fits start from 3 random points. Future entries are taken as known.

**Error.** Weighted absolute percentage error over the horizon, $E=\sum_t|y(t)-\hat y(t)|/\sum_t y(t)$.

**References.**
- *Naive:* seasonal persistence (repeat the last observed year) and convolution of future entries with the survival recovered from the window's series by deconvolution ([page 7](07_deconvolution.md)).
- *Noise floor:* the WAPE a correct model would have from natural variability alone, computed with the variance of the cost (2,000 negative binomial draws per forecast for deaths). A difference between methods counts only if it exceeds this band.

**In the paper.** Sections 5.4 and 6.
**Notebook.** `N06_validation.ipynb`: one window and origin on synthetic data, with both references and the noise floor.
