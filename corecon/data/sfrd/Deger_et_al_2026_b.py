dictionary_tag = 'Deger et al. 2026 (pop-cosmos model threshold)'
reference = "Deger, Peiris, Thorp, Mortlock, Jagwani, Alsing, et al.; MNRAS 549, stag764 (2026)"
url = 'https://arxiv.org/html/2509.20430'
description = (
    'Log10 cosmic star-formation rate density inferred from a population model trained on '
    'COSMOS2020 photometry. Digitized the published interval area for the indicated SFR-threshold '
    'model. The midpoint in log10 space represents each displayed interval. The two threshold '
    'models use the same photometry. Each redshift bin has width 0.2. '
    'Data taken from Section 3.1 and Figure 1.'
)
data_structure = 'points'
extracted = True
ndim = 1
dimensions_descriptors = ['redshift']
axes = [0.1, 0.3, 0.5, 0.7, 0.9, 1.1, 1.3, 1.5, 1.7, 1.9, 2.1, 2.3, 2.5, 2.7, 2.9, 3.1, 3.3]
values = [-1.8802, -1.7191, -1.4882, -1.3009, -1.1657, -1.0759, -1.0283, -1.0264, -1.0514, -1.0787, -1.1078,
 -1.138, -1.1681, -1.1969, -1.2228, -1.2438, -1.2577]
err_up = [0.0192, 0.0302, 0.0286, 0.0262, 0.0252, 0.0259, 0.0285, 0.034, 0.0375, 0.0412, 0.045, 0.0488,
 0.0523, 0.0552, 0.057, 0.0571, 0.0552]
err_down = [0.0192, 0.0302, 0.0286, 0.0262, 0.0252, 0.0259, 0.0285, 0.034, 0.0375, 0.0412, 0.045, 0.0488,
 0.0523, 0.0552, 0.057, 0.0571, 0.0552]
upper_lim = False
lower_lim = False
redshift_bin_width = 0.2
central_statistic = 'interval midpoint'
