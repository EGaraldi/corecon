dictionary_tag = "Chornock et al. 2013"

reference = "Chornock, Berger, Fox, Lunnan, Drout, Fong, Laskar, Roth; ApJ 774, 26 (2013)"

url       = "https://iopscience.iop.org/article/10.1088/0004-637X/774/1/26"

description = \
"""
Constraints from the afterglow of the GRB 130606A at redshift z = 5.913. The 2-sigma upper limit on the neutral fraction (x_HI < 0.11, converted here to x_HII > 0.89) comes from the lack of a red damping wing.
"""

data_structure         = "grid" #grid or points

extracted              = False

ndim                   = 1

dimensions_descriptors = ["redshift"]

axes                   = [5.913]

values      = [0.89]

err_up      = None

err_down    = None

err_up2     = None

err_down2   = None

upper_lim     = [False]

lower_lim     = [True]

limit_confidence_level = [0.95]
