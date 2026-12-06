# **General-Purpose Utilities**

This page describes general-purpose utility functions available in `pyMachDM` for calculating class-vector similarity and generating random reference points.

## **Cosine Similarity**

- ***`cos_sim_classes`***

Calculates the dot product between two class vectors after shifting their values by 3.

**Function Signature**

```python
def cos_sim_classes(class1, class2):
    class1 = np.array(class1)
    class2 = np.array(class2)
    class0 = 3 * np.ones(len(class1))
    sim = np.dot(class1 - class0, class2 - class0)
    return sim
```

**Arguments**

| Argument | Description |
|---|---|
| `class1` | First objective-class vector. |
| `class2` | Second objective-class vector. |

**Returns**

| Output | Description |
|---|---|
| `sim` | Dot product of the two class vectors after subtracting 3 from each component. |

**Example**

```python
import numpy as np
from pymachdm.utilities import cos_sim_classes

class1 = [1, 2, 3, 4]
class2 = [1, 3, 2, 4]

sim = cos_sim_classes(class1, class2)
print(sim)
```

## **Random Reference Point**

- ***`ref_point_generator`***

Generates a random reference point by independently sampling each component from a uniform distribution bounded by the lower and upper bounds.

**Function Signature**

```python
def ref_point_generator(xl, xu, RNG):
    rng = np.random.default_rng(RNG)
    random_x = rng.uniform(low=xl, high=xu)
    return random_x
```

**Arguments**

| Argument | Description |
|---|---|
| `xl` | Lower bound(s) of the reference point. |
| `xu` | Upper bound(s) of the reference point. |
| `RNG` | Seed used to initialize NumPy's random number generator. |

**Returns**

| Output | Description |
|---|---|
| `random_x` | Randomly generated reference point within the specified bounds. |

**Example**

```python
from pymachdm.utilities import ref_point_generator

xl = [0.0, 0.0, 0.0]
xu = [1.0, 1.0, 1.0]

ref_point = ref_point_generator(
    xl=xl,
    xu=xu,
    RNG=42
)

print(ref_point)
```

**Note:** Using the same `RNG` seed and identical bounds produces the same reference point.