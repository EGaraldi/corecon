dictionary_tag         = "Bolton et al. 2014"

reference              = "Bolton, Becker, Haehnelt, Viel; MNRAS 438, 2499 (2014)"  

url                    = "https://academic.oup.com/mnras/article/438/3/2499/972997"

description            = \
"""
Constraints derived from the Ly-alpha line profile in the Ly-alpha forest at <z> = 2.37, calibrating the lower cut-off
of the Rudie et al. (2012) b_HI-N_HI distribution using hydrodynamical simulations (T_0 = 1.00^{+0.32}_{-0.21} x 10^4 K,
1-sigma including systematic uncertainty in the column-density-to-overdensity relation).
"""

data_structure         = "grid" #grid or points

extracted              = False

ndim                   = 1

dimensions_descriptors = ["redshift"]

axes                   = [2.37]

values                 = [10000]

err_up                 = [3200]

err_down               = [2100]

err_up2                = None

err_down2              = None

upper_lim              = [False]

lower_lim              = [False]
