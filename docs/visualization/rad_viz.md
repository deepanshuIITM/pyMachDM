# **RadViz Visualization**

**RadViz** is a dimensionality-reduction visualization technique that maps high-dimensional data into a two-dimensional circular representation. Each objective is assigned an anchor on the circumference of a circle, and each solution is positioned according to its normalized objective values relative to these anchors.

In pyMachDM, RadViz provides a two-dimensional representation of solutions for many-objective optimization problems. It can help examine the distribution of solutions and compare their relative objective-space characteristics.

## 📊 **Function Signature**

```python
plot_radviz_highD(
    res,
    Start_F,
    iter_F,
    inter_F=None,
    figsize=(9, 9),
    c=None
)
```

**Returns:**

```python
tuple[Figure, Axes]
```
**Example:**

![radviz](../assets/images/radviz.png)

**Figure: Radial Vizualization (Rad*Viz*) plot for River Problem**

## 📥 **Input Parameters**

| Parameter | Description |
|---|---|
| `res` | Result object containing the optimization results and information required for visualization. |
| `Start_F` | Objective vector of the initial solution. Expected shape: `(n_objectives,)`. |
| `iter_F` | Objective vectors of the solutions obtained across interactive iterations. Expected shape: `(n_iterations, n_objectives)`. |
| `inter_F` | Objective vectors of intermediate solutions, if available. Default: `None`. |
| `figsize` | Figure dimensions, specified as `(width, height)`. Default: `(9, 9)`. |
| `c` | Optional coefficient controlling annotation offsets in objective space. Default: `None`. |

## 📐 **Annotation Offset Coefficients**

The `c` parameter can be used to control the annotation offset associated with the objective values.

The supported forms are:

- **Scalar:** A single coefficient applied to every label.
- **One-dimensional array:** A separate coefficient for each label.
- **Two-dimensional array:** A separate coefficient for each label and objective.

The annotation offset for objective \(i\) is calculated as:

\[
\mathrm{offset}_i
=
c_i \left(\mathbf{z}^{\mathrm{nad}}-\mathbf{z}^{*}\right),
\]

where \(\mathbf{z}^{\mathrm{nad}}\) and \(\mathbf{z}^{*}\) denote the nadir and ideal points, respectively. The coefficient controls the magnitude of the offset.

## 🚀 **Calling the Function**

The following example illustrates how to generate a RadViz visualization:

```python
import matplotlib.pyplot as plt
from pymachdm.visualization import plot_radviz_highD

fig, ax = plot_radviz_highD(
    MachDM,
    results["F0"],
    results["SubF"],
    [],
    figsize=(6, 6),
    c=None
)

plt.show()
```

The `c` parameter can be adjusted when a different annotation offset is required.

## 📤 **Return Values**

The function returns:

- `fig`: Matplotlib figure object.
- `ax`: Matplotlib axes object.

The returned objects can be used to customize the plot or save the visualization.

```python
fig.savefig("radviz_visualization.png", dpi=300, bbox_inches="tight")
```