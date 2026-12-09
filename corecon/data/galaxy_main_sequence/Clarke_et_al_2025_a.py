dictionary_tag = 'Clarke et al. 2025 (AURORA; Reddy et al.)'
reference = "Clarke, Shapley, Lam, Topping, Brammer, Sanders, et al.; ApJ 1010, 180 (2026)"
url = 'https://arxiv.org/html/2510.06681'
description = (
    'Star-forming main-sequence fit from JADES and AURORA. The main value is SFR in Msun per year '
    "at the authors' pivot log10(Mstar/Msun)=9.11. The statistical errors come from the fitted "
    'intercept. Population scatter is recorded separately in dex. Fits at z=4--5 carry the '
    'selection bias flagged by the authors. Alternative SFR and attenuation estimates overlap. '
    'Data taken from Appendix D and Table 4.'
)
data_structure = 'points'
extracted = False
ndim = 2
dimensions_descriptors = ['redshift', 'log stellar mass [Msun]']
axes = [[2.05, 9.11], [3.35, 9.11], [4.5, 9.11], [5.5, 9.11], [6.5, 9.11]]
values = [1.995262315, 4.168693835, 8.317637711, 12.58925412, 13.80384265]
err_up = [0.1426997745, 0.2981420868, 1.454734499, 2.546358366, 3.178593879]
err_down = [0.1331751783, 0.2782423848, 1.238179867, 2.117968637, 2.583658103]
upper_lim = False
lower_lim = False
sfms_slope = [0.85, 0.85, 0.76, 0.92, 1.12]
sfms_slope_err_up = [0.06, 0.06, 0.26, 0.29, 0.27]
sfms_slope_err_down = [0.06, 0.06, 0.24, 0.28, 0.26]
intrinsic_scatter_dex = [0.37, 0.35, 0.36, 0.38, 0.27]
intrinsic_scatter_err_up = [0.02, 0.02, 0.05, 0.07, 0.1]
intrinsic_scatter_err_down = [0.02, 0.02, 0.04, 0.06, 0.08]
scatter_log_mass_le_8_5 = [0.76, 0.56, 0.33, 0.49, 0.73]
scatter_log_mass_8_5_to_9_5 = [0.4, 0.38, 0.37, 0.36, 0.21]
scatter_log_mass_ge_9_5 = [0.32, 0.3, 0.47, 0.06, 0.37]
galaxy_count = [165, 154, 66, 31, 17]
err_left = [[0.65, None], [0.65, None], [0.5, None], [0.5, None], [0.5, None]]
err_right = [[0.65, None], [0.65, None], [0.5, None], [0.5, None], [0.5, None]]
