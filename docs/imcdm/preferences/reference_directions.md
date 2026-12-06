# **Reference Directions**

Reference directions define search directions in the objective space and guide the optimization process toward regions of interest. In pyMachDM, reference directions can be constructed using three approaches, depending on the reference point used as the origin.

## 🎯 **Via Ideal Point**

Reference directions are constructed with respect to the ideal point, $\mathbf{z}^*$. The ideal point serves as the origin, and the reference direction points toward a desired region of the objective space.

## 📍 **Via Current Point**

Reference directions are constructed with respect to the current objective vector, $\mathbf{z}^{c}$. The current point serves as the origin, allowing the reference direction to guide the search relative to the decision-maker's current solution.

## 🔻 **Via Nadir Point**

Reference directions are constructed with respect to the nadir point, $\mathbf{z}^{\rm nad}$. The nadir point serves as the reference origin, and the direction is defined toward a desired region of the objective space.