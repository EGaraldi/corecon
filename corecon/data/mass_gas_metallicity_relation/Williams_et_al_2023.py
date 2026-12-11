dictionary_tag         = "Williams et al. 2023"

reference              = "Williams, Kelly, Chen, Brammer, Zitrin, Treu, Scarlata, et al.; Science 380, 416 (2023)"

url                    = "https://ui.adsabs.harvard.edu/abs/2023Sci...380..416W/abstract"

description            = \
"""
From JWST NIRCam and NIRSpec observations of a z=9.51 galaxy magnified by the RX J2129+0005 cluster.
Gas-phase oxygen abundance (12+log(O/H) = 7.48 +/- 0.08) is the paper's primary spectroscopic NIRSpec emission-line determination using the Izotov et al. (2019) calibration (plotted on the MZR/FMR in Figure 4), paired with the Hbeta-derived SFR = 1.69 +0.51/-0.34 Msun/yr and Prospector SED stellar mass log(M*/Msun) = 7.63 +0.22/-0.24.
Note: Photometric Prospector SED template fitting alternatively gives 12+log(O/H) = 7.63 +0.07/-0.05 and SFR = 0.90 +/- 0.32 Msun/yr.
"""

data_structure         = "points" #grid or points

extracted              = False

ndim                   = 2

dimensions_descriptors = ["redshift", "log stellar mass [Msun]"]

axes                   = [[9.51, 7.63]]

err_left               = [[0.01, 0.24]]

err_right              = [[0.01, 0.22]]

values                 = [7.48]

err_up                 = [0.08]

err_down               = [0.08]

upper_lim              = False

lower_lim              = False

MUV                    = [-17.4]

err_down_MUV           = [0.22]

err_up_MUV             = [0.22]

SFR                    = [1.69]

err_down_SFR           = [0.34]

err_up_SFR             = [0.51]
