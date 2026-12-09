dictionary_tag = 'Robertson et al. 2024 (JADES Origins Field star formation rate density)'
reference = "Robertson, Johnson, Tacchella, Eisenstein, Hainline, Arribas, et al.; ApJ 970, 31 (2024)"
url = 'https://arxiv.org/html/2312.10033'
description = (
    'Uses the posterior median and the 16th and 84th percentiles. Digitized the main JADES Origins '
    'Field fit with M\\_UV \\(<\\) -17. The redshifts trace one evolving fit. The luminosity density '
    'and star formation rate density use the same posterior. The log10 SFR density uses Msun '
    "yr\\(^{-1}\\) cMpc\\(^{-3}\\) and the authors' UV conversion factor of 1.15e-28 Msun yr\\(^{-1}\\) "
    'per (erg s\\(^{-1}\\) Hz\\(^{-1}\\)). '
    'Data taken from Section V.3.1 and Figure 17.'
)
data_structure = 'points'
extracted = True
ndim = 1
dimensions_descriptors = ['redshift']
axes = [11.5, 12.0, 12.5, 13.0, 13.5, 14.0, 14.5, 15.0, 15.5, 16.0, 16.5, 17.0, 17.5, 18.0, 18.5, 19.0,
 19.5]
values = [-2.939, -3.029, -3.129, -3.229, -3.329, -3.419, -3.509, -3.609, -3.699, -3.789, -3.889, -3.979,
 -4.079, -4.169, -4.269, -4.359, -4.459]
err_up = [0.37, 0.34, 0.32, 0.31, 0.32, 0.31, 0.3, 0.32, 0.31, 0.33, 0.36, 0.37, 0.41, 0.42, 0.46, 0.48,
 0.52]
err_down = [0.27, 0.25, 0.26, 0.23, 0.22, 0.24, 0.26, 0.29, 0.31, 0.34, 0.36, 0.41, 0.44, 0.47, 0.52, 0.55,
 0.6]
upper_lim = False
lower_lim = False
limiting_magnitude = -17
posterior_interval_level = 0.68
