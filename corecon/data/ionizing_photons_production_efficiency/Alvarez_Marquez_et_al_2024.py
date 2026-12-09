dictionary_tag = 'Alvarez-Marquez et al. 2024'
reference = '\\\'{A}lvarez-M\\\'{a}rquez, Colina, Crespo G\\\'{o}mez, Rinaldi, Melinder, \\"{O}stlin, et al.; A\\&A 686, A85 (2024)'
url = 'https://arxiv.org/html/2309.06319'
description = (
    'Log10 efficiency in Hz erg\\(^{-1}\\) for strongly lensed MACS1149-JD1 from JWST/MIRI H-alpha '
    'and the rest-UV continuum. The paper denotes this ratio zeta\\_ion. It uses zero LyC escape '
    'and an H-alpha conversion at electron temperature 15000 K. The galaxy-integrated and '
    'spatially resolved clump measurements share the same galaxy. The series axis identifies the '
    'source series. Data taken from Table 1 and Section 4.3.'
)
data_structure = 'points'
extracted = False
ndim = 2
dimensions_descriptors = ['redshift', 'series']
axes = [
    [9.1092, 'MACS1149-JD1 clump N'],
    [9.1092, 'MACS1149-JD1 clump S'],
    [9.1092, 'MACS1149-JD1 integrated galaxy'],
]
values = [25.91, 25.47, 25.55]
err_up = [0.09, 0.03, 0.03]
err_down = [0.09, 0.03, 0.03]
upper_lim = False
lower_lim = False
source_id = 'MACS1149-JD1'
region = ['clump N', 'clump S', 'integrated galaxy']
redshift_statistical_error = 0.0002
UV_magnitude = [-17.4, -18.9, -19.2]
escape_fraction_assumed = 0
