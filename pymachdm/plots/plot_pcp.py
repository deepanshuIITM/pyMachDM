import matplotlib.pyplot as plt
import numpy as np

def make_pcp_iter(pf, idx, STEM_Start_F, STEM_iter_F, NIM_F, figsize, STEM_inter_F=None):
    n_obj = pf.shape[1]
    x = np.arange(n_obj + 1)
    x_inter = np.arange(n_obj)
    if STEM_inter_F is None:
        data1 = np.vstack([pf, STEM_Start_F, STEM_iter_F])
    else:
        data1 = np.vstack([pf, STEM_Start_F, STEM_iter_F, STEM_inter_F])
    data1_min = data1.min(axis=0)
    data1_max = data1.max(axis=0)

    # Normalize PF
    pf_norm = np.concatenate([(pf - data1_min) / (data1_max - data1_min),
                              np.ones([len(pf), 1])], axis=1)
    STEM_Target_FN = np.concatenate([(pf[idx] - data1_min) / (data1_max - data1_min),
                                    np.array([1])])
    STEM_Start_FN = np.concatenate([(STEM_Start_F - data1_min) / (data1_max - data1_min),
                                    np.array([[0]])], axis=1)
    ticks_orig = np.linspace(0.1, 0.9, len(STEM_iter_F))
#     ticks_orig = ticks_def[1:len(STEM_iter_F)+1]
    STEM_iter_FN = np.concatenate([(STEM_iter_F - data1_min) / (data1_max - data1_min),
                                   ticks_orig.reshape(-1, 1)], axis=1)

    # Optional intermediate set (no iteration numbers, exclude last axis)
    indices = []
    if STEM_inter_F is not None:
        dtype = np.dtype((np.void, NIM_F.dtype.itemsize * NIM_F.shape[1]))
        NIM_F_view = NIM_F.view(dtype).ravel()
        NIM_inter_view = STEM_inter_F.view(dtype).ravel()
        indices = np.array([np.where(NIM_F_view == row)[0][0] for row in NIM_inter_view])
        STEM_inter_FN = (STEM_inter_F - data1_min) / (data1_max - data1_min)

    # --- Main axis ---
    fig, ax = plt.subplots(figsize= figsize)
    for row in pf_norm:
        ax.plot(x, row, color="gray", alpha=0.1, linewidth=0.25)
    ax.plot([], [], color="gray", alpha=0.3, linewidth=1.5, label="Pareto Front")

    ax.plot(x, STEM_Target_FN, color="red", alpha=1.0, linewidth=2.5, label="Pref. Soln.")
    ax.plot(x, STEM_Start_FN[0], color="black", alpha=1.0, linewidth=2.5, label="Start Point")

    # --- Secondary y-axis for iteration ---
    ax_iter = ax.twinx()
    ax_iter.set_ylim(0, 1)
    ax_iter.set_ylabel("MCDM Steps", rotation=-90, labelpad=15)
    ax_iter.spines["right"].set_position(("data", x[-1]))
    ax_iter.yaxis.tick_right()
    ax_iter.spines["right"].set_visible(True)
    ax_iter.grid(False)

    # --- Scale iteration lines visually ---
    iter_ymin, iter_ymax = ax_iter.get_ylim()
    iter_scale = 1 / (iter_ymax - iter_ymin)
    STEM_iter_FN_scaled = STEM_iter_FN.copy()
    STEM_iter_FN_scaled[:, -1] = (STEM_iter_FN[:, -1] - iter_ymin) * iter_scale

    for i, row in enumerate(STEM_iter_FN_scaled):
        if len(indices) > 0:
            color = "magenta" if i in indices else "green"
        else:
            color = "green"
        ax.plot(x, row, color=color, alpha=1.0, linewidth=1.0)
    ax.plot([], [], color="green", alpha=1.0, linewidth=1.5, label="Alter. Solns.") 
#     ax.plot([], [], color="magenta", alpha=1.0, linewidth=1.5, label="Inter. Solns.")

    # --- Format axes ---
    ax.set_xticks(x)
    ax.set_xticklabels([fr"$f_{{{i}}}$" for i in range(1, n_obj+1)] + ["Iteration"], fontsize=11)
    ax.set_xlabel("Objectives", fontsize=11)
    ax.set_ylabel("Normalized Objective Value", fontsize=11)
    ax.grid(alpha=0.3)
    ax.legend()

    yticks_dense = np.arange(0, 1.2, 0.1)
    ax.set_yticks(yticks_dense)
    yticks_iter1 = np.linspace(0.1275, 0.825, len(STEM_iter_F))
    yticks_iter = np.array([0.045, *yticks_iter1, 0.92])
    labels_iter = ["Start Point"] + [f"Iteration: {i}" for i in range(1, len(STEM_iter_F)+1)] + ["Pref. Soln."]
    ax_iter.set_yticks(yticks_iter)
    ax_iter.set_yticklabels(labels_iter)

    # Make outer boundary (spines) light
    for axis in [ax, ax_iter]:
        for spine in axis.spines.values():
            spine.set_color((0.15, 0.15, 0.15, 0.25))
            spine.set_linewidth(0.1)

    plt.tight_layout()
    plt.show()
    return fig, ax
