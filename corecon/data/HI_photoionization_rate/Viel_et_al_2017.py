dictionary_tag = 'Viel et al. 2017'

reference   = "Viel, Haehnelt, Bolton, Kim, Puchwein, Nasir, Wakker; MNRAS letters 467, L86 (2017)" 

url         = "https://ui.adsabs.harvard.edu/abs/2017MNRAS.467L..86V/abstract"

description = \
"""Inferred by rescaling optical depths of 7 hydrodynamical simulations at z=0.1 to fit the observed COS HI column density distribution function (CDDF) over log(N_HI/cm^-2) = 13-14 (Table 1 and Section 3). The range spans all 7 models in Table 1, from Illustris (4.9e-14 s^-1) to HM01 (1.01e-13 s^-1), including Sherwood (7.1e-14 s^-1), summarized as [0.05-0.1] x 10^-12 s^-1 in Section 3.
"""

data_structure         = "range" #grid, points, or range

extracted              = False
        
ndim        = 1

dimensions_descriptors = ["redshift"]

axes        = [0.1]

values      = [[4.9e-14, 1.01e-13]]

upper_lim     = False

lower_lim     = False
