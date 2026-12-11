dictionary_tag = 'Stanton et al. 2024'
reference = "Stanton, Cullen, McLure, Shapley, Arellano-C\\'{o}rdova, Begley, et al.; MNRAS 532, 3102 (2024)"
url = 'https://arxiv.org/html/2405.00774'
description = (
    'Gas-phase abundances for the new low- and high-mass KMOS composites under the B18, C20 and '
    'S24 calibrations. Redshifts represent the sample median (z=3.5). All values are converted '
    "from log(Z_g/Z_sun) using the paper's Asplund et al. (2009) solar oxygen abundance of 8.69. "
    'Data taken from Table 3 (median stellar masses and B18 composite values) and Appendix Table A1 '
    '(C20 and S24 composite values).'
)
data_structure = 'points'
extracted = False
ndim = 3
dimensions_descriptors = ['redshift', 'log stellar mass [Msun]', 'series']
axes = [
    [3.5, 9.23, 'KMOS B18 gas-phase stacks'],
    [3.5, 9.68, 'KMOS B18 gas-phase stacks'],
    [3.5, 9.23, 'KMOS C20 gas-phase calibration'],
    [3.5, 9.68, 'KMOS C20 gas-phase calibration'],
    [3.5, 9.23, 'KMOS S24 gas-phase calibration'],
    [3.5, 9.68, 'KMOS S24 gas-phase calibration'],
]
values = [8.23, 8.37, 8.23, 8.32, 8.28, 8.41]
err_up = [0.05, 0.04, 0.04, 0.03, 0.08, 0.06]
err_down = [0.05, 0.04, 0.04, 0.03, 0.08, 0.06]
upper_lim = False
lower_lim = False
