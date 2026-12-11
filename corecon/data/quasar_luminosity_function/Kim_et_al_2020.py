dictionary_tag = 'Kim et al. 2020'
reference = 'Kim, Im, Jeon, Kim, Pak, Hyun, et al.; ApJ 904, 111 (2020)'
url = 'https://arxiv.org/html/2010.05859'
description = (
    'IMS binned quasar luminosity function with rebinned Yang et al. (2016) SDSS bright bins '
    '(M_1450 < -27). Table 5 lists three distinct series separated by the series axis: Case 1 (IMS '
    'broadband-selected sample, 9 bins; note that Kim et al. exclude the single M_1450 = -27.25 '
    'IMS quasar from their parametric QLF fits), Case 2 (IMS broadband+medium-band sample, 8 '
    'bins), and SDSS (Yang et al. 2016) (4 rebinned SDSS bins). Values are log10 comoving '
    'Mpc\\(^{-3}\\) mag\\(^{-1}\\). For the three N = 1 IMS bins where the linear lower error '
    'endpoint reaches zero, err_down is set to None and upper_lim = True per CoReCon convention, '
    'while the original linear errors are retained in phi_err_linear. Data taken from Section '
    'III.4 and Table 5.'
)
data_structure = 'points'
extracted = False
ndim = 3
dimensions_descriptors = ['redshift', 'M_1450', 'series']
axes = [
    [5, -27.25, 'Case 1'],
    [5, -26.75, 'Case 1'],
    [5, -26.25, 'Case 1'],
    [5, -25.75, 'Case 1'],
    [5, -25.25, 'Case 1'],
    [5, -24.75, 'Case 1'],
    [5, -24.25, 'Case 1'],
    [5, -23.75, 'Case 1'],
    [5, -23.25, 'Case 1'],
    [5, -26.75, 'Case 2'],
    [5, -26.25, 'Case 2'],
    [5, -25.75, 'Case 2'],
    [5, -25.25, 'Case 2'],
    [5, -24.75, 'Case 2'],
    [5, -24.25, 'Case 2'],
    [5, -23.75, 'Case 2'],
    [5, -23.25, 'Case 2'],
    [5, -28.75, 'SDSS (Yang et al. 2016)'],
    [5, -28.25, 'SDSS (Yang et al. 2016)'],
    [5, -27.75, 'SDSS (Yang et al. 2016)'],
    [5, -27.25, 'SDSS (Yang et al. 2016)'],
]
values = [
    -8.327902142, -8.327902142, -7.821023053, -7.782516056, -7.511449283,
    -7.317854924, -7.150580586, -7.229147988, -6.98254927,
    -8.148741651, -7.707743929, -7.716698771, -7.540607512, -7.289882635,
    -7.259637311, -7.158015195, -7.166852888,
    -10.187086643, -9.89279003, -9.13667714, -8.818156412,
]
err_up = [
    0.301029996, 0.301029996, 0.19760001, 0.197489404, 0.160784142,
    0.139368452, 0.119530267, 0.139238534, 0.148683241,
    0.301029996, 0.197702408, 0.1981414, 0.176091259, 0.148419832,
    0.148939013, 0.148797887, 0.197857169,
    0.232409622, 0.176091259, 0.081159812, 0.061194461,
]
err_down = [
    None, None, 0.372796973, 0.372385904, 0.258101795,
    0.206473888, 0.165472283, 0.206185947, 0.227870017,
    None, 0.373177979, 0.37481621, 0.301029996, 0.227243782,
    0.228479329, 0.228142983, 0.373754624,
    0.534159756, 0.301029996, 0.099894867, 0.071253878,
]
upper_lim = [
    True, True, False, False, False, False, False, False, False,
    True, False, False, False, False, False, False, False,
    False, False, False, False,
]
lower_lim = False
err_left = [
    [0.3, None],
    [0.3, None],
    [0.3, None],
    [0.3, None],
    [0.3, None],
    [0.3, None],
    [0.3, None],
    [0.3, None],
    [0.3, None],
    [0.3, None],
    [0.3, None],
    [0.3, None],
    [0.3, None],
    [0.3, None],
    [0.3, None],
    [0.3, None],
    [0.3, None],
    [0.3, None],
    [0.3, None],
    [0.3, None],
    [0.3, None],
]
err_right = [
    [0.4, None],
    [0.4, None],
    [0.4, None],
    [0.4, None],
    [0.4, None],
    [0.4, None],
    [0.4, None],
    [0.4, None],
    [0.4, None],
    [0.4, None],
    [0.4, None],
    [0.4, None],
    [0.4, None],
    [0.4, None],
    [0.4, None],
    [0.4, None],
    [0.4, None],
    [0.4, None],
    [0.4, None],
    [0.4, None],
    [0.4, None],
]
magnitude_bin_width = 0.5
n_quasars = [
    1, 1, 3, 3, 5, 7, 10, 7, 6,
    1, 3, 3, 4, 6, 6, 6, 3,
    2, 4, 23, 45,
]
survey = [
    'IMS', 'IMS', 'IMS', 'IMS', 'IMS', 'IMS', 'IMS', 'IMS', 'IMS',
    'IMS', 'IMS', 'IMS', 'IMS', 'IMS', 'IMS', 'IMS', 'IMS',
    'SDSS', 'SDSS', 'SDSS', 'SDSS',
]
phi_err_linear = [
    4.7e-09, 4.7e-09, 8.7e-09, 9.5e-09, 1.38e-08, 1.82e-08, 2.24e-08, 2.23e-08, 4.25e-08,
    7.1e-09, 1.13e-08, 1.11e-08, 1.44e-08, 2.09e-08, 2.25e-08, 2.84e-08, 3.93e-08,
    4.6e-11, 6.4e-11, 1.5e-10, 2.3e-10,
]
