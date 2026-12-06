# **2-D Scatter Plot**

The **2-D Scatter Plot** is designed for bi-objective optimization problems. It represents solutions in a two-dimensional objective space, allowing users to examine the Pareto front and observe how the preferred solutions evolve during the interactive decision-making process.

## 📊 **Function Signature**

```python
plot_2D(
    res,
    Start_F,
    iter_F,
    inter_F,
    F_all,
    location,
    figsize=(9, 9)
)
```

**Returns:**

```python
tuple[Figure, Axes]
```

**Example:**

![2d-Scatter Plot](../assets/images/2d_plot.png)

**Fig.: 2d Scatter plot for WAVY Example**

## 📥 **Input Parameters**

| Parameter | Description |
|---|---|
| `res` | Result object containing the optimization results and information required for visualization. |
| `Start_F` | Objective vector of the initial solution. Expected shape: `(n_objectives,)`. |
| `iter_F` | Objective vectors of the solutions obtained across interactive iterations. Expected shape: `(n_iterations, n_objectives)`. |
| `inter_F` | Objective vectors of intermediate solutions, if available. |
| `F_all` | Collection of objective vectors to be included in the visualization. |
| `location` | Argument used to specify the location or positioning configuration associated with the visualization. |
| `figsize` | Figure dimensions, specified as `(width, height)`. Default: `(9, 9)`. |

## 🚀 **Calling the Function**

The following example illustrates how to generate a 2-D scatter plot using the results returned by Machine-DM:

```python
import matplotlib.pyplot as plt
from pymachdm.visualization import plot_2D

fig, ax = plot_2D(
    MachDM,
    results["F0"],
    results["SubF"],
    [],
    results["F"],
    location=None,
    figsize=(6, 6)
)

plt.show()
```

Here, `MachDM` represents the Machine-DM result object, while the remaining arguments provide the objective vectors used in the visualization.

## 📤 **Return Values**

The function returns:

- `fig`: Matplotlib figure object.
- `ax`: Matplotlib axes object.

These objects can be used to further customize the plot, adjust its appearance, or save the resulting figure.

```python
fig.savefig("2d_visualization.png", dpi=300, bbox_inches="tight")
```