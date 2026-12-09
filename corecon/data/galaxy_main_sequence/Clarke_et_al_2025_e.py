dictionary_tag = 'Clarke et al. 2025 (UV SFMS)'
reference = "Clarke, Shapley, Lam, Topping, Brammer, Sanders, et al.; ApJ 1010, 180 (2026)"
url = 'https://arxiv.org/html/2510.06681'
description = (
    'Star-forming main-sequence fit from JADES and AURORA. The main value is SFR in Msun per year '
    "at the authors' pivot log10(Mstar/Msun)=9.11. The statistical errors come from the fitted "
    'intercept. Population scatter is recorded separately in dex. Fits at z=4--5 carry the '
    'selection bias flagged by the authors. Alternative SFR and attenuation estimates overlap. '
    'Data taken from Section III.1.4 and Table 2.'
)
data_structure = 'points'
extracted = False
ndim = 2
dimensions_descriptors = ['redshift', 'log stellar mass [Msun]']
axes = [[2.05, 9.11], [3.35, 9.11], [4.5, 9.11], [5.5, 9.11], [6.5, 9.11]]
values = [2.344228815, 4.073802778, 4.677351413, 7.079457844, 8.128305162]
err_up = [0.1676576162, 0.19199241, 0.5707231896, 1.048847318, 1.421620699]
err_down = [0.1564671914, 0.1833513281, 0.5086575782, 0.769884399, 1.209995452]
upper_lim = False
lower_lim = False
sfms_slope = [0.77, 0.76, 0.57, 1.08, 0.79]
sfms_slope_err_up = [0.05, 0.04, 0.16, 0.2, 0.21]
sfms_slope_err_down = [0.05, 0.04, 0.15, 0.2, 0.2]
intrinsic_scatter_dex = [0.28, 0.24, 0.22, 0.21, 0.2]
intrinsic_scatter_err_up = [0.02, 0.02, 0.03, 0.05, 0.08]
intrinsic_scatter_err_down = [0.02, 0.02, 0.03, 0.05, 0.07]
scatter_log_mass_le_8_5 = [0.47, 0.38, 0.24, 0.54, 0.27]
scatter_log_mass_8_5_to_9_5 = [0.3, 0.27, 0.25, 0.17, 0.25]
scatter_log_mass_ge_9_5 = [0.33, 0.26, 0.25, 0.5, 0.22]
galaxy_count = [170, 171, 71, 31, 17]
err_left = [[0.65, None], [0.65, None], [0.5, None], [0.5, None], [0.5, None]]
err_right = [[0.65, None], [0.65, None], [0.5, None], [0.5, None], [0.5, None]]
