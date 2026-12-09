import numpy as np

def Perform_Metric(results, ga_gen=200, ga_pop=100):

    Classes_all = np.asarray(results['Class'])
    Pref_Vals_all = np.asarray(results['Pref_Vals'])

    DM_call = Classes_all.shape[0]
    M = Classes_all.shape[1]

    Classes = Classes_all[-1, :]

    Success_Rate = 1 if np.all(np.isin(Classes, [3, 4])) else 0

    Av_Dev = np.sum(np.abs(3 - Classes)) / (2 * M)

    N_eval = (DM_call + 1) * ga_gen * ga_pop

    M_PE = Pref_Vals_all[-1]

    return {
        "DM_call": DM_call,
        "Success_Rate": Success_Rate,
        "Average_Deviation": Av_Dev,
        "N_eval": N_eval,
        "Pref_evalator": M_PE
    }