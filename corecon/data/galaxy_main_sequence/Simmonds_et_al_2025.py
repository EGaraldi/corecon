dictionary_tag = 'Simmonds et al. 2025'
reference = "Simmonds, Tacchella, McClymont, Curtis-Lake, D'Eugenio, Hainline, et al.; MNRAS 544, 4551 (2025)"
url = 'https://arxiv.org/html/2508.04410'
description = (
    'Continuous SFMS fit from JADES NIRCam photometry. Stores the published normalizations '
    'evaluated at log10 stellar mass 10 and redshifts 3 and 9. The model has log SFR mass slope 1 '
    '+ beta and redshift dependence (1+z)\\(^{\\mu}\\). Values at both pivots and all averaging '
    'timescales use the same observations. The SFR averaging timescale [Myr] axis identifies the '
    'source series. Data taken from Equation 2 and Table 1.'
)
data_structure = 'points'
extracted = False
ndim = 3
dimensions_descriptors = ['redshift', 'log stellar mass [Msun]', 'SFR averaging timescale [Myr]']
axes = [
    [3.0, 10.0, 100.0],
    [9.0, 10.0, 100.0],
    [3.0, 10.0, 10.0],
    [9.0, 10.0, 10.0],
    [3.0, 10.0, 20.0],
    [9.0, 10.0, 20.0],
    [3.0, 10.0, 30.0],
    [9.0, 10.0, 30.0],
    [3.0, 10.0, 40.0],
    [9.0, 10.0, 40.0],
    [3.0, 10.0, 50.0],
    [9.0, 10.0, 50.0],
]
values = [13.0, 34.4, 12.1, 99.8, 14.6, 75.7, 15.4, 66.1, 14.6, 52.7, 14.7, 50.3]
err_up = [0.9, 2.3, 2.4, 20.0, 1.3, 6.3, 1.8, 7.8, 1.4, 5.0, 1.3, 4.4]
err_down = [0.9, 2.3, 2.4, 20.0, 1.2, 6.3, 0.9, 3.9, 1.4, 5.0, 1.3, 4.4]
upper_lim = False
lower_lim = False
averaging_timescale_Myr = [100.0, 100.0, 10.0, 10.0, 20.0, 20.0, 30.0, 30.0, 40.0, 40.0, 50.0, 50.0]
fit_log_mass_min = 9.0
fit_log_mass_max = 10.3
fit_z_min = 3.0
fit_z_max = 9.0
s_b_per_Gyr = [0.3, 0.3, 0.05, 0.05, 0.12, 0.12, 0.17, 0.17, 0.21, 0.21, 0.23, 0.23]
s_b_error_up = [0.02, 0.02, 0.01, 0.01, 0.01, 0.01, 0.02, 0.02, 0.02, 0.02, 0.02, 0.02]
s_b_error_down = [0.02, 0.02, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.02, 0.02, 0.02, 0.02]
beta = [0.0, 0.0, 0.02, 0.02, 0.03, 0.03, 0.04, 0.04, 0.03, 0.03, 0.02, 0.02]
beta_error_up = [0.04, 0.04, 0.08, 0.08, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05]
beta_error_down = [0.04, 0.04, 0.06, 0.06, 0.06, 0.06, 0.05, 0.05, 0.04, 0.04, 0.05, 0.05]
mu = [1.06, 1.06, 2.3, 2.3, 1.8, 1.8, 1.59, 1.59, 1.4, 1.4, 1.34, 1.34]
mu_error_up = [0.01, 0.01, 0.03, 0.03, 0.05, 0.05, 0.01, 0.01, 0.02, 0.02, 0.01, 0.01]
mu_error_down = [0.03, 0.03, 0.01, 0.01, 0.02, 0.02, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01]
