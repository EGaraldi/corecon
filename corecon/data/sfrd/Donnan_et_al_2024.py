dictionary_tag = 'Donnan et al. 2024 (PRIMER UV-derived SFR density)'
reference = "Donnan, McLure, Dunlop, McLeod, Magee, Arellano-C\\'{o}rdova, et al.; MNRAS 533, 3222 (2024)"
url = 'https://arxiv.org/html/2403.03171'
description = (
    'Log10 SFR density in Msun yr\\(^{-1}\\) cMpc\\(^{-3}\\). Uses the double-power-law UV luminosity '
    'density integrated to M\\_UV=-17 and a Salpeter-IMF UV-to-SFR calibration of 1.15e-28 Msun '
    'yr\\(^{-1}\\) per (erg s\\(^{-1}\\) Hz\\(^{-1}\\)). The fits at z=9 and z=11 also include previously '
    'published data. '
    'Data taken from Section 4.3, Table 3 and Figure 8.'
)
data_structure = 'points'
extracted = False
ndim = 1
dimensions_descriptors = ['redshift']
axes = [9.0, 10.0, 11.0, 12.5, 14.5]
values = [-2.649, -2.819, -2.819, -3.299, -4.019]
err_up = [0.05, 0.07, 0.14, 0.18, 0.27]
err_down = [0.05, 0.08, 0.2, 0.32, 0.81]
upper_lim = False
lower_lim = False
magnitude_limit = -17
log10_UV_density = [25.29, 25.12, 25.12, 24.64, 23.92]
