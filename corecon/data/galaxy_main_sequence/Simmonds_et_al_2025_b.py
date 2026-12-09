dictionary_tag = 'Simmonds et al. 2025 (JADES SFR averaged over 10 Myr)'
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
values = [12.1, 99.8]
err_up = [2.4, 20.0]
err_down = [2.4, 20.0]
upper_lim = False
lower_lim = False
averaging_timescale_Myr = 10.0
fit_log_mass_min = 9.0
fit_log_mass_max = 10.3
fit_z_min = 3.0
fit_z_max = 9.0
s_b_per_Gyr = 0.05
s_b_error_up = 0.01
s_b_error_down = 0.01
beta = 0.02
beta_error_up = 0.08
beta_error_down = 0.06
mu = 2.3
mu_error_up = 0.03
mu_error_down = 0.01
