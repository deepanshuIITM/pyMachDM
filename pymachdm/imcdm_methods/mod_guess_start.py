from pymoo.optimize import minimize
from pymoo.termination import get_termination
from pymoo.algorithms.soo.nonconvex.nelder import NelderMead
from pymoo.algorithms.soo.nonconvex.ga import GA

from pymachdm.soo_aasf.mod_guess_asf import COIN_Problem
from pymachdm.utils.predict_prob import predict_class_parameters_probabilistic

def COIN_Start_Point(problem,Start_point_X,pop_size,n_gen,xl,xu,ideal_point,nadir_point,ANN_1,ANN_2,RNG):

#     Start_point_X = ref_point_generator(xl, xu, RNG)
    COIN_Start_F1 = problem.evaluate(Start_point_X)
    n_ieq_constr = getattr(problem, "n_ieq_constr", 0)
    n_eq_constr = getattr(problem, "n_eq_constr", 0)
    n_cons = n_ieq_constr + n_eq_constr
    if n_cons>=1:
        COIN_Start_F1 = problem.evaluate(Start_point_X)[0]
    
    COIN_Method_Start = COIN_Problem(problem=problem,start_F=COIN_Start_F1, mode='start', 
                                      ideal_point=ideal_point, nadir_point=nadir_point)
    
    print("=" * 100)
    
    print("Running Optimization ...")
    algorithm = GA(pop_size=pop_size,eliminate_duplicates=True)
    termination = get_termination("n_gen", n_gen) 
    res_COIN_Start = minimize(COIN_Method_Start,
                   algorithm,
                   termination=termination,
                   seed=1,          
                   verbose=False)
    print("Optimization Completed ...")
    
    print("=" * 100)
    
    COIN_Start_X = res_COIN_Start.X 
    print("Start Point X:", COIN_Start_X)
    COIN_Start_F = problem.evaluate(res_COIN_Start.X)
    if n_cons>=1:
        COIN_Start_F = problem.evaluate(res_COIN_Start.X)[0]
    print("Start Point F:", COIN_Start_F)
    Class1, I1, param1, Class2, I2, param2 = predict_class_parameters_probabilistic(COIN_Start_X, ANN_1, ANN_2)
    
    print("Objective Classifications:", Class1)
    print('Parameters:', param1)
    print("Class-wise Objectives i's:", I1)
    return COIN_Start_X,COIN_Start_F,Class1,param1,I1,Class2,param2,I2