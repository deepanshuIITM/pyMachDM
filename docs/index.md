
# <span style="color: #1e85ca !important;">**pyMachDM: Machine Learning-Based Decision-Makers in Python**</span>


<div class="sidebar-badges">
  <a href="https://github.com/deepanshuIITM/pyMachDM"><img src="https://img.shields.io/badge/version-0.1.2-blue.svg" alt="Version"></a>
  <a href="https://opensource.org/licenses/MIT"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT"></a>
</div>

---

## 🏷️ **About**

**pyMachDM** is an open-source Python package that benchmarks interactive multi-criteria decision-making (iMCDM) methods by simulating human preferences using machine learning-based decision makers (Machine-DM).


**`pip install pyMachDM`**

---

## 🔭 **Big Picture**

![pyMachDM Outline](assets/images/MachDM_Outline.png){ width="1500"}

**Fig.: Outline of Machine Learning-Based Decision-Makers**

- **🧠 Class Predictor (ANN1):** Predicts the objective preference classifications for a given Pareto-optimal solution.
- **📐 Parameter Predictor (ANN2):** Estimates the preference-related parameters required to formulate the preference-based optimization problem.
- **⚙️ iMCDM Procedure:** Uses the predicted classifications and parameters to generate a preferred solution through achievement scalarizing function (ASF)-based optimization.
- **🔬 Preference Evaluator (PrEv):** Evaluates the generated preferred solution, updates its preference information, and determines whether the stopping criterion is satisfied.

---

## 🔔 **News and Updates**

Furthermore, our framework offers a variety of different features which cover various facets of benchmarking iMCDM methods:

<div class="grid card" markdown>
<div class="grid cards" markdown>

-   📢 **Announcement** 

    ---

    ![Logo](assets/images/logo1.png){ width="50"} Release of **pyMachDM** 

    <span style="margin-left: 15px;">
    <a href="https://github.com/deepanshuIITM/pyMachDM" target="_blank"><img src="https://img.shields.io/badge/version-0.1.2-blue.svg" style="vertical-align: middle;" alt="Version"></a>
    <a href="https://opensource.org/licenses/MIT" target="_blank"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" style="vertical-align: middle; margin-left: 5px;" alt="License"></a>
  </span>
</div>
   
<div class="grid cards" markdown>
-   [💻 <span style="color: inherit !important;">**Interface**</span>](home/quickstart.md)

    ---

    Main entry point function to run your Machine-DM:
    
    * **[`run_machdm`](./home/quickstart/#run-machine-dm)**
</div>
</div>

---

## ⚠️ **Disclaimer**

 We acknowledge that:
 
- Human decision-making cannot be fully replicated by Machine-DM
- The primary goal is to enable systematic benchmarking of iMCDM methods
- The framework provides a digital platform for interactive MCDM research and development
- We hope to facilitate the design of more effective iMCDM methods for real-world use

---

## 🚀 **Main Function**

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

## 🔄 **Select iMCDMs**

The `method` argument determines which Machine-DM procedure is executed.

```python
methods = ["guess", "stem", "stom", "nimbus", "mod_guess"]
```

For example, to run the NIMBUS procedure:

```python
results = run_machdm(
    problem_name="welded_beam",
    method=methods["nimbus"],
    x_start=x_start,
    n_iter=15,
    ga_pop=100,
    ga_gen=200
)
```
