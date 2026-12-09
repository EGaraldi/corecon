dictionary_tag = 'Niida et al. 2020 (SDSS DR7)'
reference = "Niida, Nagao, Ikeda, Akiyama, Matsuoka, He, et al.; ApJ 904, 89 (2020)"
url = 'https://arxiv.org/html/2010.00481'
description = (
    'Digitized the rest-frame 1450-Angstrom quasar luminosity function. Redshifts use the quoted '
    'sample means. The full HSC mean represents the two faint bins which are sensitive to '
    'contamination. The brighter HSC sample supplies the fit. The SDSS sample uses a spectroscopic '
    'selection and is drawn from the same DR7 catalogue used in other measurements. The lowest SDSS '
    'uncertainty endpoint is unavailable. '
    'Data taken from Section 4.1 and Figure 7.'
)
data_structure = 'points'
extracted = True
ndim = 2
dimensions_descriptors = ['redshift', 'M_1450']
axes = [[4.75, -26.125], [4.75, -26.375], [4.75, -26.625], [4.75, -26.875], [4.75, -27.125],
 [4.75, -27.375], [4.75, -27.625], [4.75, -27.875], [4.75, -28.125], [4.75, -28.375],
 [4.75, -28.625]]
values = [-8.195, -8.112, -8.202, -8.302, -8.557, -8.673, -9.08, -9.256, -10.035, -9.734, -9.734]
err_up = [0.103, 0.046, 0.05, 0.055, 0.073, 0.082, 0.125, 0.149, 0.301, 0.232, 0.232]
err_down = [0.135, 0.052, 0.056, 0.064, 0.088, 0.102, 0.176, 0.228, None, 0.533, 0.533]
upper_lim = False
lower_lim = False
sample_selection = 'SDSS DR7'
lower_error_clipped = True
