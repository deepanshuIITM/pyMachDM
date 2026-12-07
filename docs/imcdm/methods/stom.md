# **STOM Subproblem**

The `STOM_SubProblem()` function executes the optimization subproblem associated with the STOM (Satisficing Trade-Off Method) interactive MCDM procedure. It uses the current solutions, objective classifications, preference-related parameters, ideal and nadir points, and trained artificial neural networks to guide the evolutionary search toward solutions that reflect the decision-maker's preferences.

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
| `Start_Fa` | Objective-space information corresponding to the starting solutions, used in formulating the STOM subproblem. |
| `parameters` | Collection of parameters required by the STOM procedure. |
| `I` | Objective classification information representing the decision-maker's preferences. |
| `ideal_point` | Ideal point of the multi-objective optimization problem. |
| `nadir_point` | Nadir point of the multi-objective optimization problem. |
| `ANN_1` | Trained artificial neural network used for objective classification prediction. |
| `ANN_2` | Trained artificial neural network used for preference-related parameter prediction. |
| `RNG` | Random number generator used to control stochastic operations. |

## 🚀 **Calling the Function**

```python
result = STOM_SubProblem(
    problem=problem,
    pop_size=100,
    n_gen=200,
    STOM_Start_X=STOM_Start_X,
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
    STOM_SubProb_X,
    STOM_SubProb_F,
    Class1,
    param1,
    I1,
    Class2,
    param2,
    I2
) = STOM_SubProblem(...)
```

| Output | Description |
|---|---|
| `STOM_SubProb_X` | Decision-variable vectors of the solutions obtained from the STOM subproblem. |
| `STOM_SubProb_F` | Objective-function values corresponding to the returned solutions. |
| `Class1` | First set of objective classifications predicted using `ANN_1`. |
| `param1` | Preference-related parameters predicted using `ANN_2` for the first classification set. |
| `I1` | Dictionary mapping the objective classifications in the first set to their corresponding objective indices. |
| `Class2` | Second set of objective classifications predicted using `ANN_1`. |
| `param2` | Preference-related parameters predicted using `ANN_2` for the second classification set. |
| `I2` | Dictionary mapping the objective classifications in the second set to their corresponding objective indices. |

The returned decision and objective vectors represent the solutions obtained from the STOM optimization subproblem. The remaining outputs provide the predicted preference classifications, their associated parameters, and the corresponding objective-index mappings.