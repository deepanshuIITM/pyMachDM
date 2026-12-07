# **GUESS Subproblem**

The `GUESS_SubProblem()` function executes the optimization subproblem associated with the GUESS interactive MCDM procedure. It uses the current solutions, reference solutions, decision-maker preferences, objective classifications, and trained artificial neural network models to guide the subproblem search.

The function also uses the ideal and nadir points to support the optimization process and preference-related computations.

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
| `problem` | Definition of the multi-objective optimization problem. |
| `pop_size` | Population size used by the evolutionary algorithm for solving the GUESS subproblem. |
| `n_gen` | Number of generations performed during the optimization process. |
| `GUESS_Start_X` | Decision-variable vectors of the starting solutions used to initialize the GUESS subproblem. |
| `GUESS_Start_F` | Objective vectors corresponding to the starting solutions in `GUESS_Start_X`. |
| `GUESS_Ref_F` | Reference objective vector used to guide the GUESS subproblem search. |
| `parameters` | Preference-related parameters required by the GUESS procedure. |
| `I` | Objective classification information representing the current preferences of the decision-maker. |
| `ideal_point` | Ideal objective vector, containing the best known value of each objective. |
| `nadir_point` | Nadir objective vector, containing the worst objective values on the considered Pareto-front approximation. |
| `ANN_1` | Trained ANN model used to predict objective preference classifications. |
| `ANN_2` | Trained ANN model used to predict preference-related parameters associated with the predicted classifications. |
| `RNG` | Random number generator or seed used to control stochastic operations. |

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
    GUESS_SubProb_X,
    GUESS_SubProb_F,
    Class1,
    param1,
    I1,
    Class2,
    param2,
    I2
) = GUESS_SubProblem(...)
```

The returned values are described below.

| Output | Description |
|---|---|
| `GUESS_SubProb_X` | Decision-variable vectors of the solutions obtained from the GUESS subproblem optimization. |
| `GUESS_SubProb_F` | Objective-function values corresponding to the solutions in `GUESS_SubProb_X`. |
| `Class1` | First set of predicted objective preference classifications obtained using `ANN_1`. |
| `param1` | Preference-related parameters predicted using `ANN_2` for the first classification set. |
| `I1` | Dictionary containing the objective indices associated with the respective preference classes in `Class1`. |
| `Class2` | Second set of predicted objective preference classifications obtained using `ANN_1`. |
| `param2` | Preference-related parameters predicted using `ANN_2` for the second classification set. |
| `I2` | Dictionary containing the objective indices associated with the respective preference classes in `Class2`. |

The outputs `Class1` and `Class2`, together with their corresponding parameter values and objective-index dictionaries, provide two sets of preference information for subsequent decision-making operations.

**Note:** The precise distinction between the first and second classification sets, including how they are generated and selected, depends on the implementation of `GUESS_SubProblem()`. The descriptions above identify their roles without assuming a particular selection or ranking mechanism.