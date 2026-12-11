dictionary_tag = 'Deger et al. 2026'
reference = 'Deger, Peiris, Thorp, Mortlock, Jagwani, Alsing, et al.; MNRAS 549, stag764 (2026)'
url = 'https://arxiv.org/html/2509.20430'
description = (
    'Log10 cosmic star-formation rate density inferred from a population model trained on '
    'COSMOS2020 photometry (Chabrier IMF). Extracted from the vector polygons in Figure 1. '
    'The midpoint in log10 space represents each displayed interval. The COSMOS2020 threshold '
    'series spans the dark-red COSMOS2020-thresholded band. Because Figure 1 draws the light-red '
    'model-thresholded band starting at the upper edge of the COSMOS2020-thresholded band (so '
    'its lower edge is occluded), the second series records the full combined pop-cosmos envelope '
    'from the lower edge of the COSMOS2020-thresholded band to the upper edge of the '
    'model-thresholded band (Section 3.2, Equations 4-5). Both series use the same photometry. '
    'Each redshift bin has width 0.2. The series axis identifies the source series. Data taken '
    'from Section 3.2 and Figure 1.'
)
data_structure = 'points'
extracted = True
ndim = 2
dimensions_descriptors = ['redshift', 'series']
axes = [
    [0.1, 'pop-cosmos COSMOS2020 threshold'],
    [0.3, 'pop-cosmos COSMOS2020 threshold'],
    [0.5, 'pop-cosmos COSMOS2020 threshold'],
    [0.7, 'pop-cosmos COSMOS2020 threshold'],
    [0.9, 'pop-cosmos COSMOS2020 threshold'],
    [1.1, 'pop-cosmos COSMOS2020 threshold'],
    [1.3, 'pop-cosmos COSMOS2020 threshold'],
    [1.5, 'pop-cosmos COSMOS2020 threshold'],
    [1.7, 'pop-cosmos COSMOS2020 threshold'],
    [1.9, 'pop-cosmos COSMOS2020 threshold'],
    [2.1, 'pop-cosmos COSMOS2020 threshold'],
    [2.3, 'pop-cosmos COSMOS2020 threshold'],
    [2.5, 'pop-cosmos COSMOS2020 threshold'],
    [2.7, 'pop-cosmos COSMOS2020 threshold'],
    [2.9, 'pop-cosmos COSMOS2020 threshold'],
    [3.1, 'pop-cosmos COSMOS2020 threshold'],
    [3.3, 'pop-cosmos COSMOS2020 threshold'],
    [0.1, 'pop-cosmos full envelope'],
    [0.3, 'pop-cosmos full envelope'],
    [0.5, 'pop-cosmos full envelope'],
    [0.7, 'pop-cosmos full envelope'],
    [0.9, 'pop-cosmos full envelope'],
    [1.1, 'pop-cosmos full envelope'],
    [1.3, 'pop-cosmos full envelope'],
    [1.5, 'pop-cosmos full envelope'],
    [1.7, 'pop-cosmos full envelope'],
    [1.9, 'pop-cosmos full envelope'],
    [2.1, 'pop-cosmos full envelope'],
    [2.3, 'pop-cosmos full envelope'],
    [2.5, 'pop-cosmos full envelope'],
    [2.7, 'pop-cosmos full envelope'],
    [2.9, 'pop-cosmos full envelope'],
    [3.1, 'pop-cosmos full envelope'],
    [3.3, 'pop-cosmos full envelope'],
]
values = [
    -1.988, -1.8162, -1.5633, -1.3638, -1.2225, -1.1305, -1.0834, -1.0852, -1.112, -1.1415,
    -1.1732, -1.2061, -1.239, -1.2703, -1.2978, -1.319, -1.3313,
    -1.9687, -1.786, -1.5348, -1.3376, -1.1973, -1.1045, -1.0549, -1.0512, -1.0745, -1.1003,
    -1.1282, -1.1573, -1.1867, -1.2151, -1.2408, -1.2619, -1.2762,
]
err_up = [
    0.0885, 0.0669, 0.0465, 0.0367, 0.0316, 0.0287, 0.0266, 0.0248, 0.0231, 0.0216, 0.0204,
    0.0194, 0.0186, 0.0182, 0.018, 0.0181, 0.0185,
    0.1077, 0.0971, 0.0751, 0.0628, 0.0569, 0.0546, 0.0551, 0.0588, 0.0606, 0.0628, 0.0653,
    0.0681, 0.0709, 0.0733, 0.0749, 0.0753, 0.0737,
]
err_down = [
    0.0885, 0.0669, 0.0465, 0.0367, 0.0316, 0.0287, 0.0266, 0.0248, 0.0231, 0.0216, 0.0204,
    0.0194, 0.0186, 0.0182, 0.018, 0.0181, 0.0185,
    0.1077, 0.0971, 0.0751, 0.0628, 0.0569, 0.0546, 0.0551, 0.0588, 0.0606, 0.0628, 0.0653,
    0.0681, 0.0709, 0.0733, 0.0749, 0.0753, 0.0737,
]
upper_lim = False
lower_lim = False
redshift_bin_width = 0.2
central_statistic = 'interval midpoint'
