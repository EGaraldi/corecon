dictionary_tag = 'Goovaerts et al. 2024 (lensed LAE main sequence)'
reference = "Goovaerts, Pello, Burgarella, Thai, Richard, Claeyssens, et al.; A\\&A 683, A184 (2024)"
url = 'https://arxiv.org/html/2401.12289'
description = (
    'Linear star-formation rates in Msun yr\\(^{-1}\\) sampled from the published fit for 96 VLT/MUSE '
    'Ly-alpha emitters lensed by Abell 2744. The fit uses a reference age of 1.5 Gyr, corresponding '
    'to approximately z=4.1. The coefficient uncertainties describe one shared fit. The sample is '
    'selected by Ly-alpha emission. '
    'Data taken from Section 4, Equation 1, Table 1 and Figure 3.'
)
data_structure = 'points'
extracted = False
ndim = 2
dimensions_descriptors = ['redshift', 'log stellar mass [Msun]']
axes = [[4.1, 6.8], [4.1, 7.3], [4.1, 7.8], [4.1, 8.3], [4.1, 8.8], [4.1, 9.3], [4.1, 9.8], [4.1, 10.3]]
values = [0.30761, 0.804452, 2.103778, 5.501739, 14.387986, 37.627035, 98.401111, 257.335676]
err_up = None
err_down = None
upper_lim = False
lower_lim = False
err_left = [[1.2, None], [1.2, None], [1.2, None], [1.2, None], [1.2, None], [1.2, None],
            [1.2, None], [1.2, None]]
err_right = [[2.6, None], [2.6, None], [2.6, None], [2.6, None], [2.6, None], [2.6, None],
             [2.6, None], [2.6, None]]
reference_cosmic_age_Gyr = 1.5
slope_intercept = 0.88
slope_intercept_error = 0.06
slope_time_coefficient = -0.03
slope_time_coefficient_error = 0.027
normalization_intercept = 6.31
normalization_intercept_error = 0.41
normalization_time_coefficient = -0.08
normalization_time_coefficient_error = 0.37
galaxy_count = 96
