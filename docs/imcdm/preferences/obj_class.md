# **Objective Classes in Machine-DM**

## 🔻 **Objective Class $I^<$**

**Objective to be improved.** The current objective value is unsatisfactory, and the decision-maker expects a meaningful improvement in this objective.

## 🔽 **Objective Class $I^\leq$**

**Objective to reach an aspiration level.** The current objective value should be improved until it reaches the specified aspiration level $\bar{z}_i$.

## ➖ **Objective Class $I^=$**

**Objective to maintain.** The current objective value is satisfactory and should remain approximately unchanged.


![Objective Classification](<../../assets/images/Bench-iMCDM Background.png>){ width="400"}

**Fig.: Definition of Objectve Classes**


## 🔼  **Objective Class $I^\geq$**

**Objective allowed to deteriorate.** The current objective value is satisfactory, and a limited deterioration is acceptable to facilitate improvements in other objectives, within the specified tolerance $\epsilon_i$.

## 💎 **Objective Class $I^\diamond$**

**Unclassified or unrestricted objective.** No explicit preference is specified for this objective during the current decision-making iteration. Its value can change according to the optimization process. 

- **Note: We do not use Objective Class $I^\diamond$ in training ANNs** 