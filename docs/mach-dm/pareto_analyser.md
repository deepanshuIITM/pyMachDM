
## **ParetoAnalyzer**

The `ParetoAnalyzer` class is used for generating and analyzing Pareto-optimal solutions for a given multi-objective optimization problem. It provides an interface for configuring the optimization algorithm and its associated parameters, allowing users to generate Pareto-front data for subsequent analysis and machine-based decision-making.

The class can also accept an existing dataset, allowing users to work with previously generated solutions instead of generating new data.

### 📝 **Class Signature**

```python
class ParetoAnalyzer(
    problem: Any,
    data: Any | None = None,
    algo: str = "nsga2",
    das_danis_parts: Any | None = None,
    pop_size: int = 100,
    n_gen: int = 200,
    seed: int = 1
)
```

### 📥 Input Parameters

🎯 **Problem and Data Parameters**

| Parameter | Type | Default | Description |
|---|---|---:|---|
| `problem` | `Any` | Required | Multi-objective optimization problem for which Pareto-optimal solutions are to be generated or analyzed. |
| `data` | `Any \| None` | `None` | Existing dataset of solutions. If provided, it can be used for Pareto analysis instead of generating a new dataset. |

⚙️ **Optimization Parameters**

| Parameter | Type | Default | Description |
|---|---|---:|---|
| `algo` | `str` | `"nsga2"` | Multi-objective optimization algorithm used for data generation. |
| `das_danis_parts` | `Any \| None` | `None` | Number of partitions used for generating Das–Dennis reference directions, where applicable. |
| `pop_size` | `int` | `100` | Population size used by the optimization algorithm. |
| `n_gen` | `int` | `200` | Number of generations used during optimization. |
| `seed` | `int` | `1` | Random seed used to control stochastic operations and improve reproducibility. |

### 🚀 **Creating an Object**

The following example illustrates how to initialize `ParetoAnalyzer` for generating Pareto-optimal data:

```python
from pymachdm import ParetoAnalyzer

pareto_analyzer = ParetoAnalyzer(
    problem=problem,
    algo="nsga2",
    pop_size=100,
    n_gen=200,
    seed=1
)
```

For problems where reference directions are required, the `das_danis_parts` parameter can be specified:

```python
pareto_analyzer = ParetoAnalyzer(
    problem=problem,
    algo="nsga3",
    das_danis_parts=7,
    pop_size=100,
    n_gen=200,
    seed=1
)
```

Alternatively, an existing dataset can be supplied through the `data` parameter:

```python
pareto_analyzer = ParetoAnalyzer(
    problem=problem,
    data=data
)
```

### 📊 **Data Generation**

The `ParetoAnalyzer` class provides the configuration for generating or analyzing Pareto-optimal solution data. The generated data can subsequently be used in Machine-DM experiments.

The typical workflow is:

1. Define the multi-objective optimization problem.
2. Initialize `ParetoAnalyzer` with the desired optimization algorithm and parameters.
3. Generate Pareto-optimal solution data.
4. Use the resulting data for subsequent Machine-DM analysis.

### 💡 **Notes**

- `algo="nsga2"` selects NSGA-II as the default optimization algorithm.
- The `das_danis_parts` parameter is relevant when using an algorithm that requires Das–Dennis reference directions.
- The `data` parameter allows previously generated data to be supplied.
- The population size, number of generations, and random seed can be adjusted to suit the optimization problem.

**Note:** The constructor signature specifies the initialization parameters only. The exact method used to execute data generation, the expected structure of `data`, and the format of the generated outputs should be documented using the corresponding class methods.

## **Classes and Parameters**

The `classification()` method of the `ParetoAnalyzer` class performs objective classification based on the supplied objective vectors and preference-related parameters. It returns three arrays containing the classification results.

### 📝 **Method Signature**

```python
classification(
    f,
    ref_point,
    Delta,
    Alpha
) -> tuple[NDArray[float64], NDArray[float64], NDArray[float64]]
```

### 📥 **Input Parameters**

| Parameter | Type | Description |
|---|---|---|
| `f` | `Any` | Objective vector or objective data to be classified. |
| `ref_point` | `Any` | Reference point used for the classification procedure. |
| `Delta` | `Any` | Preference-related parameter controlling the classification tolerance or relaxation. |
| `Alpha` | `Any` | Additional preference-related parameter used in the classification procedure. |

### 🚀 **Calling the Method**

The `classification()` method can be called using an initialized `ParetoAnalyzer` object:

```python
Class, V, param = pareto_analyzer.classification(
    f=F,
    ref_point=ref_point,
    Delta=0.1,
    Alpha=0.1
)
```

Here, `F` represents the objective data supplied for classification.

### 📤 **Return Values**

The method returns three NumPy arrays:

| Output | Type | Description |
|---|---|---|
| `Class` | `NDArray[float64]` | Objective classification results. |
| `V` | `NDArray[float64]` | Auxiliary values calculated during the classification procedure. |
| `param` | `NDArray[float64]` | Parameter values associated with the classification results. |

The three returned arrays can be used in subsequent Machine-DM data preparation and model-training procedures.

**Note:** The precise mathematical interpretation and array dimensions of `V` and `param` depend on the method implementation.