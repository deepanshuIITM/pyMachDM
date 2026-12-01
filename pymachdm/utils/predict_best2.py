import numpy as np

def predict_class_parameters(X_input, ANN_1, ANN_2):
    """
    For a given input X_input, predict:
        - best and next-best class (next-best differs from best by flipping one objective)
        - indices corresponding to these classes
        - parameters predicted from ANN_2 (zeros for class 1 and 3)

    Args:
        X_input : array-like, shape (n_features,)
        ANN_1 : trained classification model
        ANN_2 : trained regression model

    Returns:
        best_class, I_best, best_parameters,
        next_best_class, I_next, next_best_parameters
    """
    # Step 1: Predict class probabilities using ANN_1
    pred_probs = ANN_1.predict_with_prob(np.array([X_input]))
    pred_original = ANN_1.inverse_transform_predictions(pred_probs)

    # Extract probabilities and predicted class
    probs = np.vstack([d['probabilities'] for d in pred_original]).squeeze()  # shape (n_obj, n_classes)
    
    # Step 2: Identify top-2 classes and their probabilities
    top2_idx = np.argsort(probs, axis=1)[:, -2:]         # last two indices per objective
    top2_probs = np.take_along_axis(probs, top2_idx, axis=1)

    best_class = top2_idx[:, 1] + 1                      # +1 if classes start from 1
    second_best_class = top2_idx[:, 0] + 1

    # Step 3: Compute probability gaps and choose one objective to flip
    prob_gap = top2_probs[:, 1] - top2_probs[:, 0]
    flip_idx = np.argmin(prob_gap)                       # flip the most uncertain objective

    next_best_class = best_class.copy()
    next_best_class[flip_idx] = second_best_class[flip_idx]

    # Step 4: Get indices for each class
    def get_class_indices(classes_array):
        return {cl: np.where(classes_array == cl)[0] for cl in range(1, 5)}
    
    I_best = get_class_indices(best_class)
    I_next = get_class_indices(next_best_class)

    best_indices = np.concatenate(list(I_best.values()))
    next_best_indices = np.concatenate(list(I_next.values()))

    # Step 5: Predict parameters using ANN_2
    params_best = ANN_2.predict(np.array([X_input])).flatten()
    params_next = ANN_2.predict(np.array([X_input])).flatten()

    # Set parameters to zero for classes 1 and 3
    for idx in best_indices:
        if best_class[idx] in [1, 3]:
            params_best[idx] = 0.0
    for idx in next_best_indices:
        if next_best_class[idx] in [1, 3]:
            params_next[idx] = 0.0

    return best_class, I_best, params_best, next_best_class, I_next, params_next
