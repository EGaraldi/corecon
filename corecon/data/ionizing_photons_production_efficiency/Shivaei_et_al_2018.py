dictionary_tag = 'Shivaei et al. 2018'
reference = 'Shivaei, Reddy, Siana, Shapley, Kriek, Mobasher, et al.; ApJ 855, 42 (2018)'
url = 'https://arxiv.org/html/1711.00013'
description = (
    'MOSDEF mean \\(\\log_{10}\\xi_{\\rm ion}\\) in Hz erg\\(^{-1}\\) using the Calzetti and SMC UV '
    'attenuation laws on the same observations. The sample-wide estimates use H-beta detections, '
    'assume zero Lyman-continuum escape, and use the midpoint of the rounded selection range. The '
    'two redshift bins use the reported representative redshifts and overlap the H-beta-detected '
    'sample. Data taken from the Abstract, Section 3 and Figure 1 for the sample-wide estimates '
    'and Section 3 and the Summary for the redshift bins.'
)
data_structure = 'points'
extracted = False
ndim = 2
dimensions_descriptors = ['redshift', 'series']
axes = [
    [2.0, 'MOSDEF Calzetti'],
    [1.5, 'MOSDEF Calzetti redshift bins'],
    [2.3, 'MOSDEF Calzetti redshift bins'],
    [2.0, 'MOSDEF SMC'],
    [1.5, 'MOSDEF SMC redshift bins'],
    [2.3, 'MOSDEF SMC redshift bins'],
]
values = [25.06, 25.05, 25.13, 25.34, 25.29, 25.36]
err_up = None
err_down = None
upper_lim = False
lower_lim = False
uv_attenuation_law = ['Calzetti', 'Calzetti', 'Calzetti', 'SMC', 'SMC', 'SMC']
escape_fraction_assumed = 0
err_left = [0.63, 0.1, 0.3, 0.63, 0.1, 0.3]
err_right = [0.61, 0.5, 0.3, 0.61, 0.5, 0.3]
population_observed_scatter_dex = [0.36, None, None, None, None, None]
population_intrinsic_scatter_dex = [0.28, None, None, None, None, None]
