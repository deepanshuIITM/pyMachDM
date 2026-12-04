import numpy as np
import matplotlib.pyplot as plt
import string


# ============================================================
# 1. Generate alphabetical labels
# ============================================================

def get_labels(n):
    """
    Generate labels:
    A, B, C, ..., Z, AA, AB, ...
    """
    labels = []

    for i in range(n):
        label = ""
        num = i

        while True:
            label = string.ascii_uppercase[num % 26] + label
            num = num // 26 - 1

            if num < 0:
                break

        labels.append(label)

    return labels


# ============================================================
# 2. Main RadViz function
# ============================================================

def plot_radviz_highD(
    res,
    Start_F,
    iter_F,
    inter_F=None,
    figsize=(9, 9),
    c=None
):
    """
    RadViz visualization for interactive MCDM iterations.

    Parameters
    ----------
    res : object
        Result object containing the Pareto front and preferred solution index.

    Start_F : ndarray
        Starting solution (n_objectives,).

    iter_F : ndarray
        Alternate solutions (n_iterations, n_objectives).

    Start_F : ndarray
        Starting solution (n_objectives,).

    iter_F : ndarray
        Alternate solutions (n_iterations, n_objectives).

    figsize : tuple
        Figure size.

    inter_F : ndarray, optional
        Intermediate solutions.

    c : float or ndarray, optional
        Controls annotation positions.

        Scalar:
            Same coefficient for every label.

        1D array:
            One coefficient per label.

        2D array:
            One coefficient per label and objective.

        Annotation offset in objective space:
            offset_i = c_i * (nadir_point - ideal_point)

    Returns
    -------
    fig, ax
    """

    # ========================================================
    # 3. Convert inputs
    # ========================================================

    # --- Helper: ensure 2D arrays ---
    def to_2d(arr):
            arr = np.array(arr)
            if arr.ndim == 1:
                arr = arr.reshape(1, -1)
            return arr
    
    pf = to_2d(res.F)
    idx = res.idx

    Start_F = np.asarray(
        Start_F, dtype=float
    ).reshape(1, -1)

    iter_F = np.asarray(
        iter_F, dtype=float
    ).reshape(-1, pf.shape[1])

    if inter_F is not None:
        inter_F = np.asarray(
            inter_F, dtype=float
        ).reshape(-1, pf.shape[1])

    n_obj = pf.shape[1]

    if not 0 <= idx < len(pf):
        raise IndexError("idx must be a valid index of pf.")

    if Start_F.shape[1] != n_obj:
        raise ValueError("Starting solution has incorrect objective dimension.")

    if iter_F.shape[1] != n_obj:
        raise ValueError("Alternate solutions have incorrect objective dimension.")

    if inter_F is not None and inter_F.shape[1] != n_obj:
        raise ValueError("Intermediate solutions have incorrect objective dimension.")

    # ========================================================
    # 4. Common normalization
    # ========================================================

    datasets = [
        pf,
        Start_F,
        iter_F
    ]

    if inter_F is not None:
        datasets.append(inter_F)

    data = np.vstack(datasets)

    ideal_point = data.min(axis=0)
    nadir_point = data.max(axis=0)

    data_range = nadir_point - ideal_point

    safe_range = data_range.copy()
    safe_range[safe_range == 0] = 1.0

    def normalize(X):
        return (
            np.asarray(X, dtype=float) - ideal_point
        ) / safe_range

    pf_norm = normalize(pf)
    start_norm = normalize(Start_F)
    iter_norm = normalize(iter_F)

    if inter_F is not None:
        inter_norm = normalize(inter_F)

    target_norm = pf_norm[idx]

    # ========================================================
    # 5. RadViz projection
    # ========================================================

    angles = np.linspace(
        0, 2 * np.pi, n_obj, endpoint=False
    )

    anchors = np.column_stack([
        np.cos(angles),
        np.sin(angles)
    ])

    def radviz_transform(X):
        """
        Standard RadViz projection.
        """

        X = np.asarray(X, dtype=float)

        denominator = X.sum(axis=1, keepdims=True)

        denominator[denominator == 0] = 1e-12

        return (X @ anchors) / denominator

    pf_2d = radviz_transform(pf_norm)

    start_2d = radviz_transform(start_norm)

    iter_2d = radviz_transform(iter_norm)

    target_2d = radviz_transform(
        target_norm.reshape(1, -1)
    )

    if inter_F is not None:
        inter_2d = radviz_transform(inter_norm)

    # ========================================================
    # 6. Construct solution sequence
    # ========================================================

    # Sequence:
    # A = Start
    # B, C, D, ... = Alternate solutions
    # Next labels = Intermediate solutions
    # Last label = Final preferred solution

    all_points_2d = [
        start_2d[0],
        *list(iter_2d)
    ]

    annotation_points_norm = [
        start_norm[0],
        *list(iter_norm)
    ]

    if inter_F is not None:

        all_points_2d.extend(list(inter_2d))

        annotation_points_norm.extend(list(inter_norm))

    # Final preferred solution
    all_points_2d.append(target_2d[0])

    annotation_points_norm.append(target_norm)

    n_labels = len(all_points_2d)

    all_labels = get_labels(n_labels)

    # ========================================================
    # 7. Annotation position coefficients
    # ========================================================

    if c is None:

        c = np.full(n_labels, 0.05)

    c = np.asarray(c, dtype=float)

    if c.ndim == 0:

        c = np.full(n_labels, float(c))

    if c.shape == (n_labels,):

        offsets = c[:, None] * data_range[None, :]

    elif c.shape == (n_labels, n_obj):

        offsets = c * data_range[None, :]

    else:

        raise ValueError(
            f"c must be scalar, ({n_labels},), "
            f"or ({n_labels}, {n_obj})."
        )

    def annotation_position(point_norm, offset):

        shifted_objectives = (
            point_norm + offset / safe_range
        )

        return radviz_transform(
            shifted_objectives.reshape(1, -1)
        )[0]

    # ========================================================
    # 8. Create figure
    # ========================================================

    fig, ax = plt.subplots(figsize=figsize)

    # ========================================================
    # 9. RadViz unit circle
    # ========================================================

    circle = plt.Circle(
        (0, 0),
        1,
        fill=False,
        color="black",
        linewidth=1.0,
        alpha=0.5
    )

    ax.add_patch(circle)

    # ========================================================
    # 10. Objective anchors
    # ========================================================

    for j in range(n_obj):

        ax.plot(
            [0, anchors[j, 0]],
            [0, anchors[j, 1]],
            color="gray",
            linewidth=0.7,
            alpha=0.4
        )

        ax.scatter(
            anchors[j, 0],
            anchors[j, 1],
            color="black",
            s=30,
            zorder=5
        )

        ax.text(
            1.10 * anchors[j, 0],
            1.10 * anchors[j, 1],
            fr"$f_{{{j+1}}}$",
            fontsize=11,
            ha="center",
            va="center"
        )

    # ========================================================
    # 11. Pareto front
    # ========================================================

    ax.scatter(
        pf_2d[:, 0],
        pf_2d[:, 1],
        color="gray",
        alpha=0.15,
        s=12,
        linewidths=0,
        label="Pareto Front",
        zorder=2
    )

    # ========================================================
    # 12. Starting solution
    # ========================================================

    ax.scatter(
        start_2d[:, 0],
        start_2d[:, 1],
        color="black",
        marker="s",
        s=90,
        edgecolors="black",
        linewidths=1.0,
        label="Start Point",
        zorder=7
    )

    # ========================================================
    # 13. Alternate solutions
    # ========================================================

    ax.scatter(
        iter_2d[:, 0],
        iter_2d[:, 1],
        color="green",
        marker="o",
        s=65,
        edgecolors="black",
        linewidths=0.5,
        label="Alter. Solns.",
        zorder=6
    )

    # ========================================================
    # 14. Intermediate solutions
    # ========================================================

    if inter_F is not None:

        ax.scatter(
            inter_2d[:, 0],
            inter_2d[:, 1],
            color="magenta",
            marker="D",
            s=75,
            edgecolors="black",
            linewidths=0.5,
            label="Inter. Solns.",
            zorder=8
        )

    # ========================================================
    # 15. Final preferred solution
    # ========================================================

    ax.scatter(
        target_2d[:, 0],
        target_2d[:, 1],
        color="red",
        marker="*",
        s=100,
        edgecolors="black",
        linewidths=0.8,
        label="Pref. Soln.",
        zorder=10
    )

    # ========================================================
    # 16. Alphabetical annotations: A, B, C, ...
    # ========================================================

    for i, (point_norm, label) in enumerate(
        zip(annotation_points_norm, all_labels)
    ):

        annotation_xy = annotation_position(
            point_norm,
            offsets[i]
        )

        ax.annotate(
            label,
            xy=all_points_2d[i],
            xytext=annotation_xy,
            textcoords="data",
            fontsize=10,
            fontweight="normal",
            color="blue",
            ha="center",
            va="center",
            zorder=11
        )


    # ========================================================
    # 17. Serial arrows (exclude final target)
    # ========================================================
    
    # Exclude the last point (red preferred solution) as an arrow destination.
    for i in range(len(all_points_2d) - 2):
    
        x1, y1 = all_points_2d[i]
        x2, y2 = all_points_2d[i + 1]
    
        ax.annotate(
            "",
            xy=(x2, y2),
            xytext=(x1, y1),
            arrowprops=dict(
                arrowstyle="->",
                color="black",
                linewidth=0.5,
                mutation_scale=12,
                shrinkA=0,
                shrinkB=0
            ),
            zorder=9
        )

    # ========================================================
    # 18. Formatting
    # ========================================================

    ax.set_aspect("equal", adjustable="box")

    ax.set_xlim(-1.25, 1.25)
    ax.set_ylim(-1.25, 1.25)

    ax.set_xlabel(
        "$d_1$",
        fontsize=11
    )

    ax.set_ylabel(
        "$d_2$",
        fontsize=11
    )

    # ax.set_title(
    #     "RadViz: Interactive MCDM Iterations",
    #     fontsize=13
    # )

    ax.grid(alpha=0.2)

    ax.legend(
        loc="upper right",
        frameon=True,
        fontsize=10
    )

    plt.tight_layout()
    plt.show()

    return fig, ax