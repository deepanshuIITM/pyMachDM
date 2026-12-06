# **Troubleshooting**

This page provides solutions to common issues encountered while installing and using **pyMachDM**. If you encounter an error that is not covered here, check the package installation, Python environment, and input configurations before proceeding.

## 📦 **Installation Issues**

- ***`pip` is not recognized***

**Problem:** The terminal reports that `pip` is not recognized as an internal or external command.

**Solution:** Use Python to invoke pip directly:

```bash
python -m pip install --upgrade pip
```

Then install pyMachDM:

```bash
python -m pip install pymachdm
```

- ***Package installation fails***

**Problem:** Installation fails because of outdated packaging tools or dependency conflicts.

**Solution:** Upgrade the packaging tools:

```bash
python -m pip install --upgrade pip setuptools wheel
```

Then retry the installation:

```bash
python -m pip install pymachdm
```

If the problem persists, verify that your Python version is compatible with the package dependencies.

## 📥 **Import Errors**

- ***`ModuleNotFoundError: No module named 'pymachdm'`***

**Problem:** Python cannot locate the pyMachDM package.

**Solution:**

a. Verify that the virtual environment is activated.

b. Check whether pyMachDM is installed:

```bash
python -m pip show pymachdm
```

c. If the package is missing, install it:

```bash
python -m pip install pymachdm
```

d. Verify the import:

```python
import pymachdm
from pymachdm import run_machdm
```

- ***Import errors involving dependencies***

**Problem:** An import fails because a required Python package is missing.

**Solution:** Install or upgrade the corresponding dependency. For example:

```bash
python -m pip install --upgrade numpy scipy pymoo matplotlib scikit-learn pandas
```

## 🧩 **Benchmark Problem Issues**

- ***Unrecognized problem name***

**Problem:** Machine-DM reports that the specified benchmark problem is not recognized.

**Solution:** Ensure that the problem identifier passed to `run_machdm()` matches the registered problem name.

For example:

```python
from pymachdm.problems.problem_factory import DPF4_Example

Problem = DPF4_Example
problem_name = "dpf4_ex2"
```

The imported problem class and its corresponding lowercase identifier serve different purposes. The `problem_name` argument must use the identifier recognized internally by Machine-DM.

- ***Invalid initial decision vector***

**Problem:** An error occurs because the initial decision vector has an incorrect dimension or contains values outside the feasible variable bounds.

**Solution:** Verify that:

- The number of elements in `x_start` matches the number of decision variables.
- Each element satisfies the corresponding lower and upper bounds.
- The initial decision vector is feasible with respect to the problem constraints, where required.

For example:

```python
import numpy as np

x_start = np.array([x1, x2, ..., xn])
```

Replace the entries with valid values for the selected benchmark problem.

## ⚙️ **Machine-DM Execution Issues**

- ***Optimization takes too long***

**Problem:** Machine-DM requires substantial computational time to complete.

**Solution:** Reduce the computational budget for preliminary testing.

```python
results = run_machdm(
    problem_name=problem_name,
    method="nimbus",
    x_start=x_start,
    n_iter=5,
    ga_pop=50,
    ga_gen=50
)
```

Once the configuration is verified, increase the population size, number of generations, and interactive iterations as needed.

- ***Invalid MCDM method***

**Problem:** Machine-DM does not recognize the selected interactive MCDM procedure.

**Solution:** Check the method identifier and use a supported method name.

```python
methods = ["guess", "stom", "stem", "nimbus", "mod_guess"]
```

Use lowercase method identifiers.

- ***Optimization fails or returns unexpected results***

**Problem:** The optimization procedure fails to converge or produces unexpected objective values.

**Solution:** Check the following:

- Verify the initial decision vector.
- Confirm that the selected benchmark problem is correctly specified.
- Check the feasibility of the initial solution.
- Consider increasing the population size or number of generations.
- Verify that the selected problem and interactive MCDM method are compatible.

## 📊 **Visualization Issues**

- ***Matplotlib plots do not appear***

**Problem:** Visualization commands execute, but the plots are not displayed.

**Solution:** If running a Python script, explicitly display the figures:

```python
import matplotlib.pyplot as plt

plt.show()
```

For Jupyter Notebook environments, use:

```python
%matplotlib inline
```

- ***t-SNE visualization error***

**Problem:** The t-SNE visualization reports an error related to perplexity.

**Solution:** Ensure that the selected perplexity is smaller than the number of samples being embedded.

For example:

```python
plot_tsne_highD(
    MachDM,
    results["F0"],
    results["SubF"],
    [],
    figsize=(6, 6),
    perplexity=30,
    random_state=42,
    learning_rate="auto",
    n_iter=1000
)
```

If the number of available samples is small, reduce the perplexity accordingly. Depending on the installed scikit-learn version, `n_iter` may need to be replaced with `max_iter`.

- ***Missing visualization dependencies***

**Problem:** A visualization module cannot be imported.

**Solution:** Install the relevant packages:

```bash
python -m pip install matplotlib scikit-learn pandas
```

## 🔍 **Verify the Python Environment**

When encountering persistent issues, verify that Python and pip refer to the same environment.

Execute:

```bash
python --version
python -m pip --version
python -m pip list
```

If using a virtual environment, ensure it is activated before installing or executing pyMachDM.

## 🐞 **Reporting an Issue**

If the above solutions do not resolve the problem, report the issue through the project's GitHub repository:

[Report an Issue on GitHub](https://github.com/deepanshuIITM/pyMachDM/issues)

When reporting an issue, include:

- Python version and operating system.
- pyMachDM version.
- Relevant dependency versions.
- The complete error message or traceback.
- A minimal code example that reproduces the issue.

Providing these details will help identify and resolve the problem more efficiently.