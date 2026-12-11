dictionary_tag         = "Roberts-Borsani et al. 2022"

reference              = "Roberts-Borsani, Morishita, Treu, Leethochawalit, Trenti; ApJ 927, 236 (2022)"

url                    = "https://ui.adsabs.harvard.edu/abs/2022ApJ...927..236R/abstract"

description            = \
"""
Subset of 17 luminous z~8-10 galaxy candidates with Spitzer/IRAC coverage from the 31-candidate HST SuperBoRG pure-parallel search (~1267 arcmin2 across 288 sightlines).
NOTE: Unlike spectroscopic emission-line metallicities, these values are derived purely from broadband HST+IRAC Bagpipes SED fitting with a uniform [0, 1] Z_sun prior (median ~0.48 +/- 0.27 Z_sun, largely prior-dominated).
Tabulated linear metallicities Z/Z_sun (Table 7) are converted to 12+log(O/H) = 8.69 + log10(Z/Z_sun) assuming the Asplund et al. (2009) solar oxygen abundance, with asymmetric errors err_up = log10(1 + sigma_Z/Z) and err_down = -log10(1 - sigma_Z/Z). Photometric redshifts and 1-sigma uncertainties are taken from Table 8 and stellar masses from Table 7.
"""

data_structure         = "points" #grid or points

extracted              = False

ndim                   = 2

dimensions_descriptors = ["redshift", "log stellar mass [Msun]"]

axes                   = [[7.58, 9.62], [8.11, 9.69], [7.93, 9.47], [7.84, 9.65], [8.76, 9.77],
                          [7.75, 9.68], [7.66, 9.59], [7.66, 9.58], [8.11, 9.45], [7.58, 9.37],
                          [7.58, 9.37], [7.84, 9.73], [7.66, 9.43], [7.58, 9.31], [7.75, 9.56],
                          [7.75, 9.65], [10.0, 9.46]]

values                 = [8.35275783, 8.38897, 8.33345268, 8.38019608, 8.46815125,
                          8.43818803, 8.31324929, 8.45342799, 8.40600334, 8.34321251,
                          8.37124124, 8.43036269, 8.23406804, 8.33345268, 8.39757018,
                          8.43036269, 8.40600334]

err_up                 = [0.19457466, 0.17026172, 0.21387982, 0.19629465, 0.14612804,
                          0.16562583, 0.2155998, 0.16085129, 0.18162375, 0.21011035,
                          0.20524949, 0.1627273, 0.26884531, 0.21987018, 0.18452443,
                          0.17345116, 0.19248168]

err_down               = [0.36172784, 0.28399666, 0.43933269, 0.36797679, 0.22184875,
                          0.27106677, 0.44715803, 0.25827802, 0.31806333, 0.42276359,
                          0.40248764, 0.26324143, 0.84509804, 0.46736142, 0.32735893,
                          0.29320466, 0.35427551]

err_left               = [[0.2, 0.25], [0.19, 0.22], [0.12, 0.3], [0.14, 0.22], [0.34, 0.17],
                          [0.29, 0.2], [0.23, 0.22], [0.25, 0.26], [0.65, 0.34], [0.2, 0.29],
                          [0.21, 0.3], [0.15, 0.17], [0.3, 0.24], [0.23, 0.3], [0.22, 0.27],
                          [0.25, 0.21], [0.27, 0.29]]

err_right              = [[0.54, 0.25], [0.6, 0.22], [0.52, 0.3], [0.75, 0.22], [0.52, 0.17],
                          [0.42, 0.2], [0.23, 0.22], [0.54, 0.26], [0.2, 0.34], [0.61, 0.29],
                          [0.46, 0.3], [0.34, 0.17], [0.12, 0.24], [0.47, 0.3], [0.46, 0.27],
                          [0.42, 0.21], [0.46, 0.29]]

upper_lim              = False

lower_lim              = False

IRAC_detection_above_3sigma = [True, True, True, True, True, False, False, False, False,
                               False, False, False, False, False, False, False, False]

individual_redshifts   = [7.58, 8.11, 7.93, 7.84, 8.76, 7.75, 7.66, 7.66, 8.11,
                          7.58, 7.58, 7.84, 7.66, 7.58, 7.75, 7.75, 10.0]

galaxy_id              = ['0925+1360_899', '0956+2848_986', '1033+5051_164', '2203+1851_1071',
                          '1607+1332_996', '0830+6555_244', '0853+0310_112', '0948+5757_697',
                          '1017-2052_310', '1104+2813_447', '1218+3008_638', '1437+5043_1241',
                          '0104+0021_339', '2134-0708_2928', '0859+4114_138', '0859+4114_718',
                          '1459+7146_344']
