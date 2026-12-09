# Importing required packages

import numpy as np
from pymachdm import run_machdm
from pymachdm.ann.multioutput_class import MultiOutputANN
from pymachdm.ann.multioutput_reg import MultiOutputANNRegressor, R2_Score
from pymachdm.machdm_imcdm.perform_metrics import Perform_Metric
from pymachdm.problems.problem_factory import (WATER, WAVY_2Obj, Welded_Beam, OSY_2Obj, FLOWER_3Obj, MW8_Problem, Car_Side, C2DTLZ2_5Obj, Clutch_Brake,
                                               DTLZ7, FLOW_3Obj, C2DTLZ2_5Obj, River, DPF4_Example, Clutch_Brake)
from pymachdm.plots import plot_scatter_3D
from pymachdm.plots import plot_2D
from pymachdm.plots.plot_pcp import plot_pcp_highD
from pymachdm.plots.plot_radviz import plot_radviz_highD, get_labels
from pymachdm.plots.plot_tsne import plot_tsne_highD

## Running Machine-DM

# Start Point
Start_X = np.array([0.010, 0.51, 0.51, 0.51, 0.51])

# Select interactive MCDM method
# methods = ["guess", "stom", "stem", "nimbus", "mod_guess"]
methods = ["mod_guess"]

highD_plot_method = ["pcp", "tsne", "radviz"]
# highD_plot_method = ["pcp"]


# Store results from all methods
all_results = {}

# Run Machine-DM for each method
for method in methods:

    print(f"\n\n{'='*55}")
    print(f"Running Machine-DM: {method.upper()}")
    print(f"{'='*55}")

    results = run_machdm(
        problem_name="wavy_2obj_2",
        method=method,
        x_start=Start_X,
        n_iter=15,
        ga_pop=100,
        ga_gen=200
    )

    all_results[method] = results

    # Print final results
    print("\nObjectives:")
    print(results["F"])

    print("\nClass:")
    print(results["Class"])

    print("\nParameters:")
    print(results["Param"])

    print("\nPreference Values:")
    print(results["Pref_Vals"])

    print("\nRanks:")
    print(results["Ranks"])

    MachDM = results["MachineDM"]

    print(f"\nCompleted: {method.upper()}")

## Plotting results based on the number of objectives

    if results["F"].shape[1] == 2:
            plot_2D(MachDM, results["F0"], results["SubF"], [], results["F"],location=None, figsize=(6, 6))

    elif results["F"].shape[1] == 3:
        plot_scatter_3D(MachDM, results["F0"], results["SubF"], [], results["F"], location=None, elev=10, azim=-15, c=None, figsize=(6, 6))

    elif results["F"].shape[1] >= 4:
        if "pcp" in highD_plot_method:
            plot_pcp_highD(MachDM, results["F0"], results["SubF"], results["F"], figsize=(4, 2.5))
        if "tsne" in highD_plot_method:
            plot_tsne_highD(MachDM, results["F0"], results["SubF"], [], figsize=(4, 4), perplexity=30, random_state=42, learning_rate="auto", n_iter=1000)
        if "radviz" in highD_plot_method:
            plot_radviz_highD(MachDM, results["F0"], results["SubF"], [], figsize=(4, 4))

print("\nAll Machine-DM methods completed.")

metric = Perform_Metric(results, ga_gen=200, ga_pop=100)

print("\nPerformance Metrics:", metric)


# print("ANN1 Predict:", MultiOutputANN.predict_with_prob(MachDM.ANN_1, results["X0"]))
# print("ANN2 Predict:", MultiOutputANNRegressor.predict(MachDM.ANN_2, results["X0"]))


