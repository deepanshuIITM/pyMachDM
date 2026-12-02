import sympy as sp
import math as ma

# ============================================================
# ========== Symbolic Problem Definitions ====================
# ============================================================

# =======================================
# ========= OSY 2-Objective =============
# =======================================
class Symbolic_OSY_2Obj:
    
    def __init__(self):
        self.n_var = 6
        self.n_obj = 2

    def evaluate_symbolic(self, x):

        f1 = -(25*(x[0]-2)**2 + (x[1]-2)**2 + (x[2]-1)**2 + (x[3]-4)**2 + (x[4]-1)**2)
        f2 = x[0]**2 + x[1]**2 + x[2]**2 + x[3]**2 + x[4]**2 + x[5]**2
        
        g1 = (x[0] + x[1] -2)/2
        g2 = (6 - x[0] - x[1])/6
        g3 = (2- x[1] + x[0])/2
        g4 = (2- x[0] + 3*x[1])/2
        g5 = (4- (x[2]-3)**2 - x[3])/4
        g6 = ((x[4]-3)**2 + x[5] - 4)/4

        return [f1, f2]

# =======================================
# ======== WAVY 2-Objective =============
# =======================================
class Symbolic_WAVY_2Obj:
    
    def __init__(self):
        self.n_var = 5
        self.n_obj = 2

    def evaluate_symbolic(self, x):

        g = 10*((x[1]-0.5)**2 + (x[2]-0.5)**2 + (x[3]-0.5)**2 + (x[4]-0.5)**2)
        f1 = (1+g)*x[0]
        f2 = (1+g)*(1- (x[0]**0.5 + 0.115*sp.sin(1.75*ma.pi*x[0])))

        return [f1, f2]

# =======================================
# ======== ZDT2 2-Objective =============
# =======================================

class Symbolic_ZDT2_POW:

    def __init__(self):
        self.n_var = 5
        self.n_obj = 2

    def evaluate_symbolic(self, x):
        # f1 is simply the first decision variable
        f1 = x[0]
        
        g = 1.0 + (9.0/4.0) * (x[1]+x[2]+x[3]+x[4])
        
        # h function defines the non-convex (concave) shape
        h = 1.0 - (f1 / g)**6
        
        f2 = g * h

        return [f1, f2]   
    
# ---------- ZDT3 2-Objective ----------
class Symbolic_ZDT3_Problem:
    def __init__(self):
        self.n_var = 5
        self.n_obj = 2

    def evaluate_symbolic(self, x):

        f1 = x[0] # Objective 1
        g = 1 + 9*(x[1]+x[2]+x[3]+x[4])/4
        h = 1 - (f1/(0.001+g))**0.5 - (f1/(0.001+g))*sp.sin(10*sp.pi*f1)
        f2 = g*h   # Objective 2

        return [f1, f2]

class Symbolic_Welded_Beam:

    def __init__(self):
        self.n_var = 4
        self.n_obj = 2

    def evaluate_symbolic(self, x):
        
        h=x[0]; b=x[1]; l=x[2]; t=x[3]
        f1 = 1.10471 * h**2 * l + 0.04811 * t * b * (14 + l)
        f2 = (2.1952 / (t**3 * b))
        
        sigma = 504000 / (t**2 * b)
        Pc = 64746.022 * (1 - 0.0282346 * t) * t * b**3
        tau1 = 6000 / (sp.sqrt(2) * h * l)
        tau2 = (6000*(14+0.5*l)*sp.sqrt(0.25*(l**2+(h + t)**2)))/(2*(0.707*h*l*((l**2/12)+0.25*(h+t)**2)))
        tau = sp.sqrt(tau1**2 + tau2**2 + (l * tau1 * tau2) / sp.sqrt(0.25 * (l**2 + (h + t)**2)))
            
        g1 = 13600 - tau
        g2 = 30000 - sigma
        g3 = b - h
        g4 = Pc - 6000

        return [f1, f2]
    
# ---------- Knee 2-Objective ----------
class Symbolic_Knee_Problem:
    def __init__(self):
        self.n_var = 5
        self.n_obj = 2

    def evaluate_symbolic(self, x):
        K = 5
        r = 5 + 10 * (x[0] - 0.5)**2 + sp.cos(2 * K * sp.pi * x[0]) / K
        g = 1 + (9/4) * (x[1] + x[2] + x[3] + x[4])
        f1 = g * r * sp.sin(sp.pi * x[0] / 2)
        f2 = g * r * sp.cos(sp.pi * x[0] / 2)
        return [f1, f2]


# ---------- Knee 3-Objective ----------
class Symbolic_Knee_Problem_3D:
    def __init__(self):
        self.n_var = 5
        self.n_obj = 3

    def evaluate_symbolic(self, x):
        K = 2
        r1 = 5 + 10*(x[0]-0.5)**2 + 2*sp.cos(2*K*sp.pi*x[0])/K
        r2 = 5 + 10*(x[1]-0.5)**2 + 2*sp.cos(2*K*sp.pi*x[1])/K
        r = 0.5*(r1 + r2)
        g = 1 + (9/4)*(x[2] + x[3] + x[4])

        f1 = g*r*sp.sin(sp.pi*x[0]/2)*sp.sin(sp.pi*x[1]/2)
        f2 = g*r*sp.sin(sp.pi*x[0]/2)*sp.cos(sp.pi*x[1]/2)
        f3 = g*r*sp.cos(sp.pi*x[0]/2)
        return [f1, f2, f3]


# =======================================
# ======== WAVY 3-Objective =============
# =======================================
class Symbolic_WAVY_3Obj:
    
    def __init__(self):
        self.n_var = 5
        self.n_obj = 3

    def evaluate_symbolic(self, x):

        g = 10*((x[2]-0.5)**2 + (x[3]-0.5)**2 + (x[4]-0.5)**2)
        f1 = (1+g)*x[0]
        f2 = (1+g)*x[1]
        f3 = (1+g)*(2- (x[0]**0.5 + 0.115*sp.sin(1.75*3.14*x[0])) - (x[1]**0.5 + 0.115*sp.sin(1.75*3.14*x[1])))

        return [f1, f2, f3]   

        
# =======================================
# ======== FLOWER 3-Objective =============
# =======================================

class Symbolic_FLOWER_3Obj:
    
    def __init__(self):
        self.n_var = 2
        self.n_obj = 3

    def evaluate_symbolic(self, x):

        g = 2.718**(x[1]*(x[1]-5)) - 6*(sp.sin(2*x[1]))/5 - 2*x[1] - 1
        f1 = g*sp.sin(x[0])/10
        f2 = g*sp.cos(x[0])/10
        f3 = (x[1]**2)/20

        return [f1, f2, f3] 
    
# =======================================
# ======== FLOW 3-Objective =============
# =======================================

class Symbolic_FLOW_3Obj:
    
    def __init__(self):
        self.n_var = 5
        self.n_obj = 3

    def evaluate_symbolic(self, x):

        g = 10*((x[2]-0.5)**2 + (x[3]-0.5)**2 + (x[4]-0.5)**2)
 
        f1 = x[0]
        f2 = x[1]
        f3 = (1 + g)*(1- (x[0] + x[1]) - 0.15*sp.sin(2*3.14*(x[0] + x[1])))
        g1 = x[0] + x[1] - 1 

        return [f1, f2, f3]  

        
# ---------- DTLZ1 3-Objective ----------
class Symbolic_DTLZ1_3Obj:
    def __init__(self):
        self.n_var = 5
        self.n_obj = 3

    def evaluate_symbolic(self, x):
        M = self.n_obj
        x_m = x[M-1:]
        k = len(x_m)
        g = 100 * (k + sp.Add(*[(xi - 0.5)**2 - sp.cos(20 * sp.pi * xi) for xi in x_m]))

        f = []
        for m in range(1, M+1):
            prod1 = 1 if M-m == 0 else sp.Mul(*[x[i] for i in range(M-m)], evaluate=False)
            prod2 = 1 if m == 1 else (1 - x[M-m])
            f.append(0.5 * (1 + g) * prod1 * prod2)
        return f


# ======================================
# =========== MW-8 3-Objective =========
# ======================================        
class Symbolic_MW8_Problem:
    def __init__(self):
        self.n_var = 15
        self.n_obj = 3

    def evaluate_symbolic(self, x):

        # Distance function
        z = [1 - sp.exp(-10.0 * (xi - 0.5)**2) for xi in x[2:]]

        g = 1 + sum(0.1 * zi**2 + 1.5 - 1.5 * sp.cos(2 * sp.pi * zi) for zi in z)

        # Objectives
        f1 = g * sp.cos(sp.pi * x[0] / 2) * sp.cos(sp.pi * x[1] / 2)
        f2 = g * sp.cos(sp.pi * x[0] / 2) * sp.sin(sp.pi * x[1] / 2)
        f3 = g * sp.sin(sp.pi * x[0] / 2)

        return [f1, f2, f3]
   
    
# ---------- Crashworthiness 3-Objective ----------
class Symbolic_Crash_Worth:
    def __init__(self):
        self.n_var = 5
        self.n_obj = 3

    def evaluate_symbolic(self, x):
        f1 = 1640.2823 + 2.3573285*x[0] + 2.3220035*x[1] + 4.5688768*x[2] + 7.7213633*x[3] + 4.4559504*x[4]
        f2 = (6.5856 + 1.15*x[0] - 1.0427*x[1] + 0.9738*x[2] + 0.8364*x[3]
              - 0.3695*x[0]*x[3] + 0.0861*x[0]*x[4] + 0.3628*x[1]*x[3]
              - 0.1106*x[0]**2 - 0.3437*x[2]**2 + 0.1764*x[3]**2)
        f3 = (-0.0551 + 0.0181*x[0] + 0.1024*x[1] + 0.0421*x[2]
              - 0.0073*x[0]*x[1] + 0.024*x[1]*x[2] - 0.0118*x[1]*x[3]
              - 0.0204*x[2]*x[3] - 0.008*x[2]*x[4] - 0.0241*x[1]**2 + 0.0109*x[3]**2)
        return [f1, f2, f3]

    
# ---------- Carside Impact 3-Objective ----------
class Symbolic_Car_Side:
    def __init__(self):
        self.n_var = 7
        self.n_obj = 3
        self.n_constr = 10

    def evaluate_symbolic(self, x):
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
        return [f1, f2, f3]
        # out["G"] = [-g1, -g2, -g3, -g4, -g5, -g6, -g7, -g8, -g9, -g10]


# ---------- C2-DTLZ-2 3-Objective ----------  
class Symbolic_C2DTLZ2:
    def __init__(self):
        self.n_var = 10
        self.n_obj = 3
        self.n_constr = 1

    def evaluate_symbolic(self, x):
        G = sum((xi - 0.5)**2 for xi in x[2:10])
        f1 = (1 + G) * sp.cos(sp.pi * x[0]/2) * sp.cos(sp.pi * x[1]/2)
        f2 = (1 + G) * sp.cos(sp.pi * x[0]/2) * sp.sin(sp.pi * x[1]/2)
        f3 = (1 + G) * sp.sin(sp.pi * x[0]/2)

        g1 = sp.Min(
            (f1-1)**2 + f2**2 + f3**2 - 0.4**2,
            f1**2 + (f2-1)**2 + f3**2 - 0.4**2,
            f1**2 + f2**2 + (f3-1)**2 - 0.4**2,
            (f1-1/sp.sqrt(3))**2 + (f2-1/sp.sqrt(3))**2 + (f3-1/sp.sqrt(3))**2 - 0.16
        )

        return [f1, f2, f3]

# ---------- DTLZ7 3-Objective ----------    
class Symbolic_DTLZ7:

    def __init__(self):
        self.n_var = 5
        self.n_obj = 3

    def evaluate_symbolic(self, x):

        # f1 and f2
        f1 = x[0]
        f2 = x[1]

        # g(x3...x5)
        g = 1 + (9.0 / (5 - 2)) * (x[2] + x[3] + x[4])

        # h term
        h = 3 - (f1 / (1 + g)) * (1 + sp.sin(3 * sp.pi * f1)) - (f2 / (1 + g)) * (1 + sp.sin(3 * sp.pi * f2))

        f3 = (1 + g) * h

        return [f1, f2, f3]    

# ---------- DPF4 4-Objective ----------    
class Symbolic_DPF4:

    def __init__(self):
        self.n_obj = 4
        self.n_var = 2   
        self.n_constr = 1

    def evaluate_symbolic(self, x):
        f1 = ((x[0]-50)**2 + (x[1]-50)**2)**0.5
        f2 = ((x[0]-50)**2 + (x[1]-150)**2)**0.5
        f3 = ((x[0]-150)**2 + (x[1]-50)**2)**0.5
        f4 = ((x[0]-150)**2 + (x[1]-150)**2)**0.5
        g1 = ((x[0]-100)**2 + (x[1]-100)**2)/400-1
        g2 = 1-((x[0]-100)**2 + (x[1]-100)**2)/3025
        return [f1, f2, f3, f4]
 
        
# ---------- C2-DTLZ-2 5-Objective ----------
class Symbolic_C2DTLZ2_5Obj:
    def __init__(self):
        self.n_obj = 5
        self.n_var = 10    
        self.n_constr = 1
    def evaluate_symbolic(self, x):
        M = self.n_obj
        G = sum((xi - 0.5)**2 for xi in x[M-1:self.n_var])
        F = []
        for i in range(M):
            val = (1 + G)
            for j in range(M - i - 1):
                val *= sp.cos(sp.pi * x[j] / 2)
            if i > 0:
                val *= sp.sin(sp.pi * x[M - i - 1] / 2)
            F.append(val)
        f1, f2, f3, f4, f5 = F
        # C2 constraint
        g1 = sp.Min(
            (f1-1)**2 + f2**2 + f3**2 + f4**2 + f5**2 - 0.4**2,
            f1**2 + (f2-1)**2 + f3**2 + f4**2 + f5**2 - 0.4**2,
            f1**2 + f2**2 + (f3-1)**2 + f4**2 + f5**2 - 0.4**2,
            f1**2 + f2**2 + f3**2 + (f4-1)**2 + f5**2 - 0.4**2,
            f1**2 + f2**2 + f3**2 + f4**2 + (f5-1)**2 - 0.4**2,
            (f1-1/sp.sqrt(5))**2 + (f2-1/sp.sqrt(5))**2 +
            (f3-1/sp.sqrt(5))**2 + (f4-1/sp.sqrt(5))**2 +
            (f5-1/sp.sqrt(5))**2 - 0.16
        )

        return F
    
# ---------- KNEE 5-Objective ----------
class Symbolic_Knee_5Obj:
    def __init__(self):
        self.n_var = 8
        self.n_obj = 5
        
    def evaluate_symbolic(self, x):
        K = 2
        # Knee-inducing radius terms
        r1 = 5 + 10 * (x[0] - 0.5)** 2 + 2*sp.cos(2 * K * sp.pi * x[0]) / K
        r2 = 5 + 10 * (x[1] - 0.5)** 2 + 2*sp.cos(2 * K * sp.pi * x[1]) / K
        r = 0.5 * (r1 + r2)
        # Distance term
        g = 1 + (9 / 6) * (x[4] + x[5] + x[6] + x[7])
        # Objectives (5D hyperspherical knee)
        f1 = g*r*sp.sin(sp.pi * x[0] / 2) * sp.sin(sp.pi * x[1] / 2) * sp.sin(sp.pi * x[2] / 2) * sp.sin(sp.pi * x[3] / 2)
        f2 = g*r*sp.sin(sp.pi * x[0] / 2) * sp.sin(sp.pi * x[1] / 2) * sp.sin(sp.pi * x[2] / 2) * sp.cos(sp.pi * x[3] / 2)
        f3 = g*r*sp.sin(sp.pi * x[0] / 2) * sp.sin(sp.pi * x[1] / 2) * sp.cos(sp.pi * x[2] / 2)
        f4 = g*r*sp.sin(sp.pi * x[0] / 2) * sp.cos(sp.pi * x[1] / 2)
        f5 = g*r*sp.cos(sp.pi * x[0] / 2)
        return [f1, f2, f3, f4, f5]    
    

# =============================================
# ======== Clutch Brake 6-Objective ===========
# =============================================  

class Symbolic_Clutch:
    def __init__(self):
        self.n_var = 5
        self.n_obj = 5

    def evaluate_symbolic(self, x): 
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

        return [f1, f2, f3, f4, f5]  
    
    
# ---------- NIMBUS 6-Objective ----------
class Symbolic_NIMBUS_Bench:
    def __init__(self):
        self.n_var = 2
        self.n_obj = 6

    def evaluate_symbolic(self, x):
        f1 = -(x[0]*x[1])
        f2 = (x[0]-4)**2 + x[1]**2
        f3 = -(x[0]+x[1])
        f4 = x[0]-x[1]
        f5 = 50*x[0]**4 + 10*x[1]**4
        f6 = 30*(x[0]-5)**4 + 100*(x[1]-3)**4
        return [f1, f2, f3, f4, f5, f6]


# ---------- River 4-Objective ----------
class Symbolic_River:
    def __init__(self):
        self.n_var = 2
        self.n_obj = 4

    def evaluate_symbolic(self, x):
        f1 = -(4.07 + 2.27*x[0])
        f2 = -(2.60 + 0.03*x[0] + 0.02*x[1] + 0.01/(1.39-x[0]**2) + 0.30/(1.39-x[1]**2))
        f3 = -8.21 + 0.71/(1.09-x[0]**2)
        f4 = -0.96 + 0.96/(1.09-x[1]**2)
        return [f1, f2, f3, f4]

# ======================================
# ======== WATER 5-Objective ===========
# ====================================== 
        
class Symbolic_WATER:
    def __init__(self):
        self.n_var = 3
        self.n_obj = 5
        self.n_constr = 7

    def evaluate_symbolic(self, x):
        x1, x2, x3 = x

        # Objective functions
        f1 = 106780.37 * (x2 + x3) + 61704.67
        f2 = 3000 * x1
        f3 = (305700 * 2289 * x2) / ((0.06 * 2289)**0.65)
        f4 = 250 * 2289 * (2.71828**(-39.75 * x2 + 9.9 * x3 + 2.74))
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
        return [f1, f2, f3, f4, f5]
        # out["G"] = np.array([-g1, -g2, -g3, -g4, -g5, -g6, -g7])

        
# =======================================
# ======== DTLZ-2 8-Objective ===========
# =======================================        
        
class Symbolic_DTLZ2_8obj:
    def __init__(self):
        self.n_var = 10
        self.n_obj = 8

    def evaluate_symbolic(self, x):
        a = (1 + (x[7]-0.5)**2 + (x[8]-0.5)**2 + (x[9]-0.5)**2)
        f = []
        f1 = a*sp.cos((11*x[0])/7)*sp.cos((11*x[1])/7)*sp.cos((11*x[2])/7)*sp.cos((11*x[3])/7)*sp.cos((11*x[4])/7)*sp.cos((11*x[5])/7)*sp.cos((11*x[6])/7)
        f2 = a*sp.cos((11*x[0])/7)*sp.cos((11*x[1])/7)*sp.cos((11*x[2])/7)*sp.cos((11*x[3])/7)*sp.cos((11*x[4])/7)*sp.cos((11*x[5])/7)*sp.sin((11*x[6])/7)
        f3 = a*sp.cos((11*x[0])/7)*sp.cos((11*x[1])/7)*sp.cos((11*x[2])/7)*sp.cos((11*x[3])/7)*sp.cos((11*x[4])/7)*sp.sin((11*x[5])/7)
        f4 = a*sp.cos((11*x[0])/7)*sp.cos((11*x[1])/7)*sp.cos((11*x[2])/7)*sp.cos((11*x[3])/7)*sp.sin((11*x[4])/7)
        f5 = a*sp.cos((11*x[0])/7)*sp.cos((11*x[1])/7)*sp.cos((11*x[2])/7)*sp.sin((11*x[3])/7)
        f6 = a*sp.cos((11*x[0])/7)*sp.cos((11*x[1])/7)*sp.sin((11*x[2])/7)
        f7 = a*sp.cos((11*x[0])/7)*sp.sin((11*x[1])/7)
        f8 = a*sp.sin((11*x[0])/7)

        return [f1, f2, f3, f4, f5, f6, f7, f8]
    
# ========================================
# ======== DTLZ-2 15-Objective ===========
# ======================================== 

class Symbolic_DTLZ2_15Obj:
    def __init__(self):
        self.n_obj = 15
        self.n_var = 24    
        self.n_constr = 1
    def evaluate_symbolic(self, x):
        M = self.n_obj
        G = sum((xi - 0.5)**2 for xi in x[M-1:self.n_var])
        F = []
        for i in range(M):
            val = (1 + G)
            for j in range(M - i - 1):
                val *= sp.cos(sp.pi * x[j] / 2)
            if i > 0:
                val *= sp.sin(sp.pi * x[M - i - 1] / 2)
            F.append(val)
        f1, f2, f3, f4, f5, f6, f7, f8, f9, f10, f11, f12, f13, f14, f15 = F

        return F
        

# ======================================
# ======== C2-DTLZ-2 15-Objective ======
# ======================================
class Symbolic_C2DTLZ2_15Obj:
    def __init__(self):
        self.n_obj = 15
        self.n_var = 24    
        self.n_constr = 1
    def evaluate_symbolic(self, x):
        M = self.n_obj
        G = sum((xi - 0.5)**2 for xi in x[M-1:self.n_var])
        F = []
        for i in range(M):
            val = (1 + G)
            for j in range(M - i - 1):
                val *= sp.cos(sp.pi * x[j] / 2)
            if i > 0:
                val *= sp.sin(sp.pi * x[M - i - 1] / 2)
            F.append(val)
        f1, f2, f3, f4, f5, f6, f7, f8, f9, f10, f11, f12, f13, f14, f15 = F

        return F


# ============================================================
# ========== Symbolic Problem Factory ========================
# ============================================================

def get_symbolic_problem(name: str):
    name = name.lower()

    if name == "sym_knee_example":
        return Symbolic_Knee_Problem()

    elif name == "sym_zdt2_pow":
        return Symbolic_ZDT2_POW()
    
    elif name == "sym_osy_2obj":
        return Symbolic_OSY_2Obj()
    
    elif name == "sym_wavy_2obj_1":
        return Symbolic_WAVY_2Obj()
    
    elif name == "sym_wavy_2obj_2":
        return Symbolic_WAVY_2Obj()
    
    elif name == "sym_wavy_3obj":
        return Symbolic_WAVY_3Obj()
    
    elif name == "sym_flower_3obj":
        return Symbolic_FLOWER_3Obj()
    
    elif name == "sym_flow_3obj":
        return Symbolic_FLOW_3Obj()
    
    elif name == "sym_welded_beam":
        return Symbolic_Welded_Beam()
    
    elif name == "sym_zdt3_example":
        return Symbolic_ZDT3_Problem()
    
    elif name == "sym_knee_example_3d":
        return Symbolic_Knee_Problem_3D()
    
    elif name == "sym_zdt3_example":
        return Symbolic_ZDT3_Problem()
    
    elif name == "sym_dtlz1_3d":
        return Symbolic_DTLZ1_3Obj()
    
    elif name == "sym_mw8_1":
        return Symbolic_MW8_Problem()
    
    elif name == "sym_mw8_2":
        return Symbolic_MW8_Problem()

    elif name == "sym_crash":
        return Symbolic_Crash_Worth()
    
    elif name == "sym_carside_1":
        return Symbolic_Car_Side()
    
    elif name == "sym_carside_2":
        return Symbolic_Car_Side()
    
    elif name == "sym_c2dtlz2":
        return Symbolic_C2DTLZ2()
    
    elif name == "sym_dtlz7_1":
        return Symbolic_DTLZ7()
    
    elif name == "sym_dtlz7_2":
        return Symbolic_DTLZ7()
    
    elif name == "sym_dpf4_ex1":
        return Symbolic_DPF4()

    elif name == "sym_dpf4_ex2":
        return Symbolic_DPF4()
    
    elif name == "sym_c2dtlz2_5obj_ex1":
        return Symbolic_C2DTLZ2_5Obj()
    
    elif name == "sym_c2dtlz2_5obj_ex2":
        return Symbolic_C2DTLZ2_5Obj()
    
    elif name == "sym_knee_5obj":
        return Symbolic_Knee_5Obj()
    
    elif name == "sym_nimbus_bench1":
        return Symbolic_NIMBUS_Bench()

    elif name == "sym_nimbus_bench2":
        return Symbolic_NIMBUS_Bench()

    elif name == "sym_river_ex1":
        return Symbolic_River()
    
    elif name == "sym_river_ex2":
        return Symbolic_River()

    elif name == "sym_water_ex1":
        return Symbolic_WATER()
    
    elif name == "sym_water_ex2":
        return Symbolic_WATER()
    
    elif name == "sym_clutch_ex1":
        return Symbolic_Clutch()

    elif name == "sym_clutch_ex2":
        return Symbolic_Clutch()
    
    elif name == "sym_dtlz2_8obj":
        return Symbolic_DTLZ2_8obj()
    
    elif name == "sym_dtlz2_15obj":
        return Symbolic_DTLZ2_15Obj()
    
    elif name == "sym_c2dtlz2_15obj":
        return Symbolic_C2DTLZ2_15Obj()

    else:
        raise ValueError(f"Unknown symbolic problem name: {name}")
