dictionary_tag         = "Yang et al. 2016"

reference              = "Yang, Wang, Wu, Fan, McGreer, Bian, Yi, Yang, Ai, et al.; ApJ. 829, 33 (2016)"
 
url                    = "https://iopscience.iop.org/article/10.3847/0004-637X/829/1/33"

description            = \
"""
Based on 99 QSOs at 4.7 < z < 5.4 and -29 < M_1450 < -26.8 within the SDSS footprint.
Note: the brightest bin (M_1450 = -28.99, N = 1) has Phi - Delta_Phi = 0 linearly (Table 2
prints log Phi = -9.48 and Delta_Phi = 0.33 x 10^-9 Mpc^-3 mag^-1 from rounding 10^-9.48 =
0.331 x 10^-9) and is therefore stored with err_down = None and flagged as an upper limit
(upper_lim = True) per CoReCon convention.
"""

data_structure         = "grid" #grid or points

extracted              = False

ndim                   = 2

dimensions_descriptors = ["redshift", "M_1450"]

axes                   = [[5.0], [-28.99, -28.55, -28.05, -27.55, -27.05]]

values                 = [[-9.48, -9.86, -9.36, -9.09, -8.7]]

err_up                 = [[0.3002876 , 0.19853304, 0.12827974, 0.09122754, 0.0646002]]

err_down               = [[None, 0.37628437, 0.18285137, 0.11563012, 0.07591718]]

err_up2                = None

err_down2              = None

upper_lim              = [[True, False, False, False, False]]

lower_lim              = [[False, False, False, False, False]]
