# **Benchmarking iMCDM Methods**

The `MachDM_iMCDM` class provides the interface for conducting **Machine-DM-assisted interactive multi-criteria decision-making (iMCDM)**. It combines a trained or configured Machine-DM model with an interactive optimization procedure to iteratively identify preferred solutions based on the decision-maker's preferences.

The class allows users to specify the optimization problem, an optional symmetric problem representation, the Machine-DM object, the initial decision vector, and the parameters controlling the interactive optimization process.

## 📝 **Class Signature**

```python
class MachDM_iMCDM(
    problem: Any | None = None,
    sym_problem: Any | None = None,
    machdm: Any | None = None,
    x_Start: Any | None = None,
    n_iter: int = 10,
    ga_pop: int = 100,
    ga_gen: int = 200,
    n_int_sol: int = 1,
    RNG: int = 42
)
```

## 📥 **Input Parameters**

🎯 **Problem and Model Parameters**

| Parameter | Type | Default | Description |
|---|---|---:|---|
| `problem` | `Any \| None` | `None` | Multi-objective optimization problem on which the interactive decision-making procedure is performed. |
| `sym_problem` | `Any \| None` | `None` | Symmetric problem representation supplied to the interactive procedure, when required. |
| `machdm` | `Any \| None` | `None` | Machine-DM object containing the machine-learning models and associated configuration used to support interactive decision-making. |
| `x_Start` | `Any \| None` | `None` | Initial decision vector from which the interactive optimization process begins. |

⚙️ Interactive Optimization Parameters

| Parameter | Type | Default | Description |
|---|---|---:|---|
| `n_iter` | `int` | `10` | Number of interactive decision-making iterations. |
| `ga_pop` | `int` | `100` | Population size used by the genetic algorithm in each optimization run. |
| `ga_gen` | `int` | `200` | Number of generations used by the genetic algorithm in each optimization run. |
| `n_int_sol` | `int` | `1` | Number of intermediate solutions generated or considered during an interactive iteration. |

🔢 Reproducibility Parameter

| Parameter | Type | Default | Description |
|---|---|---:|---|
| `RNG` | `int` | `42` | Random seed used to control stochastic operations and improve reproducibility. |

## 🚀 **Creating an Object**

The following example illustrates how to initialize the interactive decision-making procedure:

```python
from pymachdm import MachDM_iMCDM

interactive_dm = MachDM_iMCDM(
    problem=problem,
    sym_problem=sym_problem,
    machdm=machdm,
    x_Start=x_Start,
    n_iter=10,
    ga_pop=100,
    ga_gen=200,
    n_int_sol=1,
    RNG=42
)
```

The `problem` and `machdm` objects provide the optimization problem and machine-based decision-making model, respectively. The `x_Start` parameter specifies the initial decision vector, while the remaining parameters control the interactive optimization process.

## 💡 **Notes**

- The `machd m` parameter should refer to the configured Machine-DM object used in the interactive procedure.
- The `x_Start` parameter defines the starting point in the decision space.
- Increasing `n_iter` allows more interactive decision-making iterations.
- The `ga_pop` and `ga_gen` parameters control the computational effort allocated to the genetic algorithm.
- The `n_int_sol` parameter controls the number of intermediate solutions considered.

**Note:** The constructor signature specifies the initialization parameters. The exact execution method and output structure should be documented using the corresponding class methods.