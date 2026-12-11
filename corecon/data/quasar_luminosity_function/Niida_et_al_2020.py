dictionary_tag = 'Niida et al. 2020'
reference = 'Niida, Nagao, Ikeda, Akiyama, Matsuoka, He, et al.; ApJ 904, 89 (2020)'
url = 'https://arxiv.org/html/2010.00481'
description = (
    'Rest-frame 1450-Angstrom quasar luminosity function from HSC S16A-Wide2 and SDSS DR7. '
    'Redshifts use the quoted sample means. The full HSC mean (z = 4.91) represents the two '
    'faint bins (i > 23.1) which are sensitive to point-like galaxy contamination, while the '
    'brighter HSC sample (i < 23.1, z = 4.87) supplies the QLF fit. The SDSS sample (z = 4.75) '
    'uses a spectroscopic selection from the DR7 catalog. For the N_corr = 1 SDSS bin at '
    'M_1450 = -28.13 (Phi = (0.0092 +/- 0.0092) x 10^-8 Mpc^-3 mag^-1), the linear lower bound '
    'reaches zero, so err_down is set to None and upper_lim = True per CoReCon convention. The '
    'series axis identifies the source series. Data taken from Section 4.1 and Table 3.'
)
data_structure = 'points'
extracted = False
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
    [4.75, -26.13, 'SDSS DR7'],
    [4.75, -26.38, 'SDSS DR7'],
    [4.75, -26.63, 'SDSS DR7'],
    [4.75, -26.88, 'SDSS DR7'],
    [4.75, -27.13, 'SDSS DR7'],
    [4.75, -27.38, 'SDSS DR7'],
    [4.75, -27.63, 'SDSS DR7'],
    [4.75, -27.88, 'SDSS DR7'],
    [4.75, -28.13, 'SDSS DR7'],
    [4.75, -28.38, 'SDSS DR7'],
    [4.75, -28.63, 'SDSS DR7'],
]
values = [
    -7.920819, -8.221849, -7.744727, -7.525784, -7.109020, -7.268411, -6.970616, -6.903090,
    -6.636388, -6.161781,
    -8.194499, -8.112383, -8.202040, -8.301899, -8.557520, -8.673664, -9.080922, -9.259637,
    -10.036212, -9.744727, -9.744727,
]
err_up = [
    0.364864, 0.520702, 0.294956, 0.223884, 0.133916, 0.163281, 0.113631, 0.104487,
    0.075721, 0.041450,
    0.102984, 0.046376, 0.049613, 0.055483, 0.073394, 0.081904, 0.126245, 0.151732,
    0.301030, 0.236089, 0.236089,
]
err_down = [
    0.455932, 0.778151, 0.341459, 0.246330, 0.138931, 0.171682, 0.115570, 0.105684,
    0.075810, 0.045828,
    0.135255, 0.051927, 0.056021, 0.063623, 0.088371, 0.101027, 0.178715, 0.235213,
    None, 0.556303, 0.556303,
]
upper_lim = [
    False, False, False, False, False, False, False, False,
    False, False,
    False, False, False, False, False, False, False, False, True, False, False,
]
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
    False, False, False, False, False, False, False, False, True, False, False,
]
