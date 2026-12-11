dictionary_tag         = "Chen et al. 2022"

reference              = "Chen, Stark, Endsley, Topping, Whitler, Charlot; MNRAS 518, 5607 (2023)"

url                    = "https://ui.adsabs.harvard.edu/abs/2023MNRAS.518.5607C/abstract"

description            = \
"""
Based on 12 UV-bright z = 6 - 8 galaxies in the CEERS JWST/NIRCam imaging footprint of the EGS field
(Tables 1 and 2 of the published paper, using updated NIRCam photometry). NOTE: SFR values are computed
from the published stellar masses and specific star formation rates (M* * sSFR), with asymmetric log-space
uncertainties propagated in quadrature.
"""

data_structure         = "points" #grid or points

extracted              = False

ndim                   = 2

dimensions_descriptors = ["redshift", "log stellar mass [Msun]"]

axes                   = [[5.26, 9.13], [6.12, 7.60], [6.54, 8.18], [6.56, 8.30], [6.59, 8.11], [6.66, 8.20], \
                          [6.69, 8.81], [6.74, 7.57], [6.74, 7.93], [7.25, 8.35], [7.32, 8.72], [7.54, 8.59]]

values                 = [12.14066594,  1.75167155, 35.72004546,  8.18057549,  8.50244704, \
                          53.41090059,  7.74785075,  1.04029864, 30.72608318,  6.94003553, \
                          13.64499397,  7.39185775]

err_up                 = [ 9.55966484,  1.83679039, 28.25615541,  6.57682833, 11.81431271, 14.48880527, \
                          11.08865278,  0.30283679,  8.77068418,  7.33460672, 15.14018762, 13.78682288]

err_down               = [ 4.51598925,  0.84196284, 19.64685412,  3.62687024,  4.53798547, 14.25303985, \
                           4.64747984,  0.26292710,  7.30164974,  3.48610443,  8.00234214,  3.90646616]

err_right              = [[0.01, 0.12], [0.23, 0.18], [0.04, 0.23], [0.04, 0.16], [0.03, 0.18], [0.01, 0.05], \
                          [0.02, 0.19], [0.04, 0.02], [0.01, 0.09], [0.11, 0.20], [0.23, 0.23], [0.03, 0.18]]

err_left               = [[0.01, 0.17], [0.20, 0.04], [0.09, 0.21], [0.10, 0.16], [0.04, 0.25], [0.01, 0.03], \
                          [0.02, 0.26], [0.03, 0.02], [0.01, 0.09], [0.11, 0.19], [0.09, 0.30], [0.04, 0.17]]

upper_lim              = False

lower_lim              = False
