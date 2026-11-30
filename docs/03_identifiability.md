# 3. Identifiability: cost profiles and synthetic recovery

**Question.** Which rates can be interpreted? (structural and practical identifiability; Bellman and Åström 1970; Raue et al. 2009)

**Cost profiles.** Each rate is fixed on a grid while the others are re-estimated. A flat profile means the data do not distinguish its values. For a progression rate, the test of $p_j=0$ uses $\Delta\chi^2$ against the operational threshold 3.84.

**Synthetic recovery without progression.** For each cancer, the generator is the best fit to the data with $p_1=p_2=p_3=0$, so that synthetic series look as much as possible like the real ones but no patient changes grade. Noise is generated as in the bootstrap. In each of 50 series per cancer the full model is fitted, and we count how often the test accepts progression that does not exist. A rate is interpretable only when both checks agree.

**Supporting checks.** Observability rank (and Popov-Belevitch-Hautus test) of each cohort, Fisher information, and the comparison of the cohort model (12 series) with the severity model (3 totals), which measures what is lost by aggregation.

**In the paper.** Sections 5.1 and 6 (Identifiability), Tables on profiles and information criteria.
**Notebook.** `N03_identifiability.ipynb`: profile of $p_3$ on synthetic series with and without progression.
