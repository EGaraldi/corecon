dictionary_tag = 'Clarke et al. 2025 (MOSDEF; Reddy et al.)'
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
values = [1.862087137, 3.311311215, 6.025595861, 8.912509381, 9.54992586]
err_up = [0.1331751783, 0.2368226775, 0.8927138484, 1.558776099, 1.931610355]
err_down = [0.1242863079, 0.2210157823, 0.7775212582, 1.326733631, 1.606643513]
upper_lim = False
lower_lim = False
sfms_slope = [0.85, 0.85, 0.77, 0.88, 0.92]
sfms_slope_err_up = [0.05, 0.06, 0.21, 0.26, 0.25]
sfms_slope_err_down = [0.05, 0.06, 0.21, 0.25, 0.24]
intrinsic_scatter_dex = [0.36, 0.34, 0.32, 0.34, 0.27]
intrinsic_scatter_err_up = [0.02, 0.02, 0.04, 0.06, 0.09]
intrinsic_scatter_err_down = [0.02, 0.02, 0.03, 0.05, 0.07]
scatter_log_mass_le_8_5 = [0.76, 0.58, 0.36, 0.48, 0.55]
scatter_log_mass_8_5_to_9_5 = [0.39, 0.37, 0.33, 0.32, 0.23]
scatter_log_mass_ge_9_5 = [0.32, 0.32, 0.44, 0.16, 0.27]
galaxy_count = [177, 171, 72, 31, 17]
err_left = [[0.65, None], [0.65, None], [0.5, None], [0.5, None], [0.5, None]]
err_right = [[0.65, None], [0.65, None], [0.5, None], [0.5, None], [0.5, None]]
