from pymoo.optimize import minimize
from pymoo.termination import get_termination
from pymoo.algorithms.soo.nonconvex.nelder import NelderMead
from pymoo.algorithms.soo.nonconvex.ga import GA

from pymachdm.soo_aasf.stom_asf import STOM_Problem
from pymachdm.utils.predict_best2 import predict_class_parameters

def STOM_SubProblem(problem,pop_size,n_gen,STOM_Start_X,Start_Fa,parameters,I,ideal_point,nadir_point,ANN_1,ANN_2,RNG):
 
    i1, i2, i3, i4 = I[1], I[2], I[3], I[4]

    STOM_Method_SubProblem = STOM_Problem(problem=problem,start_F=Start_Fa,eps=parameters, i1=i1, i2=i2, i3=i3, i4=i4, 
                                          mode='sub', ideal_point=ideal_point, nadir_point=nadir_point)
    print("Checking:::",Start_Fa)
    algorithm = GA(pop_size=pop_size,eliminate_duplicates=True)
    print("=" * 100)
    print("Running optimization for STOM Subproblem...")
    termination = get_termination("n_gen", n_gen) 
    res_STOM_SubProb = minimize(STOM_Method_SubProblem,
                   algorithm,
                   termination=termination,
                   seed=1,          
                   verbose=False)
    print("Optimization for STOM Subproblem Completed ...")
    n_ieq_constr = getattr(problem, "n_ieq_constr", 0)
    n_eq_constr = getattr(problem, "n_eq_constr", 0)
    n_cons = n_ieq_constr + n_eq_constr
    if res_STOM_SubProb.X is None:
        print("No solution found for given class ...\n Setting to Previous Solution")
        STOM_SubProb_X = STOM_Start_X 
        STOM_SubProb_F = problem.evaluate(STOM_SubProb_X) 
        if n_cons>=1:
            STOM_SubProb_F = problem.evaluate(STOM_SubProb_X)[0]
    else:
        STOM_SubProb_X = res_STOM_SubProb.X  
        STOM_SubProb_F = problem.evaluate(STOM_SubProb_X)
        if n_cons>=1:
            STOM_SubProb_F = problem.evaluate(STOM_SubProb_X)[0]
    print("STOM Subproblem X:", STOM_SubProb_X)
    print("STOM Subproblem F:", STOM_SubProb_F)
    Class1, I1, param1, Class2, I2, param2 = predict_class_parameters(STOM_SubProb_X,ANN_1, ANN_2)
    print("Objective Classifications:", Class1)
    print('Parameters:', param1)
    print("Class-wise Objectives i's:", I1)
    
    return STOM_SubProb_X, STOM_SubProb_F, Class1, param1, I1, Class2, param2, I2