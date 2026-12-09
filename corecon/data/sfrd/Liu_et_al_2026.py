dictionary_tag = 'Liu et al. 2026'
reference = 'Liu, Dunlop, McLure, McLeod, Barrufet, Carnall, et al.; MNRAS 545, staf1961 (2026)'
url = 'https://arxiv.org/html/2503.07774'
description = (
    'Log10 star formation rate density in Msun yr\\(^{-1}\\) cMpc\\(^{-3}\\). The directly selected mm '
    'component and the model-corrected obscured total describe overlapping galaxies. Redshift '
    'coordinates are the selection-bin midpoints. The series axis identifies the source series. '
    'Data taken from Section 4 and Table 3.'
)
data_structure = 'points'
extracted = False
ndim = 2
dimensions_descriptors = ['redshift', 'series']
axes = [
    [0.5, 'PRIMER COSMOS ALMA-detected component'],
    [1.5, 'PRIMER COSMOS ALMA-detected component'],
    [2.5, 'PRIMER COSMOS ALMA-detected component'],
    [3.5, 'PRIMER COSMOS ALMA-detected component'],
    [4.5, 'PRIMER COSMOS ALMA-detected component'],
    [5.5, 'PRIMER COSMOS ALMA-detected component'],
    [6.5, 'PRIMER COSMOS ALMA-detected component'],
    [2.5, 'PRIMER COSMOS incompleteness-corrected obscured'],
    [3.5, 'PRIMER COSMOS incompleteness-corrected obscured'],
    [4.5, 'PRIMER COSMOS incompleteness-corrected obscured'],
    [5.5, 'PRIMER COSMOS incompleteness-corrected obscured'],
    [6.5, 'PRIMER COSMOS incompleteness-corrected obscured'],
]
values = [-2.21, -2.09, -1.61, -2.16, -2.15, -2.55, -4.05, -1.0, -1.48, -1.85, -1.97, -2.42]
err_up = [0.12, 0.05, 0.05, 0.06, 0.15, 0.13, 0.43, 0.03, 0.06, 0.12, 0.16, 0.32]
err_down = [0.12, 0.05, 0.05, 0.06, 0.15, 0.13, 0.43, 0.03, 0.06, 0.12, 0.16, 0.32]
upper_lim = False
lower_lim = False
population = [
    'ALMA-detected component', 'ALMA-detected component', 'ALMA-detected component',
    'ALMA-detected component', 'ALMA-detected component', 'ALMA-detected component',
    'ALMA-detected component',
    'incompleteness-corrected obscured', 'incompleteness-corrected obscured',
    'incompleteness-corrected obscured', 'incompleteness-corrected obscured',
    'incompleteness-corrected obscured',
]
err_left = 0.5
err_right = 0.5
