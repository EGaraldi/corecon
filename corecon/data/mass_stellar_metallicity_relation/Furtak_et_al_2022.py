dictionary_tag         = "Furtak et al. 2022"

reference              = "Furtak, Shuntov, Atek, Zitrin, Richard, Lehnert, Chevallard; MNRAS 519, 3064 (2023)"

url                    = "https://arxiv.org/pdf/2208.05473.pdf"

description            = \
"""
Detailed BEAGLE SED-fitting analysis of the 10 gravitationally lensed z ~ 9 - 16 galaxy candidates detected behind the galaxy cluster SMACS J0723.3-7327 in Atek et al. (2023). Data taken from Table 2 of the published paper (MNRAS 519, 3064, 2023; arXiv:2208.05473v2).
"""

data_structure         = "points" #grid or points

extracted              = False

ndim                   = 2

dimensions_descriptors = ["log stellar mass [Msun]", "redshift"]

axes                   = [[8.86, 9.77], [10.21, 9.03], [9.72, 9.78], [6.95, 9.32], [6.87, 10.88],
                          [6.46, 11.08], [8.27, 12.16], [8.26, 12.27], [8.02, 15.93], [7.89, 15.25]]

values                 = [-0.39, -1.19, -1.83, -1.21, -1.42,
                          -0.88, -0.57, -1.63, -1.13, -1.41]

err_up                 = [0.07, 0.01, 0.13, 0.11, 0.17, 0.09, 0.20, 0.38, 0.38, 0.36]

err_down               = [0.23, 0.02, 0.08, 0.12, 0.21, 0.07, 0.32, 0.29, 0.29, 0.40]

err_left               = [[0.15, 0.02], [0.05, 0.01], [0.05, 0.01], [1.40, 0.07], [1.35, 0.10],
                          [1.06, 0.05], [0.10, 0.08], [0.29, 0.10], [2.28, 0.11], [1.99, 0.09]]

err_right              = [[0.16, 0.02], [0.05, 0.01], [0.05, 0.01], [2.45, 0.07], [1.42, 0.11],
                          [1.16, 0.06], [0.12, 0.08], [0.29, 0.09], [1.07, 0.11], [2.37, 0.09]]

upper_lim              = False

lower_lim              = False
