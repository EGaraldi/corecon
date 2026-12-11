dictionary_tag         = "Boyett et al. 2023"

reference              = "Boyett, Trenti, Leethochawalit, Calabro, Metha, Roberts-Borsani, et al.; Nature Astronomy 8, 657 (2024)"

url                    = "https://ui.adsabs.harvard.edu/abs/2024NatAs...8..657B/abstract"

description            = \
"""
From high-resolution spatially-resolved JWST/NIRSpec spectroscopy of Gz9p3, a bright z = 9.3127 galaxy. Stellar mass and SFR are from the full-photometry SED fit in Table 1 of the published paper (Nature Astronomy 8, 657 (2024)), and the oxygen abundance is from the Ne3O2 diagnostic (including systematic calibration uncertainty).
"""

data_structure         = "points" #grid or points

extracted              = False

ndim                   = 2

dimensions_descriptors = ["redshift", "log stellar mass [Msun]"]

axes                   = [[9.3127, 9.2]]

err_left               = [[0.0002, 0.2]]

err_right              = [[0.0002, 0.1]]

values                 = [7.6]

err_up                 = [0.5]

err_down               = [0.5]

upper_lim              = False

lower_lim              = False

SFR                    = [19.0]

err_down_SFR           = [6.0]

err_up_SFR             = [5.0]
