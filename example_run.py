# Importing required packages

import numpy as np
from pymachdm import run_machdm
from pymachdm.problems.problem_factory import WAVY_3Obj
# from pymachdm.problems.symbolic_problem_factory import get_symbolic_problem

# Start Point
Start_X = np.array([1.0, 1.0, 0.5, 0.5, 0.5])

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
        problem_name="wavy_3obj",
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
