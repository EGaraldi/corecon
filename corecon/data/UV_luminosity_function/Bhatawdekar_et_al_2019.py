dictionary_tag = 'Bhatawdekar et al. 2019'
reference = "Bhatawdekar, Conselice, Margalef-Bentabol, Duncan; MNRAS 486, 3805 (2019)"
url = 'https://arxiv.org/html/1807.07580'
description = (
    'Binned rest-frame 1500-Angstrom UV luminosity function in MACSJ0416.1-2403 and its parallel '
    'field. Uses the completeness model for disk galaxies. Phi per magnitude and comoving volume '
    'follows the 1/Vmax estimator and the magnitude-based Schechter comparison. The error bars '
    'include lensing-map, photometric and Poisson contributions. Cosmic variance is shown '
    'separately by the paper. Some lower uncertainty bounds are unavailable, and the z=8, '
    'M_UV=-17.981 bin (0 galaxies) is an upper limit. '
    'Data taken from Section 4.1.1, Equation 10 and Figure 10.'
)
data_structure = 'points'
extracted = True
ndim = 2
dimensions_descriptors = ['redshift', 'M_UV']
axes = [[6, -21.881], [6, -20.931], [6, -19.981], [6, -19.031], [6, -18.081], [6, -17.131], [6, -16.181],
 [6, -15.231], [6, -14.281], [7, -20.623], [7, -19.673], [7, -18.723], [7, -17.773], [7, -16.823],
 [7, -15.873], [8, -20.831], [8, -19.881], [8, -18.931], [8, -17.981], [8, -17.031], [8, -16.081],
 [9, -21.0], [9, -20.15], [9, -19.3]]
values = [-5.152, -4.165, -3.43, -2.949, -2.487, -2.271, -1.679, -1.328, -0.899, -4.067, -3.442, -2.91,
 -2.541, -2.138, -1.567, -4.596, -3.811, -3.168, -2.71, -2.211, -1.781, -4.952, -4.13, -3.533]
err_up = [0.301, 0.292, 0.201, 0.188, 0.175, 0.142, 0.166, 0.202, 0.254, 0.301, 0.17, 0.176, 0.14, 0.221,
 0.276, 0.301, 0.214, 0.204, None, 0.232, 0.243, 0.264, 0.281, 0.275]
err_down = [None, 1.381, 0.385, 0.34, 0.297, 0.212, 0.271, 0.388, 0.684, None, 0.283, 0.301, 0.208, 0.473,
 0.949, None, 0.441, 0.398, None, 0.533, 0.604, 0.787, 1.045, 0.934]
upper_lim = [False, False, False, False, False, False, False, False, False, False, False, False,
 False, False, False, False, False, False, True, False, False, False, False, False]
lower_lim = False
completeness_model = 'disk galaxies'
