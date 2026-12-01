from pymachdm.pareto.pareto_analyser import ParetoAnalyzer
import numpy as np
from pymachdm.ann.multioutput_class import MultiOutputANN
from pymachdm.ann.multioutput_reg import MultiOutputANNRegressor

class MachineDM:
    def __init__(self,
                 problem=None,
                 Delta=0.1,
                 Alpha=0.1,
                 ref_point=None,
                 file_path=None,
                 MOO_algo="nsga3",
                 n_gen=200,
                 pop_size=1000,
                 parts=7,
                 epochs=200,
                 batch_size=32,
                 hidden_layers=None,
                 learn_rate=0.001,
                 l2_reg=0.0001,
                 RNG=42):

        if hidden_layers is None:
            hidden_layers = [128, 64, 32, 16]

        # Store inputs
        self.problem = problem
        self.Delta = Delta
        self.Alpha = Alpha
        self.ref_point = ref_point
        self.file_path = file_path
        self.algo = MOO_algo.lower()
        self.n_gen = n_gen
        self.pop_size = pop_size
        self.parts = parts
        self.epochs = epochs
        self.batch_size = batch_size
        self.hidden_layers = hidden_layers
        self.learn_rate = learn_rate
        self.l2_reg = l2_reg
        self.RNG = RNG

        print("=" * 100)
        print(f"Building Machine-DM Setup: {self.problem.__class__.__name__}")
        print("=" * 100)

        # Load or generate Pareto data
        if self.file_path is None:
            self.pa = ParetoAnalyzer(self.problem,
                                     data=None,
                                     algo=self.algo,
                                     das_danis_parts=self.parts,
                                     pop_size=self.pop_size,
                                     n_gen=self.n_gen,
                                     seed=self.RNG)
        else:
            self.pa = ParetoAnalyzer(self.problem,
                                     data=self.file_path,
                                     algo=self.algo,
                                     das_danis_parts=self.parts,
                                     pop_size=self.pop_size,
                                     n_gen=self.n_gen,
                                     seed=self.RNG)

        # Store Pareto sets
        self.X = np.asarray(self.pa.X)
        self.F = np.asarray(self.pa.F)

        # Preferred solution (optional)
        if self.ref_point is not None:
            self.X_best, self.F_best, self.idx = self.pa.get_preferred_solution(self.ref_point)
        else:
            self.X_best = None
            self.F_best = None
            self.idx = None

        print("=" * 100)
        print("Pareto Summary")
        print("=" * 100)
        self.pa.summary()

        # Problem properties
        self.ideal_point = self.pa.ideal_point
        self.nadir_point = self.pa.nadir_point
        self.n_vars = self.problem.n_var
        self.n_obj = self.problem.n_obj

        # Class and parameter data generation
        self.Out_Class, self.Out_Class_Vec, self.Out_Param = self.pa._data_generation(
            self.F,
            self.ref_point,
            self.Delta,
            self.Alpha
        )

        # Train Classifier (ANN_1)
        print("=" * 100)
        print("ANN 1: Class Predictor")
        print("=" * 100)
        self.ANN_1 = MultiOutputANN(hidden_layers=self.hidden_layers)
        self.ANN_1.fit(self.X, self.Out_Class,
                       epochs=self.epochs,
                       batch_size=self.batch_size)

        # Train Parameter Predictor (ANN_2)
        print("=" * 100)
        print("ANN 2: Parameter Predictor")
        print("=" * 100)
        self.ANN_2 = MultiOutputANNRegressor(hidden_layers=self.hidden_layers,
                                             lr=self.learn_rate,
                                             l2_reg=self.l2_reg)
        self.ANN_2.fit(self.X, self.Out_Param,
                       epochs=self.epochs,
                       batch_size=self.batch_size)

        print("=" * 100)
        print(f"MachineDM Setup Complete: {self.problem.__class__.__name__}")
        print("=" * 100)

    # Provide accessor (optional)
    def get_models(self):
        """Return pa, ANN_1, ANN_2 for external use."""
        return self.pa, self.ANN_1, self.ANN_2
