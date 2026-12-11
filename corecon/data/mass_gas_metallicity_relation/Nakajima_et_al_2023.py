dictionary_tag         = "Nakajima et al. 2023"

reference              = "Nakajima, Ouchi, Isobe, Harikane, Zhang, et al.; ApJS 269, 33 (2023)"

url                    = "https://ui.adsabs.harvard.edu/abs/2023ApJS..269...33N/abstract"

description            = \
"""
Full Table 1 catalog of 183 galaxies (146 with O/H measurements loaded by CoReCon) identified in the ERO, GLASS, and CEERS programs on JWST.
NOTE: The paper's 135-galaxy MZR sample excludes the 10 broad-line AGN flagged by broad_line_AGN=True (which have uncertain AGN continuum contributions to stellar mass) and 1 object without a stellar mass estimate (CEERS_01115, axes[:,1]=np.nan); 2 loaded galaxies (GLASS_80029 at z=3.951 and CEERS_11624 at z=3.796) lie slightly below z=4.
photometry_flag gives Table 1 Flag P (1 = NIRCam SED mass and Hbeta SFR; 0 = HST UV-based mass and SFR).
"""

data_structure         = "points" #grid or points

extracted              = False

ndim                   = 2

dimensions_descriptors = ["redshift", "log stellar mass [Msun]"]

axes                   = [[8.496, 7.6], [6.378, 8.55], [7.665, 8.77], [5.275, 9.45], [7.66, 7.78], [7.881, 8.16], [7.874, 9.15], [7.877, 8.27],
       [7.879, 8.38], [7.286, 8.51], [6.229, 8.23], [5.772, 9.09], [5.763, 9.22], [5.331, np.nan], [5.133, 8.87], [4.797, 7.42],
       [4.584, 9.12], [4.02, 9.4], [4.015, 8.11], [3.951, 8.5], [8.005, 8.61], [8.873, 8.01], [7.104, 7.94], [6.212, 6.11],
       [5.27, 8.72], [5.668, 7.23], [6.105, 7.83], [5.641, 8.41], [6.051, 7.34], [5.513, 9.03], [6.618, 7.6], [6.005, 8.45],
       [5.766, 9.35], [7.029, 7.61], [7.179, 7.45], [7.179, 7.82], [5.664, 8.48], [7.115, 8.72], [7.064, 8.25], [5.668, 9.03],
       [6.695, 7.46], [6.059, 9.1], [6.055, 8.06], [5.273, 8.76], [5.804, 7.66], [5.666, 9.03], [7.752, 8.44], [7.549, 8.7],
       [7.471, 9.39], [4.899, 8.76], [6.961, 9.42], [6.934, 9.34], [5.626, 9.3], [6.257, 8.54], [7.167, 7.58], [4.243, 8.13],
       [8.681, 10.12], [7.779, 8.76], [8.714, 8.54], [7.825, 8.12], [8.612, 8.8], [7.197, 8.38], [6.794, 8.63], [6.19, 8.91],
       [6.994, 8.75], [6.3, np.nan], [6.957, 9.41], [6.93, 8.71], [8.179, 8.65], [6.566, 8.67], [7.451, 8.98], [4.997, 9.38],
       [4.897, 8.81], [4.637, 9.61], [4.48, 8.91], [4.482, 8.62], [5.152, 8.45], [4.88, 8.56], [4.999, 8.89], [5.007, 8.53],
       [5.503, 8.96], [5.504, 8.39], [4.307, 9.05], [4.999, 9.17], [4.548, 8.74], [4.283, 9.14], [4.492, 8.45], [5.375, 8.92],
       [5.262, 8.91], [5.296, 9.11], [4.481, 9.15], [4.756, 9.24], [4.471, 8.8], [5.274, 8.87], [4.631, 8.58], [4.631, 8.85],
       [6.108, 9.29], [4.588, 8.93], [5.036, 8.85], [4.888, 8.72], [4.192, 8.51], [6.204, 8.7], [4.792, 9.03], [4.631, 9.11],
       [4.637, 8.81], [5.303, 8.58], [4.638, 8.55], [5.076, 9.9], [4.382, 8.85], [4.61, 8.56], [4.488, 9.79], [5.206, 9.54],
       [5.872, 9.07], [5.038, 9.54], [5.078, 8.83], [4.581, 8.74], [4.641, 9.54], [4.56, 8.59], [5.452, 8.87], [5.104, 8.81],
       [4.547, 9.0], [4.474, 8.9], [5.104, 8.67], [4.608, 8.46], [4.809, 8.97], [4.645, 8.7], [4.645, 8.97], [5.28, 8.64],
       [5.289, 9.51], [4.897, 9.01], [5.658, 8.94], [5.308, 8.47], [5.322, 9.67], [5.251, 8.53], [4.642, 8.89], [4.673, 8.63],
       [5.065, 8.9], [5.261, 9.05], [4.18, 9.8], [4.482, 9.48], [4.105, 8.8], [5.072, 9.87], [3.796, 8.52], [4.269, 8.81],
       [3.887, 9.0], [4.158, 8.92], [4.192, 8.74], [4.471, 8.78], [6.142, 9.51], [5.15, 8.41], [5.268, 8.21], [8.637, 8.94],
       [7.487, 8.13], [7.483, 8.19], [7.174, 9.0], [7.477, 8.5], [7.509, 8.34], [5.428, 8.4], [5.45, 8.26], [6.542, 8.17],
       [6.545, 8.16], [5.674, 8.44], [5.93, 7.6], [5.861, 8.14], [5.3, 7.94], [5.433, 8.67], [5.427, 8.25], [6.738, 8.36],
       [6.086, 8.16], [6.272, 8.0], [4.324, 8.33], [5.156, 8.43], [4.707, 8.47], [4.986, 8.36], [4.554, 8.47], [4.824, 7.32],
       [4.249, 7.46], [5.736, 7.7], [5.288, 8.63], [4.307, 8.23], [4.556, 7.99], [4.493, 8.3], [4.995, 7.76]]

err_right = [[0, 0.63], [0, 0.18], [0, 0.08], [0, 0.08], [0, 0.29], [0, 0.27], [0, 0.55], [0, 0.38],
       [0, 0.43], [0, 0.3], [0, 0.49], [0, 0.39], [0, 0.16], [0, np.nan], [0, 0.29], [0, 0.7],
       [0, 0.03], [0, 0.33], [0, 0.41], [0, 0.22], [0, 0.48], [0, 0.23], [0, 0.28], [0, 0.35],
       [0, 0.09], [0, 0.06], [0, 0.64], [0, 0.17], [0, 0.31], [0, 0.11], [0, 0.54], [0, 0.53],
       [0, 0.27], [0, 0.81], [0, 0.4], [0, 0.32], [0, 0.21], [0, 0.28], [0, 0.07], [0, 0.58],
       [0, 0.56], [0, 0.1], [0, 0.06], [0, 0.41], [0, 0.73], [0, 0.05], [0, np.nan], [0, np.nan],
       [0, 0.17], [0, 1.09], [0, 0.18], [0, 0.17], [0, 0.05], [0, 0.24], [0, 0.23], [0, 0.54],
       [0, 0.12], [0, 0.33], [0, np.nan], [0, 0.34], [0, 0.33], [0, 0.12], [0, np.nan], [0, np.nan],
       [0, np.nan], [0, np.nan], [0, 0.17], [0, np.nan], [0, 0.33], [0, np.nan], [0, np.nan], [0, 1.12],
       [0, 0.05], [0, 1.13], [0, 0.18], [0, 0.88], [0, np.nan], [0, 0.05], [0, 0.14], [0, 0.05],
       [0, np.nan], [0, 0.05], [0, 0.08], [0, 0.18], [0, np.nan], [0, 0.9], [0, 0.17], [0, np.nan],
       [0, np.nan], [0, 1.11], [0, 0.9], [0, 0.2], [0, 0.89], [0, 0.48], [0, np.nan], [0, np.nan],
       [0, 0.86], [0, 0.24], [0, 1.09], [0, np.nan], [0, np.nan], [0, 0.83], [0, 1.1], [0, 1.1],
       [0, 1.09], [0, np.nan], [0, np.nan], [0, 1.15], [0, 0.89], [0, np.nan], [0, 0.92], [0, 0.16],
       [0, 0.84], [0, 1.13], [0, 1.09], [0, np.nan], [0, 1.13], [0, 1.08], [0, 0.22], [0, 1.09],
       [0, 1.1], [0, 0.89], [0, 0.64], [0, 0.29], [0, 0.24], [0, np.nan], [0, 1.1], [0, 0.38],
       [0, 1.13], [0, np.nan], [0, np.nan], [0, np.nan], [0, 0.35], [0, 0.42], [0, 0.55], [0, np.nan],
       [0, 1.09], [0, np.nan], [0, 0.92], [0, 0.08], [0, 0.88], [0, 0.22], [0, 0.08], [0, 0.88],
       [0, 0.89], [0, 0.89], [0, 0.89], [0, 0.89], [0, 0.86], [0, 0.12], [0, 0.28], [0, 0.08],
       [0, 0.19], [0, 0.05], [0, 0.07], [0, 0.05], [0, 0.05], [0, 0.06], [0, 0.06], [0, 0.3],
       [0, 0.29], [0, 0.05], [0, 0.05], [0, 0.1], [0, 0.05], [0, 0.19], [0, 0.13], [0, 0.15],
       [0, 0.07], [0, 0.13], [0, 0.27], [0, 0.05], [0, 0.05], [0, 0.85], [0, 0.05], [0, 0.09],
       [0, 0.26], [0, 0.36], [0, 0.05], [0, 0.08], [0, 0.05], [0, 0.34], [0, 0.05]]

err_left = [[0, 0.51], [0, 1.03], [0, 0.01], [0, 0.68], [0, 0.03], [0, 0.07], [0, 0.0], [0, 0.04],
       [0, 0.13], [0, 0.22], [0, 0.15], [0, 0.09], [0, 0.27], [0, np.nan], [0, 0.08], [0, 0.04],
       [0, 0.33], [0, 0.1], [0, 0.22], [0, 0.49], [0, 0.43], [0, 0.05], [0, 0.42], [0, 0.05],
       [0, 0.22], [0, 0.05], [0, 0.07], [0, 0.26], [0, 0.17], [0, 0.12], [0, 0.29], [0, 0.06],
       [0, 0.09], [0, 0.28], [0, 0.05], [0, 0.05], [0, 0.36], [0, 0.4], [0, 0.1], [0, 0.11],
       [0, 0.23], [0, 0.51], [0, 0.06], [0, 0.23], [0, 0.05], [0, 0.18], [0, np.nan], [0, np.nan],
       [0, 0.17], [0, 1.09], [0, 0.18], [0, 0.17], [0, 0.14], [0, 0.66], [0, 0.06], [0, 0.05],
       [0, 0.11], [0, 0.33], [0, np.nan], [0, 0.05], [0, 0.33], [0, 0.05], [0, np.nan], [0, np.nan],
       [0, np.nan], [0, np.nan], [0, 0.17], [0, np.nan], [0, 0.33], [0, np.nan], [0, np.nan], [0, 1.12],
       [0, 0.05], [0, 1.13], [0, 0.18], [0, 0.88], [0, np.nan], [0, 0.05], [0, 0.07], [0, 0.05],
       [0, np.nan], [0, 0.05], [0, 0.32], [0, 0.06], [0, np.nan], [0, 0.9], [0, 0.05], [0, np.nan],
       [0, np.nan], [0, 1.11], [0, 0.9], [0, 0.05], [0, 0.89], [0, 0.14], [0, np.nan], [0, np.nan],
       [0, 0.86], [0, 0.05], [0, 1.09], [0, np.nan], [0, np.nan], [0, 0.83], [0, 1.1], [0, 1.1],
       [0, 1.09], [0, np.nan], [0, np.nan], [0, 1.15], [0, 0.89], [0, np.nan], [0, 0.92], [0, 0.05],
       [0, 0.84], [0, 1.13], [0, 1.09], [0, np.nan], [0, 1.13], [0, 1.08], [0, 0.09], [0, 1.09],
       [0, 1.1], [0, 0.89], [0, 0.24], [0, 0.06], [0, 0.64], [0, np.nan], [0, 1.1], [0, 0.3],
       [0, 1.13], [0, np.nan], [0, np.nan], [0, np.nan], [0, 0.58], [0, 0.05], [0, 0.19], [0, np.nan],
       [0, 1.09], [0, np.nan], [0, 0.92], [0, 0.05], [0, 0.88], [0, 0.07], [0, 0.05], [0, 0.88],
       [0, 0.89], [0, 0.89], [0, 0.89], [0, 0.89], [0, 0.86], [0, 0.05], [0, 0.25], [0, 0.14],
       [0, 0.56], [0, 0.05], [0, 0.4], [0, 0.05], [0, 0.05], [0, 0.05], [0, 0.05], [0, 0.12],
       [0, 0.28], [0, 0.23], [0, 0.05], [0, 0.05], [0, 0.05], [0, 0.09], [0, 0.05], [0, 0.05],
       [0, 0.07], [0, 0.05], [0, 0.07], [0, 0.25], [0, 0.36], [0, 0.49], [0, 0.05], [0, 0.05],
       [0, 0.05], [0, 0.08], [0, 0.05], [0, 0.14], [0, 0.05], [0, 0.09], [0, 0.05]]

axes_upper_lim = [[False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, np.nan], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, True], [False, True],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, True], [False, False], [False, False], [False, False], [False, True], [False, True],
       [False, True], [False, np.nan], [False, False], [False, True], [False, False], [False, True], [False, True], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, True], [False, False], [False, False], [False, False],
       [False, True], [False, False], [False, False], [False, False], [False, True], [False, False], [False, False], [False, True],
       [False, True], [False, False], [False, False], [False, False], [False, False], [False, False], [False, True], [False, True],
       [False, False], [False, False], [False, False], [False, True], [False, True], [False, False], [False, False], [False, False],
       [False, False], [False, True], [False, True], [False, False], [False, False], [False, True], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, True], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, True], [False, False], [False, False],
       [False, False], [False, True], [False, True], [False, True], [False, False], [False, False], [False, False], [False, True],
       [False, False], [False, True], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False]]

axes_lower_lim = [[False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, np.nan], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, np.nan], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False],
       [False, False], [False, False], [False, False], [False, False], [False, False], [False, False], [False, False]]

values                 = [7.26, 7.82, 8.35, 8.4, 7.59, np.nan, 8.31, 7.64, np.nan, 7.87, 8.17, 8.1, 8.11, np.nan, np.nan, 7.8, 7.7, 8.15, 7.95, 8.16, 7.8, np.nan, np.nan,
       np.nan, 7.95, 7.32, 7.93, np.nan, 7.48, 7.79, 7.97, 7.87, 8.11, 7.71, 7.71, 7.47, 8.41, np.nan, np.nan, 7.93, 7.2, 7.82, 7.88, 8.18, 7.88,
       8.57, np.nan, 8.0, 7.87, 7.92, np.nan, 7.87, 8.29, 7.98, 7.92, 7.96, 8.04, 7.61, 7.64, 7.83, 8.19, 7.84, np.nan, 7.99, 7.97, 7.62, 7.98,
       7.91, 7.82, 8.26, 7.99, 8.01, 7.96, np.nan, 7.55, 7.67, 7.98, 8.12, 7.98, 7.61, np.nan, 8.06, 8.34, 7.9, 8.31, 7.87, 8.11, 7.92, 7.97,
       8.21, 7.97, 8.22, 7.69, 8.25, 7.95, 7.75, 7.87, 7.99, 7.61, 7.96, 7.69, 7.62, np.nan, 8.12, 7.98, 7.54, 7.9, np.nan, 7.75, 7.76, 8.05,
       np.nan, 8.29, 7.67, 7.79, 7.96, 8.62, 7.82, 8.27, 7.97, 7.45, 7.99, 7.97, 7.98, 7.99, np.nan, 7.92, 7.91, 7.79, np.nan, 7.97, 8.12, 8.45,
       7.51, np.nan, 8.1, 8.2, 8.04, 7.88, 7.97, np.nan, np.nan, 8.05, 7.99, np.nan, np.nan, 7.97, np.nan, np.nan, np.nan, np.nan, 7.64, 7.67, 7.46, 7.61,
       8.1, np.nan, 7.97, 7.69, 8.23, 8.19, 7.73, 7.8, 8.12, 7.96, np.nan, np.nan, 7.88, 8.08, 7.65, 8.14, 7.98, 8.25, np.nan, np.nan, 7.22, 7.14,
       np.nan, 7.82, np.nan, 7.18, np.nan, 7.97]

err_up = [0.15, 0.12, 0.11, 0.15, 0.08, np.nan, 0.24, 0.23, np.nan, 0.12, 0.23, 0.16, 0.15, np.nan, np.nan, 0.19, 0.09, 0.23, 0.06, 0.23, 0.31, np.nan,
       np.nan, np.nan, 0.32, 0.15, 0.19, np.nan, 0.22, 0.29, 0.27, 0.14, 0.18, 0.36, 0.37, 0.3, 0.19, np.nan, np.nan, 0.19, 0.19, 0.19, 0.28, 0.23,
       0.22, 0.3, np.nan, 0.24, 0.14, 0.19, np.nan, 0.17, 0.24, 0.16, 0.37, 0.16, 0.17, 0.22, 0.18, 0.2, 0.25, 0.25, np.nan, 0.15, 0.28, 0.15,
       0.26, 0.16, 0.16, 0.18, 0.24, 0.23, 0.29, np.nan, 0.29, 0.2, 0.26, 0.15, 0.14, 0.28, np.nan, 0.24, 0.19, 0.15, 0.26, 0.2, 0.25, 0.2,
       0.27, 0.26, 0.28, 0.22, 0.18, 0.23, 0.34, 0.15, 0.15, 0.15, 0.18, 0.19, 0.27, 0.15, np.nan, 0.26, 0.26, 0.22, 0.28, np.nan, 0.2, 0.16,
       0.19, np.nan, 0.21, 0.18, 0.15, 0.31, 0.19, 0.14, 0.24, 0.28, 0.2, 0.24, 0.27, 0.26, 0.15, np.nan, 0.25, 0.3, 0.15, np.nan, 0.27, 0.28,
       0.28, 0.16, np.nan, 0.24, 0.25, 0.23, 0.15, 0.27, np.nan, np.nan, 0.24, 0.24, np.nan, np.nan, 0.29, np.nan, np.nan, np.nan, np.nan, 0.28, 0.42, 0.25,
       0.3, 0.25, np.nan, 0.27, 0.39, 0.23, 0.23, 0.35, 0.3, 0.26, 0.29, np.nan, np.nan, 0.15, 0.21, 0.22, 0.24, 0.26, 0.24, np.nan, np.nan, 0.21,
       0.27, np.nan, 0.27, np.nan, 0.25, np.nan, 0.28]

err_down = [0.13, 0.09, 0.08, 0.15, 0.08, np.nan, 0.2, 0.19, np.nan, 0.1, 0.23, 0.15, 0.15, np.nan, np.nan, 0.18, 0.08, 0.23, 0.05, 0.23, 0.44, np.nan,
       np.nan, np.nan, 0.32, 0.15, 0.19, np.nan, 0.21, 0.28, 0.27, 0.14, 0.17, 0.28, 0.29, 0.29, 0.17, np.nan, np.nan, 0.19, 0.2, 0.19, 0.27, 0.23,
       0.22, 0.23, np.nan, 0.24, 0.15, 0.24, np.nan, 0.18, 0.22, 0.18, 0.37, 0.17, 0.17, 0.23, 0.2, 0.15, 0.24, 0.28, np.nan, 0.15, 0.28, 0.16,
       0.26, 0.17, 0.16, 0.17, 0.24, 0.2, 0.29, np.nan, 0.28, 0.23, 0.26, 0.37, 0.14, 0.26, np.nan, 0.24, 0.17, 0.16, 0.21, 0.24, 0.21, 0.21,
       0.27, 0.25, 0.28, 0.19, 0.2, 0.22, 0.34, 0.15, 0.15, 0.15, 0.15, 0.21, 0.28, 0.15, np.nan, 0.26, 0.26, 0.28, 0.28, np.nan, 0.23, 0.16,
       0.19, np.nan, 0.19, 0.21, 0.15, 0.31, 0.18, 0.14, 0.24, 0.28, 0.23, 0.24, 0.27, 0.26, 0.15, np.nan, 0.27, 0.21, 0.15, np.nan, 0.27, 0.26,
       0.22, 0.16, np.nan, 0.22, 0.21, 0.22, 0.15, 0.27, np.nan, np.nan, 0.24, 0.24, np.nan, np.nan, 0.29, np.nan, np.nan, np.nan, np.nan, 0.25, 0.31, 0.25,
       0.31, 0.25, np.nan, 0.27, 0.22, 0.23, 0.23, 0.26, 0.37, 0.26, 0.29, np.nan, np.nan, 0.16, 0.19, 0.2, 0.24, 0.26, 0.24, np.nan, np.nan, 0.23,
       0.28, np.nan, 0.33, np.nan, 0.25, np.nan, 0.28]

upper_lim = [False, False, False, False, False, np.nan, False, False, np.nan, False, False, False, False, np.nan, np.nan, False, False, False, False, False,
       False, np.nan, np.nan, np.nan, False, False, False, np.nan, False, False, False, False, False, False, False, False, False, np.nan, np.nan, False,
       False, False, False, False, False, False, np.nan, False, False, False, np.nan, False, False, False, False, False, False, False,
       False, False, False, False, np.nan, False, False, False, False, False, False, False, False, False, False, np.nan, False, False,
       False, False, False, False, np.nan, False, False, False, False, False, False, False, False, False, False, False, False, False,
       False, False, False, False, False, False, False, False, np.nan, False, False, False, False, np.nan, False, False, False, np.nan, False,
       False, False, False, False, False, False, False, False, False, False, False, False, np.nan, False, False, False, np.nan, False, False,
       False, False, np.nan, False, False, False, False, False, np.nan, np.nan, False, False, np.nan, np.nan, False, np.nan, np.nan, np.nan, np.nan, False,
       False, False, False, False, np.nan, False, False, False, False, False, False, False, False, np.nan, np.nan, False, False, False, False,
       False, False, np.nan, np.nan, False, False, np.nan, False, np.nan, False, np.nan, False]

lower_lim = [False, False, False, False, False, np.nan, False, False, np.nan, False, False, False, False, np.nan, np.nan, False, False, False, False, False,
       False, np.nan, np.nan, np.nan, False, False, False, np.nan, False, False, False, False, False, False, False, False, False, np.nan, np.nan, False,
       False, False, False, False, False, False, np.nan, False, False, False, np.nan, False, False, False, False, False, False, False,
       False, False, False, False, np.nan, False, False, False, False, False, False, False, False, False, False, np.nan, False, False,
       False, False, False, False, np.nan, False, False, False, False, False, False, False, False, False, False, False, False, False,
       False, False, False, False, False, False, False, False, np.nan, False, False, False, False, np.nan, False, False, False, np.nan, False,
       False, False, False, False, False, False, False, False, False, False, False, False, np.nan, False, False, False, np.nan, False, False,
       False, False, np.nan, False, False, False, False, False, np.nan, np.nan, False, False, np.nan, np.nan, False, np.nan, np.nan, np.nan, np.nan, False,
       False, False, False, False, np.nan, False, False, False, False, False, False, False, False, np.nan, np.nan, False, False, False, False,
       False, False, np.nan, np.nan, False, False, np.nan, False, np.nan, False, np.nan, False]

MUV = [-17.95, -18.94, -20.33, -19.63, -20.07, -20.36, -20.29, -20.69, -20.06, -21.44, -19.71, -20.12, -19.91, np.nan, -19.44, -17.77,
       -19.2, -20.43, -18.94, -18.92, -18.76, -20.31, -19.38, -15.87, -19.04, -18.7, -19.79, -18.26, -18.55, -18.54, -18.48, -21.23,
       -20.3, -18.55, -19.28, -20.2, -16.89, -20.1, -19.89, -20.86, -18.35, -19.98, -19.57, -19.55, -18.05, -16.71, -20.42, -20.93,
       -21.6, -19.74, -21.65, -21.49, -17.82, -18.84, -19.57, -20.64, -22.44, -21.06, -20.61, -20.73, -21.14, -19.24, -20.09, -20.31,
       -20.32, np.nan, -21.64, -20.24, -20.83, -20.15, -20.78, -20.98, -20.68, -21.44, -19.61, -19.5, -19.12, -20.12, -20.86, -19.94,
       -20.41, -19.69, -19.73, -21.48, -19.7, -20.46, -19.52, -20.06, -20.04, -20.44, -20.47, -21.18, -19.84, -19.72, -19.37, -19.92,
       -21.07, -20.02, -19.91, -19.65, -19.3, -19.91, -20.28, -20.45, -19.84, -19.37, -19.33, -22.01, -19.93, -19.35, -21.66, -22.0,
       -20.64, -21.29, -19.88, -19.7, -21.3, -19.4, -20.57, -19.83, -20.22, -20.02, -20.71, -20.0, -20.29, -19.62, -20.16, -20.03,
       -21.24, -20.24, -20.39, -19.16, -18.02, -19.5, -20.94, -19.47, -20.03, -20.32, -21.69, -22.29, -19.84, -22.74, -20.34, -19.86,
       -20.2, -20.05, -19.71, -19.8, -21.52, -19.69, -18.21, -19.11, -17.92, -19.27, -18.09, -20.05, -19.66, -19.7, -19.13, -18.54,
       -17.85, -17.88, -17.72, -19.04, -18.63, -18.28, -19.28, -19.61, -19.04, -18.3, -18.85, -18.0, -18.49, -19.34, -19.79, -16.98,
       -17.28, -18.43, -20.16, -18.77, -18.63, -17.49, -18.08]

err_up_MUV = [0.23, 0.34, 0.0, 0.0, 0.08, 0.16, 0.5, 0.1, 0.45, 0.34, 1.01, 1.36, 0.64, np.nan, 0.65, 1.01, 0.1, 1.86, 0.08, 1.0, 1.02, 0.35, 0.13,
       0.15, 0.4, 0.04, 0.19, 0.63, 0.03, 0.34, 0.81, 0.17, 0.69, 0.11, 0.08, 0.05, 0.98, 0.51, 0.38, 1.32, 0.7, 0.17, 0.18, 0.93, 0.53,
       0.31, np.nan, np.nan, 0.11, 0.2, 0.17, 0.12, 0.33, 0.24, 0.06, 0.09, 0.45, 0.17, np.nan, 0.12, 0.14, 0.18, np.nan, np.nan, np.nan, np.nan, 0.14,
       np.nan, 0.19, np.nan, np.nan, 0.11, 0.04, 0.07, 0.27, 0.18, np.nan, 0.04, 0.12, 0.11, np.nan, 0.05, 0.32, 0.07, np.nan, 0.13, 0.18, np.nan, np.nan,
       0.21, 0.14, 0.32, 0.19, 1.81, np.nan, np.nan, 0.16, 0.46, 0.18, np.nan, np.nan, 0.13, 0.14, 0.13, 0.2, np.nan, np.nan, 0.06, 0.13, np.nan, 0.07,
       0.28, 0.11, 0.12, 0.18, np.nan, 0.1, 0.2, 0.26, 0.16, 0.12, 0.18, 0.38, 0.43, 0.33, np.nan, 0.18, 0.45, 0.11, np.nan, np.nan, np.nan, 0.66,
       0.12, 0.96, np.nan, 0.14, np.nan, 0.12, 0.08, 0.13, 0.44, 0.02, 0.13, 0.11, 0.21, 0.22, 0.18, 0.16, 0.03, 0.11, 0.61, 1.07, 0.04, 6.67,
       0.04, 0.03, 0.02, 0.11, 0.35, 0.34, 0.53, 0.13, 0.07, 0.05, 0.05, 0.09, 0.11, 0.12, 0.18, 0.34, 0.07, 0.16, 0.66, 0.05, 0.05, 0.14,
       0.38, 0.04, 0.06, 0.11, 0.73, 0.05]

err_down_MUV = [0.23, 0.34, 0.0, 0.0, 0.08, 0.14, 0.29, 0.17, 0.27, 0.28, 0.15, 0.19, 0.34, np.nan, 0.44, 0.19, 1.08, 0.26, 0.09, 0.5, 0.52, 0.32,
       0.33, 0.38, 0.08, 0.1, 0.47, 0.42, 0.28, 0.89, 0.32, 0.24, 0.28, 0.48, 0.22, 0.22, 2.12, 0.24, 0.06, 0.0, 0.43, 1.06, 0.1, 0.38,
       0.35, 1.16, np.nan, np.nan, 0.11, 0.2, 0.17, 0.12, 0.61, 0.33, 0.1, 0.3, 0.17, 0.17, np.nan, 0.14, 0.14, 0.12, np.nan, np.nan, np.nan, np.nan,
       0.14, np.nan, 0.19, np.nan, np.nan, 0.11, 0.08, 0.07, 0.23, 0.18, np.nan, 0.07, 0.08, 0.07, np.nan, 0.05, 0.35, 0.11, np.nan, 0.13, 0.11, np.nan,
       np.nan, 0.21, 0.14, 0.12, 0.19, 0.45, np.nan, np.nan, 0.16, 0.1, 0.18, np.nan, np.nan, 0.13, 0.14, 0.13, 0.2, np.nan, np.nan, 0.06, 0.13, np.nan,
       0.07, 0.06, 0.11, 0.12, 0.18, np.nan, 0.1, 0.2, 0.08, 0.16, 0.12, 0.18, 0.66, 0.07, 0.67, np.nan, 0.18, 0.63, 0.11, np.nan, np.nan, np.nan,
       0.11, 0.0, 0.32, np.nan, 0.14, np.nan, 0.12, 0.07, 0.13, 0.13, 0.08, 0.13, 0.11, 0.21, 0.22, 0.18, 0.16, 0.08, 0.53, 0.02, 0.0, 0.03,
       2.38, 0.02, 0.02, 0.07, 0.07, 0.09, 1.44, 0.53, 0.06, 0.06, 0.0, 0.33, 0.1, 0.12, 0.09, 0.08, 0.11, 0.12, 0.49, 0.81, 0.01, 0.1,
       0.12, 0.22, 0.04, 0.23, 0.04, 0.04, 0.03]

upper_lim_MUV = [False, False, False, False, False, False, False, False, False, False, False, False, False, np.nan, False, False, False, False,
       False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False,
       False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False,
       False, False, False, False, False, False, False, False, False, False, False, np.nan, False, False, False, False, False, False,
       False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False,
       False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False,
       False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False,
       False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False,
       False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False,
       False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False,
       False, False, False]

lower_lim_MUV = [False, False, False, False, False, False, False, False, False, False, False, False, False, np.nan, False, False, False, False,
       False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False,
       False, False, False, False, False, False, False, False, False, False, True, True, False, False, False, False, False, False, False,
       False, False, False, True, False, False, False, True, True, True, np.nan, False, True, False, True, True, False, False, False, False,
       False, True, False, False, False, True, False, False, False, True, False, False, True, True, False, False, False, False, False, True,
       True, False, False, False, True, True, False, False, False, False, True, True, False, False, True, False, False, False, False, False,
       True, False, False, False, False, False, False, False, False, False, True, False, False, False, True, True, True, False, False,
       False, True, False, True, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False,
       False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False,
       False, False, False, False, False, False, False, False, False, False, False, False]

logSFR = [0.66, 0.65, 1.41, 0.54, 1.14, 1.25, 0.95, 1.22, 1.25, 1.09, 0.63, 0.91, 0.53, np.nan, 0.47, 0.17, 1.04, 1.57, 1.16, 0.47, np.nan, np.nan,
       np.nan, np.nan, np.nan, 0.78, 0.95, np.nan, 0.49, 0.74, np.nan, 1.76, 1.2, 0.54, np.nan, np.nan, 0.65, np.nan, np.nan, 1.34, 0.46, 1.19, 0.81, np.nan,
       1.11, 1.2, np.nan, np.nan, 1.71, 1.36, np.nan, 1.72, 0.92, 0.97, np.nan, 1.78, 1.97, 1.49, 1.31, 1.23, np.nan, 0.74, 1.1, 2.0, np.nan, np.nan,
       np.nan, 1.66, 1.4, 1.13, np.nan, 2.26, np.nan, np.nan, 0.24, 2.36, np.nan, 0.79, 1.44, 0.66, 2.08, 0.95, 1.32, 1.81, 1.36, 1.93, 0.88, 1.18,
       np.nan, 1.47, np.nan, 1.68, 1.0, 0.84, np.nan, 1.46, 1.62, 1.27, 1.2, 1.41, 0.98, 1.28, np.nan, 1.55, 1.33, 0.82, np.nan, np.nan, 1.04, 1.09,
       2.42, np.nan, 1.44, 1.95, 1.16, np.nan, 1.59, 0.83, np.nan, np.nan, 1.36, np.nan, np.nan, np.nan, 1.35, np.nan, 1.4, 0.87, 1.65, 1.16, np.nan, 0.73,
       1.8, 1.68, 1.39, 1.28, 1.5, 1.67, 2.08, np.nan, 1.0, np.nan, 1.28, np.nan, 1.15, 1.28, 0.95, np.nan, 1.68, np.nan, np.nan, 0.76, 0.36, 0.6,
       np.nan, np.nan, np.nan, np.nan, 0.88, np.nan, np.nan, 0.78, 0.14, np.nan, np.nan, np.nan, np.nan, 1.21, 0.98, 0.6, 1.0, np.nan, np.nan, np.nan, np.nan, -0.04,
       0.03, np.nan, 0.9, np.nan, 0.68, np.nan, np.nan]
        
err_up_logSFR = [0.03, 0.01, 0.01, 0.04, 0.01, 0.03, 0.1, 0.04, 0.13, 0.02, 0.02, 0.04, 0.04, np.nan, 0.18, 0.04, 0.02, 0.02, 0.01, 0.04, np.nan, np.nan,
       np.nan, np.nan, np.nan, 0.03, 0.05, np.nan, 0.08, 0.12, np.nan, 0.02, 0.06, 0.09, np.nan, np.nan, 0.07, np.nan, np.nan, 0.07, 0.1, 0.12, 0.11, np.nan,
       0.12, 0.11, np.nan, np.nan, 0.14, 0.16, np.nan, 0.15, 0.11, 0.07, np.nan, 0.05, 0.04, 0.15, np.nan, 0.03, np.nan, 0.08, np.nan, np.nan, np.nan, np.nan,
       np.nan, np.nan, 0.15, np.nan, np.nan, 0.14, np.nan, np.nan, 0.11, 0.15, np.nan, 0.07, 0.09, 0.1, np.nan, 0.1, 0.07, 0.04, np.nan, 0.14, 0.11, np.nan,
       np.nan, 0.15, np.nan, 0.05, 0.15, 0.1, np.nan, np.nan, 0.14, 0.08, 0.15, np.nan, np.nan, 0.15, np.nan, 0.14, 0.15, np.nan, np.nan, np.nan, 0.14, np.nan,
       0.14, np.nan, 0.15, 0.16, 0.15, np.nan, 0.14, 0.15, np.nan, np.nan, 0.21, np.nan, np.nan, np.nan, 0.04, np.nan, 0.15, 0.05, 0.14, np.nan, np.nan, np.nan,
       0.12, 0.05, 0.04, np.nan, 0.14, np.nan, 0.14, np.nan, 0.14, np.nan, 0.09, np.nan, 0.14, 0.15, 0.15, np.nan, 0.14, np.nan, np.nan, 0.09, 0.11, 0.05,
       np.nan, np.nan, np.nan, np.nan, 0.07, np.nan, np.nan, 0.08, 0.11, np.nan, np.nan, np.nan, np.nan, 0.04, 0.09, 0.06, 0.1, np.nan, np.nan, np.nan, np.nan, 0.12,
       0.1, np.nan, 0.1, np.nan, 0.06, np.nan, np.nan]

err_down_logSFR = [0.03, 0.01, 0.01, 0.04, 0.02, 0.04, 0.13, 0.05, 0.18, 0.02, 0.02, 0.05, 0.05, np.nan, 0.31, 0.05, 0.02, 0.02, 0.01, 0.05, np.nan, np.nan,
       np.nan, np.nan, np.nan, 0.04, 0.05, np.nan, 0.11, 0.17, np.nan, 0.03, 0.07, 0.12, np.nan, np.nan, 0.09, np.nan, np.nan, 0.09, 0.12, 0.16, 0.14, np.nan,
       0.17, 0.15, np.nan, np.nan, 0.21, 0.26, np.nan, 0.23, 0.14, 0.08, np.nan, 0.06, 0.05, 0.22, np.nan, 0.03, np.nan, 0.09, np.nan, np.nan, np.nan, np.nan,
       np.nan, np.nan, 0.22, np.nan, np.nan, 0.21, np.nan, np.nan, 0.15, 0.22, np.nan, 0.09, 0.11, 0.13, np.nan, 0.14, 0.08, 0.05, np.nan, 0.21, 0.14, np.nan,
       np.nan, 0.23, np.nan, 0.06, 0.22, 0.12, np.nan, np.nan, 0.22, 0.1, 0.22, np.nan, np.nan, 0.22, np.nan, 0.21, 0.23, np.nan, np.nan, np.nan, 0.21, np.nan,
       0.2, np.nan, 0.24, 0.27, 0.22, np.nan, 0.21, 0.23, np.nan, np.nan, 0.41, np.nan, np.nan, np.nan, 0.05, np.nan, 0.22, 0.05, 0.21, np.nan, np.nan, np.nan,
       0.17, 0.05, 0.04, np.nan, 0.21, np.nan, 0.21, np.nan, 0.21, np.nan, 0.12, np.nan, 0.21, 0.23, 0.23, np.nan, 0.22, np.nan, np.nan, 0.11, 0.15, 0.06,
       np.nan, np.nan, np.nan, np.nan, 0.08, np.nan, np.nan, 0.1, 0.14, np.nan, np.nan, np.nan, np.nan, 0.05, 0.11, 0.07, 0.13, np.nan, np.nan, np.nan, np.nan, 0.16,
       0.13, np.nan, 0.13, np.nan, 0.08, np.nan, np.nan]

upper_lim_logSFR = [False, False, False, False, False, False, False, False, False, False, False, False, False, np.nan, False, False, False, False,
                      False, False, np.nan, np.nan, np.nan, np.nan, np.nan, False, False, np.nan, False, False, np.nan, False, False, False, np.nan, np.nan, False, np.nan,
                      np.nan, False, False, False, False, np.nan, False, False, np.nan, np.nan, False, False, np.nan, False, False, False, np.nan, False, False, False,
                      True, False, np.nan, False, True, True, np.nan, np.nan, np.nan, True, False, True, np.nan, False, np.nan, np.nan, False, False, np.nan, False,
                      False, False, True, False, False, False, True, False, False, True, np.nan, False, np.nan, False, False, False, np.nan, True, False, False,
                      False, True, True, False, np.nan, False, False, True, np.nan, np.nan, False, True, False, np.nan, False, False, False, np.nan, False, False,
                      np.nan, np.nan, False, np.nan, np.nan, np.nan, False, np.nan, False, False, False, True, np.nan, True, False, False, False, True, False, True,
                      False, np.nan, False, np.nan, False, np.nan, False, False, False, np.nan, False, np.nan, np.nan, False, False, False, np.nan, np.nan, np.nan, np.nan,
                      False, np.nan, np.nan, False, False, np.nan, np.nan, np.nan, np.nan, False, False, False, False, np.nan, np.nan, np.nan, np.nan, False, False, np.nan,
                      False, np.nan, False, np.nan, np.nan]

lower_lim_logSFR = [False, False, False, False, False, False, False, False, False, False, False, False, False, np.nan, False, False, False, False,
                      False, False, np.nan, np.nan, np.nan, np.nan, np.nan, False, False, np.nan, False, False, np.nan, False, False, False, np.nan, np.nan, False, np.nan,
                      np.nan, False, False, False, False, np.nan, False, False, np.nan, np.nan, False, False, np.nan, False, False, False, np.nan, False, False, False,
                      False, False, np.nan, False, False, False, np.nan, np.nan, np.nan, False, False, False, np.nan, False, np.nan, np.nan, False, False, np.nan, False,
                      False, False, False, False, False, False, False, False, False, False, np.nan, False, np.nan, False, False, False, np.nan, False, False,
                      False, False, False, False, False, np.nan, False, False, False, np.nan, np.nan, False, False, False, np.nan, False, False, False, np.nan, False,
                      False, np.nan, np.nan, False, np.nan, np.nan, np.nan, False, np.nan, False, False, False, False, np.nan, False, False, False, False, False,
                      False, False, False, np.nan, False, np.nan, False, np.nan, False, False, False, np.nan, False, np.nan, np.nan, False, False, False, np.nan, np.nan,
                      np.nan, np.nan, False, np.nan, np.nan, False, False, np.nan, np.nan, np.nan, np.nan, False, False, False, False, np.nan, np.nan, np.nan, np.nan, False,
                      False, np.nan, False, np.nan, False, np.nan, np.nan]

broad_line_AGN = [
       False, False, False, False, False, False, False, False, False, False, False, False, False, False, False,
       False, True, False, True, False, False, False, False, False, False, False, False, False, False, False,
       False, True, False, False, False, False, False, False, False, False, False, False, False, False, False,
       True, False, False, False, False, False, True, True, False, False, False, False, False, False, False,
       False, False, False, False, False, False, False, False, False, False, False, False, False, False, True,
       True, False, False, False, False, False, False, False, False, False, False, False, False, False, False,
       False, False, False, False, False, False, False, False, False, False, False, False, False, False, False,
       False, False, False, False, False, True, False, False, False, False, False, False, False, False, False,
       False, False, False, False, False, False, False, False, False, False, False, False, False, True, False,
       False, False, False, False, False, False, False, False, False, False, False, False, False, False, False,
       False, False, False, False, False, False, False, False, False, False, False, False, False, False, False,
       False, False, False, False, False, False, False, False, False, False, False, False, False, False, False,
       False, False, False
]

photometry_flag = [
       1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, np.nan, 1, 1, 1, 1, 1, 1,
       1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1,
       1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 1,
       0, 1, 0, 0, 0, np.nan, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 1, 1, 1,
       0, 1, 1, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0,
       0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0,
       0, 0, 1, 1, 1, 0, 0, 1, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 1,
       0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1,
       1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1,
       1, 1, 1
]

galaxy_ID = ['ERO_04590', 'ERO_05144', 'ERO_06355', 'ERO_08140', 'ERO_10612', 'GLASS_10000', 'GLASS_100001', 'GLASS_100003', 'GLASS_100005',
       'GLASS_10021', 'GLASS_150008', 'GLASS_50038', 'GLASS_110000', 'GLASS_160122', 'GLASS_50002', 'GLASS_80070', 'GLASS_150029',
       'GLASS_40066', 'GLASS_160133', 'GLASS_80029', 'CEERS_00003', 'CEERS_00007', 'CEERS_00044', 'CEERS_00067', 'CEERS_00314',
       'CEERS_00323', 'CEERS_00355', 'CEERS_00356', 'CEERS_00362', 'CEERS_00381', 'CEERS_00386', 'CEERS_00397', 'CEERS_00403',
       'CEERS_00407', 'CEERS_00439', 'CEERS_00498', 'CEERS_00515', 'CEERS_00534', 'CEERS_00542', 'CEERS_00545', 'CEERS_00577',
       'CEERS_00603', 'CEERS_00618', 'CEERS_00669', 'CEERS_00670', 'CEERS_00672', 'CEERS_00686', 'CEERS_00689', 'CEERS_00698',
       'CEERS_00707', 'CEERS_00716', 'CEERS_00717', 'CEERS_00746', 'CEERS_00792', 'CEERS_00829', 'CEERS_00933', 'CEERS_01019',
       'CEERS_01023', 'CEERS_01025', 'CEERS_01027', 'CEERS_01029', 'CEERS_01038', 'CEERS_01064', 'CEERS_01065', 'CEERS_01102',
       'CEERS_01115', 'CEERS_01142', 'CEERS_01143', 'CEERS_01149', 'CEERS_01160', 'CEERS_01163', 'CEERS_01173', 'CEERS_01207',
       'CEERS_01217', 'CEERS_01236', 'CEERS_01244', 'CEERS_01267', 'CEERS_01289', 'CEERS_01294', 'CEERS_01324', 'CEERS_01334',
       'CEERS_01358', 'CEERS_01365', 'CEERS_01374', 'CEERS_01388', 'CEERS_01395', 'CEERS_01400', 'CEERS_01401', 'CEERS_01410',
       'CEERS_01420', 'CEERS_01433', 'CEERS_01449', 'CEERS_01452', 'CEERS_01465', 'CEERS_01467', 'CEERS_01477', 'CEERS_01518',
       'CEERS_01534', 'CEERS_01536', 'CEERS_01539', 'CEERS_01544', 'CEERS_01561', 'CEERS_01565', 'CEERS_01605', 'CEERS_01617',
       'CEERS_01620', 'CEERS_01626', 'CEERS_01634', 'CEERS_01651', 'CEERS_01658', 'CEERS_01665', 'CEERS_01672', 'CEERS_01677',
       'CEERS_01691', 'CEERS_01699', 'CEERS_01706', 'CEERS_01732', 'CEERS_01746', 'CEERS_01756', 'CEERS_01759', 'CEERS_01767',
       'CEERS_01836', 'CEERS_01912', 'CEERS_01953', 'CEERS_02000', 'CEERS_02036', 'CEERS_02089', 'CEERS_02116', 'CEERS_02123',
       'CEERS_02140', 'CEERS_02168', 'CEERS_02174', 'CEERS_02362', 'CEERS_02782', 'CEERS_03584', 'CEERS_04144', 'CEERS_04196',
       'CEERS_04210', 'CEERS_08288', 'CEERS_10995', 'CEERS_11117', 'CEERS_11383', 'CEERS_11624', 'CEERS_11676', 'CEERS_11728',
       'CEERS_12221', 'CEERS_12496', 'CEERS_14777', 'CEERS_31329', 'CEERS_37697', 'CEERS_80072', 'CEERS_80083', 'CEERS_80239',
       'CEERS_80372', 'CEERS_80374', 'CEERS_80432', 'CEERS_80445', 'CEERS_80573', 'CEERS_80576', 'CEERS_80596', 'CEERS_80710',
       'CEERS_80916', 'CEERS_80954', 'CEERS_81018', 'CEERS_81022', 'CEERS_81026', 'CEERS_81032', 'CEERS_81049', 'CEERS_81063',
       'CEERS_81068', 'CEERS_82043', 'CEERS_82052', 'CEERS_82300', 'CEERS_82507', 'CEERS_83398', 'CEERS_83439', 'CEERS_83502',
       'CEERS_83592', 'CEERS_83772', 'CEERS_83779', 'CEERS_83856', 'CEERS_83860', 'CEERS_85836']
