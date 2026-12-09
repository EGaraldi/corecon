dictionary_tag = 'Laseter et al. 2025'
reference = 'Laseter, Maseda, Simmonds, Endsley, Stark, Bunker, et al.; ApJ 988, 73 (2025)'
url = 'https://arxiv.org/html/2412.04542'
description = (
    'JADES EW subsets. Medians of the JADES spectroscopic H-alpha-based log10 xi\\_ion\\(^{HII}\\) '
    'distributions in Hz erg\\(^{-1}\\), grouped by H-beta+[O III] equivalent width. Redshifts are '
    'the sample medians. The quoted standard deviations describe galaxy-to-galaxy scatter. '
    'Selection depends on EW and on the availability of JADES spectroscopy. '
    'JADES-GN+189.16215+62.26381. Individual spectroscopic log10 xi\\_ion\\(^{HII}\\) in Hz '
    'erg\\(^{-1}\\) for an auroral [O III] emitter. It uses dust-corrected Balmer luminosity and UV '
    'continuum. The associated direct gas oxygen abundance is 7.30 \\(\\pm\\) 0.12. The series axis '
    'identifies the source series. Data taken from Section 4 and Figure 1 (JADES EW subsets). '
    'Section 5.1 and Figure 4 (JADES-GN+189.16215+62.26381).'
)
data_structure = 'points'
extracted = False
ndim = 2
dimensions_descriptors = ['redshift', 'series']
axes = [
    [2.59, 'JADES EW subsets'],
    [3.62, 'JADES EW subsets'],
    [5.8, 'JADES EW subsets'],
    [6.3, 'JADES-GN+189.16215+62.26381'],
]
values = [25.22, 25.52, 25.52, 25.8]
err_up = [None, None, None, 0.01]
err_down = [None, None, None, 0.01]
upper_lim = False
lower_lim = False
sample_size = [27, 116, 31, None]
population_scatter_dex = [0.48, 0.33, 0.27, None]
blend_equivalent_width_min_A = [None, 200, 750, None]
blend_equivalent_width_max_A = [200, 750, None, None]
source_id = [None, None, None, 'JADES-GN+189.16215+62.26381']
oxygen_abundance_12pluslog = [None, None, None, 7.3]
oxygen_abundance_error_dex = [None, None, None, 0.12]
