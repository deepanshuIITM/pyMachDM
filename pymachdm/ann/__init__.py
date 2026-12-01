# pymachdm/ann/__init__.py

"""
ANN Subpackage
Contains:
- MultiOutputANN: for multi-output classification
- MultiOutputANNRegressor: for multi-output regression
"""

from .multioutput_class import MultiOutputANN
from .multioutput_reg import MultiOutputANNRegressor

__all__ = [
    "MultiOutputANN",
    "MultiOutputANNRegressor",
]