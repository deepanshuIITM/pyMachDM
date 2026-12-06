## **NIMBUS Subproblem**

The `NIMBUS_SubProblem()` function executes the optimization subproblem associated with the NIMBUS interactive MCDM procedure. It uses the current solutions, objective classifications, decision-maker preferences, problem-specific bounding information, and trained artificial neural networks to guide the search toward preferred regions of the objective space.

### 📝 **Function Signature**

```python
NIMBUS_SubProblem(
    problem,
    pop_size,
    n_gen,
    NIM_Start_X,
    NIM_Start_F,
    parameters,
    I,
    ideal_point,
    nadir_point,
    ANN_1,
    ANN_2,
    RNG
)
```

### 📥 **Input Parameters**

| Parameter | Description |
|---|---|
| `problem` | Multi-objective optimization problem definition. |
| `pop_size` | Population size used by the evolutionary algorithm. |
| `n_gen` | Number of generations for the optimization process. |
| `NIM_Start_X` | Decision-variable vectors representing the starting solutions for the NIMBUS subproblem. |
| `NIM_Start_F` | Objective vectors corresponding to the starting solutions. |
| `parameters` | Collection of parameters required by the NIMBUS procedure. |
| `I` | Objective classification information representing the decision-maker's preferences. |
| `ideal_point` | Ideal point of the multi-objective optimization problem. |
| `nadir_point` | Nadir point of the multi-objective optimization problem. |
| `ANN_1` | Trained artificial neural network used for objective classification prediction. |
| `ANN_2` | Trained artificial neural network used for preference-related prediction. |
| `RNG` | Random number generator used to control stochastic operations. |

### 🚀 **Function Calling**

```python
result = NIMBUS_SubProblem(
    problem=problem,
    pop_size=100,
    n_gen=200,
    NIM_Start_X=Start_X,
    NIM_Start_F=Start_F,
    parameters=parameters,
    I=I,
    ideal_point=ideal_point,
    nadir_point=nadir_point,
    ANN_1=ANN_1,
    ANN_2=ANN_2,
    RNG=RNG
)
```

Replace the example variables with the corresponding inputs from your optimization problem and NIMBUS configuration.

### 📤 **Return Values**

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
) = NIMBUS_SubProblem(...)
```

The returned values contain the optimization results and associated solution information generated during the NIMBUS subproblem execution.

**Note:** The exact meaning and ordering of the nine return values should be confirmed from the function implementation.

## **NIMBUS Intermediate Solutions**

The `NIMBUS_Intermediate()` function generates intermediate solutions for the NIMBUS interactive MCDM procedure. It uses the selected NIMBUS solutions as starting points and generates additional alternatives to facilitate the exploration of trade-offs between the preferred solutions.

### 📝 **Function Signature**

```python
NIMBUS_Intermediate(
    problem,
    pop_size,
    n_gen,
    N_Soln,
    NIM_Sol1_X,
    NIM_Sol2_X,
    ideal_point,
    nadir_point,
    ANN_1,
    ANN_2
)
```

### 📥 **Input Parameters**

| Parameter | Description |
|---|---|
| `problem` | Multi-objective optimization problem definition. |
| `pop_size` | Population size used by the evolutionary algorithm. |
| `n_gen` | Number of generations for the optimization process. |
| `N_Soln` | Number of intermediate solutions to be generated. |
| `NIM_Sol1_X` | Decision-variable vectors corresponding to the first selected NIMBUS solution. |
| `NIM_Sol2_X` | Decision-variable vectors corresponding to the second selected NIMBUS solution. |
| `ideal_point` | Ideal point of the multi-objective optimization problem. |
| `nadir_point` | Nadir point of the multi-objective optimization problem. |
| `ANN_1` | Trained artificial neural network used for objective classification prediction. |
| `ANN_2` | Trained artificial neural network used for preference-related prediction. |

### 🚀 **Function Calling**

```python
result = NIMBUS_Intermediate(
    problem=problem,
    pop_size=100,
    n_gen=200,
    N_Soln=5,
    NIM_Sol1_X=Sol1_X,
    NIM_Sol2_X=Sol2_X,
    ideal_point=ideal_point,
    nadir_point=nadir_point,
    ANN_1=ANN_1,
    ANN_2=ANN_2
)
```

Replace the example variables with the corresponding inputs from your optimization problem and NIMBUS configuration.

### 📤 **Return Values**

The function returns a tuple containing five outputs:

```python
(
    intermediate_F,
    result_2,
    result_3,
    result_4,
    result_5
) = NIMBUS_Intermediate(...)
```

The first output, `intermediate_F`, represents the objective vectors of the generated intermediate solutions. The remaining outputs contain additional solution information produced during the intermediate-solution generation process.

**Note:** The exact meaning and ordering of the remaining four return values should be confirmed from the function implementation.