dictionary_tag = 'Vaughan et al. 2022'
reference = "Vaughan, Barone, Croom, Cortese, D'Eugenio, Brough, et al.; MNRAS 516, 2971 (2022)"
url = 'https://arxiv.org/html/2208.06939'
description = (
    'Central stellar [Z/H] from the fitted mass--metallicity relation of the indicated SAMI '
    'population. The point is the fit intercept at log10(Mstar/Msun)=10.3. Local sample redshift '
    'is represented by the midpoint of the SAMI DR3 selection z\\(<\\)0.11. The series axis '
    'identifies the source series. Data taken from Section 5 and Table 1.'
)
data_structure = 'points'
extracted = False
ndim = 3
dimensions_descriptors = ['redshift', 'log stellar mass [Msun]', 'series']
axes = [
    [0.055, 10.3, 'SAMI Intermediate'],
    [0.055, 10.3, 'SAMI Passive'],
    [0.055, 10.3, 'SAMI Star-forming'],
]
values = [-0.0, 0.16, -0.07]
err_up = [0.01, 0.0, 0.01]
err_down = [0.01, 0.0, 0.01]
upper_lim = False
lower_lim = False
err_left = [[0.055, None], [0.055, None], [0.055, None]]
err_right = [[0.055, None], [0.055, None], [0.055, None]]
mzr_slope = [0.57, 0.26, 0.72]
mzr_slope_err_up = [0.02, 0.01, 0.02]
mzr_slope_err_down = [0.02, 0.01, 0.02]
