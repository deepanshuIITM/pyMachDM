# **Modified GUESS Subproblem**

The `COIN_SubProblem()` function executes the optimization subproblem associated with the Modified GUESS interactive MCDM procedure. It uses the current solutions, reference solutions, decision-maker preferences, objective classifications, and trained artificial neural network models to guide the subproblem search.

The function also uses the ideal and nadir points and the decision-variable bounds to support the optimization process.

## 📝 **Function Signature**

```python
COIN_SubProblem(
    problem,
    pop_size,
    n_gen,
    COIN_Start_X,
    COIN_Start_F,
    COIN_Ref_F,
    parameters,
    I,
    ideal_point,
    nadir_point,
    lb,
    ub,
    ANN_1,
    ANN_2,
    RNG
)
```

## 📥 **Input Parameters**

| Parameter | Description |
|---|---|
| `problem` | Definition of the multi-objective optimization problem. |
| `pop_size` | Population size used by the evolutionary algorithm for solving the COIN subproblem. |
| `n_gen` | Number of generations performed during the optimization process. |
| `COIN_Start_X` | Decision-variable vectors of the starting solutions used to initialize the COIN subproblem. |
| `COIN_Start_F` | Objective vectors corresponding to the starting solutions in `COIN_Start_X`. |
| `COIN_Ref_F` | Reference objective vector used to guide the COIN subproblem search. |
| `parameters` | Preference-related parameters used to formulate the COIN subproblem. |
| `I` | Objective classification information representing the current preferences of the decision-maker. |
| `ideal_point` | Ideal objective vector, containing the best known value of each objective. |
| `nadir_point` | Nadir objective vector, containing the worst objective values on the considered Pareto front approximation. |
| `lb` | Lower bounds of the decision variables. |
| `ub` | Upper bounds of the decision variables. |
| `ANN_1` | Trained ANN model used to predict objective preference classifications. |
| `ANN_2` | Trained ANN model used to predict preference-related parameters associated with the predicted classifications. |
| `RNG` | Random number generator or seed used to control stochastic operations. |

## 🚀 **Calling the Function**

```python
result = COIN_SubProblem(
    problem=problem,
    pop_size=100,
    n_gen=200,
    COIN_Start_X=COIN_Start_X,
    COIN_Start_F=COIN_Start_F,
    COIN_Ref_F=COIN_Ref_F,
    parameters=parameters,
    I=I,
    ideal_point=ideal_point,
    nadir_point=nadir_point,
    lb=lb,
    ub=ub,
    ANN_1=ANN_1,
    ANN_2=ANN_2,
    RNG=RNG
)
```

Replace the example variables with the corresponding inputs from your optimization problem and Modified GUESS configuration.

## 📤 **Return Values**

The function returns a tuple containing eight outputs:

```python
(
    COIN_SubProb_X,
    COIN_SubProb_F,
    Class1,
    param1,
    I1,
    Class2,
    param2,
    I2
) = COIN_SubProblem(...)
```

The returned values are described below.

| Output | Description |
|---|---|
| `COIN_SubProb_X` | Decision-variable vectors of the solutions obtained from the COIN subproblem optimization. |
| `COIN_SubProb_F` | Objective-function values corresponding to the solutions in `COIN_SubProb_X`. |
| `Class1` | First set of predicted objective preference classifications obtained using `ANN_1`. |
| `param1` | Preference-related parameters predicted using `ANN_2` for the first classification set. |
| `I1` | Dictionary containing the objective indices associated with the respective preference classes in `Class1`. |
| `Class2` | Second set of predicted objective preference classifications obtained using `ANN_1`. |
| `param2` | Preference-related parameters predicted using `ANN_2` for the second classification set. |
| `I2` | Dictionary containing the objective indices associated with the respective preference classes in `Class2`. |

The outputs `Class1` and `Class2`, together with their corresponding parameter values and objective-index dictionaries, provide two sets of preference information for subsequent decision-making operations.

**Note:** The precise distinction between the first and second classification sets, including how they are generated and selected, depends on the implementation of `COIN_SubProblem()`. The descriptions above identify their roles without assuming a particular selection or ranking mechanism.