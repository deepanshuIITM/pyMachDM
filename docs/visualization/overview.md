# **Visualization**

The **pyMachDM** visualization module provides graphical representations of the solutions generated during interactive multi-criteria decision-making (iMCDM). These visualizations help examine the Pareto front, track the progress of the decision-making process, and understand the relationship between objectives and preferred solutions.

The appropriate visualization depends primarily on the number of objectives in the optimization problem.

## 📊 **Available Visualizations**

🔹 **Bi-objective Problems: 2-D Scatter Plot**

A two-dimensional scatter plot represents solutions in objective space, making it easier to examine the Pareto front and the progression of preferred solutions.

[Explore 2-D Visualization](2d_viz.md)

🔹 **Three-objective Problems: 3-D Scatter Plot**

A three-dimensional scatter plot represents solutions in three-dimensional objective space. The viewing angle can be adjusted to examine the distribution of solutions from different perspectives.

[Explore 3-D Visualization](3d_viz.md)

🔹 **Many-objective Problems: Parallel Coordinate Plot**

A Parallel Coordinate Plot (PCP) represents each solution as a line connecting its objective values across parallel axes. It provides a convenient way to inspect solution characteristics when the number of objectives is greater than three.

[Explore Parallel Coordinate Plot](pcp.md)

🔹 **Many-objective Problems: t-SNE**

t-distributed Stochastic Neighbor Embedding (t-SNE) projects high-dimensional objective vectors into a two-dimensional representation. It can help explore the neighborhood structure and distribution of solutions in a lower-dimensional space.

[Explore t-SNE Visualization](t_sne.md)

 🔹 **Many-objective Problems: RadViz**

RadViz maps objective values onto a two-dimensional circular representation using objective anchors. It provides an alternative way to examine the distribution of solutions in many-objective problems.

[Explore RadViz Visualization](rad_viz.md)

## ⚙️ **Selecting a Visualization**

| Number of objectives | Recommended visualization |
|:---:|---|
| 2 | 2-D Scatter Plot |
| 3 | 3-D Scatter Plot |
| 4 or more | Parallel Coordinate Plot |
| 4 or more | t-SNE |
| 4 or more | RadViz |

The three many-objective visualization methods provide complementary perspectives. PCP retains the individual objective dimensions, whereas t-SNE and RadViz provide two-dimensional representations.

## 📦 **Importing the Visualization Functions**

The visualization functions can be imported from the pyMachDM visualization module:

```python
from pymachdm.visualization import (
    plot_2D,
    plot_scatter_3D,
    plot_pcp_highD,
    plot_tsne_highD,
    plot_radviz_highD,
    get_labels
)
```

Use the function corresponding to the desired visualization method after obtaining the results from Machine-DM.

**Note:** The import path above should match the module structure of the installed pyMachDM version.