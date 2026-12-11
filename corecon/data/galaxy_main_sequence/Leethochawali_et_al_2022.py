dictionary_tag         = "Leethochawali et al. 2022"

reference              = "Leethochawalit, Trenti, Santini, Yang, Merlin, Castellano, et al.; ApJL 942, L26 (2023)"

url                    = "https://ui.adsabs.harvard.edu/abs/2023ApJ...942L..26L/abstract"

description            = \
"""
Based on broadband imaging (0.8-5 micron) using the NIRCam instrument on JWST, as part of the GLASS-JWST Early Release Science program. Angular resolution < ~0.14 arcsec. 13 F090W-dropout galaxies (9 LBG+photo-z and 4 photo-z candidates) identified at S/N >= 8 in F444W from 8 arcmin^2 of data (Table 1 of the published paper).
"""

data_structure         = "points" #grid or points

extracted              = False

ndim                   = 2

dimensions_descriptors = ["redshift", "log stellar mass [Msun]"]

axes                   = [[7.6, 8.4], [8.0, 8.0], [7.4, 8.4], [6.9, 9.3], [7.2, 9.1], [7.4, 8.5], [9.0, 8.5], \
                          [8.1, 8.1], [8.1, 8.3], [7.8, 8.8], [8.1, 8.8], [8.2, 8.7], [8.2, 8.5]]

values                 = [1.4, 0.9, 1.6, 9.1, 4.2, 3.2, 2.0, 1.4, 1.6, 3.3, 2.6, 2.6, 2.1]

err_up                 = [0.4, 0.3, 0.3, 3.6, 1.5, 1.3, 0.4, 0.4, 0.4, 0.8, 1.3, 1.4, 0.7]

err_down               = [0.2, 0.6, 0.3, 1.9, 0.9, 1.3, 0.5, 0.7, 0.7, 0.7, 0.5, 1.4, 1.9]

err_left               = [[0.5, 0.1], [0.7, 0.7], [0.3, 0.3], [0.2, 0.1], [5.0, 0.2], [0.3, 0.2], [0.6, 0.3], \
                          [0.5, 0.3], [0.8, 0.4], [0.6, 0.2], [0.6, 0.2], [0.6, 0.7], [5.7, 0.4]]

err_right              = [[0.5, 0.2], [0.6, 0.3], [0.3, 0.1], [0.2, 0.2], [0.6, 0.1], [0.3, 0.3], [0.7, 0.2], \
                          [0.4, 0.3], [0.7, 0.2], [0.4, 0.2], [0.6, 0.2], [0.6, 0.2], [0.5, 0.2]]

upper_lim              = False

lower_lim              = False
