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
    STEM_SubProb_X,
    STEM_SubProb_F,
    STEM_SubProb_G,
    Class1,
    param1,
    I1,
    Class2,
    param2,
    I2
) = STEM_SubProblem(...)
```

| Output | Description |
|---|---|
| `STEM_SubProb_X` | Decision-variable vectors of the solutions obtained from the STEM subproblem. |
| `STEM_SubProb_F` | Objective-function values corresponding to the returned solutions. |
| `STEM_SubProb_G` | Constraint-function values corresponding to the returned solutions. |
| `Class1` | First set of objective classifications predicted using `ANN_1`. |
| `param1` | Preference-related parameters predicted using `ANN_2` for the first classification set. |
| `I1` | Dictionary mapping the objective classifications in the first set to their corresponding objective indices. |
| `Class2` | Second set of objective classifications predicted using `ANN_1`. |
| `param2` | Preference-related parameters predicted using `ANN_2` for the second classification set. |
| `I2` | Dictionary mapping the objective classifications in the second set to their corresponding objective indices. |

`STEM_SubProb_X`, `STEM_SubProb_F`, and `STEM_SubProb_G` represent the decision variables, objective values, and constraint values, respectively. The remaining outputs provide the predicted preference classifications and their associated parameters and objective-index mappings.