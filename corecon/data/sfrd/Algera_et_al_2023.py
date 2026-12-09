dictionary_tag = 'Algera et al. 2023'
reference = 'Algera, Inami, Oesch, Sommovigo, Bouwens, Topping, et al.; MNRAS 518, 6142 (2023)'
url = 'https://arxiv.org/html/2208.08243'
description = (
    'Dust-obscured log10 SFR density in Msun yr\\(^{-1}\\) cMpc\\(^{-3}\\). Published alternatives use '
    'the same REBELS sample with different treatments of stellar-mass completeness. Lower-limit '
    'rows retain the uncertainty on the bound. The series axis identifies the source series. Data '
    'taken from Section 5.2 and Table 1 (REBELS corrected for mass completeness, fiducial and '
    'REBELS without mass completeness correction, fiducial). Section 5.1 and Table 1 (REBELS '
    'corrected for mass completeness, lower bound and REBELS without mass completeness correction, '
    'lower bound).'
)
data_structure = 'points'
extracted = False
ndim = 2
dimensions_descriptors = ['redshift', 'series']
axes = [
    [7.0, 'REBELS corrected for mass completeness, fiducial'],
    [7.0, 'REBELS corrected for mass completeness, lower bound'],
    [7.0, 'REBELS without mass completeness correction, fiducial'],
    [7.0, 'REBELS without mass completeness correction, lower bound'],
]
values = [-2.24, -2.56, -2.57, -2.74]
err_up = [1.18, 0.3, 0.75, 0.32]
err_down = [0.61, 0.3, 0.48, 0.34]
upper_lim = False
lower_lim = [False, True, False, True]
limit_confidence_level = None
component = 'dust obscured'
