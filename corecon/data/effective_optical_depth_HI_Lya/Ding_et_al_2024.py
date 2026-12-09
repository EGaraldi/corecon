dictionary_tag = 'Ding et al. 2024 (eBOSS DR14 spline)'
reference = "Ding, Madau, Prochaska; MNRAS 532, 2082 (2024)"
url = 'https://arxiv.org/html/2310.00524'
description = (
    'Corrected Ly-alpha effective optical depth from the 95\\% posterior interval. Values are '
    'interval midpoints, with the approximate 95\\% bounds in the error columns. Corrections account '
    'for metal absorption and optically thick systems. The redshift samples share a spline fit. '
    'Continuum systematics are 6--8\\% below z=4 and 10--12\\% above z=4. '
    'Data taken from Sections 4--5 and Figure 8.'
)
data_structure = 'points'
extracted = True
ndim = 1
dimensions_descriptors = ['redshift']
axes = [2.5, 2.7, 2.9, 3.1, 3.3, 3.5, 3.7, 3.9, 4.1, 4.3]
values = [0.2535, 0.323, 0.3725, 0.4275, 0.503, 0.588, 0.683, 0.7895, 0.952, 1.132]
err_up = [0.0205, 0.022, 0.0215, 0.0205, 0.02, 0.021, 0.022, 0.0265, 0.029, 0.033]
err_down = [0.0205, 0.022, 0.0215, 0.0205, 0.02, 0.021, 0.022, 0.0265, 0.029, 0.033]
upper_lim = False
lower_lim = False
posterior_interval_level = 0.95
central_statistic = 'interval midpoint'
