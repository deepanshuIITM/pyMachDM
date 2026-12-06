# **Bounding Parameters**

The interactive MCDM procedures use bounding parameters to define the objective-space region of interest and represent the decision-maker's preferences. These parameters are categorized into **problem-specific parameters** and **human-defined parameters**.

## 📐 **Problem-specific Parameters**

These parameters characterize the objective space of the underlying multi-objective optimization problem.

- **Ideal Point: $\textbf{z}^*$**

The ideal point represents the best attainable value of each objective when optimized individually. It is defined as:

\[
\textbf{z}^* = (z_1^*, z_2^*, \ldots, z_M^*)
\]

where $z_i^*$ denotes the minimum attainable value of the $i$-th objective.

- **Nadir Point: $\textbf{z}^{\rm nad}$**

The nadir point represents the worst objective values among the Pareto-optimal solutions. It is expressed as:

\[
\textbf{z}^{\rm nad} =
(z_1^{\rm nad}, z_2^{\rm nad}, \ldots, z_M^{\rm nad})
\]

where $z_i^{\rm nad}$ denotes the worst value of the $i$-th objective within the Pareto-optimal objective space.

## 👤 **Human-defined Parameters**

These parameters are specified by the decision-maker to express preferences and control the acceptable ranges of objective values.

- **Relaxation Parameter: $\bar{z}$**

The relaxation parameter specifies the aspiration level for an objective that the decision-maker wishes to improve. It defines a target value that the optimization process should attempt to achieve.

- **Tightening Parameter: $\varepsilon$**

The tightening parameter specifies the acceptable deterioration in an objective that the decision-maker is willing to tolerate in exchange for improvements in other objectives. It controls the permissible deviation from the current objective value.