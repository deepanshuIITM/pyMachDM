# ⚙️ **Automatic Trade-off Computation**

This page documents the functions used for computing non-negative trade-off multipliers, associated parameters, and aspiration-level updates for automatic trade-off calculations.

## 🎯 **Compute Trade-off Multipliers ($\lambda_m$)**

- ***`compute_lambda`***

Computes non-negative trade-off multipliers \(\lambda\) satisfying the simplex constraints using a non-negative least-squares (NNLS) projection.

**Function Signature**

```python
def compute_lambda(
    problem: Any,
    point: Any
) -> tuple[float, float] | tuple[Any, NDArray[float64] | NDArray[complex128]]
```

**Arguments**

| Argument | Description |
|---|---|
| `problem` | Multi-objective optimization problem. |
| `point` | Point at which the trade-off multipliers are computed. |

**Mathematical Constraints**

The computed multipliers satisfy

\[
\lambda_i \geq 0,\qquad
\sum_i \lambda_i = 1.
\]

The computation uses an NNLS projection.

## 🔗 **Compute ($\lambda_m, \lambda_j$)**

- ***`compute_lambda_const`***

Computes non-negative multipliers for objectives and constraints by solving a constrained minimization problem.

**Function Signature**

```python
def compute_lambda_const(
    problem: Any,
    point: Any
) -> tuple[Any, NDArray[float64] | NDArray[complex128]]
```

**Arguments**

| Argument | Description |
|---|---|
| `problem` | Constrained multi-objective optimization problem. |
| `point` | Point at which the objective and constraint multipliers are computed. |

**Mathematical Formulation**

The function solves

\[
\begin{aligned}
\min_{\lambda}\quad & \|A\lambda\| \\
\text{subject to}\quad
& \lambda \geq 0,\\
& \sum_i \lambda_i = 1,
\end{aligned}
\]

where

\[
A = [J_{\mathrm{obj}}; J_{\mathrm{con}}]^T
\]

is the transpose of the stacked objective and constraint Jacobian matrix.

## 🧮 **Compute \(\varepsilon_i, i \in I^{\geq}\)**

- ***`param_i4`***

Computes parameters used in the automatic trade-off procedure.

**Function Signature**

```python
def param_i4(
    i1: Any,
    i2: Any,
    i4: Any,
    fh: Any,
    fh1: Any,
    ideal_point: Any,
    lamb: Any
) -> Any
```

**Arguments**

| Argument | Description |
|---|---|
| `i1` | Index of objective class 1. |
| `i2` | Index of objective class 2. |
| `i4` | Index of objective class 4. |
| `fh` | Current point. |
| `fh1` | Additional input point used in the parameter computation. |
| `ideal_point` | Ideal point of the multi-objective optimization problem. |
| `lamb` | Non-negative trade-off multiplier vector. |

**Returns**

The function returns the computed parameter value.

## 📐 **Aspiration-Level Update**

The automatic trade-off procedure updates the aspiration level \(\varepsilon_i\) of each objective according to

\[
\varepsilon_i^{h+1}
=
f_i(\mathbf{x}^h)
+
\frac{1}{N(\lambda_i^h+\rho)w_i^h}
\sum_{j\in I^<}
(\lambda_j^h+\rho)w_j^h
\left(
f_i(\mathbf{x}^h)-\varepsilon_i^{h+1}
\right).
\]

where:

| Symbol | Description |
|---|---|
| \(\varepsilon_i^{h+1}\) | Updated aspiration level for objective \(i\) at iteration \(h+1\). |
| \(f_i(\mathbf{x}^h)\) | Value of objective \(i\) at the current solution \(\mathbf{x}^h\). |
| \(\lambda_i^h\) | Trade-off multiplier associated with objective \(i\) at iteration \(h\). |
| \(\rho\) | Regularization parameter added to the trade-off multipliers. |
| \(w_i^h\) | Weight associated with objective \(i\) at iteration \(h\). |
| \(N\) | Number of objectives considered in the update. |
| \(I^<\) | Set of objectives classified as requiring improvement. |
| \(h\) | Current iteration index. |

The update accounts for the relative contributions of the objectives in \(I^<\), weighted by their trade-off multipliers and objective weights. It determines the aspiration levels used in the subsequent iteration of the interactive decision-making procedure.

**Mathematical note:** The expression is implicit in \(\varepsilon_i^{h+1}\), because the updated aspiration level appears on both sides. Its numerical evaluation must therefore account for this dependence.