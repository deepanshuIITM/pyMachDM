# **Utilities**

The **pyMachDM** utility module provides supporting functions for preference processing, reference-direction generation, machine-learning-based prediction, and automatic parameter computation. These utilities support the internal operations of Machine-DM and interactive multi-criteria decision-making (iMCDM).

## 🧰 **Available Utilities**

### 📐 **Cosine Similarity**

Computes the cosine similarity between vectors. This measure can be used to quantify the directional similarity between objective-space vectors or preference representations.

[Explore Cosine Similarity](general_purpose.md)

### 🎯 **Random Reference Direction Generation**

Generates random reference directions in objective space. These directions can be used to explore different regions of the Pareto front and support reference-direction-based multi-objective optimization.

[Explore Random Reference Direction Generation](general_purpose.md)

### 🧠 **Predicting Objective Classes and Parameters**

Uses trained machine-learning models to predict objective classification labels and associated preference parameters. These predictions support the emulation of decision-maker preferences during interactive optimization.

[Explore Class and Parameter Prediction](predict_class_parameters.md)

### 📊 **Predicting Solution Ranks**

Predicts the ranking of candidate solutions based on the learned decision-maker preferences. The predicted ranks can be used to compare alternatives and identify preferred solutions.

[Explore Rank Prediction](predict_rank.md)

### ⚙️ **Automatic STOM Trade-off Computation**

Automatically computes trade-off information required by the Satisficing Trade-off Method (STOM). This utility supports the generation of trade-off parameters for interactive optimization without requiring manual computation.

[Explore Automatic STOM Trade-off Computation](auto_trade.md)

## 💡 **Role of Utilities in pyMachDM**

These utility functions support different stages of the Machine-DM workflow:

| Utility | Main purpose |
|---|---|
| Cosine similarity | Measure directional similarity |
| Random reference direction generation | Generate search directions in objective space |
| Class and parameter prediction | Predict decision-maker preference information |
| Rank prediction | Estimate the relative preference of candidate solutions |
| STOM automatic trade-off computation | Calculate STOM trade-off information |
