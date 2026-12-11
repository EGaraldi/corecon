dictionary_tag         = "Becker et al. 2011"

reference              = "Becker, Bolton, Haehnelt, Sargent; MNRAS 410, 1096 (2011)"

url                    = "https://academic.oup.com/mnras/article/410/2/1096/1031334"

description            = \
"""
Constraints from 61 high-resolution QSOs at 1.8 < z < 5.0 (path-length-weighted mean redshifts <z> = 2.05 to 4.81),
using the curvature statistics calibrated with a suite of hydrodynamical simulations. Values are from the fiducial-slope
T_0^fid column of Table 3 (assuming gamma^fid = 1.46-1.57). Table 3 only publishes 2-sigma errors, which are stored in
err_up2 and err_down2 (with err_up and err_down set to None).
"""

data_structure         = "grid" #grid or points

extracted              = False

ndim                   = 1

dimensions_descriptors = ["redshift"]

axes                   = [2.05, 2.40, 2.79, 3.16, 3.60, 3.98, 4.37, 4.81]

values                 = [10680., 11080., 11640., 10980.,  9590.,  8670.,  7920.,  8120.]

err_up                 = None

err_down               = None

err_up2                = [ 820.,  580.,  500.,  700.,  680.,  780.,  880., 1840.]

err_down2              = [ 820.,  580.,  500.,  700.,  680.,  780.,  880., 1840.]

upper_lim              = [False, False, False, False, False, False, False, False]

lower_lim              = [False, False, False, False, False, False, False, False]


