# **Parallel Coordinate Plot (PCP)**

The **Parallel Coordinate Plot (PCP)** is a visualization technique for examining solutions in many-objective optimization problems. Each objective is represented by a parallel axis, and each solution is represented by a line connecting its objective values across these axes.

Unlike conventional scatter plots, PCP can represent solutions involving more than three objectives without projecting the objective space into fewer dimensions.

It is particularly useful for comparing objective-wise performance and identifying trade-offs among solutions.

## 📊 **Function Signature**

```python
plot_pcp_highD(
    res,
    Start_F,
    iter_F,
    F_all,
    inter_F=None,
    figsize=(6, 6)
)
```

**Returns:**

```python
tuple[Figure, Axes]
```

**Example:**

![PCP](../assets/images/pcp.png)

**Figure: Parallel Co-ordiante Plot (PCP) for River Problem**

## 📥 **Input Parameters**

| Parameter | Description |
|---|---|
| `res` | Result object containing the optimization results and information required for visualization. |
| `Start_F` | Objective vector of the initial solution. Expected shape: `(n_objectives,)`. |
| `iter_F` | Objective vectors of the solutions obtained across interactive iterations. Expected shape: `(n_iterations, n_objectives)`. |
| `F_all` | Collection of objective vectors to be included in the visualization. |
| `inter_F` | Objective vectors of intermediate solutions, if available. Default: `None`. |
| `figsize` | Figure dimensions, specified as `(width, height)`. Default: `(6, 6)`. |

## 🚀 **Calling the Function**

The following example illustrates how to generate a Parallel Coordinate Plot:

```python
import matplotlib.pyplot as plt
from pymachdm.visualization import plot_pcp_highD

fig, ax = plot_pcp_highD(
    MachDM,
    results["F0"],
    results["SubF"],
    results["F"],
    inter_F=[]
)

plt.show()
```

The resulting plot represents the objective values of the solutions across parallel axes, enabling their comparison across all objectives.

## 📤 **Return Values**

The function returns:

- `fig`: Matplotlib figure object.
- `ax`: Matplotlib axes object.

The returned objects can be used to customize the plot or save the visualization.

```python
fig.savefig("pcp_visualization.png", dpi=300, bbox_inches="tight")
```