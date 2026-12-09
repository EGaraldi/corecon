dictionary_tag = 'Clarke et al. 2025 (Calz/SMC; Calzetti et al.)'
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
values = [1.548816619, 2.511886432, 4.365158322, 6.60693448, 7.413102413]
err_up = [0.1107702885, 0.1796483724, 0.6467140139, 0.9788412702, 1.098277969]
err_down = [0.1033768482, 0.1676576162, 0.5632643592, 0.8525351067, 1.103528968]
upper_lim = False
lower_lim = False
sfms_slope = [0.89, 0.87, 0.69, 0.83, 0.84]
sfms_slope_err_up = [0.05, 0.06, 0.21, 0.21, 0.2]
sfms_slope_err_down = [0.05, 0.06, 0.21, 0.21, 0.2]
intrinsic_scatter_dex = [0.35, 0.34, 0.34, 0.29, 0.22]
intrinsic_scatter_err_up = [0.02, 0.02, 0.04, 0.05, 0.07]
intrinsic_scatter_err_down = [0.02, 0.02, 0.03, 0.04, 0.06]
scatter_log_mass_le_8_5 = [0.81, 0.61, 0.33, 0.44, 0.45]
scatter_log_mass_8_5_to_9_5 = [0.38, 0.35, 0.33, 0.26, 0.2]
scatter_log_mass_ge_9_5 = [0.31, 0.33, 0.41, 0.25, 0.17]
galaxy_count = [170, 172, 71, 31, 17]
err_left = [[0.65, None], [0.65, None], [0.5, None], [0.5, None], [0.5, None]]
err_right = [[0.65, None], [0.65, None], [0.5, None], [0.5, None], [0.5, None]]
