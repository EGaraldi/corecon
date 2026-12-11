dictionary_tag         = "Schaye et al. 2000"

reference              = "Schaye, Theuns, Rauch, Efstathiou, Sargent; MNRAS 318, 817 (2000)"  
 
url                    = "http://articles.adsabs.harvard.edu/pdf/2000MNRAS.318..817S"

description            = \
"""
Based on the cut-off in the distribution of Ly-alpha absorption lines b parameter in 9 QSO spectra.
Median redshifts are from Table 2; T_0 values and asymmetric 1-sigma uncertainties are extracted from Figure 6.
"""

data_structure         = "grid" #grid or points

extracted              = True

ndim                   = 1

dimensions_descriptors = ["redshift"]

axes                   = [1.96, 2.21, 2.29, 2.50, 2.59, 2.66, 2.84, 3.00, 3.08, 3.23, 3.37, 3.55, 3.72, 3.84, 3.91, 4.31]

values                 = [10852., 13897., 11995., 14122., 15903., 22846., 17133., 22686., 19948., 22537., \
                          15271., 10839., 12575., 13150., 15422., 11454.]

err_up                 = [11834., 5828., 1658., 3271., 1584., 1350., 5714., 4339., 1259., \
                          10749., 1741., 3055., 3651., 4365., 4634., 8719.]

err_down               = [3234., 4910., 1958., 2690., 1495., 7184., 2826., 3882., 1297., \
                          8559., 1372., 2070., 1766., 2879., 4046., 2173.]

err_up2                = None

err_down2              = None

upper_lim              = [False, False, False, False, False, False, False, False, False, False, False, \
                          False, False, False, False, False ]

lower_lim              = [False, False, False, False, False, False, False, False, False, False, False, \
                          False, False, False, False, False ]
