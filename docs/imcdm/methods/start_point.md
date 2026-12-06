# **Common Starting Point**

The `GUESS_Start_Point()` function generates the initial set of solutions used to initialize the interactive MCDM process. It performs the initial optimization and prepares the solution information required by the subsequent iterations.

This function is **common to all interactive MCDM procedures** implemented in pyMachDM, including GUESS, STEM, STOM, and NIMBUS. Therefore, the same starting-point generation procedure is used irrespective of the selected interactive MCDM method. Use `<iMCDM_Name>_Start_Point()` for a given iMCDM method.

## 📝 **Function Signature**

```python
GUESS_Start_Point(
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

## **📥 Input Parameters**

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

## **🚀 Calling the Function**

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

## **📤 Return Values**

The function returns a tuple containing eight outputs:

```python
(
    result_1,
    result_2,
    result_3,
    result_4,
    result_5,
    result_6,
    result_7,
    result_8
) = GUESS_Start_Point(...)
```

These outputs contain the initial optimization and solution information required by the subsequent interactive decision-making iterations.

**Note:** `GUESS_Start_Point()` is a common initialization routine. Its name reflects its original implementation, but it is not exclusive to the GUESS procedure.