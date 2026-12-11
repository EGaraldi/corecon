dictionary_tag         = "Worseck et al. 2019"

reference              = "Worseck, Davies, Hennawi, Prochaska; ApJ. 875, 111 (2019)"

url                    = "https://iopscience.iop.org/article/10.3847/1538-4357/ab0fa1"

description            = \
"""
Median He III fractions (1 - x_HeII) in ionized regions from Table 6, inferred from the combined sample of 24 HeII-transparent QSO sightlines observed with HST/COS (16 new/reanalyzed + 8 from Worseck et al. 2016).
Note: Table 6 reports the median x_HeII in ionized regions rather than the global volume-averaged He III filling factor; asymmetric 1-sigma errors and 1-sigma upper limits (from 84th-percentile upper limits on Gamma_HeII) are reported.
"""

data_structure         = "points" #grid or points

extracted              = False

ndim                   = 1

dimensions_descriptors = ["redshift"]

axes                   = [2.42,2.6,2.7,2.78,2.88,3.16,3.42,3.6,3.78]

err_left               = [0.12,0.06,0.04,0.04,0.06,0.10,0.08,0.10,0.08]

err_right              = [0.12,0.06,0.04,0.04,0.06,0.10,0.08,0.10,0.08]

values                 = [0.9971, 0.9968, 0.9948, 0.9939, 0.9927, 0.9746, 0.9685, 0.9729, 0.9853]

err_up                 = [0.0006, 0.0005, 0.0006, 0.0005, 0.0006, 0.0037, None, None, None]

err_down               = [0.0004, 0.0005, 0.0005, 0.0004, 0.0007, 0.0026, None, None, None]
 
upper_lim              = [False, False, False, False, False, False, True, True, True]

lower_lim              = False
