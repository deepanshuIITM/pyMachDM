import numpy as np

def predict_best_class_params(X_input, ANN_1, ANN_2):
    """
    For a given input X_input, predict:
        - best and next best class (from ANN_1)
        - indices corresponding to these classes
        - parameters predicted from ANN_2 (with zeros for class 1 and 3)

    Args:
        X_input : array-like, shape (n_features,)
        ANN_1 : trained classification model
        ANN_2 : trained regression model

    Returns:
        best_class, best_indices, best_parameters,
        next_best_class, next_best_indices, next_best_parameters
    """
    # Step 1: Predict classes with probabilities
    pred_probs = ANN_1.predict_with_prob(np.array([X_input]))
    pred_original = ANN_1.inverse_transform_predictions(pred_probs)
    
    # Extract probabilities and predicted class
    classes = np.hstack([d['predicted_class_original'] for d in pred_original])
    probs = np.vstack([d['probabilities'] for d in pred_original]).squeeze()  # shape (n_outputs, n_classes)
    
    # Step 2: Get best and next best class for each output
    best_class = np.argmax(probs, axis=1) + 1  # +1 if classes start from 1
    
    # Step 3: Get indices of each class
    def get_class_indices(classes_array):
        return {cl: np.where(classes_array == cl)[0] for cl in range(1, 5)}
    
    I_best = get_class_indices(best_class)
    
    best_indices = np.concatenate(list(I_best.values()))
    
    # Step 4: Predict parameters using ANN_2
    params = ANN_2.predict(np.array([X_input])).flatten()
    
    for idx in best_indices:
        if best_class[idx] in [1, 3]:
            params[idx] = 0.0
    best_parameters = params.copy()

    
    return best_class, I_best, best_parameters
