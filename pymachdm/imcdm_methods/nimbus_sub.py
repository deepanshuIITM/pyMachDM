from pymoo.optimize import minimize
from pymoo.termination import get_termination
from pymoo.algorithms.soo.nonconvex.nelder import NelderMead
from pymoo.algorithms.soo.nonconvex.ga import GA

from pymachdm.soo_aasf.nimbus_asf import NIMBUS_Problem
from pymachdm.utils.predict_best2 import predict_class_parameters

def NIMBUS_SubProblem(problem,pop_size,n_gen,NIM_Start_X,NIM_Start_F,parameters,I,ideal_point,nadir_point,ANN_1,ANN_2,RNG):
 
    i1, i2, i3, i4 = I[1], I[2], I[3], I[4]

    NIM_Method_SubProblem = NIMBUS_Problem(problem=problem,start_F=NIM_Start_F, eps=parameters, i1=i1, i2=i2, i3=i3, i4=i4, 
                                           mode='sub', ideal_point=ideal_point, nadir_point=nadir_point)
    
    algorithm = GA(pop_size=pop_size,eliminate_duplicates=True)
    print("=" * 100)
    print("Running optimization for NIMBUS Subproblem...")
    termination = get_termination("n_gen", n_gen) 
    res_NIM_SubProb = minimize(NIM_Method_SubProblem,
                   algorithm,
                   termination=termination,
                   seed=1,          
                   verbose=False)
    print("Optimization for NIMBUS Subproblem Completed ...")
    n_ieq_constr = getattr(problem, "n_ieq_constr", 0)
    n_eq_constr = getattr(problem, "n_eq_constr", 0)
    n_obj = getattr(problem, "n_obj", 0)
    n_cons = n_ieq_constr + n_eq_constr
    if res_NIM_SubProb.X is None:
        print("No solution found for given class ...\n Setting to Previous Solution")
        NIM_SubProb_X = NIM_Start_X 
        NIM_SubProb_F = NIM_Start_F 

    else:
        NIM_SubProb_X = res_NIM_SubProb.X  
        print("NIMBUS Subproblem X:", NIM_SubProb_X)
        NIM_SubProb_F = problem.evaluate(NIM_SubProb_X)
        n_ieq_constr = getattr(problem, "n_ieq_constr", 0)
        n_eq_constr = getattr(problem, "n_eq_constr", 0)
        n_cons = n_ieq_constr + n_eq_constr
        if n_cons>=1:
            NIM_SubProb_F = problem.evaluate(NIM_SubProb_X)[0]
        print("NIMBUS Subproblem F:", NIM_SubProb_F)
    Class1, I1, param1, Class2, I2, param2 = predict_class_parameters(NIM_SubProb_X,ANN_1, ANN_2)
    NIM_SubProb_G1 = NIM_Method_SubProblem.evaluate(NIM_SubProb_X)[1]
    if n_cons>=1:
        NIM_SubProb_G = NIM_SubProb_G1[n_cons:n_cons+n_obj]
    else:
        NIM_SubProb_G = NIM_SubProb_G1
    print("NIMBUS Subproblem G:", NIM_SubProb_G)
    print("Objective Classifications:", Class1, Class2)
    print('Parameters:', param1, param2)
    print("Class-wise Objectives i's:", I1, I2)
    
    return NIM_SubProb_X, NIM_SubProb_F, NIM_SubProb_G, Class1, param1, I1, Class2, param2, I2