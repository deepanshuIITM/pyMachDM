
import __main__
import numpy as np
import joblib
from pathlib import Path

from pymachdm.problems.problem_factory import get_Myproblem, Welded_Beam
from pymachdm.problems.symbolic_problem_factory import get_symbolic_problem
from pymachdm.ann.multioutput_class import MultiOutputANN
from pymachdm.ann.multioutput_reg import MultiOutputANNRegressor, R2_Score
from pymachdm.machdm_imcdm.machine_dm import MachineDM
from pymachdm.machdm_imcdm.machdm_all import MachDM_iMCDM
from pymachdm.pareto import ParetoAnalyzer

# Register classes required by the saved Joblib model
__main__.MachineDM = MachineDM
__main__.MachDM_iMCDM = MachDM_iMCDM
__main__.Welded_Beam = Welded_Beam
__main__.ParetoAnalyzer = ParetoAnalyzer
__main__.MultiOutputANN = MultiOutputANN
__main__.MultiOutputANNRegressor = MultiOutputANNRegressor
__main__.R2_Score = R2_Score

# Define the problem
prob_welded_beam = get_Myproblem("welded_beam")
sym_welded_beam = get_symbolic_problem("sym_welded_beam")
ref_point = np.array([20, 0.004])

# Load the trained Machine-DM model
PACKAGE_DIR = Path(__file__).resolve().parent / "pymachdm"
machdm_path = PACKAGE_DIR / "ANN_weights" / "1.Weld_Beam_MachineDM.joblib"
machdm_welded_beam = joblib.load(machdm_path)

print("Machine-DM model loaded successfully!")

# Run the Machine-DM

Start_X = np.array([0.4, 0.4, 2.5, 9.0])

Machine_DM_weld_2obj = MachDM_iMCDM(problem=prob_welded_beam,sym_problem=sym_welded_beam,machdm=machdm_welded_beam,
                                    x_Start=Start_X,n_iter=15,ga_pop=100,ga_gen=200,n_int_sol=1,RNG=142)

X0,F0,SubX,SubF,X,F,Class,Param = Machine_DM_weld_2obj.MachDM_Mod_GUESS(x_Start=Start_X, n_iter=15, ga_pop=100, ga_gen=200, 
                                                                       n_int_sol=1, RNG=142)

Ranks, Classes, Pref_Vals = Machine_DM_weld_2obj._Rank_Solutions(np.array(X))