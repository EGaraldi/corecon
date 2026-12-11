dictionary_tag = "Durovcikova et al. 2024"

reference   = "Durovcikova, Eilers, Chen, Satyavolu, Kulkarni, Simcoe, Keating, et al.; ApJ 969 162 (2024)"

url         = "https://iopscience.iop.org/article/10.3847/1538-4357/ad4888"

description = \
"""From the damping wing of 18 QSOs in the range 6.0 <= z <= 7.1, compared to two sets of simulations (CROC and ATON-based models). The inference marginalizes over the QSO lifetime.
At z = 6.10 for CROC, the 1-sigma lower bound on <x_HI> reaches the lowest neutral fraction in the CROC grid (<x_HI> = 4e-4, indicated as < 10^-4 in Table 2), corresponding to an upper bound x_HII = 0.9996 (err_up = 0.0996).
"""

data_structure         = "points" #grid or points

extracted              = False

ndim                   = 2

dimensions_descriptors = ["redshift", "simulation model"]

axes                   = [[6.10, "ATON"], [6.10, "CROC"], [6.46, "ATON"], [6.46, "CROC"], [6.87, "ATON"], [6.87, "CROC"]]

err_left               = [[0.1, None], [0.1, None], [0.16, None], [0.16, None], [0.17, None], [0.17, None]]

err_right              = [[0.2, None], [0.2, None], [0.24, None], [0.24, None], [0.23, None], [0.23, None]]

values      = [0.79, 0.90, 0.79, 0.43, 0.63, 0.43]

err_up      = [0.07, 0.0996, 0.07, 0.47, 0.17, 0.21]

err_down    = [0.17, 0.73, 0.33, 0.26, 0.17, 0.26]

upper_lim     = False

lower_lim     = False