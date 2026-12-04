import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ============================================================
# 1. 2D Scatter Plot for MCDM Iterations
# ============================================================

def plot_2D(res, Start_F,iter_F,inter_F,F_all,location, figsize=(9, 9)):
    # --- Helper: ensure 2D arrays ---
    def to_2d(arr):
        arr = np.array(arr)
        if arr.ndim == 1:
            arr = arr.reshape(1, -1)
        return arr
    
    pf = to_2d(res.F)
    idx = res.idx
    ref_point = res.ref_point
    Delta = res.Delta
    ideal_point = np.min(pf,axis=0); nadir_point = np.max(pf,axis=0);
    eps = ref_point; delta = Delta*(nadir_point-ideal_point); d = pf[idx,:]; Fin_F = d;
    
    fig, ax = plt.subplots(figsize=figsize)
    plt.scatter(pf[:, 0], pf[:, 1], s=10, label='Pareto Front', edgecolor='k', facecolor='w', alpha=1)
    plt.scatter(Start_F[:,0], Start_F[:,1], s=75, label='Start Point', edgecolor='k', facecolor='k', alpha=1)
    
    plt.scatter(iter_F[:,0], iter_F[:,1], s=75, edgecolor='k', facecolor='g', alpha=1)
    if(np.size(inter_F,0)>0):
        plt.scatter(inter_F[:,0], inter_F[:,1], s=75, edgecolor='k', facecolor='m', alpha=1)
    plt.scatter(pf[idx, 0], pf[idx, 1], s=75, label='Target Solution', edgecolor='k', facecolor='r', alpha=1)

    plt.axvline(x=eps[0], color='r', linewidth=1.5, linestyle=':')

    plt.axvline(x=Fin_F[0]+0.5*delta[0], color='y', linewidth=1.5, linestyle=':')
    plt.axvline(x=Fin_F[0]-0.5*delta[0], color='y', linewidth=1.5, linestyle=':')

    plt.axvline(x=d[0], color='g', linewidth=1.5, linestyle=':')

    plt.axhline(y=eps[1], color='r', linewidth=1.5, linestyle=':')

    plt.axhline(y=Fin_F[1]+0.5*delta[1], color='y', linewidth=1.5, linestyle=':')
    plt.axhline(y=Fin_F[1]-0.5*delta[1], color='y', linewidth=1.5, linestyle=':')

    plt.axhline(y=d[1], color='g', linewidth=1.5, linestyle=':')

    sc2 = plt.scatter(ref_point[0],ref_point[1], s=150,  marker='*',edgecolor='k',facecolor='k',alpha=1)
    sc3 = plt.scatter(ideal_point[0],ideal_point[1],s=80,edgecolor='k',facecolor='k',alpha=1)

    plt.plot([ideal_point[0], ref_point[0]], [ideal_point[1], ref_point[1]], 'bo', linestyle="--", linewidth=0.75)
    plt.plot([ideal_point[0]], [ideal_point[1]], 'mo', linestyle="--")
    plt.text(ref_point[0],ref_point[1], "$R$", fontsize=14)
    plt.text(ideal_point[0],  ideal_point[1], "$O$", fontsize=14)
    
    c = 0.035*(nadir_point-ideal_point)
    labels = ['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T']
    for (x, y), label in zip(F_all, labels):
        plt.text(x+c[0], y+c[1], label, fontsize=14, ha='center', va='center', color='blue')
    if(len(inter_F)>0):
        plt.legend(["Pareto Front", "Start Point", "Alter. Solns.", "Inter. Solns.", "Preferred Soln."], 
               loc ="upper center",fontsize=10)
    else:
        plt.legend(["Pareto Front", "Start Point", "Alter. Solns.", "Preferred Soln."], 
               loc =location, fontsize=10)

    plt.xlabel('$f_1$',fontsize=14)
    plt.ylabel('$f_2$',fontsize=14)
    plt.grid(color='k', linestyle='--', linewidth=1, alpha=0.15)

    plt.tight_layout()
    plt.show()
    return fig, ax