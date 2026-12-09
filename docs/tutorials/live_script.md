# 📜 <span style="color: #1e85ca !important;">**Live Script**</span>

## 📂 **Uploading Files** 

To run the Machine-DM demonstration, upload the following six files to the JupyterLite environment, as illustrated in Fig. 1.

1. **`live_script.ipynb`** – Jupyter Notebook for the Machine-DM demonstration. <a href="https://github.com/DeepanshuIITM/pyMachDM/blob/main/docs/tutorials/live_script.ipynb" target="_blank" rel="noopener noreferrer">⬇️ View & Download</a>

2. **`ANN1_weights.h5`** – Pre-trained weights of the Class Predictor ANN (\(\mathcal{F}_{CL}\)). <a href="https://github.com/DeepanshuIITM/pyMachDM/blob/main/docs/tutorials/ANN1_weights.h5" target="_blank" rel="noopener noreferrer">⬇️ View & Download</a>

3. **`ANN1_structure.json`** – Network architecture of the pre-trained ANN1. <a href="https://github.com/DeepanshuIITM/pyMachDM/blob/main/docs/tutorials/ANN1_structure.json" target="_blank" rel="noopener noreferrer">⬇️ View & Download</a>

4. **`ANN2_weights.h5`** – Pre-trained weights of the Parameter Predictor ANN (\(\mathcal{F}_{PP}\)). <a href="https://github.com/DeepanshuIITM/pyMachDM/blob/main/docs/tutorials/ANN2_weights.h5" target="_blank" rel="noopener noreferrer">⬇️ View & Download</a>

5. **`ANN2_structure.json`** – Network architecture of the pre-trained ANN2.<a href="https://github.com/DeepanshuIITM/pyMachDM/blob/main/docs/tutorials/ANN2_structure.json" target="_blank" rel="noopener noreferrer">⬇️ View & Download</a>

6. **`scalers.json`** – Scaling parameters used for data normalization in ANN2. <a href="https://github.com/DeepanshuIITM/pyMachDM/blob/main/docs/tutorials/scalers.json" target="_blank" rel="noopener noreferrer">⬇️ View & Download</a>

![Machine-DM Files](../assets/images/Demo_files.png){ width="800" }

**Fig. 1.** Files required for the Machine-DM live script.

**Note:** Upload all six files to the JupyterLite environment before executing the notebook. 

---

## 💻 **JupyterLite**

<iframe
  src='https://jupyterlite.github.io/demo/lab/index.html?fromURL=https://raw.githubusercontent.com/deepanshuIITM/pyMachDM/main/docs/tutorials/live_script.ipynb&fromURL=https://raw.githubusercontent.com/deepanshuIITM/pyMachDM/main/docs/tutorials/ANN1_structure.json&fromURL=https://raw.githubusercontent.com/deepanshuIITM/pyMachDM/main/docs/tutorials/ANN1_weights.h5&fromURL=https://raw.githubusercontent.com/deepanshuIITM/pyMachDM/main/docs/tutorials/ANN2_structure.json&fromURL=https://raw.githubusercontent.com/deepanshuIITM/pyMachDM/main/docs/tutorials/ANN2_weights.h5&fromURL=https://raw.githubusercontent.com/deepanshuIITM/pyMachDM/main/docs/tutorials/scalers.json'
  width="120%"
  height="1000px"
  style="border: 1px solid #207edb; border-radius: 8px; box-shadow: 0 4px 10px rgba(0,0,0,0.1);"
  allow="fullscreen">
</iframe>

> 💡 **Tip:** This environment comes pre-installed with `pymoo v0.4.1`. 