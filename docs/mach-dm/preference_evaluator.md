# 🎯 **Solution Comparison**

The preference evaluator metric, \(\mathcal{M}_{PE}\), is used to compare candidate solutions based on their consistency with the target preferences specified by the decision-maker (DM). The comparison considers two aspects:

1. **Inter-objective class comparison:** Evaluates how closely the objective classifications of a candidate solution match the target classifications.
2. **Intra-objective class comparison:** Evaluates how closely the candidate solution satisfies the aspiration and reservation bounds associated with its classified objectives.

The overall metric combines these two aspects into a single value. A lower \(\mathcal{M}_{PE}\) indicates a solution that better matches the target preferences.

## 🔹 **Inter-objective Class Comparison**

The first component evaluates the deviation of the objective classifications from the most preferred classification, represented by class 3. It is defined as

\[
\mathcal{M}_{PE}^{\mathrm{inter}}
=
\max_{m=1,\ldots,M}|3-I_m|,
\]

where:

- \(M\) is the number of objectives.
- \(I_m\in\{1,2,3,4\}\) denotes the preference class assigned to the \(m\)-th objective.
- Class 3 represents the target classification.

The absolute difference measures the deviation of each objective's classification from class 3. Taking the maximum identifies the largest classification deviation across all objectives.

Thus, \(\mathcal{M}_{PE}^{\mathrm{inter}}=0\) when all objectives belong to class 3. A larger value indicates that at least one objective has a classification farther from the target class.

## 🔹 **Intra-objective Class Comparison**

The second component evaluates how closely the candidate solution satisfies the numerical preference bounds associated with objectives classified as \(I^{\leq}\) and \(I^{\geq}\).

For objectives classified as \(I^{\leq}\), the DM specifies an aspiration bound \(\bar{z}_i\). The candidate solution is evaluated based on the normalized deviation of this bound from the target objective value.

Similarly, for objectives classified as \(I^{\geq}\), the DM specifies a reservation bound \(\varepsilon_j\). Its normalized deviation from the target objective value is also considered.

The intra-objective comparison is given by

\[
\mathcal{M}_{PE}^{\mathrm{intra}}
=
\max\left(
\left\{\bar{z}_i^n\mid i\in\mathbf{I}^{\leq}\right\}
\cup
\left\{\varepsilon_j^n\mid j\in\mathbf{I}^{\geq}\right\}
\right),
\]

where \(\mathbf{I}^{\leq}\) and \(\mathbf{I}^{\geq}\) denote the sets of objectives belonging to the corresponding preference classes.

The normalized quantities are calculated as

\[
\bar{z}_i^n
=
\frac{\bar{z}_i-f_i^T}{f_i^R-f_i^T},
\qquad
\varepsilon_j^n
=
\frac{f_j^T-\varepsilon_j}{f_j^T-f_j^*},
\]

where:

- \(f_i^T\) and \(f_j^T\) are the target objective values.
- \(f_i^R\) is the reference value associated with the aspiration bound.
- \(f_j^*\) is the ideal objective value.
- \(\bar{z}_i\) and \(\varepsilon_j\) are the aspiration and reservation bounds, respectively.

These expressions normalize the preference bounds relative to the target point, allowing deviations across different objectives to be compared on a common scale. The normalized values are assumed to lie in the interval \([0,1]\).

Taking the maximum identifies the largest normalized deviation among the considered preference bounds. A smaller value indicates that the bounds are closer to their corresponding target objective values.

## 🔹 **Overall Preference Evaluator Metric**

Combining the inter-objective and intra-objective comparisons gives the overall preference evaluator metric:

\[
\boxed{
\begin{aligned}
\mathcal{M}_{PE}
={}&
\max_{m=1,\ldots,M}|3-I_m|\\
&+
\max\left(
\left\{\bar{z}_i^n\mid i\in\mathbf{I}^{\leq}\right\}
\cup
\left\{\varepsilon_j^n\mid j\in\mathbf{I}^{\geq}\right\}
\right).
\end{aligned}
}
\]

The first term measures the maximum deviation of the objective classifications from class 3, whereas the second term measures the maximum normalized deviation of the associated aspiration and reservation bounds.

Consequently, the metric accounts for both the qualitative classification preferences and the quantitative preference bounds specified by the DM. Candidate solutions can be ranked according to their \(\mathcal{M}_{PE}\) values, with lower values indicating better agreement with the target preferences.

**Interpretation:** A candidate solution with all objectives classified as class 3 has zero inter-objective deviation. If it also has zero intra-objective deviation, then \(\mathcal{M}_{PE}=0\), representing an exact match with the target preference specification.