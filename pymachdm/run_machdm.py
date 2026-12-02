
import __main__
import numpy as np
import joblib
from pathlib import Path

from pymachdm.problems import get_Myproblem, get_symbolic_problem

from pymachdm.ann.multioutput_class import MultiOutputANN
from pymachdm.ann.multioutput_reg import MultiOutputANNRegressor, R2_Score

from pymachdm.machdm_imcdm.machine_dm import MachineDM
from pymachdm.machdm_imcdm.machdm_all import MachDM_iMCDM
from pymachdm.pareto import ParetoAnalyzer


# Register classes required by saved Joblib models
__main__.MachineDM = MachineDM
__main__.MachDM_iMCDM = MachDM_iMCDM
__main__.ParetoAnalyzer = ParetoAnalyzer
__main__.MultiOutputANN = MultiOutputANN
__main__.MultiOutputANNRegressor = MultiOutputANNRegressor
__main__.R2_Score = R2_Score


# Problem-to-model mapping
MODEL_FILES = {
    "welded_beam": "1.Weld_Beam_MachineDM.joblib",
    "osy_2Obj": "2.OSY_2Obj_MachineDM.joblib",
    "zdt2_pow": "3.ZDT2_MachineDM.joblib",
    "zdt3_example": "4.ZDT3_2Obj_MachineDM.joblib",
    "wavy_2obj_1": "5.Wavy_2Obj_MachineDM.joblib",
    "wavy_2obj_2": "6.Wavy_2Obj_MachineDM.joblib",
    "carside_1": "7.CarSide_MachineDM.joblib",
    "carside_2": "8.CarSide_MachineDM.joblib",
    "flower_3obj": "9.FLOWER_3Obj_MachineDM.joblib",
    "dtlz7_1": "10.DTLZ7_MachineDM.joblib",
    "dtlz7_2": "11.DTLZ7_MachineDM.joblib",
    "mw8_1": "12.MW8_MachineDM.joblib",
    "mw8_2": "13.MW8_MachineDM.joblib",
    "wavy_3obj": "14.Wavy_3Obj_MachineDM.joblib",
    "flow_3obj": "15.FLOW_3Obj_MachineDM.joblib",
    "dpf4_ex1": "16.DPF4_MachineDM.joblib",
    "dpf4_ex2": "17.DPF4_MachineDM.joblib",
    "river_ex1": "18.RIVER_MachineDM.joblib",
    "river_ex2": "19.RIVER_MachineDM.joblib",
    "c2dtlz2_5obj_ex1": "20.C2DTLZ2_MachineDM.joblib",
    "c2dtlz2_5obj_ex2": "21.C2DTLZ2_MachineDM.joblib",
    "knee_5obj": "22.Knee_5Obj_MachineDM.joblib",
    "water_ex1": "23.WATER_MachineDM.joblib",
    "water_ex2": "24.WATER_MachineDM.joblib",
    "clutch_ex1": "25.Clutch_Brake_MachineDM.joblib",
    "clutch_ex2": "26.Clutch_Brake_MachineDM.joblib",
    "nimbus_bench1": "27.NIMBUS_Bench_MachineDM.joblib",
    "nimbus_bench2": "28.NIMBUS_Bench_MachineDM.joblib",
    "dtlz2_8obj": "29.DTLZ2_8Obj_MachineDM.joblib",
}


# Method-to-function mapping
METHODS = {
    "guess": "MachDM_GUESS",
    "stom": "MachDM_STOM",
    "stem": "MachDM_STEM",
    "nimbus": "MachDM_NIMBUS",
    "mod_guess": "MachDM_Mod_GUESS",
}


def run_machdm(
    problem_name,
    method,
    x_start,
    n_iter=15,
    ga_pop=100,
    ga_gen=200,
    n_int_sol=1,
    RNG=142,
    **method_kwargs
):

    # Validate problem
    if problem_name not in MODEL_FILES:
        raise ValueError(
            f"No trained model registered for '{problem_name}'. "
            f"Available problems: {list(MODEL_FILES.keys())}"
        )

    # Validate method
    method = method.lower()

    if method not in METHODS:
        raise ValueError(
            f"Unknown method '{method}'. "
            f"Available methods: {list(METHODS.keys())}"
        )

    # Generate problems
    problem = get_Myproblem(problem_name)
    sym_problem = get_symbolic_problem("sym_" + problem_name)

    x_start = np.asarray(x_start, dtype=float)

    # Load trained model
    package_dir = Path(__file__).resolve().parent
    model_path = package_dir / "ANN_weights" / MODEL_FILES[problem_name]

    if not model_path.exists():
        raise FileNotFoundError(f"Model not found: {model_path}")

    machdm = joblib.load(model_path)

    # Initialize Machine-DM
    machine_dm = MachDM_iMCDM(
        problem=problem,
        sym_problem=sym_problem,
        machdm=machdm,
        x_Start=x_start,
        n_iter=n_iter,
        ga_pop=ga_pop,
        ga_gen=ga_gen,
        n_int_sol=n_int_sol,
        RNG=RNG
    )

    # Select interactive MCDM method
    method_function = getattr(machine_dm, METHODS[method], None)

    if method_function is None:
        raise AttributeError(
            f"{METHODS[method]} is not available in MachDM_iMCDM."
        )

    
    # Run selected method
    results = method_function(
        x_Start=x_start,
        n_iter=n_iter,
        ga_pop=ga_pop,
        ga_gen=ga_gen,
        n_int_sol=n_int_sol,
        RNG=RNG,
        **method_kwargs
    )

    # Store method-specific outputs
    if method == "guess":
        (
            X0, F0, SubX, SubF,
            X, F, Class, Param
        ) = results

        output = {
            "X0": X0,
            "F0": F0,
            "SubX": SubX,
            "SubF": SubF,
            "X": X,
            "F": F,
            "Class": Class,
            "Param": Param
        }

    elif method == "stem":
        (
            X0, F0, SubX, SubF,
            X, F, G, Class, Param
        ) = results

        output = {
            "X0": X0,
            "F0": F0,
            "SubX": SubX,
            "SubF": SubF,
            "X": X,
            "F": F,
            "G": G,
            "Class": Class,
            "Param": Param
        }

    elif method == "nimbus":
        (
            X0, F0, SubX, SubF,
            intX, intF, X, F, G, Class, Param
        ) = results

        output = {
            "X0": X0,
            "F0": F0,
            "SubX": SubX,
            "SubF": SubF,
            "intX": intX,
            "intF": intF,
            "X": X,
            "F": F,
            "G": G,
            "Class": Class,
            "Param": Param
        }

    elif method in ["stom", "mod_guess"]:
        (
            X0, F0, SubX, SubF,
            X, F, Class, Param
        ) = results

        output = {
            "X0": X0,
            "F0": F0,
            "SubX": SubX,
            "SubF": SubF,
            "X": X,
            "F": F,
            "Class": Class,
            "Param": Param
        }

    # Rank final solutions
    Ranks, Classes, Pref_Vals = machine_dm._Rank_Solutions(
        np.asarray(output["X"])
    )

    output.update({
        "Ranks": Ranks,
        "Classes": Classes,
        "Pref_Vals": Pref_Vals,
        "MachineDM": machine_dm
    })

    return output

