dictionary_tag = "Bolton et al. 2011"

reference   = "Bolton, Haehnelt, Warren, Hewett, Mortlock, Venemans, McMahon, Simpson; MNRAS 416, L70 (2011)"
 
url         = "https://academic.oup.com/mnrasl/article/416/1/L70/1069209"

description = \
"""
Constraints derived from the quasar near-zone of ULAS J1120+0641. This assumes there is no proximate DLA.
The paper infers a lower limit on the volume-averaged neutral hydrogen fraction <f_HI>_V >= 0.1 at z = 7.085,
converted here to an upper limit on the ionized fraction x_HII = 1 - <f_HI>_V <= 0.9.
"""

data_structure         = "grid" #grid or points

extracted              = False

ndim                   = 1

dimensions_descriptors = ["redshift"]

axes                   = [7.085]

values      = [0.9]

err_up      = None

err_down    = None

err_up2     = None

err_down2   = None

upper_lim     = [True]

lower_lim     = [False]
