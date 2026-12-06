# 🧩 **Benchmark Optimization Problems**

This page presents the mathematical formulations of the benchmark optimization problems implemented in `pyMachDM`. The formulations are derived directly from the corresponding Python problem classes.

All problems are expressed as minimization problems. Unless otherwise stated, inequality constraints follow the convention used by `pymoo`:

\[
g_j(\mathbf{x})\leq 0.
\]

##📊 **Problem Dimensions**

The following table summarizes the number of decision variables, objectives, and inequality constraints for each problem formulation. Repeated instances are listed separately where they have distinct benchmark IDs.

| Benchmark ID(s) | Problem | Decision variables | Objectives | Inequality constraints |
|---|---|---:|---:|---:|
| MDMP01 | Welded Beam | 4 | 2 | 4 |
| MDMP02 | OSY | 6 | 2 | 6 |
| MDMP03 | ZDT2-POW | 5 | 2 | 0 |
| MDMP04 | ZDT3 | 5 | 2 | 0 |
| MDMP05–MDMP06 | WAVY | 5 | 2 | 0 |
| MDMP07–MDMP08 | Car Side Impact | 7 | 3 | 10 |
| MDMP09 | FLOWER | 2 | 3 | 0 |
| MDMP10–MDMP11 | DTLZ7 | 5 | 3 | 0 |
| MDMP12–MDMP13 | MW8 | 15 (default) | 3 | 1 |
| MDMP14 | WAVY | 5 | 3 | 0 |
| MDMP15 | FLOW | 5 | 3 | 1 |
| MDMP16–MDMP17 | DPF4 | 2 | 4 | 1 |
| MDMP18–MDMP19 | RIVER | 2 | 4 | 0 |
| MDMP20–MDMP21 | C2-DTLZ2 | 10 | 5 | 1 |
| MDMP22 | Knee | 8 | 5 | 0 |
| MDMP23–MDMP24 | WATER | 3 | 5 | 7 |
| MDMP25–MDMP26 | Clutch-Brake | 5 | 5 | 16 |
| MDMP27–MDMP28 | NIMBUS Benchmark | 2 | 6 | 0 |
| MDMP29 | DTLZ2 | 10 | 8 | 0 |


##📚 **Benchmark Summary**

The following table maps the 29 benchmark IDs to their corresponding problem classes, problem descriptions, and pre-trained ANN files. Different instances of the same problem may use different pre-trained ANN files.

| Benchmark ID | Problem class | Problem description | Pre-trained ANN |
|---|---|---|---|
| MDMP01 | `Welded_Beam` | Welded Beam design problem (2 objectives) | `1.Weld_Beam_MachineDM.joblib` |
| MDMP02 | `OSY_2Obj` | OSY constrained optimization problem (2 objectives) | `2.OSY_2Obj_MachineDM.joblib` |
| MDMP03 | `ZDT2_POW` | ZDT2 benchmark problem (2 objectives) | `3.ZDT2_MachineDM.joblib` |
| MDMP04 | `ZDT3_Problem` | ZDT3 benchmark problem (2 objectives) | `4.ZDT3_2Obj_MachineDM.joblib` |
| MDMP05 | `WAVY_2Obj` | Wavy benchmark problem (2 objectives, instance 1) | `5.Wavy_2Obj_MachineDM.joblib` |
| MDMP06 | `WAVY_2Obj` | Wavy benchmark problem (2 objectives, instance 2) | `6.Wavy_2Obj_MachineDM.joblib` |
| MDMP07 | `Car_Side` | Car Side Impact problem (instance 1) | `7.CarSide_MachineDM.joblib` |
| MDMP08 | `Car_Side` | Car Side Impact problem (instance 2) | `8.CarSide_MachineDM.joblib` |
| MDMP09 | `FLOWER_3Obj` | FLOWER benchmark problem (3 objectives) | `9.FLOWER_3Obj_MachineDM.joblib` |
| MDMP10 | `DTLZ7` | DTLZ7 benchmark problem (instance 1) | `10.DTLZ7_MachineDM.joblib` |
| MDMP11 | `DTLZ7` | DTLZ7 benchmark problem (instance 2) | `11.DTLZ7_MachineDM.joblib` |
| MDMP12 | `MW8_Problem` | MW8 benchmark problem (instance 1) | `12.MW8_MachineDM.joblib` |
| MDMP13 | `MW8_Problem` | MW8 benchmark problem (instance 2) | `13.MW8_MachineDM.joblib` |
| MDMP14 | `WAVY_3Obj` | Wavy benchmark problem (3 objectives) | `14.Wavy_3Obj_MachineDM.joblib` |
| MDMP15 | `FLOW_3Obj` | FLOW benchmark problem (3 objectives) | `15.FLOW_3Obj_MachineDM.joblib` |
| MDMP16 | `DPF4_Example` | DPF4 benchmark problem (instance 1) | `16.DPF4_MachineDM.joblib` |
| MDMP17 | `DPF4_Example` | DPF4 benchmark problem (instance 2) | `17.DPF4_MachineDM.joblib` |
| MDMP18 | `River` | RIVER benchmark problem (instance 1) | `18.RIVER_MachineDM.joblib` |
| MDMP19 | `River` | RIVER benchmark problem (instance 2) | `19.RIVER_MachineDM.joblib` |
| MDMP20 | `C2DTLZ2_5Obj` | C2-DTLZ2 benchmark problem (5 objectives, instance 1) | `20.C2DTLZ2_MachineDM.joblib` |
| MDMP21 | `C2DTLZ2_5Obj` | C2-DTLZ2 benchmark problem (5 objectives, instance 2) | `21.C2DTLZ2_MachineDM.joblib` |
| MDMP22 | `Knee_5obj` | Knee benchmark problem (5 objectives) | `22.Knee_5Obj_MachineDM.joblib` |
| MDMP23 | `WATER` | WATER benchmark problem (instance 1) | `23.WATER_MachineDM.joblib` |
| MDMP24 | `WATER` | WATER benchmark problem (instance 2) | `24.WATER_MachineDM.joblib` |
| MDMP25 | `Clutch_Brake` | Clutch-Brake design problem (instance 1) | `25.Clutch_Brake_MachineDM.joblib` |
| MDMP26 | `Clutch_Brake` | Clutch-Brake design problem (instance 2) | `26.Clutch_Brake_MachineDM.joblib` |
| MDMP27 | `NIMBUS_Bench` | NIMBUS benchmark problem (instance 1) | `27.NIMBUS_Bench_MachineDM.joblib` |
| MDMP28 | `NIMBUS_Bench` | NIMBUS benchmark problem (instance 2) | `28.NIMBUS_Bench_MachineDM.joblib` |
| MDMP29 | `DTLZ2_8obj` | DTLZ2 benchmark problem (8 objectives) | `29.DTLZ2_8Obj_MachineDM.joblib` |

---

###1. 🔩 **Welded Beam: Two-Objective Problem**

**Benchmark ID:** MDMP01

**Python class:** `Welded_Beam`

**Problem dimensions:** \(n=4\), \(M=2\), and 4 inequality constraints.

* Decision Variables

\[
\mathbf{x}=(h,b,l,t)^T
\]

where \(h\), \(b\), \(l\), and \(t\) denote the design variables used in the implementation.

* Objective Functions

\[
\begin{aligned}
\min\quad f_1(\mathbf{x})
={}&1.10471h^2l
+0.04811tb(14+l),\\
\min\quad f_2(\mathbf{x})
={}&\frac{2.1952}{t^3b}.
\end{aligned}
\]

* Auxiliary Functions

\[
\begin{aligned}
\sigma&=\frac{504000}{t^2b},\\
P_c&=64746.022(1-0.0282346t)tb^3,\\
\tau_1&=\frac{6000}{\sqrt{2}hl},\\
\tau_2&=
\frac{
6000(14+0.5l)
\sqrt{0.25(l^2+(h+t)^2)}
}{
2(0.707hl)
\left[
\frac{l^2}{12}+0.25(h+t)^2
\right]
},\\
\tau&=
\sqrt{
\tau_1^2+\tau_2^2+
\frac{l\tau_1\tau_2}
{\sqrt{0.25(l^2+(h+t)^2)}}
}.
\end{aligned}
\]

* Inequality Constraints

\[
\begin{aligned}
g_1(\mathbf{x})&=\tau-13600\leq0,\\
g_2(\mathbf{x})&=\sigma-30000\leq0,\\
g_3(\mathbf{x})&=h-b\leq0,\\
g_4(\mathbf{x})&=6000-P_c\leq0.
\end{aligned}
\]

* Variable Bounds

\[
\begin{aligned}
0.125&\leq h\leq5,\\
0.125&\leq b\leq5,\\
0.1&\leq l\leq10,\\
0.1&\leq t\leq10.
\end{aligned}
\]

---

###2. 🎯 **OSY: Two-Objective Problem**

**Benchmark ID:** MDMP02

**Python class:** `OSY_2Obj`

**Problem dimensions:** \(n=6\), \(M=2\), and 6 inequality constraints.

* Decision Variables

\[
\mathbf{x}=(x_1,x_2,x_3,x_4,x_5,x_6)^T
\]

* Objective Functions

\[
\begin{aligned}
\min\quad f_1(\mathbf{x})={}&-
\big[
25(x_1-2)^2+(x_2-2)^2\\
&+(x_3-1)^2+(x_4-4)^2+(x_5-1)^2
\big],
\\[4pt]
\min\quad f_2(\mathbf{x})={}&
x_1^2+x_2^2+x_3^2+x_4^2+x_5^2+x_6^2.
\end{aligned}
\]

* Inequality Constraints

\[
\begin{aligned}
g_1(\mathbf{x})&=\frac{2-x_1-x_2}{2}\leq0,\\
g_2(\mathbf{x})&=\frac{x_1+x_2-6}{6}\leq0,\\
g_3(\mathbf{x})&=\frac{x_1-x_2+2}{2}\leq0,\\
g_4(\mathbf{x})&=\frac{x_1-3x_2-2}{2}\leq0,\\
g_5(\mathbf{x})&=\frac{(x_3-3)^2+x_4-4}{4}\leq0,\\
g_6(\mathbf{x})&=\frac{4-(x_4-3)^2-x_5}{4}\leq0.
\end{aligned}
\]

* Variable Bounds

\[
\begin{aligned}
0&\leq x_1\leq10,\\
0&\leq x_2\leq10,\\
1&\leq x_3\leq5,\\
0&\leq x_4\leq6,\\
1&\leq x_5\leq5,\\
0&\leq x_6\leq10.
\end{aligned}
\]

---

###3. 📉 **ZDT2-POW: Two-Objective Problem**

**Benchmark ID:** MDMP03

**Python class:** `ZDT2_POW`

**Problem dimensions:** \(n=5\), \(M=2\), with no inequality constraints.

* Decision Variables

\[
\mathbf{x}=(x_1,x_2,x_3,x_4,x_5)^T
\]

* Auxiliary Functions

\[
\begin{aligned}
f_1(\mathbf{x})&=x_1,\\
g(\mathbf{x})&=1+\frac{9}{4}\sum_{i=2}^{5}x_i,\\
h(\mathbf{x})&=1-\left(\frac{f_1(\mathbf{x})}{g(\mathbf{x})}\right)^6.
\end{aligned}
\]

* Objective Functions

\[
\begin{aligned}
\min\quad f_1(\mathbf{x})&=x_1,\\
\min\quad f_2(\mathbf{x})&=g(\mathbf{x})h(\mathbf{x}).
\end{aligned}
\]

Equivalently,

\[
f_2(\mathbf{x})=
g(\mathbf{x})-
\frac{x_1^6}{g(\mathbf{x})^5}.
\]

* Variable Bounds

\[
0\leq x_i\leq1,\qquad i=1,\ldots,5.
\]

**Implementation note:** This implementation uses five decision variables and the exponent 6 in the shape function, as specified in the Python code.

---

###4. 🌐 **ZDT3: Two-Objective Problem**

**Benchmark ID:** MDMP04

**Python class:** `ZDT3_Problem`

**Problem dimensions:** \(n=5\), \(M=2\), with no inequality constraints.

* Decision Variables

\[
\mathbf{x}=(x_1,x_2,x_3,x_4,x_5)^T
\]

* Auxiliary Functions

\[
\begin{aligned}
f_1(\mathbf{x})&=x_1,\\
g(\mathbf{x})&=1+\frac{9}{4}\sum_{i=2}^{5}x_i,\\
h(\mathbf{x})&=
1-\sqrt{\frac{f_1(\mathbf{x})}{g(\mathbf{x})}}
-\frac{f_1(\mathbf{x})}{g(\mathbf{x})}
\sin(10\pi f_1(\mathbf{x})).
\end{aligned}
\]

* Objective Functions

\[
\begin{aligned}
\min\quad f_1(\mathbf{x})&=x_1,\\
\min\quad f_2(\mathbf{x})&=g(\mathbf{x})h(\mathbf{x}).
\end{aligned}
\]

* Variable Bounds

\[
0\leq x_i\leq1,\qquad i=1,\ldots,5.
\]

---

###5. 🌊 **WAVY: Two-Objective Problem**

**Benchmark IDs:** MDMP05 and MDMP06

**Python class:** `WAVY_2Obj`

**Problem dimensions:** \(n=5\), \(M=2\), with no inequality constraints.

The two benchmark IDs correspond to separate instances of the two-objective WAVY problem, each associated with its own pre-trained ANN.

* Decision Variables

\[
\mathbf{x}=(x_1,x_2,x_3,x_4,x_5)^T
\]

* Auxiliary Function

\[
g(\mathbf{x})=
10\sum_{i=2}^{5}(x_i-0.5)^2.
\]

* Objective Functions

\[
\begin{aligned}
\min\quad f_1(\mathbf{x})
&=(1+g(\mathbf{x}))x_1,\\
\min\quad f_2(\mathbf{x})
&=(1+g(\mathbf{x}))
\left[
1-\sqrt{x_1}
-0.115\sin(1.75\pi x_1)
\right].
\end{aligned}
\]

* Variable Bounds

\[
0\leq x_i\leq1,\qquad i=1,\ldots,5.
\]

---

###6. 🚘 **Car Side Impact: Three-Objective Problem**

**Benchmark IDs:** MDMP07 and MDMP08

**Python class:** `Car_Side`

**Problem dimensions:** \(n=7\), \(M=3\), and 10 inequality constraints.

The two benchmark IDs correspond to separate instances of the Car Side Impact problem.

* Decision Variables

\[
\mathbf{x}=(x_1,x_2,x_3,x_4,x_5,x_6,x_7)^T
\]

* Objective Functions

\[
\begin{aligned}
\min\quad f_1(\mathbf{x})={}&
1.98+4.9x_1+6.67x_2+6.98x_3\\
&+4.01x_4+1.78x_5+10^{-5}x_6+2.73x_7,
\end{aligned}
\]

\[
\min\quad f_2(\mathbf{x})
=4.72-0.5x_4-0.19x_2x_3.
\]

Define the auxiliary functions

\[
\begin{aligned}
V_{\mathrm{MBP}}&=
10.58-0.674x_1x_2-0.67275x_2,\\
V_{\mathrm{FD}}&=
16.45-0.489x_3x_7-0.843x_5x_6.
\end{aligned}
\]

The third objective is

\[
\min\quad
f_3(\mathbf{x})=
0.5V_{\mathrm{MBP}}V_{\mathrm{FD}}.
\]

* Inequality Constraints

The ten constraints are

\[
\begin{aligned}
g_1(\mathbf{x})={}&
0.3717x_2x_4+0.0092928x_3-0.16\geq0,\\
g_2(\mathbf{x})={}&
0.059+0.0159x_1x_2+0.06486x_1\\
&+0.019x_2x_7-0.0144x_3x_5-0.0154464x_6
\geq0,\\
g_3(\mathbf{x})={}&
0.106-0.00817x_5+0.045195x_1
+0.0135168x_1\\
&-0.03099x_2x_6+0.018x_2x_7
-0.007176x_3\\
&-0.023232x_3+0.00364x_5x_6
+0.018x_2^2\geq0,\\
g_4(\mathbf{x})={}&
-0.42+0.61x_2+0.031296x_3
+0.031872x_7\\
&-0.227x_2^2\geq0,\\
g_5(\mathbf{x})={}&
3.02-3.818x_3+4.2x_1x_2
-1.27296x_6+2.68065x_7\geq0,\\
g_6(\mathbf{x})={}&
-1.86-2.95x_3+5.057x_1x_2
+3.795x_2\\
&+3.4431x_7-1.45728\geq0,\\
g_7(\mathbf{x})={}&
-14.36+9.9x_2+4.4505x_1\geq0,\\
g_8(\mathbf{x})={}&
4-f_2(\mathbf{x})\geq0,\\
g_9(\mathbf{x})={}&
9.9-V_{\mathrm{MBP}}\geq0,\\
g_{10}(\mathbf{x})={}&
15.7-V_{\mathrm{FD}}\geq0.
\end{aligned}
\]

* Variable Bounds

\[
\begin{aligned}
0.5&\leq x_1\leq1.5,\\
0.45&\leq x_2\leq1.35,\\
0.5&\leq x_3\leq1.5,\\
0.5&\leq x_4\leq1.5,\\
0.875&\leq x_5\leq2.625,\\
0.4&\leq x_6\leq1.2,\\
0.4&\leq x_7\leq1.2.
\end{aligned}
\]

---

###7. 🌸 **FLOWER: Three-Objective Problem**

**Benchmark ID:** MDMP09

**Python class:** `FLOWER_3Obj`

**Problem dimensions:** \(n=2\), \(M=3\), with no inequality constraints.

* Decision Variables

\[
\mathbf{x}=(x_1,x_2)^T
\]

* Auxiliary Function

\[
g(\mathbf{x})=
\exp(x_2(x_2-5))
-\frac{6}{5}\sin(2x_2)-2x_2-1.
\]

* Objective Functions

\[
\begin{aligned}
\min\quad f_1(\mathbf{x})&=
\frac{g(\mathbf{x})\sin(x_1)}{10},\\
\min\quad f_2(\mathbf{x})&=
\frac{g(\mathbf{x})\cos(x_1)}{10},\\
\min\quad f_3(\mathbf{x})&=
\frac{x_2^2}{20}.
\end{aligned}
\]

* Variable Bounds

\[
0\leq x_1\leq1.57,
\qquad
0\leq x_2\leq4.52.
\]

---

###8. 📊 **DTLZ7: Three-Objective Problem**

**Benchmark IDs:** MDMP10 and MDMP11

**Python class:** `DTLZ7`

**Problem dimensions:** \(n=5\), \(M=3\), with no inequality constraints.

The two benchmark IDs correspond to separate instances of the DTLZ7 problem.

* Decision Variables

\[
\mathbf{x}=(x_1,x_2,x_3,x_4,x_5)^T
\]

* Auxiliary Functions

\[
\begin{aligned}
f_1(\mathbf{x})&=x_1,\\
f_2(\mathbf{x})&=x_2,\\
g(\mathbf{x})&=
1+\frac{9}{3}\sum_{i=3}^{5}x_i.
\end{aligned}
\]

The shape function is

\[
h(\mathbf{x})=
3-\frac{f_1}{1+g}
\left[1+\sin(3\pi f_1)\right]
-\frac{f_2}{1+g}
\left[1+\sin(3\pi f_2)\right].
\]

* Objective Functions

\[
\begin{aligned}
\min\quad f_1(\mathbf{x})&=x_1,\\
\min\quad f_2(\mathbf{x})&=x_2,\\
\min\quad f_3(\mathbf{x})&=(1+g(\mathbf{x}))h(\mathbf{x}).
\end{aligned}
\]

* Variable Bounds

\[
0\leq x_i\leq1,\qquad i=1,\ldots,5.
\]

---

###9. 🌐 **MW8: Three-Objective Problem**

**Benchmark IDs:** MDMP12 and MDMP13

**Python class:** `MW8_Problem`

**Problem dimensions:** \(n=15\) by default, \(M=3\), and 1 inequality constraint.

The two benchmark IDs correspond to separate instances of the MW8 problem. The implementation permits a different number of decision variables through the `n_var` constructor argument.

* Decision Variables

\[
\mathbf{x}=(x_1,x_2,\ldots,x_n)^T.
\]

* Auxiliary Functions

For \(i=3,\ldots,n\), define

\[
z_i=1-\exp\left[-10(x_i-0.5)^2\right].
\]

The distance function is

\[
G(\mathbf{x})=
\sum_{i=3}^{n}
\left[
0.1z_i^2+1.5-1.5\cos(2\pi z_i)
\right].
\]

Define

\[
r(\mathbf{x})=1+G(\mathbf{x}).
\]

* Objective Functions

\[
\begin{aligned}
\min\quad f_1(\mathbf{x})
&=r\cos\left(\frac{\pi x_1}{2}\right)
\cos\left(\frac{\pi x_2}{2}\right),\\
\min\quad f_2(\mathbf{x})
&=r\cos\left(\frac{\pi x_1}{2}\right)
\sin\left(\frac{\pi x_2}{2}\right),\\
\min\quad f_3(\mathbf{x})
&=r\sin\left(\frac{\pi x_1}{2}\right).
\end{aligned}
\]

* Auxiliary Functions for the Constraint

Define

\[
R(\mathbf{x})=
\sqrt{f_1^2+f_2^2+f_3^2}
\]

and

\[
\theta(\mathbf{x})=
\arcsin\left(\frac{f_3}{R(\mathbf{x})}\right).
\]

The constraint boundary is

\[
B(\mathbf{x})=
1.25-0.5\sin^2(6\theta(\mathbf{x})).
\]

* Inequality Constraint

\[
g_1(\mathbf{x})=
R(\mathbf{x})^2-B(\mathbf{x})^2
\leq0.
\]

* Variable Bounds

\[
0\leq x_i\leq1,\qquad i=1,\ldots,n.
\]

---

###10. 🌊 **WAVY: Three-Objective Problem**

**Benchmark ID:** MDMP14

**Python class:** `WAVY_3Obj`

**Problem dimensions:** \(n=5\), \(M=3\), with no inequality constraints.

* Decision Variables

\[
\mathbf{x}=(x_1,x_2,x_3,x_4,x_5)^T
\]

* Auxiliary Function

\[
g(\mathbf{x})=
10\sum_{i=3}^{5}(x_i-0.5)^2.
\]

* Objective Functions

\[
\begin{aligned}
\min\quad f_1(\mathbf{x})&=x_1,\\
\min\quad f_2(\mathbf{x})&=x_2,\\
\min\quad f_3(\mathbf{x})
&=(1+g(\mathbf{x}))
\Big[
2-\sqrt{x_1}-0.115\sin(1.75\pi x_1)\\
&\qquad\qquad\qquad
-\sqrt{x_2}-0.115\sin(1.75\pi x_2)
\Big].
\end{aligned}
\]

* Variable Bounds

\[
0\leq x_i\leq1,\qquad i=1,\ldots,5.
\]

---

###11. 🌊 **FLOW: Three-Objective Problem**

**Benchmark ID:** MDMP15

**Python class:** `FLOW_3Obj`

**Problem dimensions:** \(n=5\), \(M=3\), and 1 inequality constraint.

* Decision Variables

\[
\mathbf{x}=(x_1,x_2,x_3,x_4,x_5)^T
\]

* Auxiliary Function

\[
g(\mathbf{x})=
10\sum_{i=3}^{5}(x_i-0.5)^2.
\]

* Objective Functions

\[
\begin{aligned}
\min\quad f_1(\mathbf{x})&=x_1,\\
\min\quad f_2(\mathbf{x})&=x_2,\\
\min\quad f_3(\mathbf{x})
&=(1+g(\mathbf{x}))
\left[
1-(x_1+x_2)
-0.15\sin(2\pi(x_1+x_2))
\right].
\end{aligned}
\]

* Inequality Constraint

\[
g_1(\mathbf{x})=x_1+x_2-1\leq0.
\]

* Variable Bounds

\[
0\leq x_i\leq1,\qquad i=1,\ldots,5.
\]

---

###12. 📍 **DPF4: Four-Objective Problem**

**Benchmark IDs:** MDMP16 and MDMP17

**Python class:** `DPF4_Example`

**Problem dimensions:** \(n=2\), \(M=4\), and 1 inequality constraint.

The two benchmark IDs correspond to separate instances of the DPF4 problem.

* Decision Variables

\[
\mathbf{x}=(x_1,x_2)^T
\]

* Objective Functions

\[
\begin{aligned}
\min\quad f_1(\mathbf{x})
&=\sqrt{(x_1-50)^2+(x_2-50)^2},\\
\min\quad f_2(\mathbf{x})
&=\sqrt{(x_1-50)^2+(x_2-150)^2},\\
\min\quad f_3(\mathbf{x})
&=\sqrt{(x_1-150)^2+(x_2-50)^2},\\
\min\quad f_4(\mathbf{x})
&=\sqrt{(x_1-150)^2+(x_2-150)^2}.
\end{aligned}
\]

* Auxiliary Functions

\[
\begin{aligned}
g_1(\mathbf{x})
&=\frac{(x_1-100)^2+(x_2-100)^2}{400}-1,\\
g_2(\mathbf{x})
&=1-\frac{(x_1-100)^2+(x_2-100)^2}{3025}.
\end{aligned}
\]

* Inequality Constraint

\[
g(\mathbf{x})=g_1(\mathbf{x})g_2(\mathbf{x})\leq0.
\]

* Variable Bounds

\[
50\leq x_1\leq150,
\qquad
50\leq x_2\leq150.
\]

---

###13. 🌊 **RIVER: Four-Objective Problem**

**Benchmark IDs:** MDMP18 and MDMP19

**Python class:** `River`

**Problem dimensions:** \(n=2\), \(M=4\), with no inequality constraints.

The two benchmark IDs correspond to separate instances of the RIVER problem.

* Decision Variables

\[
\mathbf{x}=(x_1,x_2)^T
\]

* Objective Functions

\[
\begin{aligned}
\min\quad f_1(\mathbf{x})
&=-(4.07+2.27x_1),\\
\min\quad f_2(\mathbf{x})
&=-\left(
2.60+0.03x_1+0.02x_2
+\frac{0.01}{1.39-x_1^2}
+\frac{0.30}{1.39-x_2^2}
\right),\\
\min\quad f_3(\mathbf{x})
&=-8.21+\frac{0.71}{1.09-x_1^2},\\
\min\quad f_4(\mathbf{x})
&=-0.96+\frac{0.96}{1.09-x_2^2}.
\end{aligned}
\]

* Variable Bounds

\[
0.3\leq x_1\leq1.0,
\qquad
0.3\leq x_2\leq1.0.
\]

---

###14. 🌐 **C2-DTLZ2: Five-Objective Problem**

**Benchmark IDs:** MDMP20 and MDMP21

**Python class:** `C2DTLZ2_5Obj`

**Problem dimensions:** \(n=10\), \(M=5\), and 1 inequality constraint.

The two benchmark IDs correspond to separate instances of the five-objective C2-DTLZ2 problem.

* Decision Variables

\[
\mathbf{x}=(x_1,x_2,\ldots,x_{10})^T
\]

* Auxiliary Function

\[
G(\mathbf{x})=
\sum_{i=5}^{10}(x_i-0.5)^2.
\]

* Objective Functions

\[
\begin{aligned}
\min\quad f_1(\mathbf{x})
={}&(1+G)
\cos\left(\frac{\pi x_1}{2}\right)
\cos\left(\frac{\pi x_2}{2}\right)
\cos\left(\frac{\pi x_3}{2}\right)
\cos\left(\frac{\pi x_4}{2}\right),\\
\min\quad f_2(\mathbf{x})
={}&(1+G)
\cos\left(\frac{\pi x_1}{2}\right)
\cos\left(\frac{\pi x_2}{2}\right)
\cos\left(\frac{\pi x_3}{2}\right)
\sin\left(\frac{\pi x_4}{2}\right),\\
\min\quad f_3(\mathbf{x})
={}&(1+G)
\cos\left(\frac{\pi x_1}{2}\right)
\cos\left(\frac{\pi x_2}{2}\right)
\sin\left(\frac{\pi x_3}{2}\right),\\
\min\quad f_4(\mathbf{x})
={}&(1+G)
\cos\left(\frac{\pi x_1}{2}\right)
\sin\left(\frac{\pi x_2}{2}\right),\\
\min\quad f_5(\mathbf{x})
={}&(1+G)
\sin\left(\frac{\pi x_1}{2}\right).
\end{aligned}
\]

* Inequality Constraint

The constraint is defined using five axis-centered spherical regions and one central spherical region:

\[
\begin{aligned}
g_1(\mathbf{x})=\min\{&
(f_1-1)^2+f_2^2+f_3^2+f_4^2+f_5^2-0.16,\\
&f_1^2+(f_2-1)^2+f_3^2+f_4^2+f_5^2-0.16,\\
&f_1^2+f_2^2+(f_3-1)^2+f_4^2+f_5^2-0.16,\\
&f_1^2+f_2^2+f_3^2+(f_4-1)^2+f_5^2-0.16,\\
&f_1^2+f_2^2+f_3^2+f_4^2+(f_5-1)^2-0.16,\\
&\sum_{i=1}^{5}\left(f_i-\frac{1}{\sqrt{5}}\right)^2-0.16
\}\leq0.
\end{aligned}
\]

* Variable Bounds

\[
0\leq x_i\leq1,\qquad i=1,\ldots,10.
\]

---

###15. 🦵 **Knee: Five-Objective Problem**

**Benchmark ID:** MDMP22

**Python class:** `Knee_5obj`

**Problem dimensions:** \(n=8\), \(M=5\), with no inequality constraints.

* Decision Variables

\[
\mathbf{x}=(x_1,x_2,\ldots,x_8)^T
\]

* Auxiliary Functions

\[
K=2.
\]

\[
\begin{aligned}
r_1&=5+10(x_1-0.5)^2+
\frac{2\cos(2K\pi x_1)}{K},\\
r_2&=5+10(x_2-0.5)^2+
\frac{2\cos(2K\pi x_2)}{K},\\
r&=\frac{r_1+r_2}{2},\\
g(\mathbf{x})&=1+\frac{9}{6}\sum_{i=5}^{8}x_i.
\end{aligned}
\]

* Objective Functions

\[
\begin{aligned}
\min\quad f_1(\mathbf{x})
={}&gr
\sin\left(\frac{\pi x_1}{2}\right)
\sin\left(\frac{\pi x_2}{2}\right)
\sin\left(\frac{\pi x_3}{2}\right)
\sin\left(\frac{\pi x_4}{2}\right),\\
\min\quad f_2(\mathbf{x})
={}&gr
\sin\left(\frac{\pi x_1}{2}\right)
\sin\left(\frac{\pi x_2}{2}\right)
\sin\left(\frac{\pi x_3}{2}\right)
\cos\left(\frac{\pi x_4}{2}\right),\\
\min\quad f_3(\mathbf{x})
={}&gr
\sin\left(\frac{\pi x_1}{2}\right)
\sin\left(\frac{\pi x_2}{2}\right)
\cos\left(\frac{\pi x_3}{2}\right),\\
\min\quad f_4(\mathbf{x})
={}&gr
\sin\left(\frac{\pi x_1}{2}\right)
\cos\left(\frac{\pi x_2}{2}\right),\\
\min\quad f_5(\mathbf{x})
={}&gr
\cos\left(\frac{\pi x_1}{2}\right).
\end{aligned}
\]

* Variable Bounds

\[
0\leq x_i\leq1,\qquad i=1,\ldots,8.
\]

---

###16. 💧 **WATER: Five-Objective Problem**

**Benchmark IDs:** MDMP23 and MDMP24

**Python class:** `WATER`

**Problem dimensions:** \(n=3\), \(M=5\), and 7 inequality constraints.

The two benchmark IDs correspond to separate instances of the WATER problem.

* Decision Variables

\[
\mathbf{x}=(x_1,x_2,x_3)^T
\]

* Objective Functions

\[
\begin{aligned}
\min\quad f_1(\mathbf{x})
&=106780.37(x_2+x_3)+61704.67,\\
\min\quad f_2(\mathbf{x})
&=3000x_1,\\
\min\quad f_3(\mathbf{x})
&=\frac{305700(2289)x_2}{(0.06(2289))^{0.65}},\\
\min\quad f_4(\mathbf{x})
&=250(2289)\exp(-39.75x_2+9.9x_3+2.74),\\
\min\quad f_5(\mathbf{x})
&=25\left[
\frac{1.39}{x_1x_2}+4940x_3-80
\right].
\end{aligned}
\]

* Inequality Constraints

The seven constraints are

\[
\begin{aligned}
g_1(\mathbf{x})
&=\frac{0.00139}{x_1x_2}-4.94x_3+0.08-1
\leq0,\\
g_2(\mathbf{x})
&=\frac{0.000306}{x_1x_2}-1.082x_3+0.0986-1
\leq0,\\
g_3(\mathbf{x})
&=\frac{12.307}{x_1x_2}-49408.24x_3-4051.02-50000
\leq0,\\
g_4(\mathbf{x})
&=\frac{2.098}{x_1x_2}-8046.33x_3+696.71-16000
\leq0,\\
g_5(\mathbf{x})
&=\frac{2.138}{x_1x_2}-7883.39x_3+705.04-10000
\leq0,\\
g_6(\mathbf{x})
&=0.417x_1x_2+1721.26x_3-136.54-2000
\leq0,\\
g_7(\mathbf{x})
&=0.164x_1x_2+631.13x_3-54.48-550
\leq0.
\end{aligned}
\]

* Variable Bounds

\[
\begin{aligned}
0.01&\leq x_1\leq0.45,\\
0.01&\leq x_2\leq0.1,\\
0.01&\leq x_3\leq0.1.
\end{aligned}
\]

---

###17. ⚙️ **Clutch-Brake: Five-Objective Problem**

**Benchmark IDs:** MDMP25 and MDMP26

**Python class:** `Clutch_Brake`

**Problem dimensions:** \(n=5\), \(M=5\), and 16 inequality constraints.

The two benchmark IDs correspond to separate instances of the Clutch-Brake design problem.

* Decision Variables

\[
\mathbf{x}=(x_1,x_2,x_3,x_4,x_5)^T
\]

* Fixed Parameters

\[
\begin{aligned}
J_z&=55, & \rho&=0.0000078,\\
M_f&=3, & n&=250,\\
\mu&=0.5, & P_{\max}&=10,\\
V_{\max}&=2000, & T_{\max}&=15,\\
s&=1.5, & F_{\max}&=1000.
\end{aligned}
\]

* Auxiliary Functions

\[
\begin{aligned}
\omega&=\frac{3.14n}{30},\\
M_h&=\frac{2}{3}\mu x_4x_5
\frac{x_2^3-x_1^3}{x_2^2-x_1^2},\\
R_{sr}&=\frac{2}{3}
\frac{x_2^3-x_1^3}{x_2^2-x_1^2},\\
S&=3.14(x_2^2-x_1^2),\\
F&=\frac{M_h}{R_{sr}},\\
P_{rz}&=\frac{x_4}{S},\\
V_{sr}&=\frac{3.14R_{sr}n}{30}.
\end{aligned}
\]

* Objective Functions

\[
\begin{aligned}
\min\quad f_1(\mathbf{x})
&=3.14(x_2^2-x_1^2)x_3(x_5+1)\rho,\\
\min\quad f_2(\mathbf{x})
&=\frac{J_z\omega}{M_h+M_f},\\
\min\quad f_3(\mathbf{x})&=x_5,\\
\min\quad f_4(\mathbf{x})&=x_2,\\
\min\quad f_5(\mathbf{x})&=x_4.
\end{aligned}
\]

* Inequality Constraints

\[
\begin{aligned}
g_1(\mathbf{x})&=55-x_1\leq0,\\
g_2(\mathbf{x})&=x_2-110\leq0,\\
g_3(\mathbf{x})&=20-(x_2-x_1)\leq0,\\
g_4(\mathbf{x})&=1.5-x_3\leq0,\\
g_5(\mathbf{x})&=x_3-3\leq0,\\
g_6(\mathbf{x})&=(x_5+1)(x_3+0.5)-30\leq0,\\
g_7(\mathbf{x})&=x_5-9\leq0,\\
g_8(\mathbf{x})&=1-x_5\leq0,\\
g_9(\mathbf{x})&=P_{rz}-P_{\max}\leq0,\\
g_{10}(\mathbf{x})&=P_{rz}V_{sr}-P_{\max}V_{\max}\leq0,\\
g_{11}(\mathbf{x})&=V_{sr}-V_{\max}\leq0,\\
g_{12}(\mathbf{x})&=f_2-T_{\max}\leq0,\\
g_{13}(\mathbf{x})&=-M_hsM_f\leq0,\\
g_{14}(\mathbf{x})&=-f_2\leq0,\\
g_{15}(\mathbf{x})&=-x_4\leq0,\\
g_{16}(\mathbf{x})&=x_4-F_{\max}\leq0.
\end{aligned}
\]

* Variable Bounds

\[
\begin{aligned}
55&\leq x_1\leq80,\\
75&\leq x_2\leq110,\\
1.5&\leq x_3\leq3,\\
300&\leq x_4\leq1000,\\
2&\leq x_5\leq10.
\end{aligned}
\]

---

###18. 🧭 **NIMBUS Benchmark: Six-Objective Problem**

**Benchmark IDs:** MDMP27 and MDMP28

**Python class:** `NIMBUS_Bench`

**Problem dimensions:** \(n=2\), \(M=6\), with no inequality constraints.

The two benchmark IDs correspond to separate instances of the NIMBUS benchmark problem.

* Decision Variables

\[
\mathbf{x}=(x_1,x_2)^T
\]

* Objective Functions

\[
\begin{aligned}
\min\quad f_1(\mathbf{x})&=-x_1x_2,\\
\min\quad f_2(\mathbf{x})&=(x_1-4)^2+x_2^2,\\
\min\quad f_3(\mathbf{x})&=-(x_1+x_2),\\
\min\quad f_4(\mathbf{x})&=x_1-x_2,\\
\min\quad f_5(\mathbf{x})&=50x_1^4+10x_2^4,\\
\min\quad f_6(\mathbf{x})&=30(x_1-5)^4+100(x_2-3)^4.
\end{aligned}
\]

* Variable Bounds

\[
1\leq x_1\leq3,
\qquad
1\leq x_2\leq3.
\]

---

###19. 🌐 **DTLZ2: Eight-Objective Problem**

**Benchmark ID:** MDMP29

**Python class:** `DTLZ2_8obj`

**Problem dimensions:** \(n=10\), \(M=8\), with no inequality constraints.

* Decision Variables

\[
\mathbf{x}=(x_1,x_2,\ldots,x_{10})^T
\]

* Auxiliary Function

\[
G(\mathbf{x})=
(x_8-0.5)^2+(x_9-0.5)^2+(x_{10}-0.5)^2.
\]

Define

\[
r(\mathbf{x})=1+G(\mathbf{x})
\]

and the angular variables

\[
\theta_i=\frac{11x_i}{7},
\qquad i=1,\ldots,7.
\]

* Objective Functions

\[
\begin{aligned}
\min\quad f_1(\mathbf{x})
={}&r\prod_{j=1}^{7}\cos(\theta_j),\\
\min\quad f_2(\mathbf{x})
={}&r\left(\prod_{j=1}^{6}\cos(\theta_j)\right)
\sin(\theta_7),\\
\min\quad f_3(\mathbf{x})
={}&r\left(\prod_{j=1}^{5}\cos(\theta_j)\right)
\sin(\theta_6),\\
\min\quad f_4(\mathbf{x})
={}&r\left(\prod_{j=1}^{4}\cos(\theta_j)\right)
\sin(\theta_5),\\
\min\quad f_5(\mathbf{x})
={}&r\left(\prod_{j=1}^{3}\cos(\theta_j)\right)
\sin(\theta_4),\\
\min\quad f_6(\mathbf{x})
={}&r\left(\prod_{j=1}^{2}\cos(\theta_j)\right)
\sin(\theta_3),\\
\min\quad f_7(\mathbf{x})
={}&r\cos(\theta_1)\sin(\theta_2),\\
\min\quad f_8(\mathbf{x})
={}&r\sin(\theta_1).
\end{aligned}
\]

* Variable Bounds

\[
0\leq x_i\leq1,\qquad i=1,\ldots,10.
\]

**Implementation note:** The angular mapping in this implementation is \(\theta_i=11x_i/7\), as specified in the Python code.

---

###⚠️ **Implementation Notes**

1. **Benchmark instances:** MDMP05–MDMP06, MDMP07–MDMP08, MDMP10–MDMP13, MDMP16–MDMP21, and MDMP23–MDMP28 refer to separate instances of the corresponding problem formulations. Each benchmark ID has its own pre-trained ANN file.

2. **Constraint conventions:** Some implementations define intermediate constraint expressions using a non-positive or non-negative feasibility convention and then transform them before storing them in the `pymoo` output. The mathematical inequalities above reproduce the equivalent constraints as presented for each implementation. In particular, the OSY and Car Side Impact formulations use non-negative intermediate expressions, whereas the `pymoo` output follows its standard \(G\leq0\) convention.

3. **MW8:** The default number of decision variables is 15, but the class accepts a user-specified `n_var`. Its distance function is evaluated using all decision variables from \(x_3\) onward.

4. **DTLZ2 variant:** The angular mapping and distance function are reproduced exactly as implemented. They should not automatically be assumed to match every standard DTLZ2 formulation.

5. **Repeated problem classes:** Where two benchmark IDs share a problem class, the mathematical formulation is shown once to avoid duplication. The corresponding ANN files remain distinct.
