# **Installation Steps**

Follow the steps below to install **pyMachDM** and configure the Python environment.

## 🐍 **Install Python**

Download and install a compatible Python 3.x version from the official website:

[Download Python](https://www.python.org/downloads/)

Verify the installation by executing:

```bash
python --version
```

Also verify that `pip` is available:

```bash
pip --version
```

## 🛠️ **Create a Virtual Env.**

Creating a virtual environment is recommended to isolate pyMachDM and its dependencies from other Python projects.

```bash
python -m venv pymachdm_env
```

## ⚙️ **Activate Virtual Env.**

Activate the environment according to your operating system.

**Windows (Command Prompt):**

```bash
pymachdm_env\Scripts\activate
```

**Windows (PowerShell):**

```powershell
.\pymachdm_env\Scripts\Activate.ps1
```

**Linux/macOS:**

```bash
source pymachdm_env/bin/activate
```

Once activated, the environment name should appear in your terminal.

## 📦 **Install pyMachDM**

Install pyMachDM using pip:

```bash
pip install pymachdm
```

Alternatively, if you are installing directly from the source repository, clone the repository:

```bash
git clone https://github.com/deepanshuIITM/pyMachDM.git
```

Navigate to the project directory:

```bash
cd pyMachDM
```

Install the package:

```bash
pip install .
```

## 🔍 **Verify the Installation**

To verify that pyMachDM has been installed successfully, execute the following Python commands:

```python
import pymachdm
from pymachdm import run_machdm

print("pyMachDM installed successfully!")
```

If the imports execute without errors, the installation is complete.

## 🔄 **Update pyMachDM**

To update an existing installation to the latest published version, execute:

```bash
pip install --upgrade pymachdm
```

If installing from a local source repository, pull the latest changes and reinstall:

```bash
git pull
pip install --upgrade .
```

## 🚀 **Next Steps**

After completing the installation, proceed to the following guide to execute Machine-DM:

[Quick Start](../home/quickstart.md)

For information about the required software and dependencies, refer to the [Requirements](requirements.md) page.