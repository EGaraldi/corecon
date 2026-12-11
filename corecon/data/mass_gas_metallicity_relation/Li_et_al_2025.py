dictionary_tag = 'Li et al. 2025'
reference = 'Li, Kakiichi, Christensen, Cai, Dekel, Fan, et al.; A\\&A 703, A106 (2025)'
url = 'https://arxiv.org/html/2504.18616'
description = (
    'Gas oxygen abundances inferred with the Sanders et al. (2024) R3 calibration for stacked '
    'profiles with H-beta coverage. Alternatives using the Chakraborty et al. (2025) calibration '
    '(column header C24 in Table A.2, cited as C25 in the text) share the same spectra. The '
    'redshift coordinate is the midpoint of the H-beta-covered selection at 5.5 to 6.94. The '
    'environment splits and mass-matched stacks overlap the full data. The series axis identifies '
    'the source series. Data taken from Section 4.2, Figure 5 and Table A.2.'
)
data_structure = 'points'
extracted = False
ndim = 3
dimensions_descriptors = ['redshift', 'log stellar mass [Msun]', 'series']
axes = [
    [6.22, 7.68, 'ASPIRE EIGER all stacks'],
    [6.22, 8.16, 'ASPIRE EIGER all stacks'],
    [6.22, 8.57, 'ASPIRE EIGER all stacks'],
    [6.22, 7.73, 'ASPIRE EIGER cluster stacks'],
    [6.22, 8.23, 'ASPIRE EIGER cluster stacks'],
    [6.22, 8.67, 'ASPIRE EIGER cluster stacks'],
    [6.22, 7.67, 'ASPIRE EIGER field stacks'],
    [6.22, 8.12, 'ASPIRE EIGER field stacks'],
    [6.22, 8.55, 'ASPIRE EIGER field stacks'],
    [6.22, 8.23, 'ASPIRE EIGER mass-matched environment stacks'],
    [6.22, 8.22, 'ASPIRE EIGER mass-matched environment stacks'],
]
values = [7.31, 7.45, 7.56, 7.35, 7.51, 7.69, 7.3, 7.36, 7.5, 7.64, 7.44]
err_up = [0.21, 0.2, 0.18, 0.21, 0.19, 0.17, 0.22, 0.2, 0.19, 0.17, 0.19]
err_down = [0.21, 0.2, 0.18, 0.21, 0.19, 0.17, 0.22, 0.2, 0.19, 0.17, 0.19]
upper_lim = False
lower_lim = False
err_left = [
    [0.72, None],
    [0.72, None],
    [0.72, None],
    [0.72, None],
    [0.72, None],
    [0.72, None],
    [0.72, None],
    [0.72, None],
    [0.72, None],
    [0.72, None],
    [0.72, None],
]
err_right = [
    [0.72, None],
    [0.72, None],
    [0.72, None],
    [0.72, None],
    [0.72, None],
    [0.72, None],
    [0.72, None],
    [0.72, None],
    [0.72, None],
    [0.72, None],
    [0.72, None],
]
log10_stellar_mass_err_up = [0.13, 0.13, 0.27, 0.13, 0.1, 0.18, 0.13, 0.14, 0.27, 0.46, 0.48]
log10_stellar_mass_err_down = [0.24, 0.17, 0.15, 0.23, 0.19, 0.2, 0.24, 0.16, 0.14, 0.51, 0.5]
alternative_Chakraborty_oxygen_abundance = [
    7.37, 7.51, 7.63,
    7.41, 7.59, 7.83,
    7.37, 7.43, 7.58,
    7.75, 7.51,
]
alternative_Chakraborty_oxygen_abundance_error_dex = [
    0.2, 0.19, 0.18,
    0.21, 0.18, 0.17,
    0.21, 0.2, 0.18,
    0.16, 0.19,
]
galaxy_count = [74, 91, 95, 28, 33, 24, 47, 57, 64, 85, 85]
environment = [
    'All (Mass bin)', 'all', 'all',
    'Cluster (Mass bin)', 'cluster', 'cluster',
    'Field (Mass bin)', 'field', 'field',
    'Full Cluster', 'Mass-Matched Field',
]
