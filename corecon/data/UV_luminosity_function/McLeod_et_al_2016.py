dictionary_tag         = "McLeod et al. 2016"

reference              = "McLeod, McLure, Dunlop; MNRAS 459, 3812 (2016)"

url                    = "https://academic.oup.com/mnras/article/459/4/3812/2624050"

description            = \
"""
From 29 HST WFC3/IR pointings (first 8 Hubble Frontier Fields pointings, 20 CLASH cluster fields, and HUDF)
covering ~130 arcmin^2, based on 37 galaxy candidates at z >= 8.4 (33 from HFF+CLASH and 4 from HUDF).
The two faintest z = 9 bins (M_1500 = -17.5, -18.0) are adopted from McLure et al. (2013) Table 4, the z = 9
bins at M_1500 = -19.2 and -20.2 are digitized from Fig. 5, the bright-end upper limit at M_1500 = -21.2 is
from Section 4, and the z = 10 binned number density at M_1500 = -19.7 is from the Abstract and Section 7.
For this dataset M_UV = M_1500.
"""

data_structure         = "points" #grid or points

extracted              = True

ndim                   = 2

dimensions_descriptors = ["redshift", "M_UV"]

axes                   = [[9.0, -17.5], [9.0, -18.0], [9.0, -19.2], [9.0, -20.2], [9.0, -21.2], [10.0, -19.7]]

values                 = [-2.67778071, -2.79588002, -3.446, -4.220, -4.90, -4.1]

err_up                 = [0.15490196, 0.15760785, 0.110, 0.224, None, 0.2]

err_down               = [0.24303805, 0.24987747, 0.172, 0.525, None, 0.3]

err_up2                = None

err_down2              = None

upper_lim              = [False, False, False, False, True, False]

lower_lim              = False
