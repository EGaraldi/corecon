dictionary_tag = 'Dunlop et al. 2017'
reference = 'Dunlop, McLure, Biggs, Geach, Micha\\l{}owski, Ivison, et al.; MNRAS 466, 861 (2017)'
url = 'https://arxiv.org/pdf/1606.00227'
description = (
    'Log10 star-formation rate density from HUDF ALMA 1.3-mm detections and continuum stacking and '
    'the companion UV analysis. Adopted Chabrier IMF. The directly observed UV contribution sums '
    'the HST galaxy detections. One total estimate uses the external UV luminosity function '
    'integrated to M\\_UV=-15 for the visible contribution. These estimates share galaxy data and '
    'the same obscured component. The series axis identifies the source series. Data taken from '
    'Section 8.2 and Figure 14 (ALMA-only obscured series shared by the two panels) (HUDF obscured '
    'ALMA). Section 8.2 and Figure 14 (Left panel, total of ALMA and directly detected HST '
    'galaxies) (HUDF total HUDF). Section 8.2 and Figure 14 (Right panel, total using the visible '
    'UV luminosity function integrated to M\\_UV = -15) (HUDF total with UVLF to UV magnitude -15). '
    'Section 8.2 and Figure 14 (Left panel, visible contribution from directly detected HST '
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
    -1.5298, -1.407, -2.0211, -2.8281,
    -1.2491, -1.1702, -1.6351, -2.493,
    -1.2491, -1.1088, -1.5123, -2.0561,
    -3.3719, -2.4158, -2.4421, -2.5772, -3.4684,
]
err_up = [
    0.1404, 0.0702, 0.1754, 0.2544,
    0.0702, 0.0351, 0.1053, 0.1965,
    0.0702, 0.0439, 0.114, 0.1456,
    0.0965, 0.0877, 0.0702, 0.0737, 0.1053,
]
err_down = [
    0.1316, 0.0614, 0.1754, 0.3772,
    0.0789, 0.0526, 0.114, 0.2386,
    0.0789, 0.0649, 0.114, 0.1316,
    0.0877, 0.0877, 0.0702, 0.0632, 0.0965,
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
