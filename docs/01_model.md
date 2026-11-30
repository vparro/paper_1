# 1. Cohort model (MC) and exact aggregation (MG)

**What it does.** Follows, month by month, the patients who entered the system at each clinical stage (EC1 to EC4) through latent severity grades $G_1$–$G_4$, a controlled-disease state $Q$ and the registered remission $R$. It produces the three monthly series the registry publishes for each cohort: deaths, patients under treatment and patients in remission.

**States.** Cohort $i$ (patients who entered at stage $i$) can be in grade $G_j$, $j \ge i$, with active disease; in $Q^{(i)}$ (disease controlled, still counted as under treatment because the registry's remission deadline $D$ has not passed); or in $R^{(i)}$. The structure is triangular: 10 disease states, 4 controlled and 4 remission states. The registry stores only the stage at entry, so a patient's cohort never changes; progression $G_j \to G_{j+1}$ is latent and estimated.

**Central assumption.** Disease evolution within a grade does not depend on the stage at entry: the 13 monthly rates are shared by the four cohorts.

**Equations.** With $z_{ij,t}$ the number of cohort-$i$ patients in $G_j$ at the end of month $t$:

$$z_{ij,t} = (1-\mu_j-p_j-r_j)\,z_{ij,t-1} + p_{j-1}\,z_{i,j-1,t-1} + \delta_{ij}\,u_i(t),\quad j \ge i$$

$$Q^{(i)}_t = (1-\mu_Q)\,Q^{(i)}_{t-1} + \sum_{j\ge i} r_j z_{ij,t-1} - g_i\,u_i(t-D)$$

$$R^{(i)}_t = (1-\mu_R)\,R^{(i)}_{t-1} + g_i\,u_i(t-D)$$

Outputs: $O_i(t)=\sum_{j\ge i}\mu_j z_{ij,t-1}+\mu_Q Q^{(i)}_{t-1}+\mu_R R^{(i)}_{t-1}$, $A_i(t)=\sum_{j\ge i} z_{ij,t}+Q^{(i)}_t$, $R_i(t)=R^{(i)}_t$.

**Remission rule Q.** $g_i$ is the value at $D$ of the impulse response of $Q^{(i)}$ to a unit entry in cohort $i$: only patients in the controlled state at $D$ months move to $R$. It is not a free parameter. The alternative rule S (all survivors move to $R$ at $D$, as in the registry's definition) is a sensitivity analysis. $D$ = 66 months (colorectal, cervix, lung) or 126 months (breast, prostate).

**Model survival.** $S_i(\tau;\theta)$ is the impulse response: the fraction still alive $\tau$ months after entry. This is the curve compared with Kaplan-Meier.

**Parameters.** $\theta=(p_1,p_2,p_3,\mu_1,\dots,\mu_4,r_1,\dots,r_4,\mu_Q,\mu_R)$, each in $[0, 0.3]$ per month, which guarantees no state loses more patients than it holds.

**Exact aggregation.** Summing cohort states with the same grade, $x_{j,t}=\sum_{i\le j} z_{ij,t}$, reproduces exactly the severity model (MG), because the transition matrix is shared and the equations are linear. The reverse is not an identity: rebuilding cohorts from MG needs the entries by stage. The proof, in matrix form, is Appendix A of the paper.

**In the paper.** Section 3 (Model), Figure 1, Appendix A.
**Notebook.** `N01_model.ipynb`: simulate cohorts from given rates and entries, check the aggregation identity numerically, plot $S_i(\tau)$.
