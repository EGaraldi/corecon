dictionary_tag = 'Weibel et al. 2026 (PANORAMIC UV luminosity function)'
reference = "Weibel, Oesch, Williams, Jespersen, Shuntov, Whitaker, et al.; ApJ 1002, 136 (2026)"
url = 'https://arxiv.org/html/2507.06292'
description = (
    'Galaxy UV luminosity function in three PANORAMIC and legacy-field dropout selections. Values '
    'are log10 number densities per cMpc\\(^{3}\\) per magnitude. At z\\(\\sim\\)17 all three values are '
    "upper limits based on the authors' two-sigma Poisson-count bound. "
    'Data taken from Section III and Table 1.'
)
data_structure = 'points'
extracted = False
ndim = 2
dimensions_descriptors = ['redshift', 'M_UV']
axes = [[10.0, -21.81], [10.0, -20.75], [10.0, -19.99], [10.0, -19.07], [13.0, -21.29], [13.0, -20.08],
 [13.0, -18.87], [17.0, -21.75], [17.0, -20.25], [17.0, -19.0]]
values = [-5.95, -4.8, -4.38, -3.53, -6.17, -5.56, -4.63, -6.4, -6.1, -5.0]
err_up = [0.23, 0.22, 0.18, 0.15, 0.38, 0.4, 0.71, None, None, None]
err_down = [0.46, 0.29, 0.18, 0.27, 0.7, 0.37, 0.6, None, None, None]
upper_lim = [False, False, False, False, False, False, False, True, True, True]
lower_lim = False
limit_confidence_level = [None, None, None, None, None, None, None, 0.97725, 0.97725, 0.97725]
