from pymoo.optimize import minimize
from pymoo.termination import get_termination
from pymoo.algorithms.soo.nonconvex.nelder import NelderMead
from pymoo.algorithms.soo.nonconvex.ga import GA

from pymachdm.soo_aasf.nimbus_asf import NIMBUS_Problem
from pymachdm.utils.predict_best2 import predict_class_parameters

def NIMBUS_Start_Point(problem,Start_point_X,pop_size,n_gen,xl,xu,ideal_point,nadir_point,ANN_1,ANN_2,RNG):

#     Start_point_X = ref_point_generator(xl, xu, RNG)
    NIM_Start_F1 = problem.evaluate(Start_point_X)
    n_ieq_constr = getattr(problem, "n_ieq_constr", 0)
    n_eq_constr = getattr(problem, "n_eq_constr", 0)
    n_cons = n_ieq_constr + n_eq_constr
    if n_cons>=1:
        NIM_Start_F1 = problem.evaluate(Start_point_X)[0]
    NIM_Method_Start = NIMBUS_Problem(problem=problem,start_F=NIM_Start_F1, mode='start', 
                                      ideal_point=ideal_point, nadir_point=nadir_point)
    
    print("=" * 100)
    
    print("Running Optimization ...")
    algorithm = GA(pop_size=pop_size,eliminate_duplicates=True)
    termination = get_termination("n_gen", n_gen) 
    res_NIM_Start = minimize(NIM_Method_Start,
                   algorithm,
                   termination=termination,
                   seed=1,          
                   verbose=False)
    print("Optimization Completed ...")
    
    print("=" * 100)
    
    NIM_Start_X = res_NIM_Start.X 
    print("Start Point X:", NIM_Start_X)
    NIM_Start_F = problem.evaluate(res_NIM_Start.X)
    n_ieq_constr = getattr(problem, "n_ieq_constr", 0)
    n_eq_constr = getattr(problem, "n_eq_constr", 0)
    n_cons = n_ieq_constr + n_eq_constr
    if n_cons>=1:
        NIM_Start_F = problem.evaluate(res_NIM_Start.X)[0]
    print("Start Point F:", NIM_Start_F)
    Class1, I1, param1, Class2, I2, param2 = predict_class_parameters(NIM_Start_X, ANN_1, ANN_2)
    print("Objective Classifications:", Class1)
    print('Parameters:', param1)
    print("Class-wise Objectives i's:", I1)
    return NIM_Start_X,NIM_Start_F,Class1,param1,I1,Class2,param2,I2