# Importing required packages

import numpy as np
from pymachdm import run_machdm
from pymachdm.problems.problem_factory import Car_Side
# from pymachdm.problems.symbolic_problem_factory import get_symbolic_problem

# Start Point
Start_X = np.array([0.7097, 1.0684, 1.228 , 0.9453, 1.2939, 0.4431, 0.5364])

# Select interactive MCDM method
# Interactive MCDM methods
# methods = ["guess", "stom", "stem", "nimbus", "mod_guess"]
methods = ["mod_guess"]

# Store results from all methods
all_results = {}

# Run Machine-DM for each method
for method in methods:

    print(f"\n\n{'='*55}")
    print(f"Running Machine-DM: {method.upper()}")
    print(f"{'='*55}")

    results = run_machdm(
        problem_name="carside_1",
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

    print(f"\nCompleted: {method.upper()}")

print("\nAll Machine-DM methods completed.")
