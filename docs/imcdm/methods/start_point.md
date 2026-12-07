# **Common Starting Point**

The `<iMCDM_Name>_Start_Point()` function generates the initial set of solutions used to initialize an interactive multi-criteria decision-making (MCDM) process. It performs the initial optimization and prepares the solution information required by subsequent decision-making iterations.

This function is common to all interactive MCDM procedures implemented in pyMachDM, including GUESS, STEM, STOM, and NIMBUS. Therefore, the same starting-point generation procedure is used irrespective of the selected interactive MCDM method. The function name follows the convention `<iMCDM_Name>_Start_Point()`, where `<iMCDM_Name>` is replaced by the selected method name.

## 📝 **Function Signature**

```python
<iMCDM_Name>_Start_Point(
    problem,
    Start_point_X,
    pop_size,
    n_gen,
    xl,
    xu,
    ideal_point,
    nadir_point,
    ANN_1,
    ANN_2,
    RNG
)
```

For example, the corresponding function names are `GUESS_Start_Point()`, `STEM_Start_Point()`, `STOM_Start_Point()`, and `NIMBUS_Start_Point()`.

## 📥 **Input Parameters**

| Parameter | Description |
|---|---|
| `problem` | Multi-objective optimization problem definition. |
| `Start_point_X` | Initial decision-variable vector used to generate the starting solutions. |
| `pop_size` | Population size used by the evolutionary algorithm. |
| `n_gen` | Number of generations for the initial optimization. |
| `xl` | Lower bounds of the decision variables. |
| `xu` | Upper bounds of the decision variables. |
| `ideal_point` | Ideal point of the multi-objective optimization problem. |
| `nadir_point` | Nadir point of the multi-objective optimization problem. |
| `ANN_1` | Trained artificial neural network used for objective classification prediction. |
| `ANN_2` | Trained artificial neural network used for preference-related prediction. |
| `RNG` | Random number generator used to control stochastic operations. |

## 🚀 **Calling the Function**

The following example illustrates the initialization procedure using GUESS. Replace `GUESS` with `STEM`, `STOM`, or `NIMBUS` to use the corresponding starting-point function.

```python
Start_Point = GUESS_Start_Point(
    problem=problem,
    Start_point_X=Start_X,
    pop_size=100,
    n_gen=200,
    xl=xl,
    xu=xu,
    ideal_point=ideal_point,
    nadir_point=nadir_point,
    ANN_1=ANN_1,
    ANN_2=ANN_2,
    RNG=RNG
)
```

## 📤 **Return Values**

The starting-point function returns either eight or nine outputs, depending on the selected interactive MCDM procedure.

* **GUESS and STOM**

The GUESS and STOM starting-point functions return eight outputs:

```python
(
    Subprob_X,
    Subprob_F,
    Class1,
    param1,
    I1,
    Class2,
    param2,
    I2
) = <iMCDM_Name>_Start_Point(...)
```

* **STEM and NIMBUS**

The STEM and NIMBUS starting-point functions return nine outputs. The constraint-function values are included as the third output:

```python
(
    Subprob_X,
    Subprob_F,
    Subprob_G,
    Class1,
    param1,
    I1,
    Class2,
    param2,
    I2
) = <iMCDM_Name>_Start_Point(...)
```

For STEM and NIMBUS, `Subprob_X`, `Subprob_F`, and `Subprob_G` correspond to the decision-variable vectors, objective-function values, and constraint-function values, respectively.

The remaining outputs contain the predicted objective classifications, associated preference-related parameters, and objective-index mappings required by subsequent interactive decision-making iterations.

**Note:** `GUESS_Start_Point()` is the original function name, but the starting-point generation procedure is common to all four interactive MCDM methods. Use the corresponding `<iMCDM_Name>_Start_Point()` function for the selected method.