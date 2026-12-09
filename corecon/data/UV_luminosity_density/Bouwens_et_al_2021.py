dictionary_tag = 'Bouwens et al. 2021 (UV density integrated from Schechter fits)'
reference = "Bouwens, Oesch, Stefanon, Illingworth, Labb\\'{e}, Reddy, et al.; AJ 162, 47 (2021)"
url = 'https://arxiv.org/html/2102.07775'
description = (
    'Derived log10 UV luminosity density in erg s\\(^{-1}\\) Hz\\(^{-1}\\) cMpc\\(^{-3}\\) from the '
    'central Schechter parameters at 1600 \\AA{}. The integration covers -30 through -17 mag. The '
    'published marginalized fit-parameter errors are included as auxiliary data. The Schechter '
    'parameters have marginal uncertainties, so the integrated density has no propagated joint '
    'error. Derived from the same HST observations as the UV luminosity function. '
    'Data taken from Table 5, integrated to M\\_UV=-17.'
)
data_structure = 'points'
extracted = False
ndim = 1
dimensions_descriptors = ['redshift']
axes = [2.1, 2.9, 3.8, 4.9, 5.9, 6.8, 7.9, 8.9]
values = [26.4869, 26.52379, 26.5042, 26.28612, 26.14962, 25.94315, 25.65078, 25.24797]
err_up = None
err_down = None
upper_lim = False
lower_lim = False
limiting_magnitude = -17
bright_magnitude_endpoint = -30
rest_wavelength_angstrom = 1600
schechter_M_star = [-20.28, -20.87, -20.93, -21.1, -20.93, -21.15, -20.93, -21.15]
schechter_M_star_err = [0.09, 0.09, 0.08, 0.11, 0.09, 0.13, 0.28, None]
schechter_phi_star = [0.004, 0.0021, 0.00169, 0.00079, 0.00051, 0.00019, 9e-05, 2.1e-05]
schechter_phi_star_err_up = [0.0005, 0.0003, 0.00022, 0.00016, 0.00012, 8e-05, 9e-05, 1.4e-05]
schechter_phi_star_err_down = [0.0004, 0.0003, 0.0002, 0.00013, 0.0001, 6e-05, 5e-05, 9e-06]
schechter_alpha = [-1.52, -1.61, -1.69, -1.74, -1.93, -2.06, -2.23, -2.33]
schechter_alpha_err = [0.03, 0.03, 0.03, 0.06, 0.08, 0.11, 0.2, 0.19]
