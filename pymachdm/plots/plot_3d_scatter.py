import numpy as np
import matplotlib.pyplot as plt

def plot_scatter_3D(res, idx, NIM_Start_F1, NIM_iter_F, NIM_inter_F, NIM_F, ref_point,
                    location=None, elev=30, azim=45, c=None, figsize=(9, 9)):
    # --- Helper: ensure 2D arrays ---
    def to_2d(arr):
        arr = np.array(arr)
        if arr.ndim == 1:
            arr = arr.reshape(1, -1)
        return arr

    pf = to_2d(res.F)
    ideal_point = np.min(pf, axis=0)
    NIM_Start_F1 = to_2d(NIM_Start_F1)
    NIM_iter_F = to_2d(NIM_iter_F)
    NIM_inter_F = to_2d(NIM_inter_F)
    NIM_F = to_2d(NIM_F)
    ref_point = np.array(ref_point).reshape(1, -1)

    # --- Create figure and 3D axis ---
    fig = plt.figure(figsize=figsize)
    ax = fig.add_subplot(111, projection='3d')

    # --- Pareto Front ---
    if pf.size > 0:
        ax.scatter(pf[:, 0], pf[:, 1], pf[:, 2],
                   s=10, edgecolor='k', facecolor='w', alpha=0.15, label='Pareto Front')
        ax.scatter(pf[idx, 0], pf[idx, 1], pf[idx, 2],
                   s=75, edgecolor='k', facecolor='r', alpha=1.0, label='Pref. Soln.')

    # --- Start Point ---
    if NIM_Start_F1.size > 0:
        ax.scatter(NIM_Start_F1[:, 0], NIM_Start_F1[:, 1], NIM_Start_F1[:, 2],
                   s=75, edgecolor='k', facecolor='k', alpha=1, label='Start Point')

    # --- Iterative/Subproblem Solutions ---
    if NIM_iter_F.size > 0:
        ax.scatter(NIM_iter_F[:, 0], NIM_iter_F[:, 1], NIM_iter_F[:, 2],
                   s=75, edgecolor='k', facecolor='g', alpha=1, label='Alt. Solns.')

    # --- Intermediate Solutions ---
    if NIM_inter_F.size > 0:
        ax.scatter(NIM_inter_F[:, 0], NIM_inter_F[:, 1], NIM_inter_F[:, 2],
                   s=75, edgecolor='k', facecolor='m', alpha=1, label='Inter. Solns.')

    # --- Ideal and Reference Points ---
    ax.plot([ideal_point[0], ref_point[0, 0]],
            [ideal_point[1], ref_point[0, 1]],
            [ideal_point[2], ref_point[0, 2]],
            'b--')

    ax.scatter([ideal_point[0]], [ideal_point[1]], [ideal_point[2]], facecolor='m', edgecolor='k',
               marker='o', s=80, label='Ideal Point')
    ax.text(ideal_point[0] - 0.02, ideal_point[1], ideal_point[2], "$O$", fontsize=14, color='k')

    ax.scatter(ref_point[:, 0], ref_point[:, 1], ref_point[:, 2], facecolor='b', edgecolor='k', 
               marker='*', s=150, label='Reference Point')
    ax.text(ref_point[0, 0] + 0.02, ref_point[0, 1], ref_point[0, 2], "$R$", fontsize=14, color='k')

    # --- Label NIM solutions ---
    if c is None:
        c = np.array([0.02, 0.02, 0.02])  # default small offset
    labels = [chr(i) for i in range(65, 65 + len(NIM_F))]  # A, B, C, ...
    for (x, y, z), label in zip(NIM_F, labels):
        ax.text(x + c[0], y + c[1], z + c[2], label,
                fontsize=12, color="blue", ha='center', va='center')

    # --- Labels, Grid, and View ---
    ax.set_xlabel('$f_1$', fontsize=12)
    ax.set_ylabel('$f_2$', fontsize=12)
    ax.set_zlabel('$f_3$', fontsize=12)
    ax.grid(color='k', linestyle='--', linewidth=1, alpha=0.25)
    ax.view_init(elev=elev, azim=azim)

    # --- Equal Aspect Ratio ---
#     limits = np.array([ax.get_xlim3d(), ax.get_ylim3d(), ax.get_zlim3d()])
#     center = np.mean(limits, axis=1)
#     radius = 0.5 * np.max(np.abs(limits[:, 1] - limits[:, 0]))
#     ax.set_xlim3d([center[0] - radius, center[0] + radius])
#     ax.set_ylim3d([center[1] - radius, center[1] + radius])
#     ax.set_zlim3d([center[2] - radius, center[2] + radius])

    # --- Legend ---
    if location is None:
        location = (0.15, 0.55)
    ax.legend(loc=location, fontsize=10)

    plt.tight_layout()
    plt.show()
    return fig, ax
