from pymoo.optimize import minimize
from pymoo.termination import get_termination
from pymoo.algorithms.soo.nonconvex.nelder import NelderMead
from pymoo.algorithms.soo.nonconvex.ga import GA

from pymachdm.soo_aasf.guess_asf import GUESS_Problem
from pymachdm.utils.predict_best2 import predict_class_parameters

def GUESS_SubProblem(problem,pop_size,n_gen,GUESS_Start_X,GUESS_Start_F,GUESS_Ref_F,
                    parameters,I,ideal_point,nadir_point,ANN_1,ANN_2,RNG):
 
    i1, i2, i3, i4 = I[1], I[2], I[3], I[4]

    GUESS_Method_SubProblem = GUESS_Problem(problem=problem,start_F=GUESS_Start_F,Ref_F=GUESS_Ref_F,eps=parameters, 
                                            i1=i1, i2=i2, i3=i3, i4=i4, mode='sub',
                                            ideal_point=ideal_point, nadir_point=nadir_point)
    
    algorithm = GA(pop_size=pop_size,eliminate_duplicates=True)
    print("=" * 100)
    print("Running optimization for GUESS Subproblem...")
    termination = get_termination("n_gen", n_gen) 
    res_GUESS_SubProb = minimize(GUESS_Method_SubProblem,
                   algorithm,
                   termination=termination,
                   seed=1,          
                   verbose=False)
    print("Optimization for GUESS Subproblem Completed ...")
    n_ieq_constr = getattr(problem, "n_ieq_constr", 0)
    n_eq_constr = getattr(problem, "n_eq_constr", 0)
    n_cons = n_ieq_constr + n_eq_constr
    if res_GUESS_SubProb.X is None:
        print("No solution found for given class ...\n Setting to Previous Solution")
        GUESS_SubProb_X = GUESS_Start_X 
        GUESS_SubProb_F = problem.evaluate(GUESS_SubProb_X) 
        if n_cons>=1:
            GUESS_SubProb_F = problem.evaluate(GUESS_SubProb_X)[0]
    else:
        GUESS_SubProb_X = res_GUESS_SubProb.X  
        GUESS_SubProb_F = problem.evaluate(GUESS_SubProb_X)
        if n_cons>=1:
            GUESS_SubProb_F = problem.evaluate(GUESS_SubProb_X)[0]
    print("GUESS Subproblem X:", GUESS_SubProb_X)
    print("GUESS Subproblem F:", GUESS_SubProb_F)
    Class1, I1, param1, Class2, I2, param2 = predict_class_parameters(GUESS_SubProb_X,ANN_1, ANN_2)
    print("Objective Classifications:", Class1)
    print('Parameters:', param1)
    print("Class-wise Objectives i's:", I1)
    
    return GUESS_SubProb_X, GUESS_SubProb_F, Class1, param1, I1, Class2, param2, I2