import numpy as np
import sympy as sp
from scipy.optimize import nnls

def compute_lambda(problem, point):
    """
    Compute λ ≥ 0, sum λ = 1 using NNLS projection.
    """

    n_var = problem.n_var
    n_obj = problem.n_obj

    # Symbolic variables
    x = sp.symbols(f'x0:{n_var}')

    # Get symbolic objectives
    try:
        f_sym = problem.evaluate_symbolic(x)
    except AttributeError:
        raise AttributeError(
            "Problem must define evaluate_symbolic(x) returning sympy objective expressions."
        )

    # Jacobian
    J_sym = sp.Matrix(f_sym).jacobian(x)

    # Lambdify
    J_func = sp.lambdify(x, J_sym, "numpy")

    # Numeric evaluation
    try:
        J_numeric = np.array(J_func(*point), dtype=float)

        # Guard against NaNs / infs
        if not np.all(np.isfinite(J_numeric)):
            raise ValueError("Invalid Jacobian")

        # Gram matrix eigenvalues
        gram = J_numeric @ J_numeric.T
        eigvals = np.linalg.eigvals(gram)

        if not np.all(np.isfinite(eigvals)):
            raise ValueError("Invalid eigenvalues")

    except Exception:
        # ---- EXIT IMMEDIATELY (break-equivalent) ----
        lambda_sol = 0.0
        eigvals = 0.0
        return lambda_sol, eigvals

    # ---------------------------------------------------------
    # Solve J^T λ = 0 using NNLS
    # ---------------------------------------------------------
    A = J_numeric.T            # shape: (n_var, n_obj)
    b = np.zeros(n_var)

    lam_nnls, _ = nnls(A, b)
    print("Lambdas:", lam_nnls)

    # If solution is all zero (rank deficiency)
    if np.allclose(lam_nnls, 0):
        lam_nnls = np.ones(n_obj)

    # Normalize: sum λ = 1
    lambda_sol = lam_nnls / np.sum(lam_nnls)

    # Projection (numerical safety)
    lambda_sol = np.maximum(lambda_sol, 0)
    lambda_sol = lambda_sol / np.sum(lambda_sol)

    return lambda_sol, eigvals
