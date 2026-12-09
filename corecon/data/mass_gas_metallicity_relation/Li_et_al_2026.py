dictionary_tag = 'Li et al. 2026'
reference = 'Li, Conselice, Westcott, Austin, Harvey, Adams, et al.; arXiv:2604.25632 (2026)'
url = 'https://arxiv.org/html/2604.25632'
description = (
    'Evaluates the environment-specific linear fits over the observed mass range of the '
    '4.5\\(<\\)z\\(<\\)7 subset. Redshift is the bin midpoint. Fit parameter errors are carried '
    'separately because slope and uncentred intercept are correlated. All values in each '
    'environment are evaluations of one fit. The series axis identifies the source series. Data '
    'taken from Section 3.1, Equation 1 and Figure 2.'
)
data_structure = 'points'
extracted = False
ndim = 3
dimensions_descriptors = ['redshift', 'log stellar mass [Msun]', 'series']
axes = [
    [5.75, 7.5, 'CEERS JADES field MZR'],
    [5.75, 8.0, 'CEERS JADES field MZR'],
    [5.75, 8.5, 'CEERS JADES field MZR'],
    [5.75, 9.0, 'CEERS JADES field MZR'],
    [5.75, 9.5, 'CEERS JADES field MZR'],
    [5.75, 7.5, 'CEERS JADES overdense MZR'],
    [5.75, 8.0, 'CEERS JADES overdense MZR'],
    [5.75, 8.5, 'CEERS JADES overdense MZR'],
    [5.75, 9.0, 'CEERS JADES overdense MZR'],
    [5.75, 9.5, 'CEERS JADES overdense MZR'],
]
values = [7.515, 7.68, 7.845, 8.01, 8.175, 7.69, 7.84, 7.99, 8.14, 8.29]
err_up = None
err_down = None
upper_lim = False
lower_lim = False
err_left = [
    [1.25, None],
    [1.25, None],
    [1.25, None],
    [1.25, None],
    [1.25, None],
    [1.25, None],
    [1.25, None],
    [1.25, None],
    [1.25, None],
    [1.25, None],
]
err_right = [
    [1.25, None],
    [1.25, None],
    [1.25, None],
    [1.25, None],
    [1.25, None],
    [1.25, None],
    [1.25, None],
    [1.25, None],
    [1.25, None],
    [1.25, None],
]
galaxy_count = [27, 27, 27, 27, 27, 29, 29, 29, 29, 29]
environment = [
    'field', 'field', 'field', 'field', 'field',
    'overdense', 'overdense', 'overdense', 'overdense', 'overdense',
]
slope = [0.33, 0.33, 0.33, 0.33, 0.33, 0.3, 0.3, 0.3, 0.3, 0.3]
slope_error = 0.05
uncentred_intercept = [5.04, 5.04, 5.04, 5.04, 5.04, 5.44, 5.44, 5.44, 5.44, 5.44]
intercept_error = [0.37, 0.37, 0.37, 0.37, 0.37, 0.4, 0.4, 0.4, 0.4, 0.4]
