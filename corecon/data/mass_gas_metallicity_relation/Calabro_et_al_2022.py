dictionary_tag = 'Calabro et al. 2022'
reference = 'Calabr\\`{o}, Guaita, Pentericci, Fontanot, Castellano, De Lucia, et al.; A\\&A 664, A75 (2022)'
url = 'https://arxiv.org/pdf/2203.04934'
description = (
    'Medians and their uncertainties for the 21 NIRVANDELS star-forming galaxies in the gas-phase '
    'MZR analysis. Adopts a solar oxygen abundance of 8.69. Abundances use the Bian et al. strong- '
    'line diagnostics. Redshift is the sample range midpoint. The environmental diagnostics reuse '
    'the same spectra. The series axis identifies the source series. Data taken from Section 3.2, '
    'Table 2 and Figure 7.'
)
data_structure = 'points'
extracted = True
ndim = 3
dimensions_descriptors = ['redshift', 'log stellar mass [Msun]', 'series']
axes = [
    [3.375, 9.623, 'NIRVANDELS gas MZR local density high'],
    [3.375, 10.157, 'NIRVANDELS gas MZR local density high'],
    [3.375, 9.12, 'NIRVANDELS gas MZR local density low'],
    [3.375, 9.631, 'NIRVANDELS gas MZR local density low'],
    [3.375, 9.112, 'NIRVANDELS gas MZR structure field'],
    [3.375, 9.584, 'NIRVANDELS gas MZR structure field'],
    [3.375, 9.647, 'NIRVANDELS gas MZR structure members'],
    [3.375, 10.149, 'NIRVANDELS gas MZR structure members'],
]
values = [8.182, 8.454, 8.116, 8.249, 8.11, 8.254, 8.16, 8.46]
err_up = [0.055, 0.111, 0.105, 0.044, 0.105, 0.05, 0.055, 0.111]
err_down = [0.055, 0.105, 0.111, 0.039, 0.105, 0.061, 0.055, 0.111]
upper_lim = False
lower_lim = False
environment = [
    'local density high', 'local density high',
    'local density low', 'local density low',
    'structure field', 'structure field',
    'structure members', 'structure members',
]
err_left = [
    [0.425, None],
    [0.425, None],
    [0.425, None],
    [0.425, None],
    [0.425, None],
    [0.425, None],
    [0.425, None],
    [0.425, None],
]
err_right = [
    [0.425, None],
    [0.425, None],
    [0.425, None],
    [0.425, None],
    [0.425, None],
    [0.425, None],
    [0.425, None],
    [0.425, None],
]
mid_mass_environment_offset_dex = [-0.07, -0.07, -0.07, -0.07, -0.1, -0.1, -0.1, -0.1]
mid_mass_environment_offset_error_dex = [0.06, 0.06, 0.06, 0.06, 0.05, 0.05, 0.05, 0.05]
