# problem_factory.py
import numpy as np
import math as ma
from pymoo.core.problem import ElementwiseProblem


# --- Example Problems ---

# =======================================
# ========= OSY 2-Objective =============
# =======================================
class OSY_2Obj(ElementwiseProblem):
    
    def __init__(self):
        super().__init__(n_var=6,
                         n_obj=2,
                         n_ieq_constr=6,
                         xl=np.array([0, 0, 1,0,1,0]),
                         xu=np.array([10,10,5,6,5,10]))

    def _evaluate(self, x, out, *args, **kwargs):

        f1 = -(25*(x[0]-2)**2 + (x[1]-2)**2 + (x[2]-1)**2 + (x[3]-4)**2 + (x[4]-1)**2)
        f2 = x[0]**2 + x[1]**2 + x[2]**2 + x[3]**2 + x[4]**2 + x[5]**2
        
        g1 = (x[0] + x[1] -2)/2
        g2 = (6 - x[0] - x[1])/6
        g3 = (2- x[1] + x[0])/2
        g4 = (2- x[0] + 3*x[1])/2
        g5 = (4- (x[2]-3)**2 - x[3])/4
        g6 = ((x[4]-3)**2 + x[5] - 4)/4

        out["F"] = [f1, f2]
        out["G"] = [-g1, -g2, -g3, -g4, -g5, -g6]

# =======================================
# ======== WAVY 2-Objective =============
# =======================================
class WAVY_2Obj(ElementwiseProblem):
    
    def __init__(self):
        super().__init__(n_var=5,
                         n_obj=2,
                         n_ieq_constr=0,
                         xl=np.zeros(5),
                         xu=np.ones(5))

    def _evaluate(self, x, out, *args, **kwargs):

        g = 10*((x[1]-0.5)**2 + (x[2]-0.5)**2 + (x[3]-0.5)**2 + (x[4]-0.5)**2)
        f1 = (1+g)*x[0]
        f2 = (1+g)*(1- (x[0]**0.5 + 0.115*np.sin(1.75*ma.pi*x[0])))

        out["F"] = [f1, f2]

        
class ZDT2_POW(ElementwiseProblem):

    def __init__(self):
        # n_var=5 as requested, though ZDT2 traditionally uses 30
        super().__init__(n_var=5,
                         n_obj=2,
                         n_ieq_constr=0,
                         xl=np.zeros(5),
                         xu=np.ones(5))

    def _evaluate(self, x, out, *args, **kwargs):
        # f1 is simply the first decision variable
        f1 = x[0]
        
        g = 1.0 + (9.0/4.0) * np.sum(x[1:])
        
        # h function defines the non-convex (concave) shape
        h = 1.0 - (f1 / g)**6
        
        f2 = g * h

        out["F"] = [f1, f2]
        
# =======================================
# ======== ZDT3 2-Objective =============
# =======================================
class ZDT3_Problem(ElementwiseProblem):
    
    def __init__(self):
        super().__init__(n_var=5,
                         n_obj=2,
                         n_ieq_constr=0,
                         xl=np.zeros(5),
                         xu=np.ones(5))

    def _evaluate(self, x, out, *args, **kwargs):

        f1 = x[0] # Objective 1
        g = 1 + 9*(x[1]+x[2]+x[3]+x[4])/4
        h = 1 - (f1/g)**0.5 - (f1/g)*np.sin(10*ma.pi*f1)
        f2 = g*h   # Objective 2

        out["F"] = [f1, f2]
        
# ============================================
# ======== Welded Beam 2-Objective ===========
# ============================================

class Welded_Beam(ElementwiseProblem):

    def __init__(self):
        super().__init__(
            n_var=4,
            n_obj=2,
            n_constr=4,
            xl=np.array([0.125, 0.125, 0.1, 0.1]),
            xu=np.array([5, 5, 10, 10])
        )

    def _evaluate(self, x, out, *args, **kwargs):
        
        h=x[0]; b=x[1]; l=x[2]; t=x[3]
        f1 = 1.10471 * h**2 * l + 0.04811 * t * b * (14 + l)
        f2 = (2.1952 / (t**3 * b))
        
        sigma = 504000 / (t**2 * b)
        Pc = 64746.022 * (1 - 0.0282346 * t) * t * b**3
        tau1 = 6000 / (np.sqrt(2) * h * l)
        tau2 = (6000*(14+0.5*l)*np.sqrt(0.25*(l**2+(h + t)**2)))/(2*(0.707*h*l*((l**2/12)+0.25*(h+t)**2)))
        tau = np.sqrt(tau1**2 + tau2**2 + (l * tau1 * tau2) / np.sqrt(0.25 * (l**2 + (h + t)**2)))
            
        g1 = 13600 - tau
        g2 = 30000 - sigma
        g3 = b - h
        g4 = Pc - 6000

        out["F"] = [f1, f2]
        out["G"] = [-g1, -g2, -g3, -g4]
        

# =======================================
# ======== Knee 2-Objective =============
# =======================================

class Knee_Problem(ElementwiseProblem):

    def __init__(self):
        super().__init__(n_var=5,
                         n_obj=2,
                         n_ieq_constr=0,
                         xl=np.array([0, 0, 0, 0, 0]),
                         xu=np.array([1, 1, 1, 1, 1]))

    def _evaluate(self, x, out, *args, **kwargs):
        K = 5
        r = 5 +10*((x[0]-0.5)**2) + np.cos(2*K*ma.pi*x[0])/K
        g = 1 + 9/4 * (x[1] + x[2] + x[3] + x[4])
        
        f1 = g*r*np.sin(ma.pi*x[0]/2) # Objective 1
        f2 = g*r*np.cos(ma.pi*x[0]/2)   # Objective 2


        out["F"] = [f1, f2]

# =======================================
# ======== WAVY 3-Objective =============
# =======================================
class WAVY_3Obj(ElementwiseProblem):
    
    def __init__(self):
        super().__init__(n_var=5,
                         n_obj=3,
                         n_ieq_constr=0,
                         xl=np.zeros(5),
                         xu=np.ones(5))

    def _evaluate(self, x, out, *args, **kwargs):

        g = 10*((x[2]-0.5)**2 + (x[3]-0.5)**2 + (x[4]-0.5)**2)
        f1 = x[0]
        f2 = x[1]
        f3 = (1+g)*(2- (x[0]**0.5 + 0.115*np.sin(1.75*ma.pi*x[0])) - (x[1]**0.5 + 0.115*np.sin(1.75*ma.pi*x[1])))

        out["F"] = [f1, f2, f3]   

        
# =======================================
# ======== FLOWER 3-Objective =============
# =======================================

class FLOWER_3Obj(ElementwiseProblem):
    
    def __init__(self):
        super().__init__(n_var=2,
                         n_obj=3,
                         n_ieq_constr=0,
                         xl=np.array([0,0]),
                         xu=np.array([1.57,4.52]))

    def _evaluate(self, x, out, *args, **kwargs):

        g = np.exp(x[1]*(x[1]-5)) - 6*(np.sin(2*x[1]))/5 - 2*x[1] - 1
        f1 = g*np.sin(x[0])/10
        f2 = g*np.cos(x[0])/10
        f3 = (x[1]**2)/20

        out["F"] = [f1, f2, f3] 
        
# =======================================
# ======== FLOW 3-Objective =============
# =======================================

class FLOW_3Obj(ElementwiseProblem):
    
    def __init__(self):
        super().__init__(n_var=5,
                         n_obj=3,
                         n_ieq_constr=1,
                         xl=np.zeros(5),
                         xu=np.ones(5))

    def _evaluate(self, x, out, *args, **kwargs):

        g = 10*((x[2]-0.5)**2 + (x[3]-0.5)**2 + (x[4]-0.5)**2)
 
        f1 = x[0]
        f2 = x[1]
        f3 = (1 + g)*(1- (x[0] + x[1]) - 0.15*np.sin(2*ma.pi*(x[0] + x[1])))
        g1 = x[0] + x[1] - 1 

        out["F"] = [f1, f2, f3]  
        out["G"] = [g1]
        
# =======================================
# ======== Knee 3-Objective =============
# =======================================

class Knee_Problem_3D(ElementwiseProblem):

    def __init__(self):
        super().__init__(n_var=5,
                         n_obj=3,
                         n_ieq_constr=0,
                         xl=np.array([0, 0, 0, 0, 0]),
                         xu=np.array([1, 1, 1, 1, 1]))

    def _evaluate(self, x, out, *args, **kwargs):
        K = 2
        r1 = 5 +10*((x[0]-0.5)**2) + 2*np.cos(2*K*ma.pi*x[0])/K
        r2 = 5 +10*((x[1]-0.5)**2) + 2*np.cos(2*K*ma.pi*x[1])/K
        r = 0.5*(r1 + r2)
        g = 1 + (9/4*(x[2] + x[3] + x[4]))
        
        f1 = g*r*np.sin(ma.pi*x[0]/2)*np.sin(ma.pi*x[1]/2)    # Objective 1
        f2 = g*r*np.sin(ma.pi*x[0]/2)*np.cos(ma.pi*x[1]/2)    # Objective 2
        f3 = g*r*np.cos(ma.pi*x[0]/2)                         # Objective 3


        out["F"] = [f1, f2, f3]


# ================================================
# ======== Crashworthiness 3-Objective ===========
# ================================================  
        
class Crash_Worth(ElementwiseProblem):

    def __init__(self):
        super().__init__(n_var=5,
                         n_obj=3,
                         n_constr=0,
                         xl=np.array([1, 1, 1, 1, 1]),
                         xu=np.array([3, 3, 3, 3, 3]),
                         elementwise_evaluation=True)

    def _evaluate(self, x, out, *args, **kwargs):
        f1 = 1640.2823 + 2.3573285*x[0] + 2.3220035*x[1] + 4.5688768*x[2] + 7.7213633*x[3] + 4.4559504*x[4]
        f2 = 6.5856 + 1.15*x[0] - 1.0427*x[1] + 0.9738*x[2] +0.8364*x[3]- 0.3695*x[0]*x[3] + 0.0861*x[0]*x[4] + 0.3628*x[1]*x[3] - 0.1106*(x[0]**2) - 0.3437*(x[2]**2) + 0.1764*(x[3]**2)

        f3 = -0.0551 + 0.0181*x[0] + 0.1024*x[1] + 0.0421*x[2] - 0.0073*x[0]*x[1] + 0.024*x[1]*x[2] - 0.0118*x[1]*x[3] - 0.0204*x[2]*x[3] - 0.008*x[2]*x[4] - 0.0241*(x[1]**2) + 0.0109*(x[3]**2)


        out["F"] = [f1, f2, f3]
        

# ========================================
# ======== Carside 3-Objective ===========
# ======================================== 

class Car_Side(ElementwiseProblem):

    def __init__(self):
        super().__init__(
            n_var=7,
            n_obj=3,
            n_constr=10,
            xl=np.array([0.5, 0.45, 0.5, 0.5, 0.875, 0.4, 0.4]),
            xu=np.array([1.5, 1.35, 1.5, 1.5, 2.625, 1.2, 1.2])
        )

    def _evaluate(self, x, out, *args, **kwargs):
        # Objective functions
        f1 = 1.98 + 4.9*x[0] + 6.67*x[1] + 6.98*x[2] + 4.01*x[3] + 1.78*x[4] + 1e-5*x[5] + 2.73*x[6]
        f2 = 4.72 - 0.5*x[3] - 0.19*x[1]*x[2]
        V_MBP = 10.58 - 0.674*x[0]*x[1] - 0.67275*x[1]
        V_FD = 16.45 - 0.489*x[2]*x[6] - 0.843*x[4]*x[5]
        f3 = 0.5 * V_MBP * V_FD
        
        # Constraint functions
        g1 = 1 - 1.16 + 0.3717*x[1]*x[3] + 0.0092928*x[2]
        g2 = 0.32 - 0.261 + 0.0159*x[0]*x[1] + 0.06486*x[0] + 0.019*x[1]*x[6] - 0.0144*x[2]*x[4] - 0.0154464*x[5]
        g3 = 0.32 - 0.214 - 0.00817*x[4] + 0.045195*x[0] + 0.0135168*x[0] - 0.03099*x[1]*x[5] + 0.018*x[1]*x[6] - 0.007176*x[2] - 0.023232*x[2] + 0.00364*x[4]*x[5] + 0.018*x[1]**2
        g4 = 0.32 - 0.74 + 0.61*x[1] + 0.031296*x[2] + 0.031872*x[6] - 0.227*x[1]**2
        g5 = 32 - 28.98 - 3.818*x[2] + 4.2*x[0]*x[1] - 1.27296*x[5] + 2.68065*x[6]
        g6 = 32 - 33.86 - 2.95*x[2] + 5.057*x[0]*x[1] + 3.795*x[1] + 3.4431*x[6] - 1.45728
        g7 = 32 - 46.36 + 9.9*x[1] + 4.4505*x[0]
        g8 = 4 - (4.72 - 0.5*x[3] - 0.19*x[1]*x[2])
        g9 = 9.9 - (10.58 - 0.674*x[0]*x[1] - 0.67275*x[1])
        g10 = 15.7 - (16.45 - 0.489*x[2]*x[6] - 0.843*x[4]*x[5])
        
        # Set the objectives and constraints in the output dictionary
        out["F"] = [f1, f2, f3]
        out["G"] = [-g1, -g2, -g3, -g4, -g5, -g6, -g7, -g8, -g9, -g10]
        
# ======================================
# ======== C2-DTLZ-2 3-Objective =======
# ======================================
class C2DTLZ2(ElementwiseProblem):

    def __init__(self):
        super().__init__(n_var=10,
                         n_obj=3,
                         n_constr=1,
                         xl=np.array([0, 0, 0, 0, 0, 0, 0, 0, 0, 0]),
                         xu=np.array([1, 1, 1, 1, 1, 1, 1, 1, 1, 1]))

    def _evaluate(self, x, out, *args, **kwargs):
        G = np.sum((x[2:10]-0.5)**2)
        f1 = (1+G)*np.cos(ma.pi*x[0]/2)*np.cos(ma.pi*x[1]/2)
        f2 = (1+G)*np.cos(ma.pi*x[0]/2)*np.sin(ma.pi*x[1]/2)
        f3 = (1+G)*np.sin(ma.pi*x[0]/2)

        g1 = min(min((f1-1)**2 + f2**2 + f3**2 -0.4**2 ,f1**2 + (f2-1)**2 + f3**2 - 0.4**2,
                 f1**2 + f2**2 - 0.4**2 + (f3-1)**2) ,(f1-1/(np.sqrt(3)))**2 + (f2-1/(np.sqrt(3)))**2+
                                                                                     (f3-1/(np.sqrt(3)))**2 - 0.16)

        out["F"] = [f1, f2, f3]
        out["G"] = [g1]

# ======================================
# =========== MW-8 3-Objective =========
# ======================================        
class MW8_Problem(ElementwiseProblem):

    def __init__(self, n_var=15):
        # MW8 is standard with 3 objectives and 1 inequality constraint
        super().__init__(n_var=n_var,
                         n_obj=3,
                         n_ieq_constr=1,
                         xl=np.zeros(n_var),
                         xu=np.ones(n_var))

    def _evaluate(self, x, out, *args, **kwargs):
        # 1. Distance function (g)
        # Standard MW 'g' calculation using decision variables from index 2 onwards
        z = 1 - np.exp(-10.0 * (x[2:] - 0.5)**2)
        g = 1.0 + np.sum(0.1 * z**2 + 1.5 - 1.5 * np.cos(2 * np.pi * z))

        # 2. Objective functions (Spherical Mapping)
        # Uses x[0] and x[1] to determine position on the 3D surface
        f1 = g * np.cos(0.5 * np.pi * x[0]) * np.cos(0.5 * np.pi * x[1])
        f2 = g * np.cos(0.5 * np.pi * x[0]) * np.sin(0.5 * np.pi * x[1])
        f3 = g * np.sin(0.5 * np.pi * x[0])

        # 3. Constraint (MW8 Discontinuity)
        # Calculates the elevation angle to determine feasibility
        radius = np.sqrt(f1**2 + f2**2 + f3**2)
        theta = np.arcsin(f3 / radius)
        
        # The 'LA2' logic: A * sin(B * theta^C)^D
        # In MW8: 0.5 * sin(6.0 * theta)^2
        boundary = 1.25 - 0.5 * np.power(np.sin(6.0 * theta), 2.0)
        
        # g0 <= 0 is feasible
        g1 = radius**2 - boundary**2

        out["F"] = [f1, f2, f3]
        out["G"] = [g1]
        

# ================================================
# ======== DTLZ7 Problem 3-Objective =========
# ================================================
class DTLZ7(ElementwiseProblem):

    def __init__(self):
        super().__init__(n_var=5,
                         n_obj=3,
                         n_constr=0,
                         xl=np.zeros(5),
                         xu=np.ones(5))

    def _evaluate(self, x, out, *args, **kwargs):

        # f1 and f2
        f1 = x[0]
        f2 = x[1]

        # g(x3...x5)
        g = 1 + (9.0 / (5 - 2)) * np.sum(x[2:])

        # h term
        h = 3 - (f1 / (1 + g)) * (1 + np.sin(3 * np.pi * f1)) - (f2 / (1 + g)) * (1 + np.sin(3 * np.pi * f2))

        # f3
        f3 = (1 + g) * h

        out["F"] = np.array([f1, f2, f3])         

# ======================================
# ======== DPF4 4-Objective ===========
# ======================================

class DPF4_Example(ElementwiseProblem):

    def __init__(self):
        super().__init__(n_var=2,
                         n_obj=4,
                         n_constr=1,
                         xl=np.array([50, 50]),
                         xu=np.array([150, 150]))

    def _evaluate(self, x, out, *args, **kwargs): 
        f1 = ((x[0]-50)**2 + (x[1]-50)**2)**0.5 
        f2 = ((x[0]-50)**2 + (x[1]-150)**2)**0.5 
        f3 = ((x[0]-150)**2 + (x[1]-50)**2)**0.5 
        f4 = ((x[0]-150)**2 + (x[1]-150)**2)**0.5 
        g1 = ((x[0]-100)**2 + (x[1]-100)**2)/400-1
        g2 = 1-((x[0]-100)**2 + (x[1]-100)**2)/3025
        out["F"] = [f1, f2, f3, f4];
        out["G"] = [g2*g1] 
        
# ======================================
# ======== River 4-Objective ===========
# ======================================

class River(ElementwiseProblem):

    def __init__(self):
        super().__init__(n_var=2,
                         n_obj=4,
                         n_constr=0,
                         xl=np.array([0.3,0.3]),
                         xu=np.array([1.0,1.0]))

    def _evaluate(self, x, out, *args, **kwargs):

        f1 = -(4.07 + 2.27*x[0])
        f2 = -(2.60 + 0.03*x[0] + 0.02*x[1] + 0.01/(1.39-x[0]**2) + 0.30/(1.39-x[1]**2))
        f3 = -8.21 + 0.71/(1.09-x[0]**2)
        f4 = -0.96 + 0.96/(1.09-x[1]**2)
        
        out["F"] = [f1, f2, f3, f4]        

# ======================================
# ======== C2-DTLZ-2 5-Objective =======
# ======================================
class C2DTLZ2_5Obj(ElementwiseProblem):

    def __init__(self):
        super().__init__(n_var=10, 
                         n_obj=5, 
                         n_constr=1,
                         xl=np.zeros(10),
                         xu=np.ones(10))

    def _evaluate(self, x, out, *args, **kwargs):

        # Distance term
        G = np.sum((x[4:] - 0.5) ** 2)

        # Objectives (DTLZ2, 5 objectives)
        f1 = (1 + G) * np.cos(ma.pi * x[0] / 2) * np.cos(ma.pi * x[1] / 2) * np.cos(ma.pi * x[2] / 2) * np.cos(ma.pi * x[3] / 2)
        f2 = (1 + G) * np.cos(ma.pi * x[0] / 2) * np.cos(ma.pi * x[1] / 2) * np.cos(ma.pi * x[2] / 2) * np.sin(ma.pi * x[3] / 2)
        f3 = (1 + G) * np.cos(ma.pi * x[0] / 2) * np.cos(ma.pi * x[1] / 2) * np.sin(ma.pi * x[2] / 2)
        f4 = (1 + G) * np.cos(ma.pi * x[0] / 2) * np.sin(ma.pi * x[1] / 2)
        f5 = (1 + G) * np.sin(ma.pi * x[0] / 2)

        # Constraint (spherical regions, C2-style)
        g1 = min(
            (f1 - 1)**2 + f2**2 + f3**2 + f4**2 + f5**2 - 0.4**2,
            f1**2 + (f2 - 1)**2 + f3**2 + f4**2 + f5**2 - 0.4**2,
            f1**2 + f2**2 + (f3 - 1)**2 + f4**2 + f5**2 - 0.4**2,
            f1**2 + f2**2 + f3**2 + (f4 - 1)**2 + f5**2 - 0.4**2,
            f1**2 + f2**2 + f3**2 + f4**2 + (f5 - 1)**2 - 0.4**2,
            np.sum((np.array([f1, f2, f3, f4, f5]) - 1/np.sqrt(5))**2) - 0.16
        )

        out["F"] = [f1, f2, f3, f4, f5]
        out["G"] = [g1]

        
# ====================================
# ======== Knee 5-Objective ==========
# ====================================

class Knee_5obj(ElementwiseProblem):

    def __init__(self):
        super().__init__(n_var=8, 
                         n_obj=5, 
                         n_ieq_constr=0, 
                         xl=np.zeros(8), 
                         xu=np.ones(8))

    def _evaluate(self, x, out, *args, **kwargs):

        K = 2

        # Knee-inducing radius terms
        r1 = 5 + 10 * (x[0] - 0.5) ** 2 + 2 * np.cos(2 * K * ma.pi * x[0]) / K
        r2 = 5 + 10 * (x[1] - 0.5) ** 2 + 2 * np.cos(2 * K * ma.pi * x[1]) / K
        r = 0.5 * (r1 + r2)

        # Distance term
        g = 1 + (9 / 6) * np.sum(x[4:])

        # Objectives (5D hyperspherical knee)
        f1 = g*r*np.sin(ma.pi * x[0] / 2) * np.sin(ma.pi * x[1] / 2) * np.sin(ma.pi * x[2] / 2) * np.sin(ma.pi * x[3] / 2)
        f2 = g*r*np.sin(ma.pi * x[0] / 2) * np.sin(ma.pi * x[1] / 2) * np.sin(ma.pi * x[2] / 2) * np.cos(ma.pi * x[3] / 2)
        f3 = g*r*np.sin(ma.pi * x[0] / 2) * np.sin(ma.pi * x[1] / 2) * np.cos(ma.pi * x[2] / 2)
        f4 = g*r*np.sin(ma.pi * x[0] / 2) * np.cos(ma.pi * x[1] / 2)
        f5 = g*r*np.cos(ma.pi * x[0] / 2)

        out["F"] = [f1, f2, f3, f4, f5]
        
# ======================================
# ======== WATER 5-Objective ===========
# ====================================== 
        
class WATER(ElementwiseProblem):

    def __init__(self):
        super().__init__(n_var=3, 
                         n_obj=5, 
                         n_constr=7, 
                         xl=np.array([0.01, 0.01, 0.01]), 
                         xu=np.array([0.45, 0.1, 0.1]))

    def _evaluate(self, x, out, *args, **kwargs):
        x1, x2, x3 = x

        # Objective functions
        f1 = 106780.37 * (x2 + x3) + 61704.67
        f2 = 3000 * x1
        f3 = (305700 * 2289 * x2) / ((0.06 * 2289)**0.65)
        f4 = 250 * 2289 * np.exp(-39.75 * x2 + 9.9 * x3 + 2.74)
        f5 = 25 * ((1.39 / (x1 * x2)) + 4940 * x3 - 80)

        # Constraints
        g1 = 1 - (0.00139 / (x1 * x2) - 4.94 * x3 + 0.08)
        g2 = 1 - (0.000306 / (x1 * x2) - 1.082 * x3 + 0.0986)
        g3 = 50000 - (12.307 / (x1 * x2) - 49408.24 * x3 - 4051.02)
        g4 = 16000 - (2.098 / (x1 * x2) - 8046.33 * x3 + 696.71)
        g5 = 10000 - (2.138 / (x1 * x2) - 7883.39 * x3 + 705.04)
        g6 = 2000 - 0.417 * (x1 * x2) - 1721.26 * x3 + 136.54
        g7 = 550 - 0.164 * (x1 * x2) - 631.13 * x3 + 54.48

        # Set objective and constraint values
        out["F"] = np.array([f1, f2, f3, f4, f5])
        out["G"] = np.array([-g1, -g2, -g3, -g4, -g5, -g6, -g7])
        

# =============================================
# ======== Clutch Brake 6-Objective ===========
# =============================================  

class Clutch_Brake(ElementwiseProblem):
    def __init__(self):
        super().__init__(n_var=5,
                         n_obj=5,
                         n_constr=16,
                         xl=np.array([55, 75, 1.5, 300, 2]),
                         xu=np.array([80, 110, 3, 1000, 10]))

    def _evaluate(self, x, out, *args, **kwargs): 
        x1 = x[0]; x2 = x[1]; x3 = x[2]; x4 = x[3]; x5 = x[4]; 
        Jz = 55; rho = 0.0000078; Mf = 3; n = 250; mu = 0.5; Pmax = 10; Vmax= 2000; Tmax= 15; s = 1.5; Fmax = 1000; 

        omega = 3.14*n/30; Mh = (2/3)*(mu)*x4*x5*(x2**3 - x1**3)/(x2**2 - x1**2)
        Rsr = (2/3)*(x2**3 - x1**3)/(x2**2 - x1**2)
        S = 3.14*(x2**2 - x1**2); F = Mh/Rsr; Prz = x4/S; Vsr = 3.14*Rsr*n/30


        f1 = 3.14*(x2**2 - x1**2)*x3*(x5 + 1)*rho
        f2 = Jz*omega/(Mh+Mf)
        f3 = x5
        f4 = x2
        f5 = x4

        g1 = 55 - x1
        g2 = x2 - 110
        g3 = 20 - (x2 - x1)
        g4 = 1.5 - x3
        g5 = x3 - 3
        g6 = (x5 + 1)*(x3 + 0.5) - 30
        g7 = (x5 + 1)-10
        g8 = 1 - x5 
        g9 = Prz - Pmax
        g10= Prz*Vsr - Pmax*Vmax
        g11= Vsr - Vmax
        g12= f2 - Tmax
        g13= -Mh*s*Mf
        g14= -f2
        g15= -x4
        g16= x4-Fmax

        out["F"] = [f1, f2, f3, f4, f5]
        out["G"] = [g1, g2, g3, g4, g5, g6, g7, g8, g9, g10, g11, g12, g13, g14, g15, g16]

    
# =======================================
# ======== NIMBUS 6-Objective ===========
# =======================================

class NIMBUS_Bench(ElementwiseProblem):

    def __init__(self):
        super().__init__(n_var=2,
                         n_obj=6,
                         n_constr=0,
                         xl=np.array([1,1]),
                         xu=np.array([3,3]))

    def _evaluate(self, x, out, *args, **kwargs):

        f1 = -(x[0]*x[1])
        f2 = (x[0]-4)**2 + x[1]**2
        f3 = -(x[0]+x[1])
        f4 = x[0]-x[1]
        f5 = 50*x[0]**4 + 10*x[1]**4
        f6 = 30*(x[0]-5)**4 + 100*(x[1]-3)**4
        
        out["F"] = [f1, f2, f3, f4, f5, f6]
        
# =======================================
# ======== DTLZ-2 8-Objective ===========
# =======================================        
        
class DTLZ2_8obj(ElementwiseProblem):
    def __init__(self):
        super().__init__(n_var=10, n_obj=8, n_constr=0,
                         xl=np.zeros(10), xu=np.ones(10))

    def _evaluate(self, x, out, *args, **kwargs):
        a = (1 + (x[7]-0.5)**2 + (x[8]-0.5)**2 + (x[9]-0.5)**2)
        f = []
        f.append(a * np.cos((11*x[0])/7)*np.cos((11*x[1])/7)*np.cos((11*x[2])/7)*np.cos((11*x[3])/7)*np.cos((11*x[4])/7)
                 *np.cos((11*x[5])/7)*np.cos((11*x[6])/7))
        f.append(a * np.cos((11*x[0])/7)*np.cos((11*x[1])/7)*np.cos((11*x[2])/7)*np.cos((11*x[3])/7)*np.cos((11*x[4])/7)
                 *np.cos((11*x[5])/7)*np.sin((11*x[6])/7))
        f.append(a * np.cos((11*x[0])/7)*np.cos((11*x[1])/7)*np.cos((11*x[2])/7)*np.cos((11*x[3])/7)*np.cos((11*x[4])/7)
                 *np.sin((11*x[5])/7))
        f.append(a * np.cos((11*x[0])/7)*np.cos((11*x[1])/7)*np.cos((11*x[2])/7)*np.cos((11*x[3])/7)*np.sin((11*x[4])/7))
        f.append(a * np.cos((11*x[0])/7)*np.cos((11*x[1])/7)*np.cos((11*x[2])/7)*np.sin((11*x[3])/7))
        f.append(a * np.cos((11*x[0])/7)*np.cos((11*x[1])/7)*np.sin((11*x[2])/7))
        f.append(a * np.cos((11*x[0])/7)*np.sin((11*x[1])/7))
        f.append(a * np.sin((11*x[0])/7))
        out["F"] = np.array(f)

# ========================================
# ======== DTLZ-2 15-Objective ===========
# ======================================== 

class DTLZ2_15obj(ElementwiseProblem):

    def __init__(self):
        super().__init__(
            n_var=24,          # >= M-1 + g variables
            n_obj=15,
            n_constr=0,
            xl=np.zeros(24),
            xu=np.ones(24)
        )

    def _evaluate(self, x, out, *args, **kwargs):

        # g-function (distance term)
        g = 1 + np.sum((x[14:] - 0.5) ** 2)

        # angular variables
        theta = (11 * x[:14]) / 7.0

        f = []

        for i in range(15):
            value = g
            for j in range(14 - i):
                value *= np.cos(theta[j])
            if i > 0:
                value *= np.sin(theta[14 - i])
            f.append(value)

        out["F"] = np.array(f)
        
import numpy as np
import math as ma
from pymoo.core.problem import ElementwiseProblem

# ======================================
# ======== C2-DTLZ-2 15-Objective ======
# ======================================
class C2DTLZ2_15Obj(ElementwiseProblem):

    def __init__(self):
        M = 15
        k = 10
        n_var = M + k - 1   # standard DTLZ setting

        super().__init__(n_var=n_var,
                         n_obj=M,
                         n_constr=1,
                         xl=np.zeros(n_var),
                         xu=np.ones(n_var))

        self.M = M

    def _evaluate(self, x, out, *args, **kwargs):

        M = self.M

        # Distance term
        G = np.sum((x[M-1:] - 0.5) ** 2)

        # Objectives
        F = np.zeros(M)

        for i in range(M):
            value = 1 + G

            for j in range(M - i - 1):
                value *= np.cos(ma.pi * x[j] / 2)

            if i > 0:
                value *= np.sin(ma.pi * x[M - i - 1] / 2)

            F[i] = value

        # Constraint (C2-style hyperspheres)
        f = F

        # Distance from each axis point (e_i)
        c_vals = []
        for i in range(M):
            e = np.zeros(M)
            e[i] = 1.0
            c_vals.append(np.sum((f - e) ** 2) - 0.4**2)

        # Central spherical constraint
        center = np.ones(M) / np.sqrt(M)
        c_center = np.sum((f - center) ** 2) - 0.16

        g1 = min(c_vals + [c_center])

        out["F"] = F
        out["G"] = [g1]
        

# --- Factory Function ---

def get_Myproblem(name: str):
    """
    Returns a problem instance by name.
    Add more problems as needed.
    """
    name = name.lower()

    if name == "dtlz2_8obj":
        return DTLZ2_8obj()
    
    elif name == "osy_2obj":
        return OSY_2Obj()
    
    elif name =="zdt2_pow":
        return ZDT2_POW()
    
    elif name == "zdt3_example":
        return ZDT3_Problem()
    
    elif name == "wavy_2obj_1":
        return WAVY_2Obj()

    elif name == "wavy_2obj_2":
        return WAVY_2Obj()
    
    elif name == "wavy_3obj":
        return WAVY_3Obj()
    
    elif name == "flower_3obj":
        return FLOWER_3Obj()
    
    elif name == "flow_3obj":
        return FLOW_3Obj()
    
    elif name == "welded_beam":
        return Welded_Beam()
    
    elif name == "knee_example":
        return Knee_Problem()
    
    elif name == "knee_example_3d":
        return Knee_Problem_3D()
    
    elif name == "crash":
        return Crash_Worth()
   
    elif name == "carside_1":
        return Car_Side()

    elif name == "carside_2":
        return Car_Side()
    
    elif name == "c2dtlz2":
        return C2DTLZ2()
    
    elif name == "mw8_1":
        return MW8_Problem()

    elif name == "mw8_2":
        return MW8_Problem()
    
    elif name == "dtlz7_1":
        return DTLZ7()
    
    elif name == "dtlz7_2":
        return DTLZ7()
    
    elif name == "dpf4_ex1":
        return DPF4_Example()
    
    elif name == "dpf4_ex2":
        return DPF4_Example()
    
    elif name == "river_ex1":
        return River()
    
    elif name == "river_ex2":
        return River()
    
    elif name == "c2dtlz2_5obj_ex1":
        return C2DTLZ2_5Obj()
    
    elif name == "c2dtlz2_5obj_ex2":
        return C2DTLZ2_5Obj()

    elif name == "knee_5obj":
        return Knee_5obj()
    
    elif name == "water_ex1":
        return WATER()

    elif name == "water_ex2":
        return WATER()
    
    elif name == "clutch_ex1":
        return Clutch_Brake()

    elif name == "clutch_ex2":
        return Clutch_Brake()
    
    elif name == "nimbus_bench1":
        return NIMBUS_Bench()

    elif name == "nimbus_bench2":
        return NIMBUS_Bench()
   
    elif name == "dtlz2_15obj":
        return DTLZ2_15obj()
    
    elif name == "c2dtlz2_15obj":
        return C2DTLZ2_15Obj()
    else:
        raise ValueError(f"Unknown problem name: {name}")
