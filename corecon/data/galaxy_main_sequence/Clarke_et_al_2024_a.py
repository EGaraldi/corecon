dictionary_tag = 'Clarke et al. 2024 (JADES CEERS H-alpha main sequence)'
reference = "Clarke, Shapley, Sanders, Topping, Brammer, Bento, et al.; ApJ 977, 133 (2024)"
url = 'https://arxiv.org/html/2406.05178'
description = (
    'Linear star-formation rate in Msun yr\\(^{-1}\\) evaluated at the published pivot of '
    'log10(Mstar/Msun)=9.16. The reported log-space slope and intrinsic scatter describe the fitted '
    'sample, with redshift coordinates at the bin midpoints. H-alpha, UV and SED estimates share '
    'galaxies and probe different star-formation timescales. '
    'Data taken from Section 3, Equation 4 and Table 1.'
)
data_structure = 'points'
extracted = False
ndim = 2
dimensions_descriptors = ['redshift', 'log stellar mass [Msun]']
axes = [[2.05, 9.16], [3.35, 9.16], [4.5, 9.16], [5.5, 9.16], [6.5, 9.16]]
values = [1.445439771, 3.89045145, 6.45654229, 6.760829754, 9.332543008]
err_up = [0.3328396393, 0.8958494733, 2.054838092, 2.151679627, 5.458540874]
err_down = [0.2705422158, 0.6545148806, 1.558754097, 1.512755151, 2.725608528]
upper_lim = False
lower_lim = False
err_left = [[0.65, None], [0.65, None], [0.5, None], [0.5, None], [0.5, None]]
err_right = [[0.65, None], [0.65, None], [0.5, None], [0.5, None], [0.5, None]]
slope = [0.95, 0.67, 0.74, 0.75, 0.69]
slope_err_up = [0.15, 0.1, 0.15, 0.13, 0.13]
slope_err_down = [0.18, 0.12, 0.2, 0.16, 0.26]
intrinsic_scatter_dex = [0.56, 0.42, 0.54, 0.44, 0.42]
intrinsic_scatter_err_up = [0.1, 0.09, 0.15, 0.13, 0.21]
intrinsic_scatter_err_down = [0.08, 0.07, 0.1, 0.1, 0.14]
galaxy_count = [52, 32, 25, 23, 14]
