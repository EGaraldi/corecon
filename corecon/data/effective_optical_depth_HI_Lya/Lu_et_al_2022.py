dictionary_tag = 'Lu et al. 2022 (SHELLQs sightline means)'
reference = "Lu, Goto, Hashimoto, Santos, Wong, Kim, et al.; MNRAS 517, 1264 (2022)"
url = 'https://doi.org/10.1093/mnras/stac2681'
description = (
    'Ly-alpha effective optical depths from averaged quasar sightline transmissions. The two '
    "detections use the authors' quoted two-sigma asymmetric bounds. The other five bins are lower "
    'limits using a two-sigma transmission threshold. Continuum-fit systematics are excluded from '
    'the published errors. '
    'Data taken from Section 3.2.1 and Table 1.'
)
data_structure = 'points'
extracted = False
ndim = 1
dimensions_descriptors = ['redshift']
axes = [5.25, 5.5, 5.75, 6, 6.25, 6.5, 6.75]
values = [2.6232, 2.8622, 3.5386, 3.7246, 3.4444, 3.8761, 2.9462]
err_up = [None, 0.4638, 0.7247, None, None, None, None]
err_down = [None, 0.3156, 0.4104, None, None, None, None]
upper_lim = False
lower_lim = [True, False, False, True, True, True, True]
limit_confidence_level = [0.95, None, None, 0.95, 0.95, 0.95, 0.95]
error_interval_sigma = 2.0
detection_threshold_sigma = [2.0, None, None, 2.0, 2.0, 2.0, 2.0]
mean_transmission = [-0.0055, 0.0571, 0.0291, 0.0103, 0.0169, -0.0279, -0.017]
mean_transmission_error = [0.0726, 0.0212, 0.0147, 0.0241, 0.0319, 0.0207, 0.0525]
err_left = [0.125, 0.125, 0.125, 0.125, 0.125, 0.125, 0.125]
err_right = [0.125, 0.125, 0.125, 0.125, 0.125, 0.125, 0.125]
