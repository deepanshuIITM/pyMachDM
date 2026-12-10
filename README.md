# pyMachDM

**A Python Library for Benchmarking Interactive MCDM using Machine-based DM**

<p align="center">
  <img src="pyMachDM_logo_no_BG.png" alt="pyMachDM logo" width="500">
</p>

`pyMachDM` is a Python library for machine-based decision-making in multi-objective optimization. It provides implementations of Machine-DM procedures that use trained machine-learning models to emulate decision-making behavior and support the selection of preferred solutions from Pareto-optimal and non-Pareto-optimal regions.

The library aims to facilitate the application, evaluation, and benchmarking of machine-based interactive multi-criteria decision-making (iMCDM) procedures.

## ✨ Features

- Machine-based implementations of multiple interactive MCDM procedures.
- Support for preference-guided exploration of multi-objective optimization problems.
- Integration with trained artificial neural network (ANN) models.
- Analysis and ranking of candidate solutions.
- Support for different optimization problems through problem factories.
- Integration with [pymoo](https://pymoo.org/) for multi-objective optimization.

## 🧠 Available Machine-DM Procedures

The library currently provides the following procedures:

| Procedure | Description |
|---|---|
| **GUESS** | Machine-based implementation of the GUESS procedure. |
| **STEM** | Machine-based implementation of the STEM procedure. |
| **STOM** | Machine-based implementation of the STOM procedure. |
| **NIMBUS** | Machine-based implementation of the NIMBUS procedure. |
| **MOD-GUESS** | Machine-based implementation of the modified GUESS procedure. |

## 📦 Installation

`pyMachDM` can be installed directly from its GitHub repository using `pip`.

### Prerequisites

- Python 3.8.1 or later
- Git

### Install from GitHub

Open a terminal and execute:

```bash
pip install git+https://github.com/DeepanshuIITM/pyMachDM.git
```

### Verify the installation

```python
import pymachdm

print("pyMachDM installed successfully!")
```

### Update the package

To install the latest version from GitHub:

```bash
pip install --upgrade --force-reinstall git+https://github.com/DeepanshuIITM/pyMachDM.git
```

## 🚀 Quick Start

The following example demonstrates how to run Machine-DM using the GUESS procedure for the welded-beam design problem.

```python
import numpy as np
from pymachdm import run_machdm
from pymachdm.problems.problem_factory import Welded_Beam

# Define the initial design
x_start = np.array([0.4, 0.4, 2.5, 9.0])

# Run Machine-DM
results = run_machdm(
    problem_name="welded_beam",
    method="guess",
    x_start=x_start,
    n_iter=15,
    ga_pop=100,
    ga_gen=200
)

# Display the results
print("Objective values:")
print(results["F"])

print("Decision variables:")
print(results["Param"])

print("Solution classes:")
print(results["Class"])

print("Preference values:")
print(results["Pref_Vals"])

print("Solution ranks:")
print(results["Ranks"])
```

## 🔄 Running Different Machine-DM Procedures

The `method` argument determines which Machine-DM procedure is executed.

```python
methods = ["guess", "stem", "stom", "nimbus", "mod_guess"]
```

For example, to run the NIMBUS procedure:

```python
results = run_machdm(
    problem_name="welded_beam",
    method="nimbus",
    x_start=x_start,
    n_iter=15,
    ga_pop=100,
    ga_gen=200
)
```

## 📁 Repository Structure

```text
pyMachDM/
│
├── pymachdm/
│   ├── ANN_weights/
│   ├── ann/
│   ├── imcdm_methods/
│   ├── machdm_imcdm/
│   ├── pareto/
│   ├── plots/
│   ├── problems/
│   ├── soo_aasf/
│   ├── utils/
│   ├── __init__.py
│   └── run_machdm.py
│
├── docs/
├── mkdocs.yml
├── requirements.txt
├── pyproject.toml
├── README.md
└── example_run.py
```

## 📚 Documentation

Detailed documentation, examples, and usage instructions will be made avilabble here after acceptance of the paper.

<!-- Detailed documentation, examples, and usage instructions are available at: -->

<!-- [**pyMachDM Documentation**](https://deepanshuiitm.github.io/pyMachDM/) -->


## 🔧 Dependencies

The library relies on scientific computing, machine learning, and multi-objective optimization packages, including:

- NumPy
- SciPy
- Pandas
- Scikit-learn
- TensorFlow and Keras
- pymoo
- SymPy
- Matplotlib
- Joblib

Dependencies are installed automatically when installing the package through the GitHub installation command, provided they are specified in the package configuration.

## 📝 Citation

If you use `pyMachDM` in your research, please cite the associated research publications. Citation information will be provided here as the corresponding publications become available.

## 👨‍💻 Author

**Anonymous Authors**

<!-- **Deepanshu Yadav and Kalyanmoy Deb**

For further information, collaborations, or queries, please visit:

- [Personal Website](https://deepanshuiitm.github.io/webpage/)
- [GitHub Repository](https://github.com/DeepanshuIITM/pyMachDM) -->


## 📄 License

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

This project is licensed under the MIT License. See the [`LICENSE`](LICENSE) file for details.
