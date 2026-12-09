dictionary_tag = 'Pollock et al. 2026 (PRIMAL auroral oxygen abundances)'
reference = "Pollock, Gottumukkala, Heintz, Brammer, Roberts-Borsani, Oesch, et al.; A\\&A 708, A203 (2026)"
url = 'https://arxiv.org/html/2506.15779'
description = (
    'Individual galaxies with auroral-line oxygen abundances or limits. Redshift and mass come from '
    "the publication's own reduction. A non- detection of [O III] 4363 implies an upper bound on "
    'electron temperature and a lower bound on oxygen abundance. The JADES-GS-265801 spectrum has '
    'been analysed by Curti et al. and Laseter et al. and these results share that object. '
    'Data taken from Tables 1--2 and Sections 3.2 and 4.3.'
)
data_structure = 'points'
extracted = False
ndim = 2
dimensions_descriptors = ['redshift', 'log stellar mass [Msun]']
axes = [[9.9381, 8.39], [9.8026, 6.97], [9.7498, 8.05], [9.5704, 6.99], [9.5127, 6.87], [9.4437, 8.3],
 [9.3833, 8.19], [9.3812, 8.59], [9.3202, 9.41], [9.3042, 8.39], [9.2717, 8.3]]
values = [7.69, 7.65, 7.35, 7.11, 7.36, 7.61, 7.53, 7.57, 8.34, 7.94, 7.81]
err_up = [0.08, None, None, None, 0.14, 0.04, 0.17, 0.11, None, None, 0.11]
err_down = [0.08, None, None, None, 0.14, 0.04, 0.17, 0.11, None, None, 0.11]
upper_lim = False
lower_lim = [False, True, True, True, False, False, False, False, True, True, False]
limit_confidence_level = [None, 0.997, 0.997, 0.997, None, None, None, None, 0.997, 0.997, None]
source_id = ['CAPERS-EGS-25297', 'UNCOVER-2561-13151', 'JADES-GN-55757', 'UNCOVER-2561-22223',
 'RXJ2129-2767-11027', 'JADES-GS-265801', 'CAPERS-EGS-87132', 'JADES-GN-3990', 'UNCOVER-2561-3686',
 'RUBIES-UDS-833482', 'CAPERS-UDS-22431']
redshift_statistical_error = [0.0003, 0.0003, 0.0006, 0.0008, 0.0001, 0.0001, 0.0002, 0.0002, 0.0004, 0.0003, 0.0001]
log10_stellar_mass_err_up = [0.04, 0.1, 0.16, 0.15, 0.04, 0.03, 0.13, 0.18, 0.01, 0.03, 0.04]
log10_stellar_mass_err_down = [0.02, 0.1, 0.17, 0.05, 0.03, 0.03, 0.15, 0.12, 0.02, 0.02, 0.04]
is_lensed = [False, True, False, True, True, False, False, False, True, False, False]
auroral_flux_limit_sigma = [None, 3, 3, 3, None, None, None, None, 3, 3, None]
