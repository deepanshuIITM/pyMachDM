# <span style="color: #1e85ca !important;">**Key Features**</span>

The `pyMachDM` package provides an integrated environment for interactive multi-criteria decision-making, machine-based decision support, and systematic benchmarking. Its key features are organized into three main categories: **Problems & Methods**, **Frameworks**, and **Assistance**.

## 🧩 **Problems & Methods**

Explore a collection of benchmark optimization problems and interactive MCDM methods supported by `pyMachDM`.

- Access benchmark problems with different numbers of objectives and varying problem characteristics.
- Apply established interactive MCDM methods to incorporate decision-maker preferences into the optimization process.

<div class="grid card" markdown>

<div class="grid cards" markdown>

- [:test_tube: <span style="color: inherit !important;">**Benchmark Problems**</span>](../bench-imcdm/problems/bench_probs.md)

    ---

    Built-in benchmark test suites:

    * **Bi-objective:** ZDT, Knee, etc.
    * **Multi-objective:** DTLZ, MW8, etc.
    * **Many-objective:** DTLZ, C2-DTLZ, etc.
    * **Real-World:** WATER, Carside, etc.
</div>

<div class="grid cards" markdown>

- [:balance_scale: <span style="color: inherit !important;"> **Interactive MCDMs**</span>](../imcdm/overview.md)

    ---

    List of interactive MCDM Methods:

    * [NIMBUS Method](../imcdm/methods/nimbus.md)
    * [STEM Method](../imcdm/methods/stem.md)
    * [GUESS Method](../imcdm/methods/guess.md), [Modified GUESS Method](../imcdm/methods/mod_guess.md)
    * [STOM Method](../imcdm/methods/stom.md)
</div>
</div>

## 🏗️ **Frameworks**

Discover the core frameworks that enable machine-based decision-making and systematic evaluation of interactive MCDM methods.

- **Machine-DM:** Uses trained machine-learning models to emulate decision-maker preferences and support interactive optimization.
- **Bench-iMCDM:** Provides a benchmarking environment to evaluate and compare the performance of interactive MCDM methods.

<div class="grid card" markdown>
<div class="grid cards" markdown>
-   [:robot: <span style="color: inherit !important;"> **Machine-DM**</span>](../mach-dm/machdm.md)

    ---

    Components of Machine-DM:

    * [Class Predictor ML](../mach-dm/class_predictor.md)
    * [Parameter Predictor ML](../mach-dm/parameter_predictor.md)
    * [Preference Evaluator Metric](../mach-dm/preference_evaluator.md)
</div>
<div class="grid cards" markdown>
-   [🎯 <span style="color: inherit !important;"> **Bench-iMCDM**</span>](../bench-imcdm/overview.md)

    ---

    Benchmarking iMCDM Methods:

    * [Bench-iMCDM framework](../bench-imcdm/overview.md)
    * [Pre-trained ANNs](../bench-imcdm/pretrained.md)
    * [Performance Metrics](../bench-imcdm/metrics.md)
</div>
</div>

## 🤝 **Assistance**

Access supporting resources to visualize optimization results and learn how to use the package through tutorials and practical demonstrations.

- **Visualization:** Explore solutions and understand objective-space relationships using different visualization techniques.
- **Tutorials:** Learn the fundamental concepts and practical implementation of `pyMachDM` through guided examples and scripts.

<div class="grid card" markdown>
<div class="grid cards" markdown>
-   [📊 <span style="color: inherit !important;"> **Visualization**</span>](../visualization/overview.md)

    ---

    Visualization methods:

    * Two-dimensional: [2D Scatter Plot](../visualization/2d_viz.md)
    * Three-dimensional: [3D Scatter Plot](../visualization/3d_viz.md)
    * High-dimensional: [PCP](../visualization/pcp.md), [t-SNE](../visualization/t_sne.md), [PCP](../visualization/rda_viz.md)
</div>
<div class="grid cards" markdown>
-   [🎓 <span style="color: inherit !important;"> **Tutorial**</span>](../tutorials/tutorials.md)

    ---

    Tutorial on Basics:

    * [Core Idea](../tutorials/core_idea.md)
    * [Live Script](../tutorials/live_script.md)
    * [Video Demo](../tutorials/demo.md)
</div>
</div>

## ⚠️ **Disclaimer**

Machine-DM is not intended to fully replicate human decision-making; rather, it provides a digital platform for the systematic benchmarking of interactive MCDM methods and aims to facilitate the development of more effective iMCDM approaches for real-world applications.