import numpy as np

def cos_sim_classes(class1,class2):
    class1 = np.array(class1)
    class2 = np.array(class2)
    class0 = 3*np.ones(len(class1))
    sim = np.dot(class1-class0,class2-class0)
    return sim