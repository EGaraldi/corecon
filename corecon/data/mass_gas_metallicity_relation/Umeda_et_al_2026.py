dictionary_tag = 'Umeda et al. 2026'
reference = 'Umeda, Ouchi, Nakajima, Watanabe, Harikane, Isobe, et al.; arXiv:2607.15515 (2026)'
url = 'https://arxiv.org/html/2607.15515'
description = (
    'Mass-binned grating spectra of galaxies from JWST lensing-cluster surveys. Uses redshift and '
    'mass medians for each stack. The direct- temperature and empirical measurements reuse the '
    'same grating data with different oxygen calibrations. Stacks can contain galaxies from other '
    'JWST lensing studies. The series axis identifies the source series. Data taken from Sections '
    'IV.4--IV.5, Tables 2 and 5.'
)
data_structure = 'points'
extracted = False
ndim = 3
dimensions_descriptors = ['redshift', 'log stellar mass [Msun]', 'series']
axes = [
    [6.59, 6.63, 'lensing field stacks direct electron temperature'],
    [6.49, 7.5, 'lensing field stacks direct electron temperature'],
    [6.51, 8.28, 'lensing field stacks direct electron temperature'],
    [6.59, 6.63, 'lensing field stacks empirical strong line'],
    [6.49, 7.5, 'lensing field stacks empirical strong line'],
    [6.51, 8.28, 'lensing field stacks empirical strong line'],
    [6.95, 9.42, 'lensing field stacks empirical strong line'],
]
values = [7.27, 7.5, 8.02, 7.27, 7.51, 7.9, 8.06]
err_up = [0.21, 0.08, 0.1, 0.06, 0.03, 0.05, 0.08]
err_down = [0.14, 0.08, 0.09, 0.07, 0.03, 0.07, 0.11]
upper_lim = False
lower_lim = False
stack_id = ['GM1', 'GM2', 'GM3', 'GM1', 'GM2', 'GM3', 'GM4']
galaxy_count = [22, 47, 36, 22, 47, 36, 8]
err_left = [
    [1.79, None],
    [1.51, None],
    [1.5, None],
    [1.79, None],
    [1.51, None],
    [1.5, None],
    [1.82, None],
]
err_right = [
    [2.92, None],
    [3.07, None],
    [1.99, None],
    [2.92, None],
    [3.07, None],
    [1.99, None],
    [2.36, None],
]
log10_stellar_mass_min = [5.69, 7.0, 8.02, 5.69, 7.0, 8.02, 9.11]
log10_stellar_mass_max = [6.97, 7.98, 8.95, 6.97, 7.98, 8.95, 9.85]
log10_stellar_mass_err_up = [0.28, 0.24, 0.43, 0.28, 0.24, 0.43, 0.13]
log10_stellar_mass_err_down = [0.56, 0.31, 0.16, 0.56, 0.31, 0.16, 0.15]
