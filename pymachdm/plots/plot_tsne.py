
from sklearn.manifold import TSNE
import numpy as np
import matplotlib.pyplot as plt


def make_tsne_iter(
    pf,
    idx,
    STEM_Start_F,
    STEM_iter_F,
    NIM_F=None,
    figsize=(9, 9),
    STEM_inter_F=None,
    perplexity=30,
    random_state=42,
    learning_rate="auto",
    n_iter=1000
):
    """
    t-SNE visualization for interactive MCDM iterations.

    Parameters
    ----------
    pf : ndarray
        Pareto front (n_solutions, n_objectives).

    idx : int
        Index of final preferred solution in pf.

    STEM_Start_F : ndarray
        Starting solution (n_objectives,).

    STEM_iter_F : ndarray
        Alternate solutions (n_iterations, n_objectives).

    NIM_F : ndarray, optional
        Retained for compatibility.

    figsize : tuple
        Figure size.

    STEM_inter_F : ndarray, optional
        Intermediate solutions.

    perplexity : float
        t-SNE perplexity. Automatically reduced if necessary
        to ensure perplexity < number of samples.

    random_state : int
        Random seed for reproducibility.

    learning_rate : float or "auto"
        t-SNE learning rate.

    n_iter : int
        Number of optimization iterations.

    Returns
    -------
    fig, ax
    """

    # ========================================================
    # 1. Convert inputs
    # ========================================================

    pf = np.asarray(pf, dtype=float)

    STEM_Start_F = np.asarray(
        STEM_Start_F, dtype=float
    ).reshape(1, -1)

    STEM_iter_F = np.asarray(
        STEM_iter_F, dtype=float
    ).reshape(-1, pf.shape[1])

    if STEM_inter_F is not None:
        STEM_inter_F = np.asarray(
            STEM_inter_F, dtype=float
        ).reshape(-1, pf.shape[1])

    n_obj = pf.shape[1]

    if not 0 <= idx < len(pf):
        raise IndexError("idx must be a valid index of pf.")

    if STEM_Start_F.shape[1] != n_obj:
        raise ValueError("Starting solution has incorrect objective dimension.")

    if STEM_iter_F.shape[1] != n_obj:
        raise ValueError("Alternate solutions have incorrect objective dimension.")

    if STEM_inter_F is not None and STEM_inter_F.shape[1] != n_obj:
        raise ValueError("Intermediate solutions have incorrect objective dimension.")

    # ========================================================
    # 2. Common normalization
    # ========================================================

    datasets = [
        pf,
        STEM_Start_F,
        STEM_iter_F
    ]

    if STEM_inter_F is not None:
        datasets.append(STEM_inter_F)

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
    start_norm = normalize(STEM_Start_F)
    iter_norm = normalize(STEM_iter_F)

    if STEM_inter_F is not None:
        inter_norm = normalize(STEM_inter_F)

    target_norm = pf_norm[idx].reshape(1, -1)

    # ========================================================
    # 3. Construct complete dataset
    # ========================================================

    all_data = [
        pf_norm,
        start_norm,
        iter_norm
    ]

    if STEM_inter_F is not None:
        all_data.append(inter_norm)

    all_data.append(target_norm)

    X = np.vstack(all_data)

    n_samples = X.shape[0]

    if n_samples < 3:
        raise ValueError(
            "At least three samples are required for t-SNE."
        )

    if not np.all(np.isfinite(X)):
        raise ValueError("Input data contains NaN or infinite values.")

    # ========================================================
    # 4. t-SNE projection
    # ========================================================

    effective_perplexity = min(
        float(perplexity),
        float(n_samples - 1)
    )

    if effective_perplexity <= 0:
        raise ValueError("perplexity must be positive.")

    tsne = TSNE(
        n_components=2,
        perplexity=effective_perplexity,
        init="pca",
        learning_rate=learning_rate,
        max_iter=n_iter,
        random_state=random_state
    )

    X_2d = tsne.fit_transform(X)

    # ========================================================
    # 5. Extract projected solutions
    # ========================================================

    i = 0

    pf_2d = X_2d[i:i + len(pf_norm)]
    i += len(pf_norm)

    start_2d = X_2d[i:i + 1]
    i += 1

    iter_2d = X_2d[i:i + len(iter_norm)]
    i += len(iter_norm)

    if STEM_inter_F is not None:
        inter_2d = X_2d[i:i + len(inter_norm)]
        i += len(inter_norm)

    target_2d = X_2d[i:i + 1]

    # ========================================================
    # 6. Construct solution sequence
    # ========================================================

    all_points_2d = [
        start_2d[0],
        *list(iter_2d)
    ]

    if STEM_inter_F is not None:
        all_points_2d.extend(list(inter_2d))

    all_points_2d.append(target_2d[0])

    all_labels = get_labels(len(all_points_2d))

    # ========================================================
    # 7. Create figure
    # ========================================================

    fig, ax = plt.subplots(figsize=figsize)

    # ========================================================
    # 8. Pareto front
    # ========================================================

    ax.scatter(
        pf_2d[:, 0],
        pf_2d[:, 1],
        color="gray",
        alpha=0.20,
        s=12,
        linewidths=0,
        label="Pareto Front",
        zorder=2
    )

    # ========================================================
    # 9. Starting solution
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
    # 10. Alternate solutions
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
    # 11. Intermediate solutions
    # ========================================================

    if STEM_inter_F is not None:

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
    # 12. Final preferred solution
    # ========================================================

    ax.scatter(
        target_2d[:, 0],
        target_2d[:, 1],
        color="red",
        marker="*",
        s=150,
        edgecolors="black",
        linewidths=0.8,
        label="Pref. Soln.",
        zorder=10
    )

    # ========================================================
    # 13. Alphabetical annotations
    # ========================================================

    for point, label in zip(all_points_2d, all_labels):

        ax.annotate(
            label,
            xy=point,
            xytext=(5, 5),
            textcoords="offset points",
            fontsize=10,
            fontweight="normal",
            color="blue",
            ha="left",
            va="bottom",
            zorder=11
        )

    # ========================================================
    # 14. Serial arrows (exclude final target)
    # ========================================================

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
                linewidth=0.6,
                mutation_scale=12,
                shrinkA=3,
                shrinkB=3
            ),
            zorder=9
        )

    # ========================================================
    # 15. Formatting
    # ========================================================

    ax.set_xlabel("t-SNE 1", fontsize=11)
    ax.set_ylabel("t-SNE 2", fontsize=11)

    ax.grid(alpha=0.2)

    ax.legend(
        loc="best",
        frameon=True,
        fontsize=10
    )

    plt.tight_layout()
    plt.show()

    return fig, ax
