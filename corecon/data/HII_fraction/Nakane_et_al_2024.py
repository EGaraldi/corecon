dictionary_tag = "Nakane et al. 2024"

reference   = "Nakane, Ouchi, Nakajima, Harikane, Ono, Umeda, Isobe, Zhang, Xu; ApJ 967, 28 (2024)"
 
url         = "https://ui.adsabs.harvard.edu/abs/2024ApJ...967...28N/abstract"

description = \
"""Constraints obtained combining the Ly-alpha EW observed in multiple JWST programs and the semi-numerical model of Dijkstra et al. 2011. Subsample redshift bins are 7.0 <= z < 7.5, 7.5 <= z < 8.5, and 8.5 <= z < 13.5 (with a 3-sigma / 99.7% lower limit on x_HII in the lowest-redshift bin).
"""

data_structure         = "points" #grid or points

extracted              = False

ndim                   = 1

dimensions_descriptors = ["redshift"]

axes                   = [7.25, 8.0, 11.0]

err_left               = [0.25, 0.5, 2.5]

err_right              = [0.25, 0.5, 2.5]

values      = [0.21, 0.38, 0.07]

err_down    = [None, 0.15, 0.04]

err_up      = [None, 0.36, 0.07]

upper_lim     = False

lower_lim     = [True, False, False]

limit_confidence_level = [0.997, None, None]
