dictionary_tag         = "Jiang et al. 2016"

reference              = "Jiang, McGreer, Fan, Strauss, Banados, Becker, Bian, et al.; ApJ. 833, 222 (2016)"

url                    = "https://iopscience.iop.org/article/10.3847/1538-4357/833/2/222"

description            = \
"""
From 52 QSOs in SDSS (47 in the three complete subsamples binned in Figure 6: main survey, overlap regions, and Stripe 82).
Extracted from Figure 6 (lfplot.eps). Note: the brightest bin (M_1450 = -28.70, N = 1) has a linear lower error bound reaching zero
(extending off the bottom frame of Figure 6) and is therefore stored with err_down = None and flagged as an upper limit
(upper_lim = True) per CoReCon convention.
"""

data_structure         = "grid" #grid or points

extracted              = True

ndim                   = 2

dimensions_descriptors = ["redshift", "M_1450"]

axes                   = [[6.0], [-28.70, -27.80, -27.20, -26.60, -26.45, -25.93, -24.83]]

values                 = [[-10.821, -9.867, -9.465, -9.278, -8.977, -8.500, -8.149]]

err_up                 = [[0.299, 0.138, 0.138, 0.124, 0.118, 0.147, 0.138]]

err_down               = [[None, 0.204, 0.204, 0.174, 0.163, 0.225, 0.204]]

err_up2                = None

err_down2              = None

err_right              = [[0.50, 0.40, 0.20, 0.40, 0.75, 0.57, 0.53]]

err_left               = [[0.50, 0.40, 0.20, 0.40, 0.75, 0.57, 0.53]]

upper_lim              = [[True, False, False, False, False, False, False]]

lower_lim              = [[False, False, False, False, False, False, False]]
