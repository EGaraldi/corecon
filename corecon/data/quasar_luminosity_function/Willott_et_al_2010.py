dictionary_tag         = "Willott et al. 2010"

reference              = "Willott, Delorme, Reyle, Albert, Bergeron, Crampton, Delfosse, et al.; AJ 139, 906 (2010)"
 
url                    = "https://iopscience.iop.org/article/10.1088/0004-6256/139/3/906"

description            = \
"""
Constraints from 40 QSOs found combining CFHQS and SDSS. Note: the faintest CFHQS bin
(M_1450 = -22.22, N = 1, CFHQS J0216-0455) has a linear lower error bound reaching zero
(extending off the bottom frame of Figure 5) and is therefore stored with err_down = None
and flagged as an upper limit (upper_lim = True) per CoReCon convention.
"""

data_structure         = "grid" #grid or points

extracted              = True

ndim                   = 2

dimensions_descriptors = ["redshift", "M_1450"]

axes                   = [[6.0], [-27.74, -27.23, -26.79, -26.15, -25.98, -25.19, -24.66, -22.22]]

values                 = [[-9.64, -9.43, -8.97, -8.90, -8.68, -8.19, -8.15, -7.29]]

err_up                 = [[0.17, 0.15, 0.16, 0.17, 0.19, 0.16, 0.11, 0.29]]

err_down               = [[0.30, 0.25, 0.21, 0.29, 0.22, 0.22, 0.14, None]]

err_up2                = None

err_down2              = None

upper_lim              = [[False, False, False, False, False, False, False, True]]

lower_lim              = [[False, False, False, False, False, False, False, False]]
