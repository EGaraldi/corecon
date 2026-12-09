dictionary_tag = 'Khusanova et al. 2021'
reference = 'Khusanova, Bethermin, Le F\\`{e}vre, Capak, Faisst, Schaerer, et al.; A\\&A 649, A152 (2021)'
url = 'https://arxiv.org/html/2007.08384'
description = (
    'Log10 dust-obscured SFR density in Msun yr\\(^{-1}\\) cMpc\\(^{-3}\\) from stacks of ALPINE '
    '158-micron continuum, including individual detections and non- detections. The combined '
    'estimate uses both UV luminosity and stellar-mass function proxies. The alternative '
    'integrations share the same stacks and their source selection. The series axis identifies the '
    'source series. Data taken from Section 4, Figures 5--7 and Table 2.'
)
data_structure = 'points'
extracted = False
ndim = 2
dimensions_descriptors = ['redshift', 'series']
axes = [
    [4.5, 'ALPINE UVLF+GSMF'],
    [5.5, 'ALPINE UVLF+GSMF'],
    [4.5, 'ALPINE UVLF+GSMF observed-range lower limits'],
    [5.5, 'ALPINE UVLF+GSMF observed-range lower limits'],
    [4.5, 'ALPINE UV luminosity function'],
    [5.5, 'ALPINE UV luminosity function'],
    [4.5, 'ALPINE stellar mass function'],
    [5.5, 'ALPINE stellar mass function'],
]
values = [-1.28, -1.6, -2.44, -2.67, -1.48, -1.64, -1.07, -1.5]
err_up = [0.38, 0.36, None, None, 0.24, 0.23, 0.28, 0.38]
err_down = [0.36, 0.28, None, None, 0.25, 0.24, 0.23, 0.39]
upper_lim = False
lower_lim = [False, False, True, True, False, False, False, False]
limit_confidence_level = None
err_left = [0.1, 0.4, 0.1, 0.4, 0.1, 0.4, 0.1, 0.4]
err_right = [0.15, 0.3, 0.15, 0.3, 0.15, 0.3, 0.15, 0.3]
contribution = 'dust-obscured star formation'
