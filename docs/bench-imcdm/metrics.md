# 📊 **Performance Evaluation Metrics**

This page describes the performance evaluation metrics used to assess the quality and efficiency of Machine-DM across multiple independent experiments.

Let \(E\) denote the total number of independent experiments and \(M\) the number of objectives.

## 💬 **Number of DM Calls**

Let \(h_e\) be the number of decision-maker (DM) calls required to reach a solution close to the target in experiment \(e\). For \(E\) experiments, the average number of DM calls, \(h_E\), is defined as

\[
h_E = \frac{1}{E}\sum_{e=1}^{E}h_e.
\]

A smaller \(h_E\) indicates that fewer DM interactions are required to reach the target solution.

## 🎯 **Success Rate**

The success rate represents the proportion of experiments in which the target class is achieved. It is defined as

\[
\eta_E =
\frac{1}{E}\sum_{e=1}^{E}
\mathbb{1}\left(I_e^T \in \{I^=,I^{\geq}\}\right),
\qquad \eta_E\in[0,1],
\]

where \(I_e^T\) represents the final objective-class vector in experiment \(e\), and \(\mathbb{1}(\cdot)\) is the indicator function.

## 📐 **Deviation from Target Class**

In each independent experiment \(e\), the deviation from the ideal target class (\(I^=\), corresponding to Class 3) is computed using the absolute difference between each objective class and the ideal class. The deviation is normalized to the interval \([0,1]\).

The objective-class deviation, \(\phi_e\), for experiment \(e\) is calculated as

\[
\phi_e =
\frac{1}{2M}
\sum_{m=1}^{M}
\left|3-I_m^{T,e}\right|,
\qquad I_m^{T,e}\in\{1,2,3,4\}.
\]

Here, \(I_m^{T,e}\) denotes the class of objective \(m\) in the final preferred solution of experiment \(e\).

The average deviation across \(E\) experiments is

\[
\Phi_E =
\frac{1}{E}\sum_{e=1}^{E}\phi_e,
\qquad \Phi_E\in[0,1].
\]

A smaller \(\Phi_E\) indicates that the final preferred solutions are, on average, closer to the ideal target class.

## 🔢 **Number of Solution Evaluations**

The total number of solution evaluations across \(E\) experiments is estimated as

\[
N_{\mathrm{evl}}^E
=
Gen\times pop\times(h_E+1),
\]

where:

- \(Gen\) is the number of generations.
- \(pop\) is the population size of the real-coded genetic algorithm (RGA) used to solve the achievement scalarizing function (ASF) problem.
- \(h_E\) is the average number of DM calls.

An additional RGA run is included to account for the initial feasible starting point. Therefore, the total number of RGA runs is \(h_E+1\).

## 🧠 **Preference Evaluator Metric**

The Preference Evaluator metric, \(\mathcal{M}_{PE}\), measures the deviation of a preferred solution from the target preference specification. It is defined as

\[
\begin{aligned}
\mathcal{M}_{PE}
={}&
\max_{m=1,\ldots,M}|3-I_m|\\
&+
\max\left(
\left\{
\bar{z}_i^n,\ \forall i\in\boldsymbol{I}^{\leq}
\right\}
\cup
\left\{
\varepsilon_j^n,\ \forall j\in\boldsymbol{I}^{\geq}
\right\}
\right).
\end{aligned}
\tag{1}
\]

where \(I_m\in\{1,2,3,4\}\) represents the class of objective \(m\), corresponding to the classes \(\{I^{<},I^{\leq},I^=,I^{\geq}\}\).

The normalized quantities are computed as

\[
\bar{z}_i^n =
\frac{\bar{z}_i-f_i^T}{f_i^R-f_i^T},
\qquad
\varepsilon_j^n =
\frac{f_j^T-\varepsilon_j}{f_j^T-f_j^{*}},
\]

with

\[
\bar{z}_i^n,\varepsilon_j^n\in[0,1].
\]

Here:

- \(I_m\) denotes the class assigned to objective \(m\).
- \(\bar{z}_i\) denotes the aspiration level associated with objective \(i\) in Class \(I^{\leq}\).
- \(\varepsilon_j\) denotes the allowable deterioration level associated with objective \(j\) in Class \(I^{\geq}\).
- \(f_i^T\) and \(f_j^T\) denote the corresponding target objective values.
- \(f_i^R\) denotes the reference objective value used for normalizing the aspiration level.
- \(f_j^{*}\) denotes the ideal objective value used for normalizing the allowable deterioration.

The first term measures the maximum deviation of the objective classes from the ideal class (Class 3). The second term accounts for the maximum normalized deviation within Classes \(I^{\leq}\) and \(I^{\geq}\).

A smaller \(\mathcal{M}_{PE}\) indicates a solution closer to the target preference specification. This metric can therefore be used to rank and compare preferred (PO) solutions.