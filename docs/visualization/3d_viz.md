# **3-D Scatter Plot**

The **3-D Scatter Plot** is designed for optimization problems involving three objectives. It represents solutions in a three-dimensional objective space, allowing users to examine the distribution of Pareto-optimal solutions and the progression of preferred solutions during interactive decision-making.

The viewing angle can be adjusted using the elevation and azimuth parameters to inspect the solution distribution from different perspectives.

## 📊 **Function Signature**

```python
plot_scatter_3D(
    res,
    Start_F,
    iter_F,
    inter_F,
    F_all,
    location=None,
    elev=30,
    azim=45,
    c=None,
    figsize=(6, 6)
)
```

**Returns:**

```python
tuple[Figure, Any]

```

**Example:**

![alt text](../assets/images/3d_plot.png)

**Figure:3D scatter plot for FLOWER Problem**

## 📥 **Input Parameters**

| Parameter | Description |
|---|---|
| `res` | Result object containing the optimization results and information required for visualization. |
| `Start_F` | Objective vector of the initial solution. Expected shape: `(n_objectives,)`. |
| `iter_F` | Objective vectors of the solutions obtained across interactive iterations. Expected shape: `(n_iterations, n_objectives)`. |
| `inter_F` | Objective vectors of intermediate solutions, if available. |
| `F_all` | Collection of objective vectors to be included in the visualization. |
| `location` | Argument used to specify the location or positioning configuration associated with the visualization. Default: `None`. |
| `elev` | Elevation angle of the 3-D plot. Default: `30`. |
| `azim` | Azimuth angle of the 3-D plot. Default: `45`. |
| `c` | Optional parameter used for annotation or positioning configuration. Default: `None`. |
| `figsize` | Figure dimensions, specified as `(width, height)`. Default: `(6, 6)`. |

## 🚀 **Calling the Function**

The following example illustrates how to generate a 3-D scatter plot using Machine-DM results:

```python
import matplotlib.pyplot as plt
from pymachdm.visualization import plot_scatter_3D

fig, ax = plot_scatter_3D(
    MachDM,
    results["F0"],
    results["SubF"],
    [],
    results["F"],
    location=None,
    elev=10,
    azim=-15,
    c=None,
    figsize=(6, 6)
)

plt.show()
```

The `elev` and `azim` parameters can be modified to change the viewing perspective.

## 📤 **Return Values**

The function returns:

- `fig`: Matplotlib figure object.
- `ax`: 3-D axes object.

The returned objects can be used to customize the visualization or save it.

```python
fig.savefig("3d_visualization.png", dpi=300, bbox_inches="tight")
```