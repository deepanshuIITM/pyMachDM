# **Predicting Classes and Parameters**

The pyMachDM utility module provides three functions for predicting objective classification labels and their associated preference parameters using trained artificial neural networks (ANNs).

The functions use two trained models:

- **ANN_1:** Classification model that predicts the objective classes.
- **ANN_2:** Regression model that predicts the preference parameters associated with the predicted classes.

The three functions offer different prediction strategies depending on whether the user requires the best predicted classification, an alternative classification, or probabilistic sampling.

## 🧠 **Available Functions**

| Function | Prediction strategy |
|---|---|
| `predict_best_class_params()` | Predicts the best and next-best class configurations. |
| `predict_class_parameters()` | Predicts the best class and generates a next-best class by flipping one objective. |
| `predict_class_parameters_probabilistic()` | Samples objective classes using predicted probabilities and generates an alternative by flipping the most uncertain objective. |

## 🎯 **Predict Best**

The `predict_best_class_params()` function predicts the best and next-best objective classification configurations using ANN_1. It also identifies the objective indices associated with these classifications and predicts the corresponding preference parameters using ANN_2.

For objectives belonging to classes 1 and 3, the predicted parameters are set to zero.

- **Function Signature**

```python
predict_best_class_params(
    X_input,
    ANN_1,
    ANN_2
)
```

- **Input Parameters**

| Parameter | Description |
|---|---|
| `X_input` | Input feature vector. Expected shape: `(n_features,)`. |
| `ANN_1` | Trained classification model used to predict objective classes. |
| `ANN_2` | Trained regression model used to predict preference parameters. |

- **Calling the Function**

```python
from pymachdm.utilities import predict_best_class_params

best_class, best_indices, best_parameters = predict_best_class_params(
    X_input,
    ANN_1,
    ANN_2
)
```

- **Return Values**

| Output | Description |
|---|---|
| `best_class` | Predicted best objective classification configuration. |
| `best_indices` | Dictionary containing the objective indices corresponding to the predicted classes. |
| `best_parameters` | Predicted preference parameters. Parameters corresponding to classes 1 and 3 are set to zero. |

## 🔄 **Predict Best and Next-Best**

The `predict_class_parameters()` function predicts the best objective classification configuration and generates an alternative, next-best configuration.

The next-best configuration is obtained by flipping the classification of one objective relative to the best configuration. The function also identifies the objective indices associated with both configurations and predicts their corresponding preference parameters using ANN_2.

For objectives belonging to classes 1 and 3, the predicted parameters are set to zero.

- **Function Signature**

```python
predict_class_parameters(
    X_input,
    ANN_1,
    ANN_2
)
```

- **Input Parameters**

| Parameter | Description |
|---|---|
| `X_input` | Input feature vector. Expected shape: `(n_features,)`. |
| `ANN_1` | Trained classification model used to predict objective classes. |
| `ANN_2` | Trained regression model used to predict preference parameters. |

- **Calling the Function**

```python
from pymachdm.utilities import predict_class_parameters

(
    best_class,
    I_best,
    best_parameters,
    next_best_class,
    I_next,
    next_best_parameters
) = predict_class_parameters(
    X_input,
    ANN_1,
    ANN_2
)
```

- **Return Values**

| Output | Description |
|---|---|
| `best_class` | Predicted best objective classification configuration. |
| `I_best` | Dictionary containing the objective indices corresponding to the best classification. |
| `best_parameters` | Predicted preference parameters for the best classification. |
| `next_best_class` | Alternative classification obtained by flipping one objective relative to the best classification. |
| `I_next` | Dictionary containing the objective indices corresponding to the next-best classification. |
| `next_best_parameters` | Predicted preference parameters for the next-best classification. |

## 🎲 **Probabilistic Prediction**

The `predict_class_parameters_probabilistic()` function uses the predicted class probabilities from ANN_1 to sample an objective classification configuration.

Unlike deterministic prediction, this approach incorporates probabilistic sampling when assigning classes to individual objectives. It also generates an alternative classification by flipping the most uncertain objective.

The corresponding preference parameters are predicted using ANN_2. Parameters associated with classes 1 and 3 are set to zero.

- **Function Signature**

```python
predict_class_parameters_probabilistic(
    X_input,
    ANN_1,
    ANN_2
)
```

- **Input Parameters**

| Parameter | Description |
|---|---|
| `X_input` | Input feature vector. Expected shape: `(n_features,)`. |
| `ANN_1` | Trained classification model used to obtain objective-class probabilities. |
| `ANN_2` | Trained regression model used to predict preference parameters. |

- **Calling the Function**

```python
from pymachdm.utilities import predict_class_parameters_probabilistic

(
    sampled_class,
    I_sampled,
    params_sampled,
    next_best_class,
    I_next,
    params_next
) = predict_class_parameters_probabilistic(
    X_input,
    ANN_1,
    ANN_2
)
```

- **Return Values**

| Output | Description |
|---|---|
| `sampled_class` | Objective classification configuration sampled using the predicted class probabilities. |
| `I_sampled` | Dictionary containing the objective indices corresponding to the sampled classes. |
| `params_sampled` | Predicted preference parameters for the sampled classification. |
| `next_best_class` | Alternative classification obtained by flipping the most uncertain objective. |
| `I_next` | Dictionary containing the objective indices corresponding to the alternative classification. |
| `params_next` | Predicted preference parameters for the alternative classification. |

## 📊 **Comparison of Prediction Strategies**

| Feature | Best Class | Best and Next-Best | Probabilistic |
|---|:---:|:---:|:---:|
| Uses ANN_1 | ✓ | ✓ | ✓ |
| Uses ANN_2 | ✓ | ✓ | ✓ |
| Predicts best classification | ✓ | ✓ | — |
| Generates alternative classification | ✓ | ✓ | ✓ |
| Uses probabilistic sampling | — | — | ✓ |
| Flips one objective | — | ✓ | ✓ |
| Flips most uncertain objective | — | — | ✓ |

## 💡 **Notes**

- All three functions require a feature vector `X_input` and two trained neural-network models.
- ANN_1 predicts objective classifications, while ANN_2 predicts the associated preference parameters.
- Preference parameters corresponding to classes 1 and 3 are set to zero.
- The probabilistic function provides an alternative to deterministic class prediction by sampling from the predicted class probabilities.
- The next-best configurations provide alternative preference representations that can be considered during Machine-DM decision-making.