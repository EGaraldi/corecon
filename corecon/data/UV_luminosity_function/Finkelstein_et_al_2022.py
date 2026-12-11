dictionary_tag         = "Finkelstein et al. 2022"

reference              = "Finkelstein, Bagley, Arrabal Haro, Dickinson, Ferguson, Kartaltepe, Papovich, et al.; ApJL 940, L55 (2022)"

url                    = "https://ui.adsabs.harvard.edu/abs/2022ApJ...940L..55F/abstract"

description            = \
"""
Based on a single galaxy candidate ("Maisie's Galaxy") in the JWST CEERS survey with fiducial photometric
redshift z = 11.8 (+0.2/-0.3) and M_UV = -20.32 (+0.08/-0.06) (Table 2). The rough number density is computed
over a top-hat selection volume spanning 11.5 < z < 12.5 with Poisson uncertainties (Section 5.2).
"""

data_structure         = "points" #grid or points

extracted              = False

ndim                   = 2

dimensions_descriptors = ["redshift", "M_UV"]

axes                   = [[11.8, -20.32]]

values                 = [-4.69897000]

err_up                 = [0.51851394]

err_down               = [0.82390874]

err_right              = [[0.2, 0.08]]

err_left               = [[0.3, 0.06]]

upper_lim              = False

lower_lim              = False
