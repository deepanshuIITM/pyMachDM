import numpy as np

def param_i4(i1, i2, i4, fh, fh1, ideal_point, lamb):
    # Convert all to numpy arrays
    i1 = np.array(i1, dtype=int)
    i2 = np.array(i2, dtype=int)
    i4 = np.array(i4, dtype=int)

    # VALID INDICES only
    max_idx = len(fh) - 1
    i1 = i1[i1 <= max_idx]
    i2 = i2[i2 <= max_idx]
    i4 = i4[i4 <= max_idx]

    j = np.concatenate([i1, i2])
#     j = i1
    N = len(i4)
    rho = 0.00001

    # Avoid division by zero
    w = 1 / (fh - ideal_point + 1e-4)

    # Compute Term1
    Term1 = 0
    for t in j:
        Term1 += ((lamb[t] + rho) * w[t]) * (fh[t] - fh1[t])

    # Update fh1 for i4 indices only
    for idx in i4:
        denom = N * (lamb[idx] + rho) * w[idx]
        fh1[idx] = fh[idx] + (1 / denom) * Term1

    # Return the updated values for valid i4
    return fh1[i4]