dictionary_tag         = "Boera et al. 2014"

reference              = "Boera, Murphy, Becker, Bolton; MNRAS 441, 1916 (2014)"  

url                    = "https://academic.oup.com/mnras/article/441/3/1916/1111705"

description            = \
"""
Curvature statistics applied to 60 UVES spectra. Values correspond to the T_0^(gamma ~ 1.5) column of Table 4
(assuming gamma = 1.549-1.583 from simulation C15).
"""

data_structure         = "grid" #grid or points

extracted              = False

ndim                   = 1

dimensions_descriptors = ["redshift"]

axes                   = [1.63, 1.82, 2.0, 2.18, 2.38, 2.6, 2.8 ]

values                 = [13000., 11790., 12600., 14050., 13200., 12770., 12900.]

err_up                 = [1270.,  510.,  380.,  510.,  620.,  590.,  510.]

err_down               = [1270.,  510.,  380.,  510.,  620.,  590.,  510.]

err_up2                = None

err_down2              = None

upper_lim              = [False, False, False, False, False, False, False]

lower_lim              = [False, False, False, False, False, False, False]
