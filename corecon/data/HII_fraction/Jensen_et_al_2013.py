dictionary_tag = "Jensen et al. 2013"

reference   = "Jensen, Laursen, Mellema, Iliev, Sommer-Larsen, Shapiro; MNRAS 428, 1366 (2013)"

url         = "https://academic.oup.com/mnras/article/428/2/1366/1004492"

description = \
"""
Obtained by modeling the LAE luminosity functions at z = 6.5 (comparing to Ouchi et al. 2010 and Kashikawa et al. 2011), splitting the Ly-alpha RT into CGM and IGM.
NB: this is a mass-weighted ionized fraction (<x>_m ~ 0.5, which is higher than the volume-averaged ionized fraction under inside-out reionization).
"""

data_structure         = "grid" #grid or points

extracted              = False

ndim                   = 1

dimensions_descriptors = ["redshift"]

axes                   = [6.5]

values      = [0.5]

err_up      = None

err_down    = None

err_up2     = None

err_down2   = None

upper_lim     = [False]

lower_lim     = [False]
