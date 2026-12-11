dictionary_tag = 'Saracco et al. 2023'
reference = 'Saracco, La Barbera, De Propris, Bevacqua, Marchesini, De Lucia, et al.; MNRAS 520, 3027 (2023)'
url = 'https://arxiv.org/html/2301.09653'
description = (
    'Mass-weighted stellar [Z/H] from STARLIGHT and pPXF fits with E-MILES to the same stacked '
    'spectra of quiescent VANDELS galaxies. The corresponding luminosity-weighted metallicities '
    'and errors are also recorded. Data taken from Section 4.1 and Table 1.'
)
data_structure = 'points'
extracted = False
ndim = 3
dimensions_descriptors = ['redshift', 'log stellar mass [Msun]', 'series']
axes = [
    [1.2, 10.2, 'STARLIGHT'],
    [1.2, 10.55, 'STARLIGHT'],
    [1.2, 10.8, 'STARLIGHT'],
    [1.2, 11, 'STARLIGHT'],
    [1.2, 11.2, 'STARLIGHT'],
    [1.2, 11.5, 'STARLIGHT'],
    [1.2, 10.2, 'pPXF'],
    [1.2, 10.55, 'pPXF'],
    [1.2, 10.8, 'pPXF'],
    [1.2, 11, 'pPXF'],
    [1.2, 11.2, 'pPXF'],
    [1.2, 11.5, 'pPXF'],
]
values = [0.05, 0.07, 0.12, 0.16, 0.17, 0.17, -0.04, -0.03, 0.07, 0.09, 0.07, 0.06]
err_up = [0.06, 0.1, 0.1, 0.08, 0.1, 0.04, 0.06, 0.1, 0.1, 0.08, 0.1, 0.04]
err_down = [0.06, 0.1, 0.1, 0.08, 0.1, 0.04, 0.06, 0.1, 0.1, 0.08, 0.1, 0.04]
upper_lim = False
lower_lim = False
err_left = [
    [0.2, None],
    [0.2, None],
    [0.2, None],
    [0.2, None],
    [0.2, None],
    [0.2, None],
    [0.2, None],
    [0.2, None],
    [0.2, None],
    [0.2, None],
    [0.2, None],
    [0.2, None],
]
err_right = [
    [0.2, None],
    [0.2, None],
    [0.2, None],
    [0.2, None],
    [0.2, None],
    [0.2, None],
    [0.2, None],
    [0.2, None],
    [0.2, None],
    [0.2, None],
    [0.2, None],
    [0.2, None],
]
luminosity_weighted_metallicity = [
    -0.13, -0.09, 0.01, 0.0, 0.1, 0.03,
    -0.17, -0.11, -0.02, -0.05, 0.04, -0.08,
]
luminosity_weighted_metallicity_err = [
    0.09, 0.1, 0.1, 0.1, 0.1, 0.06,
    0.09, 0.1, 0.1, 0.1, 0.1, 0.06,
]
