# 🧠 **Training ANN2**

The **Parameter Predictor ANN (\(\mathcal{F}_{PP}\))** takes a Pareto-optimal solution \((\mathbf{x}^*)\) as input and predicts the corresponding bounding parameters \((\bar{z},\varepsilon)\) for the objectives. These parameters are used to define the preference-based bounds in the subsequent optimization process.

The parameter predictor learns the following mapping:

\[
\mathcal{F}_{PP}: {\mathbf{x}^*}^{[1\times n]}
\overset{\mathcal{F}_{PP}}{\longrightarrow}
\mathbf{p}^{[1\times M]},
\]

where the predicted parameter vector is defined as

\[
p_m =
\begin{cases}
\bar{z}_i, & \text{if } I_i=I^{\leq},\\
\varepsilon_j, & \text{if } I_j=I^{\geq},\\
0, & \text{if } I_m\in\{I^{<},I^{=}\}.
\end{cases}
\]


![Neural Network Structure](../assets/images/ANN2_new.png){ width="450" }

**Fig. 1.** Architecture of the Parameter Predictor ANN (\(\mathcal{F}_{PP}\)).

Here, \(i\) and \(j\) denote the objective indices belonging to the corresponding preference classes. Thus, the network predicts \(\bar{z}_i\) for objectives classified as \(I^{\leq}\), \(\varepsilon_j\) for objectives classified as \(I^{\geq}\), and zero for objectives classified as \(I^{<}\) or \(I^{=}\).

---

## 🔍 **ANN2 as Surrogate**

ANN2 acts as a surrogate model for predicting the preference-related bounding parameters. Once trained, it estimates these parameters directly from a Pareto-optimal solution, avoiding the need to execute the original parameter-generation procedure for every new input.

![Surrogate Classifier](../assets/images/Surr_Class2.png){ width="400" }

**Fig. 2.** Parameter Predictor ANN (\(\mathcal{F}_{PP}\)) as a surrogate model.

---

## 🏗️ **ANN2 Architecture**

ANN2 consists of four hidden fully connected (dense) layers with a fixed architecture of **[128, 64, 32, 16]**, followed by \(M\) individual output neurons, one for each objective.

| Layer Type | Output Shape | Number of Parameters | Connected To |
|:--|:--:|--:|:--|
| Input Layer | \(n\) | 0 | --- |
| Dense Layer 1 | 128 | \(128(n+1)\) | Input Layer |
| Dense Layer 2 | 64 | 8,256 | Dense Layer 1 |
| Dense Layer 3 | 32 | 2,080 | Dense Layer 2 |
| Dense Layer 4 | 16 | 528 | Dense Layer 3 |
| Output Layer 1 | 1 | 17 | Dense Layer 4 |
| \(\vdots\) | \(\vdots\) | \(\vdots\) | \(\vdots\) |
| Output Layer \(M\) | 1 | 17 | Dense Layer 4 |
| **Total Trainable Parameters** | | **\(128n+10,992+17M\)** | |

## 🧮 **Trainable Parameters**

For a fully connected dense layer, the number of trainable parameters is

\[
P=(N_{\mathrm{in}}+1)N_{\mathrm{out}},
\]

where \(N_{\mathrm{in}}\) and \(N_{\mathrm{out}}\) denote the numbers of input and output neurons, respectively. The additional parameter accounts for the bias associated with each output neuron.

Accordingly, the total number of trainable parameters in ANN2 is

\[
\begin{aligned}
P_{\mathrm{total}}
&=128(n+1)+8,256+2,080+528+17M\\
&=\boxed{128n+10,992+17M}.
\end{aligned}
\]

💡 **Key point:** ANN2 has \(M\) output neurons, with each neuron predicting one scalar parameter for its corresponding objective. Depending on the objective's preference classification, the predicted value represents either \(\bar{z}_i\), \(\varepsilon_j\), or zero.