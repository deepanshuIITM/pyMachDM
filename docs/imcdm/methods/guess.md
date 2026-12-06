# **GUESS Subproblem**

The `GUESS_SubProblem()` function executes the optimization subproblem associated with the GUESS interactive MCDM procedure. It takes the optimization problem, evolutionary algorithm settings, current and reference solutions, decision-maker preferences, objective classifications, bounding information, trained artificial neural networks, and random number generator as inputs.

## 📝 **Function Signature**

```python
GUESS_SubProblem(
    problem,
    pop_size,
    n_gen,
    GUESS_Start_X,
    GUESS_Start_F,
    GUESS_Ref_F,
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
| `GUESS_Start_X` | Initial decision-variable vectors. |
| `GUESS_Start_F` | Objective vectors corresponding to the initial solutions. |
| `GUESS_Ref_F` | Reference objective vector used to guide the GUESS subproblem. |
| `parameters` | Collection of parameters required by the GUESS procedure. |
| `I` | Objective classification information representing the decision-maker's preferences. |
| `ideal_point` | Ideal point of the multi-objective optimization problem. |
| `nadir_point` | Nadir point of the multi-objective optimization problem. |
| `ANN_1` | Trained artificial neural network used for objective classification prediction. |
| `ANN_2` | Trained artificial neural network used for preference-related prediction. |
| `RNG` | Random number generator used to control stochastic operations. |

## 🚀 **Calling the Function**

```python
result = GUESS_SubProblem(
    problem=problem,
    pop_size=100,
    n_gen=200,
    GUESS_Start_X=Start_X,
    GUESS_Start_F=Start_F,
    GUESS_Ref_F=Ref_F,
    parameters=parameters,
    I=I,
    ideal_point=ideal_point,
    nadir_point=nadir_point,
    ANN_1=ANN_1,
    ANN_2=ANN_2,
    RNG=RNG
)
```

Replace the example variables with the corresponding inputs from your optimization problem and GUESS configuration.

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
) = GUESS_SubProblem(...)
```

The returned values include optimization results and associated solution information, including integer-indexed dictionaries of solution indices.

**Note:** Refer to the function implementation for the exact meaning, structure, and ordering of the eight returned values.