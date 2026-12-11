dictionary_tag = 'Morishita et al. 2024'
reference = "Morishita, Stiavelli, Grillo, Rosati, Schuldt, Trenti, et al.; ApJ 971, 43 (2024)"
url = 'https://arxiv.org/html/2402.14084'
description = (
    'Auroral-line oxygen abundance constraints for 20 galaxies from JWST GTO program 1199 '
    '(first 20 entries) and 6 galaxies from the JADES sample (final 6 entries: IDs 18090, 18322, '
    '18846, 19519, 22251, 10058975); the 10 Nakajima et al. (2023) galaxies also listed in Table 2 '
    'are excluded. Lower bounds on O/H accompany nondetections of the temperature-sensitive line. '
    'Stellar mass is log10 in solar masses and oxygen abundance is 12+log(O/H). '
    'Data taken from Section III and Table 2.'
)
data_structure = 'points'
extracted = False
ndim = 2
dimensions_descriptors = ['redshift', 'log stellar mass [Msun]']
axes = [[3.013, 8.81], [3.214, 8.68], [3.345, 9.79], [3.45, 7.67], [3.685, 8.56], [3.696, 10.23],
 [3.732, 9.11], [4.194, 9.18], [4.247, 9.28], [4.257, 10.13], [4.495, 7.55], [4.658, 8.68],
 [4.658, 9.6], [4.659, 9.25], [5.686, 10.37], [6.311, 9.59], [6.372, 8.73], [7.232, 9.46],
 [7.238, 7.76], [9.114, 7.77], [4.769, 8.58], [3.153, 7.29], [6.336, 8.41], [3.604, 8.64],
 [5.803, 7.9], [9.435, 8.36]]
values = [7.28, 7.91, 7.79, 7.15, 6.13, 7.15, 7.49, 7.82, 8.0, 8.36, 7.5, 7.41, 8.35, 7.9, 7.69, 7.66, 7.28,
 7.92, 7.21, 7.82, 7.64, 7.26, 7.55, 7.42, 7.22, 7.11]
err_up = [None, 0.18, 0.07, None, None, None, None, None, 0.1, 0.05, None, 0.19, None, 0.11, None, 0.21,
 None, 0.04, None, 0.07, 0.21, 0.2, 0.22, 0.21, 0.18, 0.25]
err_down = [None, 0.14, 0.06, None, None, None, None, None, 0.08, 0.05, None, 0.16, None, 0.09, None, 0.16,
 None, 0.04, None, 0.07, 0.17, 0.15, 0.17, 0.16, 0.09, 0.15]
upper_lim = [False, False, False, False, False, False, False, False, False, False, False, False, False, False,
 False, False, False, False, False, False, False, False, False, False, False, False]
lower_lim = [True, False, False, True, True, True, True, True, False, False, True, False, True, False, True,
 False, True, False, True, False, False, False, False, False, False, False]
# Table 2 gives 1 sigma, while Section III.2 derives the bounds using 3-sigma flux limits.
limit_confidence_level = None
galaxy_id = ['30010', '30055', '20028', '20036', '20018', '20024', '20044', '30093', '150880', '320108',
 '80002', '320002', '320005', '150903', '60001', '10010', '10018', '2', '4', '3', '18090', '18322',
 '18846', '19519', '22251', '10058975']
mass_err_up = [0.02, 0.04, 0.01, 0.04, 0.07, 0.06, 0.03, 0.04, 0.02, 0.01, 0.34, 0.08, 0.02, 0.01, 0.02, 0.02,
 0.03, 0.02, 0.12, 0.04, 0.05, 0.23, 0.08, 0.08, 0.22, 0.32]
mass_err_down = [0.02, 0.04, 0.04, 0.05, 0.05, 0.05, 0.03, 0.11, 0.04, 0.01, 0.25, 0.05, 0.02, 0.01, 0.02, 0.03,
 0.07, 0.03, 0.12, 0.02, 0.11, 0.16, 0.07, 0.1, 0.16, 0.19]
