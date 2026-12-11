dictionary_tag = 'Dunlop et al. 2017'
reference = 'Dunlop, McLure, Biggs, Geach, Micha\\l{}owski, Ivison, et al.; MNRAS 466, 861 (2017)'
url = 'https://arxiv.org/pdf/1606.00227'
description = (
    'Log10 star-formation rate density from HUDF ALMA 1.3-mm detections and continuum stacking and '
    'the companion UV analysis. Adopted Chabrier IMF. The directly observed UV contribution sums '
    'the HST galaxy detections. One total estimate uses the external UV luminosity function '
    'integrated to M\\_UV=-15 for the visible contribution. These estimates share galaxy data and '
    'the same obscured component. The series axis identifies the source series. Data taken from '
    'Section 8.3 and Figure 14 (ALMA-only obscured series shared by the two panels) (HUDF obscured '
    'ALMA). Section 8.3 and Figure 14 (Left panel, total of ALMA and directly detected HST '
    'galaxies) (HUDF total HUDF). Section 8.3 and Figure 14 (Right panel, total using the visible '
    'UV luminosity function integrated to M\\_UV = -15) (HUDF total with UVLF to UV magnitude -15). '
    'Section 8.3 and Figure 14 (Left panel, visible contribution from directly detected HST '
    'galaxies) (HUDF visible HUDF UV).'
)
data_structure = 'points'
extracted = True
ndim = 2
dimensions_descriptors = ['redshift', 'series']
axes = [
    [1.5, 'HUDF obscured ALMA'],
    [2.5, 'HUDF obscured ALMA'],
    [3.5, 'HUDF obscured ALMA'],
    [4.5, 'HUDF obscured ALMA'],
    [1.5, 'HUDF total HUDF'],
    [2.5, 'HUDF total HUDF'],
    [3.5, 'HUDF total HUDF'],
    [4.5, 'HUDF total HUDF'],
    [1.5, 'HUDF total with UVLF to UV magnitude -15'],
    [2.5, 'HUDF total with UVLF to UV magnitude -15'],
    [3.5, 'HUDF total with UVLF to UV magnitude -15'],
    [4.5, 'HUDF total with UVLF to UV magnitude -15'],
    [0.5, 'HUDF visible HUDF UV'],
    [1.5, 'HUDF visible HUDF UV'],
    [2.5, 'HUDF visible HUDF UV'],
    [3.5, 'HUDF visible HUDF UV'],
    [4.5, 'HUDF visible HUDF UV'],
]
values = [
    -1.2649, -1.2035, -1.5106, -1.9141,
    -1.1246, -1.0851, -1.3175, -1.7465,
    -1.1246, -1.0544, -1.2561, -1.528,
    -2.186, -1.7079, -1.721, -1.7886, -2.2342,
]
err_up = [
    0.0702, 0.0351, 0.0877, 0.1272,
    0.0351, 0.0175, 0.0527, 0.0983,
    0.0351, 0.022, 0.057, 0.0728,
    0.0483, 0.0439, 0.0351, 0.0369, 0.0527,
]
err_down = [
    0.0658, 0.0307, 0.0877, 0.1886,
    0.0394, 0.0263, 0.057, 0.1193,
    0.0394, 0.0324, 0.057, 0.0658,
    0.0439, 0.0439, 0.0351, 0.0316, 0.0483,
]
upper_lim = False
lower_lim = False
contribution = [
    'obscured ALMA', 'obscured ALMA', 'obscured ALMA', 'obscured ALMA',
    'total HUDF', 'total HUDF', 'total HUDF', 'total HUDF',
    'total with UVLF to M\\_UV=-15', 'total with UVLF to M\\_UV=-15',
    'total with UVLF to M\\_UV=-15', 'total with UVLF to M\\_UV=-15',
    'visible HUDF UV', 'visible HUDF UV', 'visible HUDF UV', 'visible HUDF UV', 'visible HUDF UV',
]
redshift_bin_width = 1.0
