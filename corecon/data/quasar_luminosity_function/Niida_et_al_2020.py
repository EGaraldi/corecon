dictionary_tag = 'Niida et al. 2020'
reference = 'Niida, Nagao, Ikeda, Akiyama, Matsuoka, He, et al.; ApJ 904, 89 (2020)'
url = 'https://arxiv.org/html/2010.00481'
description = (
    'Digitized the rest-frame 1450-Angstrom quasar luminosity function. Redshifts use the quoted '
    'sample means. The full HSC mean represents the two faint bins which are sensitive to '
    'contamination. The brighter HSC sample supplies the fit. The SDSS sample uses a spectroscopic '
    'selection and is drawn from the same DR7 catalogue used in other measurements. The lowest '
    'SDSS uncertainty endpoint is unavailable. The series axis identifies the source series. Data '
    'taken from Section 4.1 and Figure 7.'
)
data_structure = 'points'
extracted = True
ndim = 3
dimensions_descriptors = ['redshift', 'M_1450', 'series']
axes = [
    [4.87, -27.07, 'HSC i below 23.1'],
    [4.87, -26.57, 'HSC i below 23.1'],
    [4.87, -26.07, 'HSC i below 23.1'],
    [4.87, -25.57, 'HSC i below 23.1'],
    [4.87, -25.07, 'HSC i below 23.1'],
    [4.87, -24.57, 'HSC i below 23.1'],
    [4.87, -24.07, 'HSC i below 23.1'],
    [4.87, -23.57, 'HSC i below 23.1'],
    [4.91, -23.07, 'HSC i above 23.1'],
    [4.91, -22.57, 'HSC i above 23.1'],
    [4.75, -26.125, 'SDSS DR7'],
    [4.75, -26.375, 'SDSS DR7'],
    [4.75, -26.625, 'SDSS DR7'],
    [4.75, -26.875, 'SDSS DR7'],
    [4.75, -27.125, 'SDSS DR7'],
    [4.75, -27.375, 'SDSS DR7'],
    [4.75, -27.625, 'SDSS DR7'],
    [4.75, -27.875, 'SDSS DR7'],
    [4.75, -28.125, 'SDSS DR7'],
    [4.75, -28.375, 'SDSS DR7'],
    [4.75, -28.625, 'SDSS DR7'],
]
values = [
    -7.921, -8.219, -7.745, -7.526, -7.109, -7.268, -6.972, -6.904,
    -6.636, -6.162,
    -8.195, -8.112, -8.202, -8.302, -8.557, -8.673, -9.08, -9.256, -10.035, -9.734, -9.734,
]
err_up = [
    0.365, 0.519, 0.295, 0.224, 0.134, 0.163, 0.112, 0.104,
    0.076, 0.041,
    0.103, 0.046, 0.05, 0.055, 0.073, 0.082, 0.125, 0.149, 0.301, 0.232, 0.232,
]
err_down = [
    0.451, 0.762, 0.341, 0.246, 0.139, 0.172, 0.115, 0.106,
    0.077, 0.046,
    0.135, 0.052, 0.056, 0.064, 0.088, 0.102, 0.176, 0.228, None, 0.533, 0.533,
]
upper_lim = False
lower_lim = False
sample_selection = [
    'HSC i\\(<\\)23.1', 'HSC i\\(<\\)23.1', 'HSC i\\(<\\)23.1', 'HSC i\\(<\\)23.1',
    'HSC i\\(<\\)23.1', 'HSC i\\(<\\)23.1', 'HSC i\\(<\\)23.1', 'HSC i\\(<\\)23.1',
    'HSC i\\(>\\)23.1', 'HSC i\\(>\\)23.1',
    'SDSS DR7', 'SDSS DR7', 'SDSS DR7', 'SDSS DR7', 'SDSS DR7', 'SDSS DR7', 'SDSS DR7',
    'SDSS DR7', 'SDSS DR7', 'SDSS DR7', 'SDSS DR7',
]
lower_error_clipped = [
    False, False, False, False, False, False, False, False,
    False, False,
    True, True, True, True, True, True, True, True, True, True, True,
]
