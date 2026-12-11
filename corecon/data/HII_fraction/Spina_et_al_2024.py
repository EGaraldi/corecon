dictionary_tag = "Spina et al. 2024"

reference   = "Spina, Bosman, Davies, Gaikwad, Zhu; A&A 688, L26 (2024)"
 
url         = "https://ui.adsabs.harvard.edu/abs/2024A&A...688L..26S/abstract"

description = \
"""Measured from the damping wing detected comparing long and short dark gaps in the Lyman-alpha forest 
(assuming long gaps come from neutral island and short from fully-ionised medium) in 38 X-shooter spectra 
at 5.4 < z < 6.5 with S/N>20 per 10 km/s pixel. At <z> = 5.67 (5.4 <= z < 5.8), x_HI = 0.19 +/- 0.07 (+0.11/-0.16 at 2-sigma),
converted to x_HII = 0.81 +/- 0.07 (+0.16/-0.11 at 2-sigma). At <z> = 5.89 (5.8 <= z < 6.1), the 2-sigma upper limit
x_HI < 0.44 is converted to a 2-sigma lower limit x_HII > 0.56.
"""

data_structure         = "points" #grid or points

extracted              = False

ndim                   = 1

dimensions_descriptors = ["redshift"]

axes                   = [5.67, 5.89]

err_left               = [0.27, 0.09]

err_right              = [0.13, 0.21]

values      = [0.81, 0.56]

err_down    = [0.07, None]

err_up      = [0.07, None]

err_down2   = [0.11, None]

err_up2     = [0.16, None]

upper_lim     = False

lower_lim     = [False, True]

limit_confidence_level = [None, 0.95]
