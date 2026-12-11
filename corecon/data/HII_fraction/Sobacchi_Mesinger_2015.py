dictionary_tag = "Sobacchi & Mesinger 2015"

reference   = "Sobacchi, Mesinger; MNRAS 453, 1843 (2015)"

url         = "https://academic.oup.com/mnras/article/453/2/1843/1149347"

description = \
"""
Constraint based on the angular correlation function (ACF) of narrow-band selected, z = 6.6 Lyα emitting galaxies (LAEs; Ouchi et al. 2010), yielding x_HI <= 0.5 (1-sigma), converted here to a lower limit on the ionized fraction x_HII = 1 - x_HI >= 0.5.
"""

data_structure         = "grid" #grid or points

extracted              = False

ndim                   = 1

dimensions_descriptors = ["redshift"]

axes                   = [6.6]

values      = [0.5]

err_up      = [None]

err_down    = [None]

err_up2     = None

err_down2   = None

upper_lim     = [False]

lower_lim     = [True]

limit_confidence_level = [0.68]
