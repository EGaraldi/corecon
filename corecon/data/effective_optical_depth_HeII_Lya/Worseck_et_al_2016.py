dictionary_tag         = "Worseck et al. 2016"

reference              = "Worseck, Prochaska, Hennawi, McQuinn; ApJ. 825, 144 (2016)"

url                    = "https://iopscience.iop.org/article/10.3847/0004-637X/825/2/144"

description            = \
"""
Measurements in 17 UV-transmitting QSOs observed with HST (Table 5, Delta z = 0.04 bins).
err_up and err_down store the statistical 1-sigma errors from Table 5 (0.0 for the 16 1-sigma sensitivity lower limits); the separate systematic error column from Table 5 is provided in err_up_systematic and err_down_systematic.
"""

data_structure         = "grid" #grid or points

extracted              = False

ndim                   = 1

dimensions_descriptors = ["redshift"]

axes                   = [2.32, 2.44, 2.48, 2.52, 2.56, 2.60, 2.64, 2.68, 2.72, 2.76, 2.68,
                          2.72, 2.76, 2.80, 2.32, 2.44, 2.48, 2.52, 2.56, 2.60, 2.64, 2.68,
                          2.72, 2.76, 2.80, 2.84, 2.68, 2.72, 2.76, 2.80, 2.68, 2.72, 2.76,
                          2.68, 2.72, 2.76, 2.80, 2.84, 2.88, 2.80, 2.84, 2.88, 2.92, 2.68,
                          2.72, 2.76, 2.80, 2.84, 2.88, 2.92, 2.72, 2.76, 2.80, 2.88, 2.92,
                          2.68, 2.72, 2.76, 2.80, 2.84, 2.88, 3.08, 2.80, 2.84, 2.88, 2.92,
                          3.08, 3.12, 2.72, 2.76, 2.80, 2.84, 2.88, 3.08, 3.16, 3.20, 2.84,
                          2.88, 3.12, 3.16, 2.84, 2.88, 3.36, 3.40, 3.40, 3.44, 3.48, 2.80,
                          2.68, 3.16, 3.12, 3.24, 3.20, 3.24, 3.36, 3.12, 3.16, 3.20, 3.36,
                          3.40, 3.44, 3.20, 3.36]

values                 = [1.52, 1.43, 1.20, 1.23, 1.79, 1.78, 1.33, 1.83, 2.49, 2.78, 1.67,
                          1.95, 1.52, 2.53, 1.08, 1.51, 1.21, 1.32, 1.60, 1.25, 1.48, 1.88,
                          1.80, 5.05, 1.93, 3.42, 1.95, 1.87, 2.53, 1.96, 2.12, 1.37, 1.80,
                          1.48, 1.96, 2.31, 2.13, 1.94, 2.51, 2.54, 2.34, 3.42, 2.10, 3.03,
                          1.89, 1.58, 2.37, 2.63, 1.92, 2.50, 2.54, 3.94, 2.98, 3.89, 2.27,
                          1.82, 1.94, 2.25, 3.78, 2.33, 3.09, 3.04, 2.07, 2.06, 4.69, 4.17,
                          5.11, 5.38, 2.14, 2.89, 2.03, 2.78, 4.46, 3.42, 3.11, 4.28, 2.89,
                          2.76, 3.41, 3.11, 3.13, 2.52, 5.17, 4.55, 4.31, 2.41, 3.59, 4.48,
                          3.39, 5.51, 5.38, 5.43, 5.27, 5.39, 5.39, 5.56, 5.56, 5.54, 5.59,
                          5.68, 5.57, 5.26, 4.88]

err_up                 = [0.60, 0.22, 0.21, 0.21, 0.16, 0.08, 0.04, 0.26, 0.26, 0.23, 0.14,
                          0.10, 0.06, 0.11, 0.14, 0.10, 0.09, 0.09, 0.07, 0.03, 0.03, 0.02,
                          0.02, 0.07, 0.01, 0.01, 0.37, 0.22, 0.22, 0.13, 0.37, 0.16, 0.12,
                          0.29, 0.23, 0.24, 0.19, 0.14, 0.21, 0.30, 0.14, 0.47, 0.13, 0.42,
                          0.10, 0.06, 0.09, 0.10, 0.06, 0.09, 0.32, 1.06, 0.35, 1.05, 0.24,
                          0.24, 0.18, 0.14, 0.61, 0.13, 0.25, 0.21, 0.18, 0.12, 1.25, 0.72,
                          1.22, 1.32, 0.24, 0.22, 0.13, 0.17, 1.13, 0.22, 0.21, 0.49, 0.15,
                          0.13, 0.20, 0.17, 0.16, 0.10, 0.90, 0.44, 0.86, 0.15, 0.58, 0.00,
                          0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00,
                          0.00, 0.00, 0.00, 0.00]

err_down               = [0.40, 0.21, 0.18, 0.18, 0.17, 0.09, 0.04, 0.23, 0.20, 0.19, 0.13,
                          0.10, 0.06, 0.11, 0.13, 0.10, 0.09, 0.10, 0.07, 0.04, 0.02, 0.03,
                          0.02, 0.09, 0.01, 0.03, 0.31, 0.15, 0.21, 0.13, 0.32, 0.11, 0.15,
                          0.25, 0.20, 0.19, 0.15, 0.13, 0.18, 0.20, 0.13, 0.26, 0.10, 0.32,
                          0.08, 0.06, 0.08, 0.09, 0.06, 0.09, 0.27, 0.58, 0.26, 0.57, 0.21,
                          0.21, 0.12, 0.15, 0.37, 0.13, 0.21, 0.19, 0.15, 0.11, 0.74, 0.44,
                          0.63, 0.73, 0.15, 0.23, 0.10, 0.17, 0.42, 0.23, 0.15, 0.36, 0.13,
                          0.12, 0.18, 0.15, 0.15, 0.09, 0.49, 0.31, 0.51, 0.14, 0.35, 0.00,
                          0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00,
                          0.00, 0.00, 0.00, 0.00]

err_up_systematic      = [0.00, 0.01, 0.00, 0.00, 0.02, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00,
                          0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00,
                          0.00, 0.02, 0.00, 0.01, 0.01, 0.00, 0.03, 0.01, 0.04, 0.00, 0.03,
                          0.02, 0.02, 0.01, 0.00, 0.01, 0.02, 0.00, 0.00, 0.00, 0.00, 0.00,
                          0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.03, 0.37, 0.00, 0.26, 0.00,
                          0.01, 0.00, 0.01, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00,
                          0.00, 0.00, 0.00, 0.04, 0.00, 0.02, 0.00, 0.03, 0.00, 0.03, 0.01,
                          0.01, 0.02, 0.00, 0.00, 0.00, 0.30, 0.07, 0.17, 0.00, 0.00, 0.00,
                          0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00,
                          0.00, 0.00, 0.00, 0.00]

err_down_systematic    = [0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00,
                          0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00,
                          0.00, 0.00, 0.00, 0.00, 0.00, 0.01, 0.00, 0.00, 0.00, 0.01, 0.00,
                          0.00, 0.00, 0.01, 0.01, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00,
                          0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00,
                          0.00, 0.02, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00,
                          0.00, 0.00, 0.02, 0.00, 0.00, 0.00, 0.05, 0.00, 0.00, 0.00, 0.00,
                          0.00, 0.00, 0.00, 0.00, 0.00, 0.04, 0.03, 0.00, 0.00, 0.00, 0.00,
                          0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00,
                          0.00, 0.00, 0.00, 0.00]

err_up2                = None

err_down2              = None

upper_lim              = [False, False, False, False, False, False, False, False, False,
                          False, False, False, False, False, False, False, False, False,
                          False, False, False, False, False, False, False, False, False,
                          False, False, False, False, False, False, False, False, False,
                          False, False, False, False, False, False, False, False, False,
                          False, False, False, False, False, False, False, False, False,
                          False, False, False, False, False, False, False, False, False,
                          False, False, False, False, False, False, False, False, False,
                          False, False, False, False, False, False, False, False, False,
                          False, False, False, False, False, False, False, False, False,
                          False, False, False, False, False, False, False, False, False,
                          False, False, False, False]

lower_lim              = [False, False, False, False, False, False, False, False, False,
                          False, False, False, False, False, False, False, False, False,
                          False, False, False, False, False, False, False, False, False,
                          False, False, False, False, False, False, False, False, False,
                          False, False, False, False, False, False, False, False, False,
                          False, False, False, False, False, False, False, False, False,
                          False, False, False, False, False, False, False, False, False,
                          False, False, False, False, False, False, False, False, False,
                          False, False, False, False, False, False, False, False, False,
                          False, False, False, False, False, False, True, True, True,
                          True, True, True, True, True, True, True, True, True,
                          True, True, True, True]
