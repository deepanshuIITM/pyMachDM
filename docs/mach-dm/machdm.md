# **Machine-DM**

The `MachineDM` class provides the main interface for configuring and executing the **Machine-DM** framework. It combines multi-objective optimization with machine learning models to support machine-based decision-making in interactive multi-criteria decision-making (iMCDM).

The class allows users to specify the optimization problem, preference-related parameters, multi-objective optimization algorithm, and machine-learning configuration.

## 📝 **Class Signature**

```python
class MachineDM(
    problem: Any | None = None,
    Delta: float = 0.1,
    Alpha: float = 0.1,
    ref_point: Any | None = None,
    file_path: Any | None = None,
    MOO_algo: str = "nsga3",
    n_gen: int = 200,
    pop_size: int = 1000,
    parts: int = 7,
    epochs: int = 200,
    batch_size: int = 32,
    hidden_layers: Any | None = None,
    learn_rate: float = 0.001,
    l2_reg: float = 0.0001,
    RNG: int = 42
)
```

## 📥 **Input Parameters**

- 🎯 Problem and Preference Parameters

| Parameter | Type | Default | Description |
|---|---|---:|---|
| `problem` | `Any \| None` | `None` | Multi-objective optimization problem supplied to Machine-DM. |
| `Delta` | `float` | `0.1` | Preference-related parameter controlling the tolerance or relaxation associated with objective classification. |
| `Alpha` | `float` | `0.1` | Preference-related parameter used by the Machine-DM framework. |
| `ref_point` | `Any \| None` | `None` | Reference point supplied for the optimization or preference-learning procedure. |

- ⚙️ Optimization Parameters

| Parameter | Type | Default | Description |
|---|---|---:|---|
| `MOO_algo` | `str` | `"nsga3"` | Multi-objective optimization algorithm used to generate solutions. |
| `n_gen` | `int` | `200` | Number of generations used by the optimization algorithm. |
| `pop_size` | `int` | `1000` | Population size used during optimization. |
| `parts` | `int` | `7` | Number of partitions used in the reference-direction or population-generation configuration. |

- 🧠 Machine-Learning Parameters

| Parameter | Type | Default | Description |
|---|---|---:|---|
| `file_path` | `Any \| None` | `None` | Path to the file containing pre-trained model data or other required model resources. |
| `epochs` | `int` | `200` | Number of training epochs for the machine-learning models. |
| `batch_size` | `int` | `32` | Number of samples processed in each training batch. |
| `hidden_layers` | `Any \| None` | `None` | Configuration specifying the hidden-layer architecture of the neural network. |
| `learn_rate` | `float` | `0.001` | Learning rate used during neural-network training. |
| `l2_reg` | `float` | `0.0001` | L2 regularization coefficient used to control model complexity and reduce overfitting. |

- 🔢 Reproducibility Parameter

| Parameter | Type | Default | Description |
|---|---|---:|---|
| `RNG` | `int` | `42` | Random seed used to control stochastic operations and improve reproducibility. |

## 🚀 **Creating a Machine-DM Object**

The following example illustrates how to initialize a `MachineDM` object:

```python
from pymachdm import MachineDM

machdm = MachineDM(
    problem=problem,
    Delta=0.1,
    Alpha=0.1,
    ref_point=ref_point,
    MOO_algo="nsga3",
    n_gen=200,
    pop_size=1000,
    parts=7,
    epochs=200,
    batch_size=32,
    hidden_layers=None,
    learn_rate=0.001,
    l2_reg=0.0001,
    RNG=42
)
```

Users can modify these parameters according to the characteristics of the optimization problem and the desired machine-learning configuration. Parameters with default values can be omitted when the default configuration is appropriate.

## 💡 **Notes**

- The `problem` parameter specifies the optimization problem on which Machine-DM operates.
- The `MOO_algo`, `n_gen`, and `pop_size` parameters control the multi-objective optimization configuration.
- The machine-learning parameters control the neural-network architecture and training process.
- The `file_path` parameter can be used when model resources are supplied through external files.
- The `RNG` parameter supports reproducible computational experiments.

**Note:** The exact mathematical roles of `Delta` and `Alpha`, the accepted values of `MOO_algo`, the expected format of `ref_point` and `file_path`, and the structure of `hidden_layers` should be specified according to the class implementation.