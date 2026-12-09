dictionary_tag = 'Clarke et al. 2025 (H alpha SFMS)'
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
values = [1.77827941, 3.090295433, 5.623413252, 8.511380382, 9.332543008]
err_up = [0.1271813079, 0.2210157823, 0.8331290384, 1.488619618, 1.632238953]
err_down = [0.1186925026, 0.2062639294, 0.7256250582, 1.267020781, 1.389260661]
upper_lim = False
lower_lim = False
sfms_slope = [0.85, 0.85, 0.72, 0.88, 0.95]
sfms_slope_err_up = [0.05, 0.06, 0.21, 0.25, 0.23]
sfms_slope_err_down = [0.05, 0.06, 0.21, 0.24, 0.22]
intrinsic_scatter_dex = [0.36, 0.34, 0.33, 0.32, 0.22]
intrinsic_scatter_err_up = [0.02, 0.02, 0.04, 0.06, 0.08]
intrinsic_scatter_err_down = [0.02, 0.02, 0.03, 0.05, 0.07]
scatter_log_mass_le_8_5 = [0.76, 0.58, 0.33, 0.47, 0.56]
scatter_log_mass_8_5_to_9_5 = [0.39, 0.36, 0.33, 0.3, 0.2]
scatter_log_mass_ge_9_5 = [0.31, 0.31, 0.42, 0.18, 0.23]
galaxy_count = [170, 171, 71, 31, 17]
err_left = [[0.65, None], [0.65, None], [0.5, None], [0.5, None], [0.5, None]]
err_right = [[0.65, None], [0.65, None], [0.5, None], [0.5, None], [0.5, None]]
