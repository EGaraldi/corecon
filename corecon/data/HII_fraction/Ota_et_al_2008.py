dictionary_tag = "Ota et al. 2008"

reference   = "Ota, Iye, Kashikawa, Shimasaku, Kobayashi et al.; ApJ 677, 12 (2008)"

url         = "https://iopscience.iop.org/article/10.1086/529006"

description = \
"""
Constraints on the ionized fraction based on the evolution of LAE Ly-alpha luminosity functions compared with the Kobayashi et al. (2007, K07) hierarchical clustering evolution model (Table 2, row 5: x_HI ~ 0.24-0.36 at z = 6.6 and x_HI ~ 0.32-0.64 at z = 7.0, converted to x_HII = 1 - x_HI = 0.70 +/- 0.06 and 0.52 +/- 0.16).
"""

data_structure         = "grid" #grid or points

extracted              = False

ndim                   = 1

dimensions_descriptors = ["redshift"]

axes                   = [6.6, 7.0]

values      = [0.70, 0.52]

err_up      = [0.06, 0.16]

err_down    = [0.06, 0.16]

err_up2     = None

err_down2   = None

upper_lim     = [False, False]

lower_lim     = [False, False]
