from pymoo.optimize import minimize
from pymoo.termination import get_termination
from pymoo.algorithms.soo.nonconvex.nelder import NelderMead
from pymoo.algorithms.soo.nonconvex.ga import GA

from pymachdm.soo_aasf.stem_asf import STEM_Problem
from pymachdm.utils.predict_best2 import predict_class_parameters

def STEM_SubProblem(problem,pop_size,n_gen,STEM_Start_X,STEM_Start_F,parameters,I,ideal_point,nadir_point,ANN_1,ANN_2,RNG):
    i1, i2, i3, i4 = I[1], I[2], I[3], I[4]

    STEM_Method_SubProblem = STEM_Problem(problem=problem,start_F=STEM_Start_F, eps=parameters, i1=i1, i2=i2, i3=i3, i4=i4, 
                                          mode='sub', ideal_point=ideal_point, nadir_point=nadir_point)
    
    algorithm = GA(pop_size=pop_size,eliminate_duplicates=True)
    print("=" * 100)
    print("Running optimization for STEM Subproblem...")
    termination = get_termination("n_gen", n_gen) 
    res_STEM_SubProb = minimize(STEM_Method_SubProblem,
                   algorithm,
                   termination=termination,
                   seed=1,          
                   verbose=False)
    print("Optimization for STEM Subproblem Completed ...")
    n_ieq_constr = getattr(problem, "n_ieq_constr", 0)
    n_eq_constr = getattr(problem, "n_eq_constr", 0)
    n_obj = getattr(problem, "n_obj", 0)
    n_cons = n_ieq_constr + n_eq_constr
    if res_STEM_SubProb.X is None:
        print("No solution found for given class ...\n Setting to Previous Solution")
        STEM_SubProb_X = STEM_Start_X 
        STEM_SubProb_F = STEM_Start_F 
    else:
        STEM_SubProb_X = res_STEM_SubProb.X  
        print("STEM Subproblem X:", STEM_SubProb_X)
        STEM_SubProb_F = problem.evaluate(STEM_SubProb_X)
        if n_cons>=1:
            STEM_SubProb_F = problem.evaluate(STEM_SubProb_X)[0]
        print("STEM Subproblem F:", STEM_SubProb_F)
    Class1, I1, param1, Class2, I2, param2 = predict_class_parameters(STEM_SubProb_X,ANN_1, ANN_2)
    STEM_SubProb_G1 = STEM_Method_SubProblem.evaluate(STEM_SubProb_X)[1]
    if n_cons>=1:
        STEM_SubProb_G = STEM_SubProb_G1[n_cons:n_cons+n_obj]
    else:
        STEM_SubProb_G = STEM_SubProb_G1
    print("STEM Subproblem G:", STEM_SubProb_G)
    print("Objective Classifications:", Class1, Class2)
    print('Parameters:', param1, param2)
    print("Class-wise Objectives i's:", I1, I2)
    
    return STEM_SubProb_X, STEM_SubProb_F, STEM_SubProb_G, Class1, param1, I1, Class2, param2, I2