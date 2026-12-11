dictionary_tag = "Choudhury et al. 2015"

reference   = "Choudhury, Puchwein, Haehnelt, Bolton; MNRAS 452, 261 (2015)"
 
url         = "https://academic.oup.com/mnras/article/452/1/261/1748658"

description = \
"""
Combines high-resolution hydrodynamical simulations with an intermediate-resolution DM-only run and an analytical model
for the growth of ionized regions. The late reionization model with a neutral fraction of ~30 (50) per cent at z = 7 (z = 8)
is consistent with the observed drop in the LAE REW distribution (while more ionized default models fail and even more neutral
models also match), so these values represent upper limits on x_HII.
"""

data_structure         = "grid" #grid or points

extracted              = False

ndim                   = 1

dimensions_descriptors = ["redshift"]

axes                   = [7.0, 8.0]

values      = [0.7, 0.5]

err_up      = None

err_down    = None

err_up2     = None

err_down2   = None

upper_lim     = [True, True]

lower_lim     = [False, False]
