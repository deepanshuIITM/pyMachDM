import numpy as np

def ref_point_generator(xl, xu, RNG):
    rng = np.random.default_rng(RNG)
    random_x = rng.uniform(low=xl, high=xu)
    return random_x