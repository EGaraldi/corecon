dictionary_tag = 'Sanders et al. (2024), CEERS direct oxygen abundances'
reference = "Sanders, Shapley, Topping, Reddy, Brammer; ApJ 962, 24 (2024)"
url = 'https://arxiv.org/pdf/2303.08149'
description = (
    'CEERS NIRSpec [O III] 4363 abundance sample joined to published SED stellar masses by MPT ID '
    'and spectroscopic redshift. The mass models are heterogeneous. CEERS 1019 and 397 have '
    'published broad-line AGN identifications. CEERS 1477 and 1746 are selected as narrow-line AGN '
    'by Mazzolari et al. Shared spectra also enter later analyses. Verified stellar mass matches '
    'for 13 of 16 eligible galaxies. Unmatched target IDs are 1559, 11728, 3537. '
    'Data taken from Table 1, with stellar masses from the cross-matched sources listed in this '
    'dataset.'
)
data_structure = 'points'
extracted = False
ndim = 2
dimensions_descriptors = ['redshift', 'log stellar mass [Msun]']
axes = [(8.679, 8.67), (8.175, 8.65), (7.819, 7.82), (7.47, 8.69), (6.257, 8.54), (6.0, 8.3),
 (5.033, 8.85), (4.631, 8.54), (4.56, 9.08), (4.482, 9.79), (4.375, 8.85), (3.302, 9.68),
 (2.295, 9.45)]
values = [7.78, 7.82, 7.62, 8.04, 7.48, 7.98, 7.48, 7.72, 7.95, 8.27, 7.77, 8.33, 8.23]
err_up = [0.11, 0.18, 0.13, 0.23, 0.12, 0.1, 0.15, 0.12, 0.14, 0.15, 0.21, 0.14, 0.14]
err_down = [0.11, 0.18, 0.13, 0.23, 0.12, 0.1, 0.15, 0.12, 0.14, 0.15, 0.21, 0.14, 0.14]
upper_lim = False
lower_lim = False
metallicity_definition = '12+log10(O/H)'
metallicity_method = 'direct electron temperature'
target_id = ['1019', '1149', '1027', '698', '792', '397', '1536', '1477', '1746', '1665', '1651', '11088',
 '3788']
stellar_mass_err_up = [0.11, 0.33, 0.12, 0.13, 0.24, 0.1, 1.09, None, None, 0.92, 0.89, None, None]
stellar_mass_err_down = [0.09, 0.33, 0.06, 0.1, 0.66, 0.1, 1.09, None, None, 0.92, 0.89, None, None]
stellar_mass_reference = ['Tang et al. (2023), Table 2, BEAGLE constant SFH, https://doi.org/10.1093/mnras/stad2763',
 'Nakajima et al. (2023), Appendix A, Prospector, https://arxiv.org/html/2301.12825',
 'Tang et al. (2023), Table 2, BEAGLE constant SFH, https://doi.org/10.1093/mnras/stad2763',
 'Tang et al. (2023), Table 2, BEAGLE constant SFH, https://doi.org/10.1093/mnras/stad2763',
 'Nakajima et al. (2023), Appendix A, Prospector, https://arxiv.org/html/2301.12825',
 'Arevalo-Gonzalez et al. (2026), Table 1, AGN host, https://arxiv.org/html/2512.16365',
 'Bhattacharya et al. (2025), Table 2, https://arxiv.org/html/2408.13396',
 'Mazzolari et al. (2025), Table C.1, CIGALE, https://doi.org/10.1051/0004-6361/202451860',
 'Mazzolari et al. (2025), Table C.1, CIGALE, https://doi.org/10.1051/0004-6361/202451860',
 'Bhattacharya et al. (2025), Table 2, https://arxiv.org/html/2408.13396',
 'Bhattacharya et al. (2025), Table 2, https://arxiv.org/html/2408.13396',
 'Bhattacharya et al. (2025), Table 2, https://arxiv.org/html/2408.13396',
 'Bhattacharya et al. (2025), Table 2, https://arxiv.org/html/2408.13396']
agn_identification = [True, None, None, None, None, True, None, True, True, None, None, None, None]
