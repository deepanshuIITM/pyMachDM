
import numpy as np
from scipy.stats import truncnorm
from pymachdm.imcdm_methods.guess_start import GUESS_Start_Point
from pymachdm.imcdm_methods.guess_sub import GUESS_SubProblem
from pymachdm.imcdm_methods.stom_start import STOM_Start_Point
from pymachdm.imcdm_methods.stom_sub import STOM_SubProblem
from pymachdm.imcdm_methods.stem_start import STEM_Start_Point
from pymachdm.imcdm_methods.stem_sub import STEM_SubProblem
from pymachdm.imcdm_methods.nimbus_start import NIMBUS_Start_Point
from pymachdm.imcdm_methods.nimbus_sub import NIMBUS_SubProblem
from pymachdm.imcdm_methods.nimbus_inter import NIMBUS_Intermediate
from pymachdm.imcdm_methods.mod_guess_start import COIN_Start_Point
from pymachdm.imcdm_methods.mod_guess_sub import COIN_SubProblem

from pymachdm.utils.auto_tradeoff_stom import param_i4
from pymachdm.utils.compute_lambda import compute_lambda
from pymachdm.utils.cos_sim import cos_sim_classes
from pymachdm.utils.predict_rank import predict_best_params_rank


class MachDM_iMCDM:
    def __init__(self,
                 problem=None,
                 sym_problem=None,
                 machdm=None,
                 x_Start=None, 
                 n_iter=10,
                 ga_pop=100,
                 ga_gen=200,
                 n_int_sol=1,
                 RNG=42):
        # --- store inputs ---
        self.problem = problem
        self.sym_problem = sym_problem
        self.machdm = machdm
        self.x_Start = x_Start
        self.ga_pop = ga_pop
        self.ga_gen = ga_gen
        self.n_int_sol = n_int_sol
        self.RNG = RNG

        print("=" * 100)
        print(f"Initializing: MachDM-iMCDM: {self.problem.__class__.__name__}")
        print("=" * 100)

        self.X = self.machdm.X
        self.F = self.machdm.F
        self.idx = self.machdm.idx
        self.Delta = self.machdm.Delta
        
        self.ideal_point = self.machdm.ideal_point
        self.nadir_point = self.machdm.nadir_point
        self.n_vars = self.problem.n_var
        self.n_obj = self.problem.n_obj

        # compute classification and parameters for Pareto points
        # NOTE: pa._data_generation in your version took (F, ref_point, Delta, Alpha)
        self.Out_Class = self.machdm.Out_Class; self.Out_Class_Vec = self.machdm.Out_Class_Vec; 
        self.Out_Param = self.machdm.Out_Param; self.Best_F = self.F[self.idx]
        self.ANN_1 = self.machdm.ANN_1; self.ANN_2 = self.machdm.ANN_2
        
    # ------------------------------
    # ------------------------------
    def MachDM_STEM(self, x_Start=None, n_iter=None, ga_pop=None, ga_gen=None, n_int_sol=None, RNG=None):
        """Main STEM iteration loop"""
        # use provided args or defaults from object
        if n_iter is None:
            n_iter = self.n_iter
        if x_Start is None:
            x_Start = self.x_Start
        if ga_pop is None:
            ga_pop = self.ga_pop
        if ga_gen is None:
            ga_gen = self.ga_gen
        if n_int_sol is None:
            n_int_sol = self.n_int_sol
        if RNG is None:
            RNG = self.RNG

        xl = self.problem.xl; xu = self.problem.xu

        # --- initialize containers as lists (so .append works) ---
        STEM_Class = []; STEM_Parameters = []; STEM_X = []; STEM_F = []; STEM_G = []; STEM_SubProb_X = []; 
        STEM_SubProb_F = []; STEM_SubProb_G = []; Start_point_X = []; SubProb_X =[]; SubProb_F=[]; SubProb_G=[]; 
        Start_F = []; Start_X = []; Start_G = np.zeros([1,self.n_obj]);
        # COMPUTE START POINT
        print("=" * 100)
        if self.x_Start is None:
            rng = np.random.default_rng(seed=self.RNG)
            Start_point_X = self._ref_point_generator(xl, xu, rng)
        else:
            Start_point_X = self.x_Start;
        print("Start X Vector:", Start_point_X)
        (STEM_Start_X, STEM_Start_F, Class1, param1, I1,
         Class1a, param1a, I1a) = STEM_Start_Point(self.problem, Start_point_X, ga_pop, ga_gen, xl, xu, self.ideal_point,
                                                          self.nadir_point, self.ANN_1, self.ANN_2, self.RNG)
            
        # append initial
        Start_X = np.atleast_1d(STEM_Start_X).squeeze(); Start_F = np.atleast_1d(STEM_Start_F).squeeze()
        STEM_X.append(Start_X); STEM_F.append(Start_F); STEM_G.append(Start_G)
        STEM_Class.append(np.atleast_1d(Class1).squeeze()); STEM_Parameters.append(np.atleast_1d(param1).squeeze())
            
        # STEM SUBPROBLEM STARTS HERE
        i = 0; p1 = 0; p2 = 0; p3 = 0;
        iter_count = n_iter

        while i < iter_count:
            print("=" * 100)
            print("Iteration Count:", i + 1)
            print("=" * 100)

            # If Class2/Class3 are not defined yet, treat them as arrays of zeros
            # (safe-guard)
            if 'Class2' in locals() and np.all(np.array(Class2) >= 3):
                print("Target Solution is Found !")
                break
                
            # Run subproblem generator
            (SubProb_X, SubProb_F, SubProb_G, Class2, param2,
             I2, Class2a, param2a, I2a) = STEM_SubProblem(self.problem, ga_pop, ga_gen, Start_X, Start_F, param1, I1, 
                                                          self.ideal_point, self.nadir_point, self.ANN_1, self.ANN_2, self.RNG)
#             print("Checking:", SubProb_X, SubProb_F)
            SubProb_X = np.atleast_1d(SubProb_X).squeeze(); SubProb_F = np.atleast_1d(SubProb_F).squeeze()
            SubProb_G = np.atleast_1d(SubProb_G).squeeze()

            STEM_SubProb_X.append(SubProb_X); STEM_SubProb_F.append(SubProb_F); STEM_SubProb_G.append(SubProb_G)
            STEM_X.append(SubProb_X); STEM_F.append(SubProb_F); STEM_G.append(SubProb_G)
            STEM_Class.append(np.atleast_1d(Class2).squeeze()); STEM_Parameters.append(np.atleast_1d(param2).squeeze())
            
            Start_F = SubProb_F; Start_X = SubProb_X; param1 = param2; I1 = I2; Class1 = Class2

            # check termination: identical solutions in consecutive iterations
            
            if len(STEM_F) > 2 and np.array_equal(np.round(STEM_F[-1],6), np.round(STEM_F[-2],6)):
                if 'Class2a' in locals() and np.all(np.array(Class2a) >= 3): 
                    print("Target Solution is Found !")
                    break
                
                print("Same Solutions in two consecutive iterations... Changing the Objective Classification")
                # STEM_SubProb_X.pop(); STEM_SubProb_F.pop(); STEM_SubProb_G.pop(); STEM_X.pop()
                # STEM_F.pop(); STEM_G.pop(); STEM_Class.pop(); STEM_Parameters.pop()
#                 i -= 1
                # fallback to alternate classification if provided
                param1n = param2
                I1n = I2
                Class1n = Class2
                i1n, i2n, i3n, i4n = I1n[1], I1n[2], I1n[3], I1n[4]
                i_n = np.concatenate([i1n, i2n, i3n, i4n])
                for k in range(self.n_obj):
                    if SubProb_G[k]>=-1e0-5:
                        if Class1n[k]==2: 
                            p1=p1+1
#                             param1n[i2n] = param1n[i2n] - p*self.Delta*(self.nadir_point[i2n]-self.ideal_point[i2n])
                            param1n[i2n] = param1n[i2n] - p1*0.05*(self.nadir_point[i2n]-self.ideal_point[i2n])
                        if Class1n[k]==4:
                            p2=p2+1
#                             param1n[i4n] = param1n[i4n] + p*self.Delta*(self.nadir_point[i4n]-self.ideal_point[i4n])
                            param1n[i4n] = param1n[i4n] + p2*0.05*(self.nadir_point[i4n]-self.ideal_point[i4n])
                        if Class1n[k]==3: 
                            p3=p3+1
                            param1n[i3n] = SubProb_F[i3n] + self.Delta*(self.nadir_point[i3n]-self.ideal_point[i3n])
#                             param1n[i3n] = SubProb_F[i3n] - p3*0.05*(self.nadir_point[i3n]-self.ideal_point[i3n])
                # param1 = param1n; I1 = I1n; Class2 = Class1n
                print("New Class:", Class2)
                print("New Parameters:", param1)
                print("=" * 100)
            i += 1
            print(f"{i} - iteration of STEM Method is Completed!")

        # finalize and convert lists to arrays
        STEM_Start_X = np.atleast_2d(STEM_Start_X)
        STEM_Start_F = np.atleast_2d(STEM_Start_F)
        STEM_SubProb_X = np.vstack([np.atleast_1d(a).squeeze() for a in STEM_SubProb_X]) if len(STEM_SubProb_X) > 0 else np.empty((0, self.n_obj))
        STEM_SubProb_F = np.vstack([np.atleast_1d(a).squeeze() for a in STEM_SubProb_F]) if len(STEM_SubProb_F) > 0 else np.empty((0, self.n_obj))
        STEM_SubProb_G = np.vstack([np.atleast_1d(a).squeeze() for a in STEM_SubProb_G]) if len(STEM_SubProb_G) > 0 else np.empty((0, self.n_obj))
        STEM_X = np.vstack([np.atleast_1d(a).squeeze() for a in STEM_X]) if len(STEM_X) > 0 else np.empty((0, self.n_obj))
        STEM_F = np.vstack([np.atleast_1d(a).squeeze() for a in STEM_F]) if len(STEM_F) > 0 else np.empty((0, self.n_obj))
        STEM_G = np.vstack([np.atleast_1d(a).squeeze() for a in STEM_G]) if len(STEM_G) > 0 else np.empty((0, self.n_obj))
        STEM_Parameters = np.vstack([np.atleast_1d(a).squeeze() for a in STEM_Parameters]) if len(STEM_Parameters) > 0 else np.empty((0, self.n_obj))
        STEM_Class = np.vstack([np.atleast_1d(a).squeeze() for a in STEM_Class]) if len(STEM_Class) > 0 else np.empty((0, self.n_obj))

        return (STEM_Start_X,STEM_Start_F,STEM_SubProb_X,STEM_SubProb_F,STEM_X,STEM_F,STEM_G,STEM_Class,STEM_Parameters)
    
        # ------------------------------
    def MachDM_GUESS(self, x_Start=None, n_iter=None, ga_pop=None, ga_gen=None, n_int_sol=None, RNG=None):
        """Main GUESS iteration loop"""
        # use provided args or defaults from object
        if x_Start is None:
            x_Start = self.x_Start
        if n_iter is None:
            n_iter = self.n_iter
        if ga_pop is None:
            ga_pop = self.ga_pop
        if ga_gen is None:
            ga_gen = self.ga_gen
        if n_int_sol is None:
            n_int_sol = self.n_int_sol
        if RNG is None:
            RNG = self.RNG

        xl = self.problem.xl; xu = self.problem.xu

        # --- initialize containers as lists (so .append works) ---
        GUESS_Class = []; GUESS_Parameters = []; GUESS_X = []; GUESS_F = []; GUESS_SubProb_X = []; GUESS_SubProb_F = []; 
        GUESS_Ref_F = []; Start_point_X = []; SubProb_X =[]; SubProb_F1=[]; Start_F = []; Start_X = []; Ref_F = []
        
        # initial start point (function must return the required tuple)
        print("=" * 100)
        print("=" * 100)
        if self.x_Start is None:
            rng = np.random.default_rng(seed=self.RNG)
            Start_point_X = self._ref_point_generator(xl, xu, rng)
        else:
            Start_point_X = self.x_Start;
        print("Start X Vector:", Start_point_X)
        (GUESS_Start_X, GUESS_Start_F, Class1, param1, I1,
         Class1a, param1a, I1a) = GUESS_Start_Point(self.problem,Start_point_X,ga_pop,ga_gen,xl,xu,self.ideal_point,
                                                    self.nadir_point, self.ANN_1, self.ANN_2, self.RNG)

        # append initial
        Start_X = np.atleast_1d(GUESS_Start_X).squeeze(); Start_F = np.atleast_1d(GUESS_Start_F).squeeze()
        GUESS_Ref_F = np.copy(GUESS_Start_F).squeeze(); 
        GUESS_X.append(Start_X); GUESS_F.append(Start_F); 
        GUESS_Class.append(np.atleast_1d(Class1).squeeze()); GUESS_Parameters.append(np.atleast_1d(param1).squeeze())
        
        ## Next Point Generation
        Fl_next = self.ideal_point.copy(); Fu_next = self.nadir_point.copy()
        i1s, i2s, i3s, i4s = I1[1], I1[2], I1[3], I1[4]
        idx1s = np.array(i1s); idx2s = np.array(i2s); idx3s = np.array(i3s); idx4s = np.array(i4s)  

        # Stochastic Method
        # Lower Bound
        Fl_next[idx4s] = param1[idx4s]; 
        # Upper Bound
        Fu_next[idx1s] = GUESS_Start_F[idx1s]; Fu_next[idx2s] = GUESS_Start_F[idx2s]; # Fu_next[idx4s] = param1[idx4s];
        GUESS_Ref_F1 = self._next_point_generator(Fl_next, Fu_next);
        GUESS_Ref_F = np.copy(GUESS_Ref_F1);
        GUESS_Ref_F[idx3s] = GUESS_Start_F[idx3s]; 
        print("GUESS Start Reference Point:", GUESS_Ref_F); Ref_F.append(GUESS_Ref_F)

        i = 0
        iter_count = n_iter

        while i < iter_count:
            print("=" * 100)
            print("Iteration Count:", i + 1)
            print("=" * 100)

            # If Class2/Class3 are not defined yet, treat them as arrays of zeros
            # (safe-guard)
            if 'Class2' in locals() and np.all(np.array(Class2) >= 3):
                print("Target Solution is Found !")
                break

            # Run subproblem generator
            (SubProb_X, SubProb_F1, Class2, param2,
             I2, Class2a, param2a, I2a) = GUESS_SubProblem(self.problem, ga_pop, ga_gen, Start_X, Start_F, GUESS_Ref_F, 
                                                           param1, I1, self.ideal_point, self.nadir_point, 
                                                           self.ANN_1, self.ANN_2, self.RNG)
            print("Checking 0:", SubProb_X, SubProb_F1)
            SubProb_X = np.atleast_1d(SubProb_X).squeeze(); SubProb_F = np.atleast_1d(SubProb_F1).squeeze()

            GUESS_SubProb_X.append(SubProb_X); GUESS_SubProb_F.append(SubProb_F1)
            GUESS_X.append(SubProb_X); GUESS_F.append(SubProb_F1)
            GUESS_Class.append(np.atleast_1d(Class2).squeeze()); GUESS_Parameters.append(np.atleast_1d(param2).squeeze())
            
            ## Next Point Generation
            GUESS_Ref_F = np.copy(SubProb_F1).squeeze()
#             Fl_next = self.ideal_point.copy(); Fu_next = self.nadir_point.copy()
            i1a, i2a, i3a, i4a = I2[1], I2[2], I2[3], I2[4]
            idx1 = np.array(i1a); idx2 = np.array(i2a); idx3 = np.array(i3a); idx4 = np.array(i4a)  
            
            # Stochastic Method
            # Lower Bound
            Fl_next[idx4] = param2[idx4]; 
            # Upper Bound
            Fu_next[idx1] = SubProb_F1[idx1]; Fu_next[idx2] = param2[idx2]; # Fu_next[idx4] = param2[idx4];
            GUESS_Ref_F = self._next_point_generator(Fl_next, Fu_next);
            GUESS_Ref_F[idx3] = SubProb_F1[idx3]

            print("GUESS next Reference Point:", GUESS_Ref_F); Ref_F.append(GUESS_Ref_F)
            Start_F = SubProb_F1; Start_X = SubProb_X; param1 = param2; I1 = I2; Class1 = Class2

            # check termination: identical solutions in consecutive iterations
            if len(GUESS_X) > 2 and np.array_equal(GUESS_X[-1], GUESS_X[-2]):
                print("Same Solutions in two consecutive iterations... Algorithm is terminated")
                break
            i += 1
            print(f"{i} - iteration of GUESS Method is Completed!")
        
        # finalize and convert lists to arrays
        GUESS_Start_X = np.atleast_2d(GUESS_Start_X)
        GUESS_Start_F = np.atleast_2d(GUESS_Start_F)
        GUESS_SubProb_X = np.vstack([np.atleast_1d(a).squeeze() for a in GUESS_SubProb_X]) if len(GUESS_SubProb_X) > 0 else np.empty((0, self.n_obj))
        GUESS_SubProb_F = np.vstack([np.atleast_1d(a).squeeze() for a in GUESS_SubProb_F]) if len(GUESS_SubProb_F) > 0 else np.empty((0, self.n_obj))
        GUESS_X = np.vstack([np.atleast_1d(a).squeeze() for a in GUESS_X]) if len(GUESS_X) > 0 else np.empty((0, self.n_obj))
        GUESS_F = np.vstack([np.atleast_1d(a).squeeze() for a in GUESS_F]) if len(GUESS_F) > 0 else np.empty((0, self.n_obj))
        GUESS_Parameters = np.vstack([np.atleast_1d(a).squeeze() for a in GUESS_Parameters]) if len(GUESS_Parameters) > 0 else np.empty((0, self.n_obj))
        GUESS_Class = np.vstack([np.atleast_1d(a).squeeze() for a in GUESS_Class]) if len(GUESS_Class) > 0 else np.empty((0, self.n_obj))

        return (GUESS_Start_X, GUESS_Start_F, GUESS_SubProb_X, GUESS_SubProb_F, GUESS_X, GUESS_F, 
                GUESS_Class, GUESS_Parameters)
    
    # ------------------------------
    def MachDM_STOM(self, x_Start=None, n_iter=None, ga_pop=None, ga_gen=None, n_int_sol=None, RNG=None):
        """Main STOM iteration loop"""
        # use provided args or defaults from object
        if x_Start is None:
            x_Start = self.x_Start
        if n_iter is None:
            n_iter = self.n_iter
        if ga_pop is None:
            ga_pop = self.ga_pop
        if ga_gen is None:
            ga_gen = self.ga_gen
        if n_int_sol is None:
            n_int_sol = self.n_int_sol
        if RNG is None:
            RNG = self.RNG

        xl = self.problem.xl; xu = self.problem.xu

        # --- initialize containers as lists (so .append works) ---
        STOM_Class = []; STOM_Parameters = []; STOM_X = []; STOM_F = []; STOM_SubProb_X = []; STOM_SubProb_F = []; 
        STOM_Ref_F = []; Start_point_X = []; SubProb_X =[]; SubProb_F11=[]; Start_F = []; Start_X = []; Ref_F = []
        
        # initial start point (function must return the required tuple)
        print("=" * 100)
        if self.x_Start is None:
            rng = np.random.default_rng(seed=self.RNG)
            Start_point_X = self._ref_point_generator(xl, xu, rng)
        else:
            Start_point_X = self.x_Start;
        print("Start X Vector:", Start_point_X)
        (STOM_Start_X, STOM_Start_F, Class1, param1, I1,
         Class1a, param1a, I1a) = STOM_Start_Point(self.problem, Start_point_X, ga_pop, ga_gen, xl, xu, self.ideal_point, 
                                                   self.nadir_point, self.ANN_1, self.ANN_2, self.RNG)

        # append initial
        Start_X = np.atleast_1d(STOM_Start_X).squeeze(); Start_F = np.atleast_1d(STOM_Start_F).squeeze()
        STOM_Ref_F = np.copy(STOM_Start_F); 
        STOM_X.append(Start_X); STOM_F.append(Start_F); 
        STOM_Class.append(np.atleast_1d(Class1).squeeze()); STOM_Parameters.append(np.atleast_1d(param1).squeeze())
        
        Fl_next = self.ideal_point.copy(); Fu_next = self.nadir_point.copy()
        i1s, i2s, i3s, i4s = I1[1], I1[2], I1[3], I1[4]
        idx1s = np.array(i1s); idx2s = np.array(i2s); idx3s = np.array(i3s); idx4s = np.array(i4s)            
        STOM_Ref_F[idx4s] = param1[idx4s]; STOM_Ref_F[idx2s] = param1[idx2s]; STOM_Ref_F[idx3s] = STOM_Start_F[idx3s];
        
        ## Previous Method
        Rand_S = self._next_point_generator(Fl_next, STOM_Start_F);
        STOM_Ref_F[idx1s] = Rand_S[idx1s]
        lambda_sol1, eigvals1 = compute_lambda(self.sym_problem, np.round(STOM_Start_X,4))
        # STOM_Ref_F[idx4s] = param_i4(i1s,i2s,i4s,STOM_Start_F,STOM_Ref_F,self.ideal_point,lambda_sol1)
        Ref_F.append(STOM_Ref_F)
        print("Weight, Eig Vals", lambda_sol1, eigvals1)
        print("STOM next Reference Point:", STOM_Ref_F)
        
        i = 0; iter_count = n_iter

        while i < iter_count:
            print("=" * 100)
            print("Iteration Count:", i + 1)
            print("=" * 100)

            # If Class2/Class3 are not defined yet, treat them as arrays of zeros
            # (safe-guard)
            if 'Class2' in locals() and np.all(np.array(Class2) >= 3):
                print("Target Solution is Found !")
                break

            # Run subproblem generator
            (SubProb_X, SubProb_F11, Class2, param2,
             I2, Class2a, param2a, I2a) = STOM_SubProblem(self.problem, ga_pop, ga_gen, Start_X, STOM_Ref_F, param1, I1, 
                                                          self.ideal_point, self.nadir_point, self.ANN_1, self.ANN_2, self.RNG)
            SubProb_X = np.atleast_1d(SubProb_X).squeeze(); SubProb_F = np.atleast_1d(SubProb_F11).squeeze()
            STOM_SubProb_X.append(SubProb_X); STOM_SubProb_F.append(SubProb_F11)
            STOM_X.append(SubProb_X); STOM_F.append(SubProb_F11)
            STOM_Class.append(np.atleast_1d(Class2).squeeze()); STOM_Parameters.append(np.atleast_1d(param2).squeeze())
            
            ## Next Point Generation
            STOM_Ref_F = np.copy(SubProb_F11).squeeze()
            Fl_next = self.ideal_point.copy(); Fu_next = self.nadir_point.copy()
            i1a, i2a, i3a, i4a = I2[1], I2[2], I2[3], I2[4]
            idx1 = np.array(i1a); idx2 = np.array(i2a); idx4 = np.array(i4a)            
            STOM_Ref_F[idx2] = param2[idx2]; 
#             STOM_Ref_F[idx1] = Fl_next[idx1];  STOM_Ref_F[idx4] = param2[idx4];
            ## Random point for class I^<
            Rand_Vec = self._next_point_generator(Fl_next, SubProb_F11); STOM_Ref_F[idx1] = Rand_Vec[idx1]
            ## STOM Method
            lambda_sol, eigvals = compute_lambda(self.sym_problem, np.round(SubProb_X,4))
            print("Weight, Eig Vals", lambda_sol, eigvals)
            STOM_Ref_F[idx4] = param_i4(i1a,i2a,i4a,SubProb_F11,STOM_Ref_F,self.ideal_point,lambda_sol)
            Ref_F.append(STOM_Ref_F)
            print("STOM next Reference Point:", STOM_Ref_F)
            Start_X = SubProb_X; param1 = param2; I1 = I2; Class1 = Class2

            # check termination: identical solutions in consecutive iterations
            if len(STOM_X) > 2 and np.array_equal(STOM_X[-1], STOM_X[-2]):
                print("Same Solutions in two consecutive iterations... Algorithm is terminated")
                break

            i += 1
            print(f"{i} - iteration of STOM Method is Completed!")
        
        # finalize and convert lists to arrays
        STOM_Start_X = np.atleast_2d(STOM_Start_X)
        STOM_Start_F = np.atleast_2d(STOM_Start_F)
        STOM_SubProb_X = np.vstack([np.atleast_1d(a).squeeze() for a in STOM_SubProb_X]) if len(STOM_SubProb_X) > 0 else np.empty((0, self.n_obj))
        STOM_SubProb_F = np.vstack([np.atleast_1d(a).squeeze() for a in STOM_SubProb_F]) if len(STOM_SubProb_F) > 0 else np.empty((0, self.n_obj))
        STOM_X = np.vstack([np.atleast_1d(a).squeeze() for a in STOM_X]) if len(STOM_X) > 0 else np.empty((0, self.n_obj))
        STOM_F = np.vstack([np.atleast_1d(a).squeeze() for a in STOM_F]) if len(STOM_F) > 0 else np.empty((0, self.n_obj))
        STOM_Parameters = np.vstack([np.atleast_1d(a).squeeze() for a in STOM_Parameters]) if len(STOM_Parameters) > 0 else np.empty((0, self.n_obj))
        STOM_Class = np.vstack([np.atleast_1d(a).squeeze() for a in STOM_Class]) if len(STOM_Class) > 0 else np.empty((0, self.n_obj))

        return (STOM_Start_X,STOM_Start_F,STOM_SubProb_X,STOM_SubProb_F,STOM_X,STOM_F,STOM_Class,STOM_Parameters)
    
    # ------------------------------
    def MachDM_NIMBUS(self, x_Start = None, n_iter=None, ga_pop=None, ga_gen=None, n_int_sol=None, RNG=None):
        """Main NIMBUS iteration loop"""
        # use provided args or defaults from object
        if x_Start is None:
            x_Start = self.x_Start
        if n_iter is None:
            n_iter = self.n_iter
        if ga_pop is None:
            ga_pop = self.ga_pop
        if ga_gen is None:
            ga_gen = self.ga_gen
        if n_int_sol is None:
            n_int_sol = self.n_int_sol
        if RNG is None:
            RNG = self.RNG

        xl = self.problem.xl; xu = self.problem.xu

        # --- initialize containers as lists (so .append works) ---
        NIM_Class = []; NIM_Parameters = []; NIM_X = []; NIM_F = []; NIM_G = []; NIM_SubProb_X = []; NIM_SubProb_F = []; 
        NIM_inter_X = []; NIM_inter_F = []; Start_point_X = []; SubProb_X =[]; SubProb_F=[]; Start_F = []; Start_X = [];
        NIM_SubProb_G = []; Nim_SubProb_G=[]; NIM_Start_G = np.zeros([1,self.n_obj]);

        # initial start point (function must return the required tuple)
        print("=" * 100)
        if self.x_Start is None:
            rng = np.random.default_rng(seed=self.RNG)
            Start_point_X = self._ref_point_generator(xl, xu, rng)
        else:
            Start_point_X = self.x_Start;
        print("Start X Vector:", Start_point_X)
        (NIM_Start_X, NIM_Start_F, Class1, param1, I1,
         Class1a, param1a, I1a) = NIMBUS_Start_Point(self.problem,Start_point_X, ga_pop, ga_gen, xl, xu, self.ideal_point,
                                                      self.nadir_point, self.ANN_1, self.ANN_2, self.RNG)

        # append initial
        Start_X = np.atleast_1d(NIM_Start_X).squeeze(); Start_F = np.atleast_1d(NIM_Start_F).squeeze()
        NIM_X.append(Start_X); NIM_F.append(Start_F); NIM_G.append(NIM_Start_G)
        NIM_Class.append(np.atleast_1d(Class1).squeeze()); NIM_Parameters.append(np.atleast_1d(param1).squeeze())

        i = 0;  p1 = 0; p2 = 0; p3 = 0;
        iter_count = n_iter

        while i < iter_count:
            print("=" * 100)
            print("Iteration Count:", i + 1)
            print("=" * 100)

            if 'Class2' in locals() and np.all(np.array(Class2) >= 3):
                print("Target Solution is Found !")
                break
#             print("CHECKING::", I1)
            # Run subproblem generator
            SubProb_X = []; SubProb_F = []; Class2 = []; param2 = []; I2 = []; 
            (SubProb_X, SubProb_F, Nim_SubProb_G, Class2, param2,
             I2, Class2a, param2a, I2a) = NIMBUS_SubProblem(self.problem, ga_pop, ga_gen, Start_X, Start_F, param1, I1,
                                                            self.ideal_point, self.nadir_point, self.ANN_1,
                                                            self.ANN_2, self.RNG)
#             print("Checking:", SubProb_X, SubProb_F)
            SubProb_X = np.atleast_1d(SubProb_X).squeeze(); SubProb_F = np.atleast_1d(SubProb_F).squeeze()
            NIM_SubProb_X.append(SubProb_X); NIM_SubProb_F.append(SubProb_F)
            NIM_X.append(SubProb_X); NIM_F.append(SubProb_F); Nim_SubProb_G = np.atleast_1d(Nim_SubProb_G).squeeze()
            NIM_Class.append(np.atleast_1d(Class2).squeeze()); NIM_Parameters.append(np.atleast_1d(param2).squeeze())
            NIM_SubProb_G.append(Nim_SubProb_G); NIM_G.append(Nim_SubProb_G)
            sim = cos_sim_classes(Class1, Class2)

            if np.all(np.array(Class2) >= 3):
                print("Target Solution is Found !")
                break

            print("Cosine Similarity:", sim)

            if sim < 0:
                # compute intermediate solutions
                inter_X, inter_F, Class3, param3, I3 = NIMBUS_Intermediate(self.problem, ga_pop, ga_gen, n_int_sol, Start_X, 
                                                                           SubProb_X, self.ideal_point, self.nadir_point,
                                                                            self.ANN_1, self.ANN_2)
                # ensure shapes
                inter_X = np.atleast_2d(inter_X).squeeze()
                inter_F = np.atleast_2d(inter_F).squeeze()

                NIM_inter_X.append(inter_X)
                NIM_inter_F.append(inter_F)
                NIM_X.append(inter_X)
                NIM_F.append(inter_F)
                NIM_Class.append(np.atleast_1d(Class3).squeeze())
                NIM_Parameters.append(np.atleast_1d(param3).squeeze())

                # Compare and rank candidate solutions (start, subprob, intermediate)
                Sol_Comp_X = np.vstack([Start_X, SubProb_X] + (list(np.atleast_2d(inter_X)) if np.ndim(inter_X) == 2 else [inter_X]))
                Rank, classes, Pref_Val = self._Rank_Solutions(Sol_Comp_X)
                idx_best_rank = Rank[0]

                # update start based on ranking
                if idx_best_rank == 0:  # numpy argsort gives 0-based index
                    Start_F = SubProb_F; Start_X = SubProb_X; param1 = param2; I1 = I2; Class1 = Class2
                else:
                    Start_F = inter_F; Start_X = inter_X; param1 = param3; I1 = I3; Class1 = Class3
                if np.all(np.array(Class1) >= 3):
                    print("Target Solution is Found !")
                    break
            else:
                # no intermediate solutions
                print("No Intermediate Solution is Computed!")
                Start_F = SubProb_F; Start_X = SubProb_X; param1 = param2; I1 = I2; Class1 = Class2
            # check termination: identical solutions in consecutive iterations
            if len(NIM_F) > 2 and np.array_equal(np.round(NIM_F[-1],4), np.round(NIM_F[-2],4)):
                if 'Class2a' in locals() and np.all(np.array(Class2a) >= 3): 
                    print("Target Solution is Found !")
                    break
                
                print("Same Solutions in two consecutive iterations... Changing the Objective Classification")
                # NIM_SubProb_X.pop(); NIM_SubProb_F.pop(); NIM_SubProb_G.pop(); NIM_X.pop()
                # NIM_F.pop(); NIM_G.pop(); NIM_Class.pop(); NIM_Parameters.pop()
#                 i -= 1
                # fallback to alternate classification if provided
                param1n = param2
                I1n = I2
                Class1n = Class2
                i1n, i2n, i3n, i4n = I1n[1], I1n[2], I1n[3], I1n[4]
                i_n = np.concatenate([i1n, i2n, i3n, i4n])
                for k in range(self.n_obj):
                    if Nim_SubProb_G[k]>=-1e0-5: 
                        if Class1n[k]==2: 
                            p1=p1+1
#                             param1n[i2n] = param1n[i2n] - p*self.Delta*(self.nadir_point[i2n]-self.ideal_point[i2n])
                            param1n[i2n] = param1n[i2n] - p1*0.05*(self.nadir_point[i2n]-self.ideal_point[i2n])
                        if Class1n[k]==4:
                            p2=p2+1
#                             param1n[i4n] = param1n[i4n] + p*self.Delta*(self.nadir_point[i4n]-self.ideal_point[i4n])
                            param1n[i4n] = param1n[i4n] + p2*0.05*(self.nadir_point[i4n]-self.ideal_point[i4n])
                        if Class1n[k]==3: 
                            p3=p3+1
                            param1n[i3n] = SubProb_F[i3n] + self.Delta*(self.nadir_point[i3n]-self.ideal_point[i3n])
#                             param1n[i3n] = SubProb_F[i3n] - p3*0.05*(self.nadir_point[i3n]-self.ideal_point[i3n])
                # param1 = param1n; I1 = I1n; Class2 = Class1n
                print("New Class:", Class2)
                print("New Parameters:", param1)
                print("=" * 100)
            i += 1
            print(f"{i} - iteration of NIMBUS Method is Completed!")

        # finalize and convert lists to arrays
        NIM_Start_X = np.atleast_2d(NIM_Start_X)
        NIM_Start_F = np.atleast_2d(NIM_Start_F)
        NIM_SubProb_X = np.vstack([np.atleast_1d(a).squeeze() for a in NIM_SubProb_X]) if len(NIM_SubProb_X) > 0 else np.empty((0, self.n_obj))
        NIM_SubProb_F = np.vstack([np.atleast_1d(a).squeeze() for a in NIM_SubProb_F]) if len(NIM_SubProb_F) > 0 else np.empty((0, self.n_obj))
        NIM_inter_X = np.vstack([np.atleast_1d(a).squeeze() for a in NIM_inter_X]) if len(NIM_inter_X) > 0 else np.empty((0, self.n_obj))
        NIM_inter_F = np.vstack([np.atleast_1d(a).squeeze() for a in NIM_inter_F]) if len(NIM_inter_F) > 0 else np.empty((0, self.n_obj))
        NIM_SubProb_G = np.vstack([np.atleast_1d(a).squeeze() for a in NIM_SubProb_G]) if len(NIM_SubProb_G) > 0 else np.empty((0, self.n_obj))
        NIM_X = np.vstack([np.atleast_1d(a).squeeze() for a in NIM_X]) if len(NIM_X) > 0 else np.empty((0, self.n_obj))
        NIM_F = np.vstack([np.atleast_1d(a).squeeze() for a in NIM_F]) if len(NIM_F) > 0 else np.empty((0, self.n_obj))
        NIM_G = np.vstack([np.atleast_1d(a).squeeze() for a in NIM_G]) if len(NIM_G) > 0 else np.empty((0, self.n_obj))
        NIM_Parameters = np.vstack([np.atleast_1d(a).squeeze() for a in NIM_Parameters]) if len(NIM_Parameters) > 0 else np.empty((0, self.n_obj))
        NIM_Class = np.vstack([np.atleast_1d(a).squeeze() for a in NIM_Class]) if len(NIM_Class) > 0 else np.empty((0, self.n_obj))

        return (NIM_Start_X, NIM_Start_F, NIM_SubProb_X, NIM_SubProb_F, NIM_inter_X, 
                NIM_inter_F, NIM_X, NIM_F, NIM_G, NIM_Class, NIM_Parameters)

    # Modified GUESS Method
    ## Parameter-free Log-N Random
    def MachDM_Mod_GUESS(self, x_Start=None, n_iter=None, ga_pop=None, ga_gen=None, n_int_sol=None, RNG=None):
        """Main BOUND iteration loop"""
        # use provided args or defaults from object
        if n_iter is None:
            n_iter = self.n_iter
        if x_Start is None:
            x_Start = self.x_Start
        if ga_pop is None:
            ga_pop = self.ga_pop
        if ga_gen is None:
            ga_gen = self.ga_gen
        if n_int_sol is None:
            n_int_sol = self.n_int_sol
        if RNG is None:
            RNG = self.RNG

        xl = self.problem.xl; xu = self.problem.xu

        # --- initialize containers as lists (so .append works) ---
        BOUND_Class = []; BOUND_Parameters = []; BOUND_X = []; BOUND_F = []; BOUND_SubProb_X = []; z_star = []; z_nad = []
        BOUND_SubProb_F = []; Start_point_X = []; SubProb_X =[]; SubProb_F=[]; SubProb_G=[]; Ref_F = []
        Start_F = []; Start_X = []; BOUND_Ref_F = []; 
        z_star = self.ideal_point.copy(); z_nad = self.nadir_point.copy()
        # COMPUTE START POINT
        print("=" * 100)
        if self.x_Start is None:
            rng = np.random.default_rng(seed=self.RNG)
            Start_point_X = self._ref_point_generator(xl, xu, rng)
        else:
            Start_point_X = self.x_Start;
        print("Start X Vector:", Start_point_X)
        (BOUND_Start_X, BOUND_Start_F, Class1, param1, I1,
         Class1a, param1a, I1a) = COIN_Start_Point(self.problem, Start_point_X, ga_pop, ga_gen, xl, xu, self.ideal_point,
                                                          self.nadir_point, self.ANN_1, self.ANN_2, self.RNG)
        
        # Update Ideal and Nadir Points
        iu1, iu2, iu3, iu4 = I1[1], I1[2], I1[3], I1[4]
        iu = np.concatenate([iu1, iu2, iu3, iu4]);
        print("Checking iu:",iu)
        iu123 = np.concatenate([iu1, iu2, iu3]); iu34 = np.concatenate([iu3, iu4]);
        z_star[iu34] =  BOUND_Start_F[iu34]; z_nad[iu123] = BOUND_Start_F[iu123];
        BOUND_Ref_F = self._next_point_generator(z_star, z_nad);
        for m in range(np.size(z_star)):
            if Class1[m]<=3:
                BOUND_Ref_F[m] = BOUND_Start_F[m] - self._shifted_scaled_lognormal(z_star[m], z_nad[m])
            else:
                BOUND_Ref_F[m] = BOUND_Start_F[m] + self._shifted_scaled_lognormal(z_star[m], z_nad[m])
        
        print("Updated Ideal and Nadir Point:", z_star, z_nad)
        print("BOUND next Reference Point:", BOUND_Ref_F)
        # append initial
        Start_X = np.atleast_1d(BOUND_Start_X).squeeze(); Start_F = np.atleast_1d(BOUND_Start_F).squeeze()
        BOUND_X.append(Start_X); BOUND_F.append(Start_F); Ref_F.append(BOUND_Ref_F)
        BOUND_Class.append(np.atleast_1d(Class1).squeeze()); BOUND_Parameters.append(np.atleast_1d(param1).squeeze())
            
        # BOUND SUBPROBLEM STARTS HERE
        i = 0; iter_count = n_iter

        while i < iter_count:
            print("=" * 100)
            print("Iteration Count:", i + 1)
            print("=" * 100)

            # If Class2/Class3 are not defined yet, treat them as arrays of zeros
            # (safe-guard)
            if 'Class2' in locals() and np.all(np.array(Class2) >= 3):
                print("Target Solution is Found !")
                break
                
            # Run subproblem generator
            (SubProb_X, SubProb_F, Class2, param2,
             I2, Class2a, param2a, I2a) = COIN_SubProblem(self.problem, ga_pop, ga_gen, Start_X, Start_F, BOUND_Ref_F , 
                                                          param1, I1, self.ideal_point, self.nadir_point, z_star, z_nad, 
                                                          self.ANN_1, self.ANN_2, self.RNG)
            # Update Ideal and Nadir Points
            ia1, ia2, ia3, ia4 = I2[1], I2[2], I2[3], I2[4]
            ia = np.concatenate([ia1, ia2, ia3, ia4]); 
            print("Checking ia:", ia)
            ia123 = np.concatenate([ia1, ia2, ia3]); ia34 = np.concatenate([ia3, ia4]);
            z_star[ia34] = SubProb_F[ia34]; z_nad[ia123] = SubProb_F[ia123];
#             z_star[ia34] =  np.maximum(z_star[ia34], SubProb_F[ia34]); 
#             z_nad[ia123] = np.minimum(z_nad[ia123],SubProb_F[ia123]);
            
#             BOUND_Ref_F = self._next_point_generator(z_star, z_nad);
            for m in range(np.size(z_star)):
                if Class2[m]<=3:
                    BOUND_Ref_F[m] = SubProb_F[m] - self._shifted_scaled_lognormal(z_star[m], z_nad[m])
                else:
                    BOUND_Ref_F[m] = SubProb_F[m] + self._shifted_scaled_lognormal(z_star[m], z_nad[m])
            print("Updated Ideal and Nadir Point:", z_star, z_nad);
            print("BOUND next Reference Point:", BOUND_Ref_F)
        
#             print("Checking:", SubProb_X, SubProb_F)
            SubProb_X = np.atleast_1d(SubProb_X).squeeze(); SubProb_F = np.atleast_1d(SubProb_F).squeeze()
            BOUND_SubProb_X.append(SubProb_X); BOUND_SubProb_F.append(SubProb_F); BOUND_X.append(SubProb_X); 
            BOUND_F.append(SubProb_F); BOUND_Class.append(np.atleast_1d(Class2).squeeze()); 
            BOUND_Parameters.append(np.atleast_1d(param2).squeeze()); Ref_F.append(BOUND_Ref_F)
            
            Start_F = SubProb_F; Start_X = SubProb_X; param1 = param2; I1 = I2; Class1 = Class2
            
            # check termination: identical solutions in consecutive iterations
            if len(BOUND_X) > 2 and np.array_equal(BOUND_X[-1], BOUND_X[-2]):
                
                print("Same Solutions in two consecutive iterations... Changing the Objective Classification")
                # fallback to alternate classification if provided
                param1 = param2a
                print("New Parameters:", param1)
                I1 = I2a
                Class2 = Class2a
                print("New Class:", Class2)
                print("=" * 100)
            i += 1
            print(f"{i} - iteration of BOUND Method is Completed!")

        # finalize and convert lists to arrays
        BOUND_Start_X = np.atleast_2d(BOUND_Start_X)
        BOUND_Start_F = np.atleast_2d(BOUND_Start_F)
        BOUND_SubProb_X = np.vstack([np.atleast_1d(a).squeeze() for a in BOUND_SubProb_X]) if len(BOUND_SubProb_X) > 0 else np.empty((0, self.n_obj))
        BOUND_SubProb_F = np.vstack([np.atleast_1d(a).squeeze() for a in BOUND_SubProb_F]) if len(BOUND_SubProb_F) > 0 else np.empty((0, self.n_obj))
        BOUND_X = np.vstack([np.atleast_1d(a).squeeze() for a in BOUND_X]) if len(BOUND_X) > 0 else np.empty((0, self.n_obj))
        BOUND_F = np.vstack([np.atleast_1d(a).squeeze() for a in BOUND_F]) if len(BOUND_F) > 0 else np.empty((0, self.n_obj))
        BOUND_Parameters = np.vstack([np.atleast_1d(a).squeeze() for a in BOUND_Parameters]) if len(BOUND_Parameters) > 0 else np.empty((0, self.n_obj))
        BOUND_Class = np.vstack([np.atleast_1d(a).squeeze() for a in BOUND_Class]) if len(BOUND_Class) > 0 else np.empty((0, self.n_obj))
        z_star = []; z_nad = []
        return (BOUND_Start_X,BOUND_Start_F,BOUND_SubProb_X,BOUND_SubProb_F,BOUND_X,BOUND_F,
                BOUND_Class,BOUND_Parameters)
    
    
    # ------------------------------
    def _Rank_Solutions(self, X_solns):
        M = self.problem.n_obj
        count = np.size(X_solns, 0)

        Classes = np.zeros((count, M))
        param = np.zeros((count, M))
        Out_Params = np.abs(self.Out_Param - self.Best_F) 
        for i in range(count):
            # predict_best_class_params should return (classes_vector, params_vector)
            classes_i, param1 = predict_best_params_rank(X_solns[i, :], self.ANN_1, self.ANN_2)
            Classes[i, :] = classes_i
            # normalize based on Out_Param stats
            denom = (np.max(Out_Params, axis=0) - np.min(Out_Params, axis=0))
#             denom[denom == 0] = 1.0  # avoid division by zero
            param[i, :] = (np.abs(param1 - self.Best_F) - np.min(Out_Params, axis=0)) / denom

        Pref_Value = np.max(3 - Classes, axis=1) + np.max(param, axis=1)
        Rank = np.argsort(Pref_Value)
        return Rank, Classes, Pref_Value
        
    def _next_point_generator(self, xl, xu):
        low_bounds = np.minimum(xl, xu)
        high_bounds = np.maximum(xl, xu)
        ref_point = np.random.uniform(low=low_bounds, high=high_bounds)
        return ref_point
    
    def _ref_point_generator(self, xl, xu, rng):
        return rng.uniform(low=xl, high=xu)

    from scipy.stats import truncnorm

    def _shifted_scaled_lognormal(self, ideal, nad):
        # Parameters
        mean = 0.35; CoV = 0.1; lower = 0.0001; upper = 1.0
        variance = mean*CoV
        shift = 0
        scale = (nad-ideal)
#         samples = shifted_scaled_lognormal(ideal, nad)

        if mean <= 0 or variance <= 0:
            raise ValueError("Mean and variance must be positive for lognormal.")
        # Convert mean/variance -> log-space parameters
        sigma2 = np.log(1 + variance / mean**2)
        sigma = np.sqrt(sigma2)
        mu = np.log(mean) - 0.5 * sigma2
        # Truncated lognormal in log-space (if bounds provided)
        if lower is not None and upper is not None:
            if lower <= 0 or upper <= lower:
                raise ValueError("Bounds must satisfy 0 < lower < upper.")
            a = (np.log(lower) - mu) / sigma
            b = (np.log(upper) - mu) / sigma
            z = truncnorm.rvs(a, b, loc=mu, scale=sigma, size=1)
        else:
            z = np.random.normal(mu, sigma, size=1)

        x = np.exp(z)  # lognormal samples

        # Apply shift and scale
 
        x = scale * x + shift

        return x    
