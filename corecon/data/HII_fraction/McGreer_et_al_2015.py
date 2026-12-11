dictionary_tag = "McGreer et al. 2015"

reference   = "McGreer, Mesinger, D'Odorico; MNRAS 447, 499 (2015)"

url         = "https://academic.oup.com/mnras/article/447/1/499/990109"

description = \
"""
Derived from Magellan, MMT, and VLT spectroscopy of 22 bright quasars, using the combined Ly-alpha + Ly-beta dark pixel statistics (Table 2; bin ranges 5.48-5.68, 5.77-5.97, and 5.97-6.17, with 1-sigma jackknife uncertainties in err_down).
"""

data_structure         = "grid" #grid or points

extracted              = False

ndim                   = 1

dimensions_descriptors = ["redshift"]

axes                   = [5.58, 5.87, 6.07]

err_left               = [0.10, 0.10, 0.10]

err_right              = [0.10, 0.10, 0.10]

values      = [0.96, 0.94, 0.62]

err_up      = None

err_down    = [0.05, 0.05, 0.20]

err_up2     = None

err_down2   = None

upper_lim     = [False, False, False]

lower_lim     = [True, True, True]
