# **STOM Subproblem**

The `STOM_SubProblem()` function executes the optimization subproblem associated with the STOM interactive MCDM procedure. It uses the current solutions, decision-maker preference information, problem-specific bounding information, and trained artificial neural networks to guide the search toward preferred regions of the objective space.

## 📝 **Function Signature**

```python
STOM_SubProblem(
    problem,
    pop_size,
    n_gen,
    STOM_Start_X,
    Start_Fa,
    parameters,
    I,
    ideal_point,
    nadir_point,
    ANN_1,
    ANN_2,
    RNG
)
```

## 📥 **Input Parameters**

| Parameter | Description |
|---|---|
| `problem` | Multi-objective optimization problem definition. |
| `pop_size` | Population size used by the evolutionary algorithm. |
| `n_gen` | Number of generations for the optimization process. |
| `STOM_Start_X` | Decision-variable vectors representing the starting solutions for the STOM subproblem. |
| `Start_Fa` | Objective vectors corresponding to the starting solutions. |
| `parameters` | Collection of parameters required by the STOM procedure. |
| `I` | Objective classification information representing the decision-maker's preferences. |
| `ideal_point` | Ideal point of the multi-objective optimization problem. |
| `nadir_point` | Nadir point of the multi-objective optimization problem. |
| `ANN_1` | Trained artificial neural network used for objective classification prediction. |
| `ANN_2` | Trained artificial neural network used for preference-related prediction. |
| `RNG` | Random number generator used to control stochastic operations. |

## 🚀 **Calling the Function**

```python
result = STOM_SubProblem(
    problem=problem,
    pop_size=100,
    n_gen=200,
    STOM_Start_X=Start_X,
    Start_Fa=Start_Fa,
    parameters=parameters,
    I=I,
    ideal_point=ideal_point,
    nadir_point=nadir_point,
    ANN_1=ANN_1,
    ANN_2=ANN_2,
    RNG=RNG
)
```

Replace the example variables with the corresponding inputs from your optimization problem and STOM configuration.

## 📤 **Return Values**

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
) = STOM_SubProblem(...)
```

The returned values contain the optimization results and associated solution information generated during the STOM subproblem execution.

**Note:** The exact meaning and ordering of the eight return values should be confirmed from the function implementation.