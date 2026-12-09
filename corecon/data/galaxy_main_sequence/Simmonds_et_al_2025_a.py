dictionary_tag = 'Simmonds et al. 2025 (JADES SFR averaged over 100 Myr)'
reference = "Simmonds, Tacchella, McClymont, Curtis-Lake, D'Eugenio, Hainline, et al.; MNRAS 544, 4551 (2025)"
url = 'https://arxiv.org/html/2508.04410'
description = (
    'Continuous SFMS fit from JADES NIRCam photometry. Stores the published normalizations '
    'evaluated at log10 stellar mass 10 and redshifts 3 and 9. The model has log SFR mass slope 1 + '
    'beta and redshift dependence (1+z)\\(^{\\mu}\\). Values at both pivots and all averaging '
    'timescales use the same observations. '
    'Data taken from Equation 2 and Table 1.'
)
data_structure = 'points'
extracted = False
ndim = 2
dimensions_descriptors = ['redshift', 'log stellar mass [Msun]']
axes = [[3.0, 10.0], [9.0, 10.0]]
values = [13.0, 34.4]
err_up = [0.9, 2.3]
err_down = [0.9, 2.3]
upper_lim = False
lower_lim = False
averaging_timescale_Myr = 100.0
fit_log_mass_min = 9.0
fit_log_mass_max = 10.3
fit_z_min = 3.0
fit_z_max = 9.0
s_b_per_Gyr = 0.3
s_b_error_up = 0.02
s_b_error_down = 0.02
beta = 0.0
beta_error_up = 0.04
beta_error_down = 0.04
mu = 1.06
mu_error_up = 0.01
mu_error_down = 0.03
