dictionary_tag = 'Rogers et al. (2026), CECILIA direct oxygen abundances'
reference = "Rogers, Strom, Rudie, Trainor, von Raesfeld, Raptis, et al.; ApJL 997, L44 (2026)"
url = 'https://arxiv.org/html/2509.18257'
description = (
    'CECILIA auroral-line galaxies joined to published KBSS and CECILIA stellar-mass estimates by '
    'Q2343 target ID and spectroscopic redshift. These masses use different SED models. The '
    'abundances for fBM40 and fC23 are direct measurements. The Raptis et al. dataset reports '
    'strong-line estimates for the same two galaxies. Rogers et al. excluded RK120 from the '
    'abundance trends owing to uncertain slit-loss corrections. Verified stellar mass matches for '
    '10 of 19 eligible galaxies. Unmatched target IDs are Q2343-BX216, Q2343-BX274, Q2343-BX350, '
    'Q2343-BX523, Q2343-BX611, Q2343-BX628, Q2343-C31, Q2343-D40, Q2343-MD43. '
    'Data taken from Appendix C, Table 2, direct 12 + log(O/H) row, and Section 4.1, with stellar '
    'masses from the cross-matched sources listed in this dataset.'
)
data_structure = 'points'
extracted = False
ndim = 2
dimensions_descriptors = ['redshift', 'log stellar mass [Msun]']
axes = [(2.5455, 10.12), (2.5759, 9.699), (2.4494, 10.49), (2.3059, 8.87), (2.1753, 9.6021), (2.568, 9.0),
 (2.2273, 10.8573), (2.2438, 10.18), (2.1477, 9.18), (2.1734, 9.42)]
values = [8.72, 8.08, 8.74, 8.04, 8.46, 8.7, 8.09, 8.08, 7.74, 8.81]
err_up = [0.1, 0.11, 0.18, 0.29, 0.22, 0.11, 0.15, 0.22, 0.12, 0.29]
err_down = [0.1, 0.11, 0.18, 0.29, 0.22, 0.11, 0.15, 0.22, 0.12, 0.29]
upper_lim = False
lower_lim = False
metallicity_definition = '12+log10(O/H)'
metallicity_method = 'direct electron temperature'
target_id = ['Q2343-BX336', 'Q2343-BX341', 'Q2343-BX348', 'Q2343-BX418', 'Q2343-BX429', 'Q2343-BX461',
 'Q2343-BX474', 'Q2343-BX587', 'Q2343-fBM40', 'Q2343-fC23']
stellar_mass_err_up = [None, None, None, None, None, None, None, None, 0.16, 0.09]
stellar_mass_err_down = [None, None, None, None, None, None, None, None, 0.18, 0.13]
stellar_mass_reference = ['Steidel et al. (2014), Table 1, https://doi.org/10.1088/0004-637X/795/2/165',
 'Erb et al. (2006), Table 3, https://doi.org/10.1086/504891',
 'Steidel et al. (2014), Table 1, https://doi.org/10.1088/0004-637X/795/2/165',
 'Steidel et al. (2014), Table 1, https://doi.org/10.1088/0004-637X/795/2/165',
 'Erb et al. (2006), Table 3, https://doi.org/10.1086/504891',
 'Erb et al. (2006), Table 3, https://doi.org/10.1086/504891',
 'Erb et al. (2006), Table 3, https://doi.org/10.1086/504891',
 'Steidel et al. (2014), Table 1, https://doi.org/10.1088/0004-637X/795/2/165',
 'Raptis et al. (2026), Table 1, https://doi.org/10.3847/2041-8213/ae7445',
 'Raptis et al. (2026), Table 1, https://doi.org/10.3847/2041-8213/ae7445']
agn_identification = [None, None, None, None, None, None, None, None, None, None]
