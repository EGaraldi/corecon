dictionary_tag = 'Jain et al. 2026'
reference = 'Jain, Sanders, Khostovan, Jones, Shapley, Reddy, et al.; ApJ 1000, 109 (2026)'
url = 'https://arxiv.org/html/2508.18369'
description = (
    'Gas-phase oxygen abundance evaluated at \\(\\log_{10}(M_\\star/M_\\odot)=10\\) for the power-law '
    'and turnover fits. The diagnostics share survey stacks, including DEIMOS and MOSDEF and '
    'literature stacks at high redshift. Fit parameters and their reported errors accompany the '
    'abundances. Data taken from Section IV.2, Equation 3 for the power-law fits and Equation 2 '
    'for the turnover fits. Tables 3, 4 and 5 give the oxygen-ratio, O3N2 and N2 results, '
    'respectively.'
)
data_structure = 'points'
extracted = False
ndim = 3
dimensions_descriptors = ['redshift', 'log stellar mass [Msun]', 'series']
axes = [
    [1.5, 10.0, 'composite MZR N2 power law'],
    [2.3, 10.0, 'composite MZR N2 power law'],
    [0.08, 10.0, 'composite MZR N2 turnover'],
    [0.3, 10.0, 'composite MZR N2 turnover'],
    [1.5, 10.0, 'composite MZR N2 turnover'],
    [2.3, 10.0, 'composite MZR N2 turnover'],
    [1.5, 10.0, 'composite MZR O3N2 power law'],
    [2.3, 10.0, 'composite MZR O3N2 power law'],
    [0.08, 10.0, 'composite MZR O3N2 turnover'],
    [0.3, 10.0, 'composite MZR O3N2 turnover'],
    [1.5, 10.0, 'composite MZR O3N2 turnover'],
    [2.3, 10.0, 'composite MZR O3N2 turnover'],
    [1.5, 10.0, 'composite MZR oxygen ratios power law'],
    [2.3, 10.0, 'composite MZR oxygen ratios power law'],
    [3.3, 10.0, 'composite MZR oxygen ratios power law'],
    [0.08, 10.0, 'composite MZR oxygen ratios turnover'],
    [0.3, 10.0, 'composite MZR oxygen ratios turnover'],
    [0.8, 10.0, 'composite MZR oxygen ratios turnover'],
    [1.5, 10.0, 'composite MZR oxygen ratios turnover'],
    [2.3, 10.0, 'composite MZR oxygen ratios turnover'],
    [3.3, 10.0, 'composite MZR oxygen ratios turnover'],
]
values = [
    8.57, 8.51,
    8.72537, 8.71879, 8.5638, 8.50689,
    8.63, 8.51,
    8.73735, 8.70425, 8.62331, 8.5116,
    8.58, 8.47, 8.38,
    8.72471, 8.6828, 8.6397, 8.58143, 8.46058, 8.38779,
]
err_up = [
    0.02, 0.01,
    None, None, None, None,
    0.02, 0.01,
    None, None, None, None,
    0.02, 0.01, 0.02,
    None, None, None, None, None, None,
]
err_down = [
    0.02, 0.01,
    None, None, None, None,
    0.02, 0.01,
    None, None, None, None,
    0.02, 0.01, 0.02,
    None, None, None, None, None, None,
]
upper_lim = False
lower_lim = False
slope = [
    0.26, 0.27,
    None, None, None, None,
    0.38, 0.34,
    None, None, None, None,
    0.31, 0.28, 0.27,
    None, None, None, None, None, None,
]
slope_error = [
    0.05, 0.03,
    None, None, None, None,
    0.06, 0.03,
    None, None, None, None,
    0.04, 0.02, 0.04,
    None, None, None, None, None, None,
]
low_mass_slope = [
    None, None,
    0.19, 0.27, 0.25, 0.26,
    None, None,
    0.28, 0.29, 0.52, 0.38,
    None, None, None,
    0.24, 0.24, 0.25, 0.36, 0.28, 0.28,
]
low_mass_slope_error = [
    None, None,
    0.02, 0.04, 0.05, 0.03,
    None, None,
    0.04, 0.04, 0.2, 0.05,
    None, None, None,
    0.03, 0.03, 0.01, 0.09, 0.02, 0.04,
]
log10_turnover_mass = [
    None, None,
    10.07, 9.95, 10.83, 11.03,
    None, None,
    9.65, 9.95, 10.06, 10.62,
    None, None, None,
    9.75, 10.13, 10.37, 10.39, 11.05, 11.32,
]
log10_turnover_mass_error = [
    None, None,
    0.08, 0.09, 0.19, 0.16,
    None, None,
    0.09, 0.09, 0.27, 0.13,
    None, None, None,
    0.09, 0.08, 0.04, 0.22, 0.11, 0.22,
]
beta_fixed = [
    None, None,
    1.2, 1.2, 1.2, 1.2,
    None, None,
    1.2, 1.2, 1.2, 1.2,
    None, None, None,
    1.2, 1.2, 1.2, 1.2, 1.2, 1.2,
]
saturation_metallicity_fixed = [
    None, None,
    8.78, 8.78, 8.78, 8.78,
    None, None,
    8.77, 8.77, 8.77, 8.77,
    None, None, None,
    8.76, 8.76, 8.76, 8.76, 8.76, 8.76,
]
