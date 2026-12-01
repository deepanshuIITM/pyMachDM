import numpy as np
import pandas as pd
from pymoo.algorithms.moo.nsga2 import NSGA2
from pymoo.algorithms.moo.nsga3 import NSGA3
from pymoo.util.ref_dirs import get_reference_directions
from pymoo.optimize import minimize

class ParetoAnalyzer:
    def __init__(self, problem, data=None, algo="nsga2", das_danis_parts=None, pop_size=100, n_gen=200, seed=1):
        """
        problem : instance of pymoo Problem (can have constraints)
        data : tuple (F, X), or path to CSV/XLSX file, or None
        algo : "nsga2" or "nsga3"
        pop_size, n_gen : evolutionary algorithm parameters
        seed : random seed for reproducibility
        """
        self.problem = problem
        self.pop_size = pop_size
        self.n_gen = n_gen
        self.algo_name = algo.lower()
        self.seed = seed
        self.parts = das_danis_parts

        # --- Data handling ---
        if data is not None:
            if isinstance(data, (tuple, list)):
                # Case 1: data = (F, X)
                self.X, self.F = data
                print("✅ Using provided Pareto data (tuple).")

            elif isinstance(data, str):
                # Case 2: data is a path to a CSV or Excel file
                print(f"📂 Reading data from file: {data}")
                self.X, self.F = self._load_data_from_file(data)
                print("✅ Extracted Pareto data from file.")

            else:
                raise ValueError("Unsupported data format. Provide (F, X) tuple or file path.")
        else:
            # Case 3: generate Pareto data using chosen algorithm
            print(f"⚙️  Generating Pareto-optimal data using {self.algo_name.upper()}...")
            self.X, self.F = self._generate_pareto_data()
            print("✅ Pareto data generated.")

        # --- Ideal & Nadir points ---
        self.ideal_point = np.min(self.F, axis=0)
        self.nadir_point = np.max(self.F, axis=0)

    # ------------------------------------------------------------------------
    def _load_data_from_file(self, filepath):
        """Load F and X from CSV/XLSX using n_var and n_obj of the problem."""
        if filepath.endswith(".csv"):
            df = pd.read_csv(filepath)
        elif filepath.endswith((".xls", ".xlsx")):
            df = pd.read_excel(filepath)
        else:
            raise ValueError("File must be CSV or Excel (.csv/.xls/.xlsx)")

        df = df.dropna(axis=0, how='any').reset_index(drop=True)
        n_var, n_obj = self.problem.n_var, self.problem.n_obj

        if df.shape[1] < n_var + n_obj:
            raise ValueError(f"Data file has insufficient columns. Expected at least {n_var + n_obj} columns.")

        X = df.iloc[:, :n_var].to_numpy()
        F = df.iloc[:, n_var:n_var + n_obj].to_numpy()
        return X, F

    # ------------------------------------------------------------------------
    def _generate_pareto_data(self):
        """Generate Pareto-optimal solutions using NSGA-II or NSGA-III."""
        if self.algo_name == "nsga2":
            algorithm = NSGA2(pop_size=self.pop_size)

        elif self.algo_name == "nsga3":
            ref_dirs = get_reference_directions("das-dennis",
                                                n_dim=self.problem.n_obj, n_partitions=self.parts)
            algorithm = NSGA3(ref_dirs=ref_dirs)

        else:
            raise ValueError("Unsupported algorithm. Choose 'nsga2' or 'nsga3'.")

        res = minimize(self.problem,
                       algorithm,
                       ('n_gen', self.n_gen),
                       seed=self.seed,
                       verbose=False)
        return res.X, res.F 

    # ------------------------------------------------------------------------
    def compute_asf(self, ref_point, rho=1e-3):
        """Compute ASF (Achievement Scalarizing Function) values for all Pareto points."""
        F_norm = (self.F - self.ideal_point) / (ref_point - self.ideal_point + 1e-12)
        ref_norm = (self.F) / (self.nadir_point - self.ideal_point + 1e-12)
        asf_vals = np.max(F_norm, axis=1) + rho * np.sum(F_norm, axis=1)
        return asf_vals

    def get_preferred_solution(self, ref_point, rho=1e-3):
        """Return (X*, F*, index) minimizing the ASF."""
        asf_vals = self.compute_asf(ref_point, rho)
        idx_best = np.argmin(asf_vals)
        return self.X[idx_best], self.F[idx_best], idx_best
    
    
    def _data_generation(self, f, ref_point, Delta, Alpha):
        f = self.F
        Num_sol = len(self.F); M = len(ref_point)
        Out_Class = np.zeros([Num_sol,M])
        Out_Class_Vec = np.zeros([Num_sol,4])
        Out_Param = np.zeros([Num_sol,M])

        for i in range(0,Num_sol):
            Out_Class[i,:], Out_Class_Vec[i,:], Out_Param[i,:] = self.classification(f[i,:], ref_point, Delta, Alpha)
        return Out_Class, Out_Class_Vec, Out_Param 
    

    def classification(self,f,ref_point, Delta, Alpha):
        Fin_X, Fin_F, idx = self.get_preferred_solution(ref_point, rho=1e-3)
        eps = ref_point; delta = Delta*(self.nadir_point-self.ideal_point); d = Fin_F
        M = len(Fin_F); alpha = Alpha*np.ones(M); 
        Class = np.zeros(M); param = np.zeros(M); V = np.zeros(4)
        for i in range(0,M):
            if(abs(f[i]-Fin_F[i])<=0.5*delta[i]):
                Class[i] = 3
                V[2] = V[2] + 1
                param[i] = f[i] + 0.5*delta[i] *(-1 + 2*np.random.rand(1))
            else:
                if(f[i]>Fin_F[i]):
                    if(f[i]>=eps[i]):
                        Class[i] = 1
                        V[0] = V[0] + 1
                        DEL1 = alpha[i]*(self.nadir_point[i] - self.ideal_point[i])
                        DEL2 = f[i] - Fin_F[i]
                        DEL = np.min(np.array([DEL1,DEL2]))
                        param[i] = f[i] - DEL + alpha[i]*DEL *(-1 + 2*np.random.rand(1))

                    if(f[i]<eps[i]):
                        Class[i] = 2
                        V[1] = V[1] + 1
                        DEL1 = alpha[i]*(self.nadir_point[i] - self.ideal_point[i])
                        DEL2 = f[i] - Fin_F[i] 
                        DEL = np.min(np.array([DEL1,DEL2]))
                        param[i] = f[i] - DEL + alpha[i]*DEL *(-1 + 2*np.random.rand(1))

                if(f[i]<Fin_F[i]):
                    Class[i] = 4
                    V[3] = V[3] + 1
                    DEL1 = alpha[i]*(self.nadir_point[i] - self.ideal_point[i])
                    DEL2 = Fin_F[i] - f[i] 
                    DEL = np.min(np.array([DEL1,DEL2]))
                    param[i] = f[i] + DEL + DEL*alpha[i] *(-1 + 2*np.random.rand(1))

        return Class, V, param
    
    def summary(self):
        """Print problem and Pareto front info."""
        print(f"Algorithm: {self.algo_name.upper()}")
        print(f"Problem: {self.problem.__class__.__name__}")
        print(f"Ideal Point: {self.ideal_point}")
        print(f"Nadir Point: {self.nadir_point}")
        print(f"Number of Pareto Points: {len(self.F)}")
        
