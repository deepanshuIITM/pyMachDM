# **STEM Subproblem**

The `STEM_SubProblem()` function executes the optimization subproblem associated with the STEM interactive MCDM procedure. It uses the current solutions, objective classifications, problem-specific bounding information, and trained artificial neural networks to guide the search toward solutions that reflect the decision-maker's preferences.

## 📝 **Function Signature**

```python
STEM_SubProblem(
    problem,
    pop_size,
    n_gen,
    STEM_Start_X,
    STEM_Start_F,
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
| `STEM_Start_X` | Decision-variable vectors representing the starting solutions for the STEM subproblem. |
| `STEM_Start_F` | Objective vectors corresponding to the starting solutions. |
| `parameters` | Collection of parameters required by the STEM procedure. |
| `I` | Objective classification information representing the decision-maker's preferences. |
| `ideal_point` | Ideal point of the multi-objective optimization problem. |
| `nadir_point` | Nadir point of the multi-objective optimization problem. |
| `ANN_1` | Trained artificial neural network used for objective classification prediction. |
| `ANN_2` | Trained artificial neural network used for preference-related prediction. |
| `RNG` | Random number generator used to control stochastic operations. |

## 🚀 **Calling the Function**

```python
result = STEM_SubProblem(
    problem=problem,
    pop_size=100,
    n_gen=200,
    STEM_Start_X=Start_X,
    STEM_Start_F=Start_F,
    parameters=parameters,
    I=I,
    ideal_point=ideal_point,
    nadir_point=nadir_point,
    ANN_1=ANN_1,
    ANN_2=ANN_2,
    RNG=RNG
)
```

Replace the example variables with the corresponding inputs from your optimization problem and STEM configuration.

## 📤 **Return Values**

The function returns a tuple containing nine outputs:

```python
(
    result_1,
    result_2,
    result_3,
    result_4,
    result_5,
    result_6,
    result_7,
    result_8,
    result_9
) = STEM_SubProblem(...)
```

The returned values contain the optimization results and associated solution information generated during the STEM subproblem execution.

**Note:** The exact meaning and ordering of the nine return values should be confirmed from the function implementation.