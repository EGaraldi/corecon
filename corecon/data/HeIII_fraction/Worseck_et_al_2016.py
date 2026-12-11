dictionary_tag         = "Worseck et al. 2016"

reference              = "Worseck, Prochaska, Hennawi, McQuinn; ApJ. 825, 144 (2016)"

url                    = "https://iopscience.iop.org/article/10.3847/0004-637X/825/2/144"

description            = \
"""
Semianalytic He III fraction estimates (x_HeIII = 1 - x_HeII) for sub-pathlength subsets of 17 UV-transmitting QSO spectra observed with HST (Section 5, after Eq. 11).
Transmitting sightline fractions yield x_HeIII ~ 0.997 at z ~ 2.7 (8/10 sightlines), x_HeIII ~ 0.994 at z ~ 3.16 (30% of pathlength), and x_HeIII > 0.99 at z ~ 3.4 (50% of pathlength).
Gunn-Peterson troughs and saturated regions yield x_HeIII ~ 0.985 at z ~ 2.8 (~10% of pathlength), x_HeIII <= 0.987 at z ~ 3.16 (65% of pathlength), and x_HeIII <= 0.99 at z ~ 3.4 (other 50% of pathlength).
These are rough sub-pathlength estimates without quoted uncertainties rather than global volume-averaged x_HeIII.
"""

data_structure         = "points" #grid or points

extracted              = False

ndim                   = 1

dimensions_descriptors = ["redshift"]

axes                   = [2.7, 2.8, 3.16, 3.16, 3.4, 3.4]

values                 = [0.997, 0.985, 0.994, 0.987, 0.99, 0.99]

err_up                 = [None, None, None, None, None, None]

err_down               = [None, None, None, None, None, None]

upper_lim              = [False, False, False, True, False, True]

lower_lim              = [False, False, False, False, True, False]
