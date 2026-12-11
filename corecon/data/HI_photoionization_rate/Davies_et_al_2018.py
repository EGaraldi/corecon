dictionary_tag = 'Davies et al. 2018'

reference   = "Davies, Hennawi, Eilers, Lukic; ApJ 855, 106 (2018)"

url         = "https://ui.adsabs.harvard.edu/abs/2018ApJ...855..106D/abstract"

description = \
"""Combining semi-analytical models with a single QSO spectrum (J0226).
Values are from the uniform-UVB column of Table 1 and include only statistical
uncertainties (excluding systematic uncertainties from the IGM thermal state or
continuum fit). The z=6.047 upper limit is a 95% credible limit."""

data_structure         = "points" #grid or points

extracted              = False
        
ndim        = 1

dimensions_descriptors = ["redshift"]

axes        = [6.2845, 6.047 , 5.845 , 5.651 , 5.465 ]

err_left    = [0.1335, 0.103 , 0.099 , 0.095 , 0.091 ]

err_right   = [0.1335, 0.103 , 0.099 , 0.095 , 0.091 ]

values      = [1.51356125e-13, 1.47910839e-13, 1.99526231e-13, 2.81838293e-13, 6.60693448e-13]

err_up      = [4.36283351e-14, None, 4.59446601e-14, 4.92928284e-14, 9.78841270e-14]

err_down    = [3.38663693e-14, None, 4.10369123e-14, 4.19550012e-14, 9.83521228e-14]

upper_lim   = [False, True, False, False, False]

lower_lim   = False

limit_confidence_level = [None, 0.95, None, None, None]
