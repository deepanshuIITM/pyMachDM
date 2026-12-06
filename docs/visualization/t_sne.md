# **t-SNE Visualization**

**t-distributed Stochastic Neighbor Embedding (t-SNE)** is a dimensionality-reduction technique that maps high-dimensional data into a lower-dimensional representation. In pyMachDM, t-SNE is used to represent objective vectors in a two-dimensional space.

This visualization provides an alternative perspective for examining the distribution and neighborhood structure of solutions in many-objective optimization problems.

Since t-SNE is a nonlinear dimensionality-reduction technique, distances and geometric relationships in the resulting two-dimensional representation should be interpreted as an embedding rather than as the original objective-space distances.

## 📊 **Function Signature**

```python
plot_tsne_highD(
    res,
    Start_F,
    iter_F,
    inter_F=None,
    figsize=(9, 9),
    perplexity=30,
    random_state=42,
    learning_rate="auto",
    n_iter=1000
)
```

**Returns:**

```python
tuple[Figure, Axes]
```

**Example:**

![tsne](../assets/images/tsne.png)

**Figure: *t*-SNE plot for River Problem**

## 📥 **Input Parameters**

| Parameter | Description |
|---|---|
| `res` | Result object containing the Pareto front and the preferred solution index required for visualization. |
| `Start_F` | Objective vector of the initial solution. Expected shape: `(n_objectives,)`. |
| `iter_F` | Objective vectors of the solutions obtained across interactive iterations. Expected shape: `(n_iterations, n_objectives)`. |
| `inter_F` | Objective vectors of intermediate solutions, if available. Default: `None`. |
| `figsize` | Figure dimensions, specified as `(width, height)`. Default: `(9, 9)`. |
| `perplexity` | t-SNE perplexity parameter, which influences the effective neighborhood size considered during embedding. Default: `30`. |
| `random_state` | Random seed used to make the embedding reproducible. Default: `42`. |
| `learning_rate` | Learning rate used by the t-SNE optimization procedure. Default: `"auto"`. |
| `n_iter` | Number of optimization iterations used to compute the embedding. Default: `1000`. |

**Perplexity adjustment:** The implementation automatically reduces the perplexity when necessary to ensure that it remains smaller than the number of samples used for embedding.

## 🚀 **Calling the Function**

The following example illustrates how to generate a t-SNE visualization:

```python
import matplotlib.pyplot as plt
from pymachdm.visualization import plot_tsne_highD

fig, ax = plot_tsne_highD(
    MachDM,
    results["F0"],
    results["SubF"],
    [],
    figsize=(6, 6),
    perplexity=30,
    random_state=42,
    learning_rate="auto",
    n_iter=1000
)

plt.show()
```

The `perplexity`, `random_state`, and `learning_rate` parameters can be adjusted to explore different embedding configurations.

## 📤 **Return Values**

The function returns:

- `fig`: Matplotlib figure object.
- `ax`: Matplotlib axes object.

The returned objects can be used to customize the visualization or save the figure.

```python
fig.savefig("tsne_visualization.png", dpi=300, bbox_inches="tight")
```

**Note:** Depending on the installed scikit-learn version, the t-SNE iteration parameter may be named `max_iter` rather than `n_iter`. Use the parameter name supported by the installed version and the pyMachDM implementation.