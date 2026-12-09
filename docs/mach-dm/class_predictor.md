# 🧠 **Training ANN1**

The **Class Predictor ANN (\(\mathcal{F}_{CL}\))** takes a Pareto-optimal solution \((\mathbf{x}^*)\) as input and predicts the corresponding objective preference classifications \(\mathbf{I}\).

The class predictor learns the following mapping:

\[
\mathcal{F}_{CL}: {\mathbf{x}^*}^{[1\times n]}
\overset{\mathcal{F}_{CL}}{\longrightarrow}
\mathbf{I}^{[1\times M]}
\]

where the predicted objective classification vector is

\[
\mathbf{I}\in
\{I^{<},I^{\leq},I^{=},I^{\geq}\}^{[1\times M]}.
\]

Each component of \(\mathbf{I}\) represents the predicted preference class of the corresponding objective.


![Neural Network Structure](../assets/images/ANN1_new.png){ width="450" }

**Fig. 1.** Architecture of the Class Predictor ANN (\(\mathcal{F}_{CL}\)).

---

## 🔍 **ANN1 as Surrogate**

ANN1 acts as a surrogate model that approximates the relationship between Pareto-optimal solutions and their objective preference classifications. Once trained, it can predict the preference classes for new solutions without requiring the original classification procedure.

![Surrogate Classifier](../assets/images/Surr_Class1.png){ width="400" }

**Fig. 2.** Class Predictor ANN (\(\mathcal{F}_{CL}\)) as a surrogate model and classifier.

---

## 🏗️ **Network Architecture**

ANN1 consists of four hidden fully connected (dense) layers with a fixed architecture of **[128, 64, 32, 16]**, followed by \(M\) individual output neurons, one for each objective.

| Layer Type | Output Shape | Number of Parameters | Connected To |
|:--|:--:|--:|:--|
| Input Layer | \(n\) | 0 | --- |
| Dense Layer 1 | 128 | \(128(n+1)\) | Input Layer |
| Dense Layer 2 | 64 | 8,256 | Dense Layer 1 |
| Dense Layer 3 | 32 | 2,080 | Dense Layer 2 |
| Dense Layer 4 | 16 | 528 | Dense Layer 3 |
| Output Layer 1 | 1 | 68 | Dense Layer 4 |
| \(\vdots\) | \(\vdots\) | \(\vdots\) | \(\vdots\) |
| Output Layer \(M\) | 1 | 68 | Dense Layer 4 |
| **Total Trainable Parameters** | | **\(128n+10,992+68M\)** | |

## 🧮 **Trainable Parameters**

For a fully connected dense layer, the number of trainable parameters is

\[
P=(N_{\mathrm{in}}+1)N_{\mathrm{out}},
\]

where \(N_{\mathrm{in}}\) and \(N_{\mathrm{out}}\) denote the numbers of input and output neurons, respectively. The additional parameter accounts for the bias associated with each output neuron.

Accordingly, the total number of trainable parameters in ANN1 is

\[
\begin{aligned}
P_{\mathrm{total}}
&=128(n+1)+8,256+2,080+528+68M\\
&=\boxed{128n+10,992+68M}.
\end{aligned}
\]

💡 **Key point:** The network has \(M\) output neurons, with each neuron predicting the preference classification of its corresponding objective.