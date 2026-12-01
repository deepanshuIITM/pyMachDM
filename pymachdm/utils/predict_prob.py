import numpy as np

def predict_class_parameters_probabilistic(X_input, ANN_1, ANN_2):
    """
    For a given input X_input, predict:
        - sampled class for each objective based on predicted probabilities
        - indices corresponding to these classes
        - parameters predicted from ANN_2 (zeros for class 1 and 3)
        - next-best class obtained by flipping the most uncertain objective
    
    Args:
        X_input : array-like, shape (n_features,)
        ANN_1 : trained classification model
        ANN_2 : trained regression model

    Returns:
        sampled_class, I_sampled, params_sampled,
        next_best_class, I_next, params_next
    """
    # Step 1: Predict class probabilities using ANN_1
    pred_probs = ANN_1.predict_with_prob(np.array([X_input]))
    pred_original = ANN_1.inverse_transform_predictions(pred_probs)

    # Extract probabilities
    probs = np.vstack([d['probabilities'] for d in pred_original]).squeeze()  # shape (n_obj, n_classes)
    n_obj, n_classes = probs.shape

    # Step 2: Sample classes using CDF
    sampled_class = []
    for prob_vector in probs:
        cdf = np.cumsum(prob_vector)
        r = np.random.rand()
        sampled_class.append(np.searchsorted(cdf, r) + 1)  # +1 if classes start from 1
    sampled_class = np.array(sampled_class)

    # Step 3: Get indices for each class
    def get_class_indices(classes_array):
        return {cl: np.where(classes_array == cl)[0] for cl in range(1, n_classes + 1)}

    I_sampled = get_class_indices(sampled_class)
    sampled_indices = np.concatenate(list(I_sampled.values()))

    # Step 4: Predict parameters using ANN_2
    params_sampled = ANN_2.predict(np.array([X_input])).flatten()
    for idx in sampled_indices:
        if sampled_class[idx] in [1, 3]:
            params_sampled[idx] = 0.0

    # Step 5: Generate next-best class by flipping the most uncertain objective
    # Compute uncertainty as difference between top-2 probabilities
    top2_idx = np.argsort(probs, axis=1)[:, -2:]
    top2_probs = np.take_along_axis(probs, top2_idx, axis=1)
    prob_gap = top2_probs[:, 1] - top2_probs[:, 0]
    flip_idx = np.argmin(prob_gap)  # flip the most uncertain objective

    second_best_class = top2_idx[:, 0] + 1
    next_best_class = sampled_class.copy()
    next_best_class[flip_idx] = second_best_class[flip_idx]

    I_next = get_class_indices(next_best_class)
    next_indices = np.concatenate(list(I_next.values()))
    params_next = ANN_2.predict(np.array([X_input])).flatten()
    for idx in next_indices:
        if next_best_class[idx] in [1, 3]:
            params_next[idx] = 0.0

    return sampled_class, I_sampled, params_sampled, next_best_class, I_next, params_next
