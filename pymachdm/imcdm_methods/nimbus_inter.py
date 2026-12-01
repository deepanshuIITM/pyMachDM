from pymoo.optimize import minimize
import numpy as np
from pymoo.termination import get_termination
from pymoo.algorithms.soo.nonconvex.nelder import NelderMead
from pymoo.algorithms.soo.nonconvex.ga import GA

from pymachdm.soo_aasf.nimbus_asf import NIMBUS_Problem
from pymachdm.utils.predict_best import predict_best_class_params

def NIMBUS_Intermediate(problem, pop_size, n_gen, N_Soln, NIM_Sol1_X, NIM_Sol2_X, ideal_point,nadir_point,ANN_1,ANN_2):
    
    P = N_Soln+2; j = np.arange(2,P); 
    t = (j-1)/(P-1)
    inter_X = np.zeros([np.size(t,0),np.size(NIM_Sol1_X,0)])
    for i in range(0,len(t)):
        inter_X[i,:] = NIM_Sol1_X + t[i]*(NIM_Sol2_X-NIM_Sol1_X)

    NIM_inter_X = inter_X
    inter_F = problem.evaluate(NIM_inter_X)
    
    n_ieq_constr = getattr(problem, "n_ieq_constr", 0)
    n_eq_constr = getattr(problem, "n_eq_constr", 0)
    n_cons = n_ieq_constr + n_eq_constr
    if n_cons>=1:
        inter_F = problem.evaluate(NIM_inter_X)[0]
        
    NIM_inter_F = inter_F

    for i in range(0,len(t)):
        print("-" * 100)
        print("Computing Intermediate Solution ...")
        print("-" * 100)

        NIM_Method_Inter = NIMBUS_Problem(problem=problem, start_F=inter_F[i,:], mode='inter', 
                                      ideal_point=ideal_point, nadir_point=ideal_point)
        
        algorithm = GA(pop_size=pop_size,eliminate_duplicates=True)
        termination = get_termination("n_gen", n_gen) 
        print("Running optimization for NIMBUS Subproblem for Intermediate Solution:", i+1)
        res_NIM_inter = minimize(NIM_Method_Inter,
                   algorithm,
                   termination=termination,
                   seed=1,          
                   verbose=False)
        NIM_inter_X[i,:] = res_NIM_inter.X
        
        if n_cons>=1:
            NIM_inter_F[i,:] = problem.evaluate(res_NIM_inter.X)[0]
        else:
            NIM_inter_F[i,:] = problem.evaluate(res_NIM_inter.X)
    
        print("NIMBUS Subproblem X:", res_NIM_inter.X)
        print("NIMBUS Subproblem F:", NIM_inter_F[i,:])
        (Class_inter1,I_inter1,param_inter1) = predict_best_class_params(res_NIM_inter.X,ANN_1,ANN_2)
#         classes.append(Class_inter1)
#         parameters.append(param_inter1)
#         I.append(I_inter1)
        print("Objective Classification:", Class_inter1)
        print('Parameters:', param_inter1)
        print("Class-wise Objectives i's:", I_inter1)
        print("-" * 100)
    print("Optimization for NIMBUS Intermediate Solutions Completed ...")
    
    return NIM_inter_X, NIM_inter_F, Class_inter1, param_inter1, I_inter1