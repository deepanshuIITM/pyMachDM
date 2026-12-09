# pymachdm/__init__.py

# Import main modules/submodules for easy access
from .problems import problem_factory, symbolic_problem_factory
from .run_machdm import run_machdm
from .pareto import pareto_analyser
from .ann import multioutput_class, multioutput_reg
from .machdm_imcdm import machdm_all, machine_dm, perform_metrics
from .imcdm_methods import( 
    guess_start, guess_sub, 
    stom_start, stom_sub, 
    stem_start, stem_sub, 
    nimbus_start, nimbus_sub, nimbus_inter, 
    mod_guess_start, mod_guess_sub)
from .plots import plot_2d_scatter, plot_3d_scatter, plot_pcp, plot_radviz, plot_tsne
from .soo_aasf import guess_asf, stom_asf, stem_asf, nimbus_asf, mod_guess_asf
from .utils import (
    generate_ref_dirs,
    auto_tradeoff_stom, 
    compute_lambda,
    compute_lambda_with_g,
    predict_prob,
    predict_rank,
    cos_sim,
    predict_best,
    predict_best2
)


# Optional: expose key classes/functions for simpler imports
__all__ = [
    "problem_factory",
    "symbolic_problem_factory",
    "run_machdm",
    "pareto_analyser",
    "multioutput_class",
    "multioutput_reg",
    "machdm_all",
    "machine_dm",
    "Perform_Metric",
    "guess_start",
    "guess_sub",    
    "stom_start",
    "stom_sub",
    "stem_start",
    "stem_sub",
    "nimbus_start",
    "nimbus_sub",
    "nimbus_inter", 
    "mod_guess_start",
    "mod_guess_sub",
    "guess_asf",
    "stom_asf",
    "stem_asf",
    "nimbus_asf",
    "mod_guess_asf",
    "pareto_analyser",
    "plot_2d_scatter",
    "plot_3d_scatter",
    "plot_pcp",
    "plot_radviz",
    "plot_tsne",
    "generate_ref_dirs",
    "auto_tradeoff_stom",
    "compute_lambda",
    "compute_lambda_with_g",
    "predict_prob",
    "predict_rank",
    "cos_sim",
    "predict_best",
    "predict_best2",
]
