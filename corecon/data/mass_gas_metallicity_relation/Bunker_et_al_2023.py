dictionary_tag         = "Bunker et al. 2023"

reference              = "Bunker, Saxena, Cameron, Willott, Curtis-Lake, et al.; A&A 677, A88 (2023)"

url                    = "https://ui.adsabs.harvard.edu/abs/2023A%26A...677A..88B/abstract"

description            = \
"""
Based on JADES JWST/NIRSpec spectroscopy of GN-z11 (M_UV = -21.5, z = 10.603). Stellar mass and nebular metallicity are taken from the BEAGLE SED fit in Table 2 (log(Z_neb/Z_sun) = -0.92^{+0.06}_{-0.05}), converted to 12+log(O/H) using the solar abundance 12+log(O/H)_sun = 8.69 stated in Section 4.1 (which also notes a strong-line estimate of 7.59 < 12+log(O/H) < 7.76).
"""

data_structure         = "points" #grid or points

extracted              = False

ndim                   = 2

dimensions_descriptors = ["redshift", "log stellar mass [Msun]"]

axes                   = [[10.603, 8.73]]

err_left               = [[0.0, 0.06]]

err_right              = [[0.0, 0.06]]

values                 = [7.77]

err_up                 = [0.06]

err_down               = [0.05]

upper_lim              = False

lower_lim              = False
