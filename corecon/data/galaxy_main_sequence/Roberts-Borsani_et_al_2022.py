dictionary_tag         = "Roberts-Borsani et al. 2022"

reference              = "Roberts-Borsani, Morishita, Treu, Leethochawalit, Trenti; ApJ 927, 236 (2022)"

url                    = "https://ui.adsabs.harvard.edu/abs/2022ApJ...927..236R/abstract"

description            = \
"""
Based on a systematic search for luminous z >= 8 galaxy candidates with HST, using ~1267 arcmin^2 of (pure-)parallel observations from a compilation of
288 random sightlines with ACS and WFC3 observations (31 candidates total). This entry contains the 17 galaxies with Spitzer/IRAC coverage
(5 with >3sigma IRAC detections and 12 with <3sigma detections). Individual photometric redshifts and uncertainties are taken from Table 8,
and stellar masses and sSFRs from Bagpipes SED fitting are taken from Table 7; SFRs are derived as 10^(log M* + log sSFR) with log-space
uncertainties propagated in quadrature.
"""

data_structure         = "points" #grid or points

extracted              = False

ndim                   = 2

dimensions_descriptors = ["redshift", "log stellar mass [Msun]"]

axes                   = [[7.58, 9.62], [8.11, 9.69], [7.93, 9.47], [7.84, 9.65], [8.76, 9.77], [7.75, 9.68], \
                          [7.66, 9.59], [7.66, 9.58], [8.11, 9.45], [7.58, 9.37], [7.58, 9.37], [7.84, 9.73], \
                          [7.66, 9.43], [7.58, 9.31], [7.75, 9.56], [7.75, 9.65], [10.00, 9.46]]

values                 = [28.84031503, 30.19951720, 21.87761624, 32.35936569, 69.18309709, \
                          41.68693835, 23.98832919, 26.30267992, 20.41737945, 15.84893192, \
                          15.13561248, 47.86300923, 17.37800829, 13.80384265, 26.30267992, \
                          41.68693835, 25.11886432]

err_up                 = [27.59456352, 23.57781845, 25.48222050, 28.17882126, 35.59670258, \
                          31.44904622, 20.29808721, 26.19820461, 27.62428920, 18.13001407, \
                          17.97749966, 31.61137203, 16.38523064, 16.39567456, 27.26081476, \
                          33.83441397, 26.62359854]

err_down               = [14.10184491, 13.24049853, 11.77137168, 15.06237348, 23.50348195, \
                          17.92571001, 10.99473016, 13.12516916, 11.74013331,  8.45645297, \
                           8.21730278, 19.03777503,  8.43351180,  7.49426920, 13.38658893, \
                          18.67621654, 12.92467583]

err_left               = [[0.20, 0.25], [0.19, 0.22], [0.12, 0.30], [0.14, 0.22], [0.34, 0.17], [0.29, 0.20], \
                          [0.23, 0.22], [0.25, 0.26], [0.65, 0.34], [0.20, 0.29], [0.21, 0.30], [0.15, 0.17], \
                          [0.30, 0.24], [0.23, 0.30], [0.22, 0.27], [0.25, 0.21], [0.27, 0.29]]

err_right              = [[0.54, 0.25], [0.60, 0.22], [0.52, 0.30], [0.75, 0.22], [0.52, 0.17], [0.42, 0.20], \
                          [0.23, 0.22], [0.54, 0.26], [0.20, 0.34], [0.61, 0.29], [0.46, 0.30], [0.34, 0.17], \
                          [0.12, 0.24], [0.47, 0.30], [0.46, 0.27], [0.42, 0.21], [0.46, 0.29]]

upper_lim              = False

lower_lim              = False

IRAC_detection_above_3sigma = [True, True, True, True, True, False, False, False, False,
                               False, False, False, False, False, False, False, False]
