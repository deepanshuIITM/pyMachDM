from pymoo.optimize import minimize
from pymoo.termination import get_termination
from pymoo.algorithms.soo.nonconvex.nelder import NelderMead
from pymoo.algorithms.soo.nonconvex.ga import GA

from pymachdm.soo_aasf.mod_guess_asf import COIN_Problem
from pymachdm.utils.predict_prob import predict_class_parameters_probabilistic

def COIN_SubProblem(problem,pop_size,n_gen,COIN_Start_X,COIN_Start_F,COIN_Ref_F,parameters,I,
                    ideal_point,nadir_point,lb,ub,ANN_1,ANN_2,RNG):
    i1, i2, i3, i4 = I[1], I[2], I[3], I[4]

    COIN_Method_SubProblem = COIN_Problem(problem=problem,start_F=COIN_Start_F,Ref_F=COIN_Ref_F,eps=parameters, 
                                          i1=i1, i2=i2, i3=i3, i4=i4, mode='sub', ideal_point=ideal_point, 
                                          nadir_point=nadir_point,lb=lb,ub=ub)
    
    algorithm = GA(pop_size=pop_size,eliminate_duplicates=True)
    print("=" * 100)
    print("Running optimization for COIN Subproblem...")
    termination = get_termination("n_gen", n_gen) 
    res_COIN_SubProb = minimize(COIN_Method_SubProblem,
                   algorithm,
                   termination=termination,
                   seed=1,          
                   verbose=False)
    print("Optimization for COIN Subproblem Completed ...")
    n_ieq_constr = getattr(problem, "n_ieq_constr", 0)
    n_eq_constr = getattr(problem, "n_eq_constr", 0)
    n_obj = getattr(problem, "n_obj", 0)
    n_cons = n_ieq_constr + n_eq_constr
    if res_COIN_SubProb.X is None:
        print("No solution found for given class ...\n Setting to Previous Solution")
        COIN_SubProb_X = COIN_Start_X 
        COIN_SubProb_F = COIN_Start_F 
    else:
        COIN_SubProb_X = res_COIN_SubProb.X  
        print("COIN Subproblem X:", COIN_SubProb_X)
        COIN_SubProb_F = problem.evaluate(COIN_SubProb_X)
        if n_cons>=1:
            COIN_SubProb_F = problem.evaluate(COIN_SubProb_X)[0]
        print("COIN Subproblem F:", COIN_SubProb_F)
    Class1, I1, param1, Class2, I2, param2 = predict_class_parameters_probabilistic(COIN_SubProb_X,ANN_1, ANN_2)
    print("Objective Classifications:", Class1, Class2)
    print('Parameters:', param1, param2)
    print("Class-wise Objectives i's:", I1, I2)
    
    return COIN_SubProb_X, COIN_SubProb_F, Class1, param1, I1, Class2, param2, I2