import numpy as np
import sympy as sp
from scipy.optimize import nnls

def compute_lambda_const(problem, point):
    """
    Compute non-negative multipliers λ for objectives and constraints:

        minimize ||A λ||  subject to  λ >= 0,  sum λ = 1

    where A = [J_obj; J_con]^T is the stacked Jacobian matrix.
    """

    n_var = problem.n_var
    n_obj = problem.n_obj

    # ---------------------------------------------------------
    # 1. Symbolic variables
    # ---------------------------------------------------------
    x = sp.symbols(f'x0:{n_var}')

    # ---------------------------------------------------------
    # 2. Get symbolic objectives
    # ---------------------------------------------------------
    try:
        f_sym = problem.evaluate_symbolic(x)
    except AttributeError:
        raise AttributeError("Problem must define evaluate_symbolic(x) returning sympy objective expressions.")

    # ---------------------------------------------------------
    # 3. Get symbolic constraints (if any)
    # ---------------------------------------------------------
    try:
        g_sym = problem.constraint_symbolic(x)   # user must implement this
    except AttributeError:
        g_sym = []  # no constraints

    # convert to list
    if not isinstance(g_sym, (list, tuple)):
        g_sym = [g_sym]

    n_con = len(g_sym)

    # ---------------------------------------------------------
    # 4. Build combined vector of objectives + constraints
    # ---------------------------------------------------------
    F_sym = list(f_sym) + list(g_sym)   # total m = n_obj + n_con

    # ---------------------------------------------------------
    # 5. Jacobian of all functions
    # ---------------------------------------------------------
    J_sym = sp.Matrix(F_sym).jacobian(x)

    # lambdify functions
    J_func = sp.lambdify(x, J_sym, "numpy")

    # numeric eval
    J_numeric = np.array(J_func(*point), dtype=float)  # shape (m × n_var)
    
    # ---------------------------------------------------------
    # 6. Gram matrix eigenvalues (for conditioning)
    # ---------------------------------------------------------
    gram = J_numeric @ J_numeric.T
    eigvals = np.linalg.eigvals(gram)

    # ---------------------------------------------------------
    # 7. Solve J^T λ = 0 using NNLS
    # ---------------------------------------------------------
    m = n_obj + n_con  # total number of multipliers

    A = J_numeric.T     # shape (n_var × m)
    b = np.zeros(n_var)

    # Solve min ||A λ - b||  s.t λ ≥ 0
    lambda_raw, _ = nnls(A, b)

    # fallback if all-zero (degenerate)
    if np.allclose(lambda_raw, 0):
        lambda_raw = np.ones(m)

    # normalize: ∑ λ = 1
    lambda_sol = np.maximum(lambda_raw, 0)
    lambda_sol /= np.sum(lambda_sol)

    return lambda_sol, eigvals
