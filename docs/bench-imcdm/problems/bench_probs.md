# 🧩 **Problem Information**

This page provides information about the optimization problem considered in a Machine-DM experiment, including its Python problem class, symbolic mathematical representation, and starting point.

## 📌 **Problem Class**

The optimization problem is defined using its corresponding Python problem class.

```python
class ProblemName()
```

- **Parameters**

| Parameter | Type | Description |
|---|---|---|
| `n_var` | `int` | Number of decision variables. |
| `n_obj` | `int` | Number of objectives. |
| `n_ieq_constr` | `int` | Number of inequality constraints. |
| `n_eq_constr` | `int` | Number of equality constraints. |
| `xl` | `np.array`, `float`, or `int` | Lower bounds of the decision variables. If a scalar is provided, the same lower bound is applied to all variables. |
| `xu` | `np.array`, `float`, or `int` | Upper bounds of the decision variables. If a scalar is provided, the same upper bound is applied to all variables. |
| `vtype` | `type` | Variable type, used as a type hint. |

## 📐 **Symbolic Problem Representation**

The selected optimization problem is represented mathematically as

\[
\begin{aligned}
\min_{\mathbf{x}}\quad
& \mathbf{F}(\mathbf{x})
=
\left(f_1(\mathbf{x}),f_2(\mathbf{x}),\ldots,f_M(\mathbf{x})\right)\\
\text{subject to}\quad
& g_j(\mathbf{x})\leq 0,
\quad j=1,\ldots,n_{\mathrm{ieq}},\\
& h_k(\mathbf{x})=0,
\quad k=1,\ldots,n_{\mathrm{eq}},\\
& \mathbf{x}^{L}\leq\mathbf{x}\leq\mathbf{x}^{U},
\end{aligned}
\]

where:

- \(\mathbf{x}\) is the decision vector.
- \(M\) is the number of objectives.
- \(f_i(\mathbf{x})\) is the \(i\)-th objective function.
- \(g_j(\mathbf{x})\) represents the inequality constraints.
- \(h_k(\mathbf{x})\) represents the equality constraints.
- \(\mathbf{x}^{L}\) and \(\mathbf{x}^{U}\) denote the lower and upper bounds, respectively.

The specific objective functions and constraints depend on the selected benchmark problem.

### 💻 **Example: OSY Two-Objective Problem**

The following example illustrates the implementation of the OSY problem using two Python classes:

1. `OSY_2Obj`: Defines the optimization problem for `pymoo`, including its objectives, inequality constraints, and variable bounds.
2. `Symbolic_OSY_2Obj`: Provides a symbolic representation of the objective functions for evaluating a decision vector.

**1. Optimization problem class**

```python
class OSY_2Obj(ElementwiseProblem):

    def __init__(self):
        super().__init__(
            n_var=6,
            n_obj=2,
            n_ieq_constr=6,
            xl=np.array([0, 0, 1, 0, 1, 0]),
            xu=np.array([10, 10, 5, 6, 5, 10])
        )

    def _evaluate(self, x, out, *args, **kwargs):

        f1 = -(25*(x[0]-2)**2 + (x[1]-2)**2 +
               (x[2]-1)**2 + (x[3]-4)**2 + (x[4]-1)**2)

        f2 = (x[0]**2 + x[1]**2 + x[2]**2 +
              x[3]**2 + x[4]**2 + x[5]**2)

        g1 = (x[0] + x[1] - 2) / 2
        g2 = (6 - x[0] - x[1]) / 6
        g3 = (2 - x[1] + x[0]) / 2
        g4 = (2 - x[0] + 3*x[1]) / 2
        g5 = (4 - (x[2]-3)**2 - x[3]) / 4
        g6 = ((x[4]-3)**2 + x[5] - 4) / 4

        out["F"] = [f1, f2]
        out["G"] = [-g1, -g2, -g3, -g4, -g5, -g6]
```

**2. Symbolic problem class**

```python
class Symbolic_OSY_2Obj:

    def __init__(self):
        self.n_var = 6
        self.n_obj = 2

    def evaluate_symbolic(self, x):

        f1 = -(25*(x[0]-2)**2 + (x[1]-2)**2 +
               (x[2]-1)**2 + (x[3]-4)**2 + (x[4]-1)**2)

        f2 = (x[0]**2 + x[1]**2 + x[2]**2 +
              x[3]**2 + x[4]**2 + x[5]**2)

        g1 = (x[0] + x[1] - 2) / 2
        g2 = (6 - x[0] - x[1]) / 6
        g3 = (2 - x[1] + x[0]) / 2
        g4 = (2 - x[0] + 3*x[1]) / 2
        g5 = (4 - (x[2]-3)**2 - x[3]) / 4
        g6 = ((x[4]-3)**2 + x[5] - 4) / 4

        return [f1, f2]
```

For the OSY problem, the objective functions are

\[
\begin{aligned}
f_1(\mathbf{x})={}&-
\left[
25(x_1-2)^2+(x_2-2)^2+(x_3-1)^2\right.\\
&\left.\qquad +(x_4-4)^2+(x_5-1)^2
\right],\\
f_2(\mathbf{x})={}&
\sum_{i=1}^{6}x_i^2.
\end{aligned}
\]

The six inequality constraints are

\[
\begin{aligned}
g_1(\mathbf{x})&=\frac{x_1+x_2-2}{2},\\
g_2(\mathbf{x})&=\frac{6-x_1-x_2}{6},\\
g_3(\mathbf{x})&=\frac{2-x_2+x_1}{2},\\
g_4(\mathbf{x})&=\frac{2-x_1+3x_2}{2},\\
g_5(\mathbf{x})&=\frac{4-(x_3-3)^2-x_4}{4},\\
g_6(\mathbf{x})&=\frac{(x_5-3)^2+x_6-4}{4}.
\end{aligned}
\]

The feasible region is defined by

\[
g_j(\mathbf{x})\geq0,\qquad j=1,\ldots,6,
\]

which is equivalent to the `pymoo` constraint convention because the optimization class assigns the negative of each expression to `out["G"]`.

The variable bounds are

\[
\begin{aligned}
0&\leq x_1,x_2\leq10,\\
1&\leq x_3\leq5,\\
0&\leq x_4\leq6,\\
1&\leq x_5\leq5,\\
0&\leq x_6\leq10.
\end{aligned}
\]

**Important:** The current `Symbolic_OSY_2Obj.evaluate_symbolic()` method returns only the two objective values. Although it calculates the six constraint expressions internally, it does not return them.

## 🚀 Starting Point

The starting point specifies the initial decision vector used to initiate the Machine-DM procedure.

\[
\mathbf{x}^{0} =
[x_1^0,x_2^0,\ldots,x_{n_{\mathrm{var}}}^0]^T
\]

The starting point must satisfy the decision-variable bounds of the selected optimization problem.