

# **Quick Start**

This guide demonstrates how to use **pyMachDM** to execute Machine-DM with a selected benchmark problem and interactive Multi-Criteria Decision-Making (iMCDM) procedure. It also illustrates how to retrieve the results and visualize solutions for bi-objective, three-objective, and many-objective problems.

## 📦 **Import Packages**

```python
import numpy as np
from pymachdm import run_machdm
from pymachdm.problems.problem_factory import <Problem_Class>
from pymachdm.plots import plot_scatter_3D, plot_2D
from pymachdm.plots.plot_pcp import plot_pcp_highD
from pymachdm.plots.plot_radviz import plot_radviz_highD
from pymachdm.plots.plot_tsne import plot_tsne_highD
```

## ⚙️ **Execute Machine-DM**

Before executing Machine-DM, specify the benchmark problem, initial decision vector, interactive MCDM procedure, and visualization techniques.

- **Select a Benchmark Problem**

Specify the name of the benchmark problem to be solved.

```python
problem_name = "Problem_Name"
```

Replace `Problem_Name` with the name of any supported benchmark problem available in `pymachdm`.

- **Specify the Initial Decision Vector**

The initial decision vector provides the starting point for the optimization process.

```python
x_start = np.array([x1, x2, ..., xn])
```

The dimension and values of the initial decision vector must correspond to the decision variables and their feasible ranges of the selected problem.

- **Select an Interactive MCDM Method**

Machine-DM supports multiple interactive MCDM procedures.

```python
methods = ["nimbus"]
```

Alternatively, multiple methods can be executed in a single run:

```python
methods = ["guess", "stom", "stem", "nimbus", "mod_guess"]
```

- **Select Visualization Techniques**

For problems with four or more objectives, specify the desired high-dimensional visualization techniques.

```python
highD_plot_method = ["pcp", "tsne", "radviz"]
```

Available visualization techniques include:

- **PCP:** Parallel Coordinate Plot
- **t-SNE:** t-distributed Stochastic Neighbor Embedding
- **RadViz:** Radial Visualization

## 🚀 **Run Machine-DM**

The `run_machdm()` function executes the selected interactive MCDM procedure for the specified benchmark problem.

```python
# Store results from all methods
all_results = {}

# Execute Machine-DM for each selected method
for method in methods:

    print(f"\n\n{'='*55}")
    print(f"Running Machine-DM: {method.upper()}")
    print(f"{'='*55}")

    results = run_machdm(
        problem_name=problem_name,
        method=method,
        x_start=x_start,
        n_iter=15,
        ga_pop=100,
        ga_gen=200
    )

    all_results[method] = results

    # Display results
    print("\nObjectives:")
    print(results["F"])

    print("\nClass:")
    print(results["Class"])

    print("\nParameters:")
    print(results["Param"])

    print("\nPreference Values:")
    print(results["Pref_Vals"])

    print("\nRanks:")
    print(results["Ranks"])

    MachDM = results["MachineDM"]

    print(f"\nCompleted: {method.upper()}")
```

- **Important Parameters**

| Parameter | Description |
|---|---|
| `problem_name` | Name of the selected benchmark problem |
| `method` | Interactive MCDM procedure |
| `x_start` | Initial decision vector |
| `n_iter` | Number of interactive decision-making iterations |
| `ga_pop` | Population size of the genetic algorithm |
| `ga_gen` | Number of generations of the genetic algorithm |

The optimization parameters can be adjusted according to the requirements of the problem.

## 📊 **Accessing the Results**

The `run_machdm()` function returns a dictionary containing the results of the interactive decision-making process.

| Key | Description |
|---|---|
| `F` | Objective values of the final solutions |
| `Class` | Objective classification information |
| `Param` | Preference-related parameters |
| `Pref_Vals` | Preference values |
| `Ranks` | Ranking information |
| `MachineDM` | Machine-DM object containing execution information |
| `F0` | Initial objective-space information used for visualization |
| `SubF` | Intermediate objective-space information used for visualization |

Results from different interactive MCDM procedures are stored in `all_results`, allowing users to access and compare their outcomes.

**For example:**

```python
# Access results from a selected method
method_results = all_results["nimbus"]

# Extract individual results
final_objectives = method_results["F"]
final_classes = method_results["Class"]
final_parameters = method_results["Param"]
final_preferences = method_results["Pref_Vals"]
final_ranks = method_results["Ranks"]
```

**Note:** Replace `Problem_Name` and the entries in `x_start` with a supported problem name and a feasible initial decision vector before executing the script.