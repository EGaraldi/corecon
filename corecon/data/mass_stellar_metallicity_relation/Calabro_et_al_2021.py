dictionary_tag = 'Calabro et al. 2021'
reference = 'Calabr\\`{o}, Castellano, Pentericci, Fontanot, Menci, Cullen, et al.; A\\&A 646, A39 (2021)'
url = 'https://arxiv.org/html/2011.06615'
description = (
    'Stellar metallicity log10(Zstar/Zsun) from the joint calibration of the 1501 and 1719 '
    'Angstrom UV absorption indices in VANDELS mass- binned stacks. Redshifts are spectroscopic '
    'sample medians. The full and redshift-split stacks reuse galaxies, with likely VANDELS '
    'overlap with Cullen et al. (2019). The series axis identifies the source series. Data taken '
    'from Section 3.1, Figure 5 and Table 3 panels A--B.'
)
data_structure = 'points'
extracted = False
ndim = 3
dimensions_descriptors = ['redshift', 'log stellar mass [Msun]', 'series']
axes = [
    [3.38, 9.0, 'VANDELS MZR full'],
    [3.38, 9.39, 'VANDELS MZR full'],
    [3.38, 9.62, 'VANDELS MZR full'],
    [3.38, 9.84, 'VANDELS MZR full'],
    [3.38, 10.17, 'VANDELS MZR full'],
    [2.58, 9.33, 'VANDELS MZR split'],
    [2.58, 9.57, 'VANDELS MZR split'],
    [2.58, 9.79, 'VANDELS MZR split'],
    [2.58, 10.09, 'VANDELS MZR split'],
    [3.54, 9.1, 'VANDELS MZR split'],
    [3.54, 9.56, 'VANDELS MZR split'],
    [3.54, 9.92, 'VANDELS MZR split'],
]
values = [-1.08, -0.84, -0.85, -0.63, -0.61, -0.82, -0.81, -0.67, -0.59, -1.13, -0.83, -0.78]
err_up = [0.22, 0.16, 0.11, 0.11, 0.13, 0.14, 0.14, 0.15, 0.12, 0.23, 0.17, 0.15]
err_down = [0.22, 0.16, 0.11, 0.11, 0.13, 0.14, 0.14, 0.15, 0.12, 0.23, 0.17, 0.15]
upper_lim = False
lower_lim = False
err_left = [
    [1.38, None],
    [1.38, None],
    [1.38, None],
    [1.38, None],
    [1.38, None],
    [0.58, None],
    [0.58, None],
    [0.58, None],
    [0.58, None],
    [0.54, None],
    [0.54, None],
    [0.54, None],
]
err_right = [
    [1.62, None],
    [1.62, None],
    [1.62, None],
    [1.62, None],
    [1.62, None],
    [0.42, None],
    [0.42, None],
    [0.42, None],
    [0.42, None],
    [1.46, None],
    [1.46, None],
    [1.46, None],
]
log10_mass_bin_min = [8.3, 9.25, 9.5, 9.75, 10.0, 8.8, 9.5, 9.7, 9.9, 8.3, 9.4, 9.7]
log10_mass_bin_max = [9.25, 9.5, 9.75, 10.0, 10.6, 9.5, 9.7, 9.9, 10.6, 9.4, 9.7, 10.6]
log10_mass_spread = [0.2, 0.06, 0.06, 0.06, 0.1, 0.1, 0.03, 0.04, 0.11, 0.18, 0.08, 0.15]
galaxy_count = [207, 147, 184, 110, 83, 50, 50, 40, 48, 247, 148, 135]
