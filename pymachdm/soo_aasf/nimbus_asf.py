import numpy as np
from pymoo.core.problem import ElementwiseProblem

class NIMBUS_Problem(ElementwiseProblem):
    def __init__(self, problem=None, start_F=None, eps=None, i1=None, i2=None, i3=None, i4=None, mode=None,
                 ideal_point=None, nadir_point=None):

        self.problem = problem
        self.start_F = np.array(start_F)
        self.eps = eps

        self.i1 = np.array(i1) if i1 is not None else np.array([])
        self.i2 = np.array(i2) if i2 is not None else np.array([])
        self.i3 = np.array(i3) if i3 is not None else np.array([])
        self.i4 = np.array(i4) if i4 is not None else np.array([])
        self.mode = mode
        self.n_ieq = len(self.i1) + len(self.i2) + len(self.i3) + len(self.i4)

        self.ideal_point = np.array(ideal_point)
        self.nadir_point = np.array(nadir_point)
        self.rho = 0.001
#         print("Ideal, Nadir:", ideal_point, nadir_point)
        # Count constraints from the base problem
        n_ieq_constr_base = getattr(problem, "n_ieq_constr", 0)
        n_eq_constr_base = getattr(problem, "n_eq_constr", 0)

        # For NIMBUS 'sub' mode, include additional constraints
        n_ieq_constr_total = (self.n_ieq if mode == 'sub' else 0) + n_ieq_constr_base
        n_eq_constr_total = n_eq_constr_base

        super().__init__(
            n_var=self.problem.n_var,
            n_obj=1,
            n_ieq_constr=n_ieq_constr_total,
            n_eq_constr=n_eq_constr_total,
            xl=self.problem.xl,
            xu=self.problem.xu
        )

    def _evaluate(self, x, out, *args, **kwargs):
        # Evaluate original problem
        base_out = {}
        self.problem._evaluate(x, base_out)

        f = np.array(base_out.get("F"))
        G_base = np.array(base_out.get("G", []))  # inequality constraints (<=0)
        H_base = np.array(base_out.get("H", []))  # equality constraints (=0)

        # Handle empty constraints gracefully
        if G_base.size == 0:
            G_base = np.empty(0)
        if H_base.size == 0:
            H_base = np.empty(0)

        # Combined index set
        if len(self.i1) == 0 and len(self.i2) == 0 and len(self.i3) == 0 and len(self.i4) == 0:
            i1234 = np.arange(len(f))
        else:
            i1234 = np.concatenate([self.i1, self.i2, self.i3, self.i4])

        # --- Start mode ---
        if self.mode == 'start':

            F = np.max((f[i1234]-self.start_F[i1234])/(self.nadir_point[i1234]-self.ideal_point[i1234]) + 
                   self.rho*np.sum((f[i1234])/(self.nadir_point[i1234]-self.ideal_point[i1234])))
            
            out["F"] = [F]
            out["G"] = G_base
            out["H"] = H_base

        # --- Subproblem mode ---
        elif self.mode == 'sub':
#             delta1 = self.Delta * (self.nadir_point - self.ideal_point)
            Fc = np.array([self.rho * np.sum(f[i1234] / (self.nadir_point[i1234] - self.ideal_point[i1234]))])

            Fa = (f[self.i1] - self.ideal_point[self.i1]) / (self.nadir_point[self.i1] - self.ideal_point[self.i1]) + Fc if len(self.i1) > 0 else Fc
            Fb = (f[self.i2] - self.eps[self.i2]) / (self.nadir_point[self.i2] - self.ideal_point[self.i2]) + Fc if len(self.i2) > 0 else Fc

            if len(self.i1) == 0 and len(self.i2) == 0:
                G1 = []  # nothing to compute
            else:
                i12 = np.concatenate([self.i1, self.i2])
                i12 = [i for i in i12 if i < len(f)]
                G1 = [f[i] - self.start_F[i] for i in i12]
            G2 = [f[j] - self.start_F[j] for j in self.i3]
            G3 = [f[k] - self.eps[k] for k in self.i4]

            F = np.max(np.concatenate([Fa, Fb]))
            G_nimbus = np.concatenate([G1, G2, G3])

            # Combine with original problem constraints
            out["F"] = [F]
            out["G"] = np.concatenate([G_base, G_nimbus]) if G_base.size > 0 else G_nimbus
            out["H"] = H_base

        # --- Intermediate mode ---
        elif self.mode == 'inter':
            F = np.max(f[i1234] - self.start_F[i1234])
            out["F"] = [F]
            out["G"] = G_base
            out["H"] = H_base

        else:
            raise ValueError("mode must be 'start', 'sub', or 'inter'")
