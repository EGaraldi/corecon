dictionary_tag = 'Finkelstein et al. 2024 (CEERS UV-derived SFR density)'
reference = "Finkelstein, Leung, Bagley, Dickinson, Ferguson, Papovich, et al.; ApJL 969, L2 (2024)"
url = 'https://arxiv.org/html/2311.04279'
description = (
    'Derived log10 SFR density in Msun yr\\(^{-1}\\) cMpc\\(^{-3}\\). Applies 1.15e-28 Msun yr\\(^{-1}\\) '
    'per (erg s\\(^{-1}\\) Hz\\(^{-1}\\)) to the CEERS DPL-derived UV luminosity densities integrated '
    'to M\\_UV=-17, following Weibel et al. and the Salpeter-IMF convention cited by Donnan et al. '
    '2024. The published observable is the UV luminosity density. '
    'Data taken from Table 5, with the UV-to-SFR calibration from Figure 8 of Weibel et al. (2026).'
)
data_structure = 'points'
extracted = False
ndim = 1
dimensions_descriptors = ['redshift']
axes = [9.0, 11.0, 14.0]
values = [-2.539, -2.939, -3.039]
err_up = [0.1, 0.2, 1.1]
err_down = [0.1, 0.2, 0.7]
upper_lim = False
lower_lim = False
magnitude_limit = -17
log10_UV_density = [25.4, 25.0, 24.9]
