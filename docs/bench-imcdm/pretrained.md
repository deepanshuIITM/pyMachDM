# 🧪 **Machine-DM Benchmark Problems**

This page presents the 29 benchmark problems supported by **Machine-DM**, identified as **MDMP01–MDMP29**. Each benchmark is associated with a Python problem class, a problem name used by `get_Myproblem()`, and a corresponding pre-trained artificial neural network (ANN) model.

The problem name is the string passed to `get_Myproblem()` to instantiate the corresponding problem. The ANN filename identifies the pre-trained model associated with that benchmark.

## 📚 **Pre-trained ANNs and Problem Mapping**

| Benchmark ID | Problem class (import) | Problem name (`get_Myproblem`) | Pre-trained ANN |
|---|---|---|---|
| MDMP01 | `Welded_Beam` | `"welded_beam"` | `1.Weld_Beam_MachineDM.joblib` |
| MDMP02 | `OSY_2Obj` | `"osy_2obj"` | `2.OSY_2Obj_MachineDM.joblib` |
| MDMP03 | `ZDT2_POW` | `"zdt2_pow"` | `3.ZDT2_MachineDM.joblib` |
| MDMP04 | `ZDT3_Problem` | `"zdt3_example"` | `4.ZDT3_2Obj_MachineDM.joblib` |
| MDMP05 | `WAVY_2Obj` | `"wavy_2obj_1"` | `5.Wavy_2Obj_MachineDM.joblib` |
| MDMP06 | `WAVY_2Obj` | `"wavy_2obj_2"` | `6.Wavy_2Obj_MachineDM.joblib` |
| MDMP07 | `Car_Side` | `"carside_1"` | `7.CarSide_MachineDM.joblib` |
| MDMP08 | `Car_Side` | `"carside_2"` | `8.CarSide_MachineDM.joblib` |
| MDMP09 | `FLOWER_3Obj` | `"flower_3obj"` | `9.FLOWER_3Obj_MachineDM.joblib` |
| MDMP10 | `DTLZ7` | `"dtlz7_1"` | `10.DTLZ7_MachineDM.joblib` |
| MDMP11 | `DTLZ7` | `"dtlz7_2"` | `11.DTLZ7_MachineDM.joblib` |
| MDMP12 | `MW8_Problem` | `"mw8_1"` | `12.MW8_MachineDM.joblib` |
| MDMP13 | `MW8_Problem` | `"mw8_2"` | `13.MW8_MachineDM.joblib` |
| MDMP14 | `WAVY_3Obj` | `"wavy_3obj"` | `14.Wavy_3Obj_MachineDM.joblib` |
| MDMP15 | `FLOW_3Obj` | `"flow_3obj"` | `15.FLOW_3Obj_MachineDM.joblib` |
| MDMP16 | `DPF4_Example` | `"dpf4_ex1"` | `16.DPF4_MachineDM.joblib` |
| MDMP17 | `DPF4_Example` | `"dpf4_ex2"` | `17.DPF4_MachineDM.joblib` |
| MDMP18 | `River` | `"river_ex1"` | `18.RIVER_MachineDM.joblib` |
| MDMP19 | `River` | `"river_ex2"` | `19.RIVER_MachineDM.joblib` |
| MDMP20 | `C2DTLZ2_5Obj` | `"c2dtlz2_5obj_ex1"` | `20.C2DTLZ2_MachineDM.joblib` |
| MDMP21 | `C2DTLZ2_5Obj` | `"c2dtlz2_5obj_ex2"` | `21.C2DTLZ2_MachineDM.joblib` |
| MDMP22 | `Knee_5obj` | `"knee_5obj"` | `22.Knee_5Obj_MachineDM.joblib` |
| MDMP23 | `WATER` | `"water_ex1"` | `23.WATER_MachineDM.joblib` |
| MDMP24 | `WATER` | `"water_ex2"` | `24.WATER_MachineDM.joblib` |
| MDMP25 | `Clutch_Brake` | `"clutch_ex1"` | `25.Clutch_Brake_MachineDM.joblib` |
| MDMP26 | `Clutch_Brake` | `"clutch_ex2"` | `26.Clutch_Brake_MachineDM.joblib` |
| MDMP27 | `NIMBUS_Bench` | `"nimbus_bench1"` | `27.NIMBUS_Bench_MachineDM.joblib` |
| MDMP28 | `NIMBUS_Bench` | `"nimbus_bench2"` | `28.NIMBUS_Bench_MachineDM.joblib` |
| MDMP29 | `DTLZ2_8obj` | `"dtlz2_8obj"` | `29.DTLZ2_8Obj_MachineDM.joblib` |

## 💡 **Usage**

To run Machine-DM, import the required problem classes, the problem factory function `get_Myproblem`, and `run_machdm`. The `problem_name` argument specifies the benchmark problem to be used.

```python
# Import required packages
import numpy as np
from pymachdm import run_machdm
from pymachdm.problems.problem_factory import River

# Define the starting point
Start_X = np.array([0.35, 0.35])

# Select the interactive MCDM method
methods = ["mod_guess"]

results = run_machdm(
    problem_name="river_ex2",
    method=method,
    x_start=Start_X,
    n_iter=15,
    ga_pop=100,
    ga_gen=200
)
```

In this example:

- `get_Myproblem` and the imported problem classes provide the problem definitions used by the problem factory.
- `problem_name="river_ex2"` selects the RIVER benchmark instance corresponding to MDMP19.
- `method` selects the interactive MCDM procedure. Available options include `"guess"`, `"stom"`, `"stem"`, `"nimbus"`, and `"mod_guess"`.
- `x_start` specifies the initial decision vector.
- `n_iter` specifies the number of interactive iterations.
- `ga_pop` and `ga_gen` specify the genetic algorithm population size and number of generations, respectively.
- `all_results` stores the results returned by each selected method.