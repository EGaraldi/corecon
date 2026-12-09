dictionary_tag = 'Clarke et al. 2026'
reference = 'Clarke, Shapley, Lam, Topping, Brammer, Sanders, et al.; ApJ 1010, 180 (2026)'
url = 'https://arxiv.org/html/2510.06681'
description = (
    'Star-forming main-sequence fit from JADES and AURORA. The main value is SFR in Msun per year '
    "at the authors' pivot log10(Mstar/Msun)=9.11. The statistical errors come from the fitted "
    'intercept. Population scatter is recorded separately in dex. Fits at z=4--5 carry the '
    'selection bias flagged by the authors. Alternative SFR and attenuation estimates overlap. The '
    'series axis identifies the source series. Data taken from Appendix D and Table 4 (AURORA with '
    'Reddy et al., Calz/SMC with Calzetti et al. and MOSDEF with Reddy et al.). Section III.1.4 '
    'and Table 2 (H alpha SFMS and UV SFMS).'
)
data_structure = 'points'
extracted = False
ndim = 3
dimensions_descriptors = ['redshift', 'log stellar mass [Msun]', 'series']
axes = [
    [2.05, 9.11, 'AURORA with Reddy et al.'],
    [3.35, 9.11, 'AURORA with Reddy et al.'],
    [4.5, 9.11, 'AURORA with Reddy et al.'],
    [5.5, 9.11, 'AURORA with Reddy et al.'],
    [6.5, 9.11, 'AURORA with Reddy et al.'],
    [2.05, 9.11, 'Calz/SMC with Calzetti et al.'],
    [3.35, 9.11, 'Calz/SMC with Calzetti et al.'],
    [4.5, 9.11, 'Calz/SMC with Calzetti et al.'],
    [5.5, 9.11, 'Calz/SMC with Calzetti et al.'],
    [6.5, 9.11, 'Calz/SMC with Calzetti et al.'],
    [2.05, 9.11, 'H alpha SFMS'],
    [3.35, 9.11, 'H alpha SFMS'],
    [4.5, 9.11, 'H alpha SFMS'],
    [5.5, 9.11, 'H alpha SFMS'],
    [6.5, 9.11, 'H alpha SFMS'],
    [2.05, 9.11, 'MOSDEF with Reddy et al.'],
    [3.35, 9.11, 'MOSDEF with Reddy et al.'],
    [4.5, 9.11, 'MOSDEF with Reddy et al.'],
    [5.5, 9.11, 'MOSDEF with Reddy et al.'],
    [6.5, 9.11, 'MOSDEF with Reddy et al.'],
    [2.05, 9.11, 'UV SFMS'],
    [3.35, 9.11, 'UV SFMS'],
    [4.5, 9.11, 'UV SFMS'],
    [5.5, 9.11, 'UV SFMS'],
    [6.5, 9.11, 'UV SFMS'],
]
values = [
    1.995262315, 4.168693835, 8.317637711, 12.58925412, 13.80384265,
    1.548816619, 2.511886432, 4.365158322, 6.60693448, 7.413102413,
    1.77827941, 3.090295433, 5.623413252, 8.511380382, 9.332543008,
    1.862087137, 3.311311215, 6.025595861, 8.912509381, 9.54992586,
    2.344228815, 4.073802778, 4.677351413, 7.079457844, 8.128305162,
]
err_up = [
    0.1426997745, 0.2981420868, 1.454734499, 2.546358366, 3.178593879,
    0.1107702885, 0.1796483724, 0.6467140139, 0.9788412702, 1.098277969,
    0.1271813079, 0.2210157823, 0.8331290384, 1.488619618, 1.632238953,
    0.1331751783, 0.2368226775, 0.8927138484, 1.558776099, 1.931610355,
    0.1676576162, 0.19199241, 0.5707231896, 1.048847318, 1.421620699,
]
err_down = [
    0.1331751783, 0.2782423848, 1.238179867, 2.117968637, 2.583658103,
    0.1033768482, 0.1676576162, 0.5632643592, 0.8525351067, 1.103528968,
    0.1186925026, 0.2062639294, 0.7256250582, 1.267020781, 1.389260661,
    0.1242863079, 0.2210157823, 0.7775212582, 1.326733631, 1.606643513,
    0.1564671914, 0.1833513281, 0.5086575782, 0.769884399, 1.209995452,
]
upper_lim = False
lower_lim = False
sfms_slope = [
    0.85, 0.85, 0.76, 0.92, 1.12,
    0.89, 0.87, 0.69, 0.83, 0.84,
    0.85, 0.85, 0.72, 0.88, 0.95,
    0.85, 0.85, 0.77, 0.88, 0.92,
    0.77, 0.76, 0.57, 1.08, 0.79,
]
sfms_slope_err_up = [
    0.06, 0.06, 0.26, 0.29, 0.27,
    0.05, 0.06, 0.21, 0.21, 0.2,
    0.05, 0.06, 0.21, 0.25, 0.23,
    0.05, 0.06, 0.21, 0.26, 0.25,
    0.05, 0.04, 0.16, 0.2, 0.21,
]
sfms_slope_err_down = [
    0.06, 0.06, 0.24, 0.28, 0.26,
    0.05, 0.06, 0.21, 0.21, 0.2,
    0.05, 0.06, 0.21, 0.24, 0.22,
    0.05, 0.06, 0.21, 0.25, 0.24,
    0.05, 0.04, 0.15, 0.2, 0.2,
]
intrinsic_scatter_dex = [
    0.37, 0.35, 0.36, 0.38, 0.27,
    0.35, 0.34, 0.34, 0.29, 0.22,
    0.36, 0.34, 0.33, 0.32, 0.22,
    0.36, 0.34, 0.32, 0.34, 0.27,
    0.28, 0.24, 0.22, 0.21, 0.2,
]
intrinsic_scatter_err_up = [
    0.02, 0.02, 0.05, 0.07, 0.1,
    0.02, 0.02, 0.04, 0.05, 0.07,
    0.02, 0.02, 0.04, 0.06, 0.08,
    0.02, 0.02, 0.04, 0.06, 0.09,
    0.02, 0.02, 0.03, 0.05, 0.08,
]
intrinsic_scatter_err_down = [
    0.02, 0.02, 0.04, 0.06, 0.08,
    0.02, 0.02, 0.03, 0.04, 0.06,
    0.02, 0.02, 0.03, 0.05, 0.07,
    0.02, 0.02, 0.03, 0.05, 0.07,
    0.02, 0.02, 0.03, 0.05, 0.07,
]
scatter_log_mass_le_8_5 = [
    0.76, 0.56, 0.33, 0.49, 0.73,
    0.81, 0.61, 0.33, 0.44, 0.45,
    0.76, 0.58, 0.33, 0.47, 0.56,
    0.76, 0.58, 0.36, 0.48, 0.55,
    0.47, 0.38, 0.24, 0.54, 0.27,
]
scatter_log_mass_8_5_to_9_5 = [
    0.4, 0.38, 0.37, 0.36, 0.21,
    0.38, 0.35, 0.33, 0.26, 0.2,
    0.39, 0.36, 0.33, 0.3, 0.2,
    0.39, 0.37, 0.33, 0.32, 0.23,
    0.3, 0.27, 0.25, 0.17, 0.25,
]
scatter_log_mass_ge_9_5 = [
    0.32, 0.3, 0.47, 0.06, 0.37,
    0.31, 0.33, 0.41, 0.25, 0.17,
    0.31, 0.31, 0.42, 0.18, 0.23,
    0.32, 0.32, 0.44, 0.16, 0.27,
    0.33, 0.26, 0.25, 0.5, 0.22,
]
galaxy_count = [
    165, 154, 66, 31, 17,
    170, 172, 71, 31, 17,
    170, 171, 71, 31, 17,
    177, 171, 72, 31, 17,
    170, 171, 71, 31, 17,
]
err_left = [
    [0.65, None],
    [0.65, None],
    [0.5, None],
    [0.5, None],
    [0.5, None],
    [0.65, None],
    [0.65, None],
    [0.5, None],
    [0.5, None],
    [0.5, None],
    [0.65, None],
    [0.65, None],
    [0.5, None],
    [0.5, None],
    [0.5, None],
    [0.65, None],
    [0.65, None],
    [0.5, None],
    [0.5, None],
    [0.5, None],
    [0.65, None],
    [0.65, None],
    [0.5, None],
    [0.5, None],
    [0.5, None],
]
err_right = [
    [0.65, None],
    [0.65, None],
    [0.5, None],
    [0.5, None],
    [0.5, None],
    [0.65, None],
    [0.65, None],
    [0.5, None],
    [0.5, None],
    [0.5, None],
    [0.65, None],
    [0.65, None],
    [0.5, None],
    [0.5, None],
    [0.5, None],
    [0.65, None],
    [0.65, None],
    [0.5, None],
    [0.5, None],
    [0.5, None],
    [0.65, None],
    [0.65, None],
    [0.5, None],
    [0.5, None],
    [0.5, None],
]
