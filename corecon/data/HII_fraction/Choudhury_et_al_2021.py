dictionary_tag = "Choudhury et al. 2021"

reference   = "Choudhury, Paranjape, Bosman; MNRAS 501, 5782 (2021)"
 
url         = "https://ui.adsabs.harvard.edu/abs/2021MNRAS.501.5782C/abstract"

description = \
"""From the combination of a semi-numerical code simulating the Lya signal from residual neutral islands
in the IGM and the 'GOLD standard' QSO spectra from Bosman+2018. We report the results from the 'pessimistic' sample in Table 1.
Table 1 reports only 2-sigma (95%) confidence intervals: at z = 5.0, 5.2, and 5.4 these are one-sided 2-sigma lower limits
(Q^V_HII > 0.996, > 0.983, and > 0.984, with best-fit values 0.999, 0.997, and 1.000), encoded here as lower limits with
limit_confidence_level = 0.95; at z = 5.6, 5.8, and 6.0 the two-sided 2-sigma uncertainties are stored in err_up2 and err_down2,
while 1-sigma err_up and err_down are left unset (None) as the paper does not report 1-sigma errors."""

data_structure         = "points" #grid or points

extracted              = False

ndim                   = 1

dimensions_descriptors = ["redshift"]

axes                   = [5.0, 5.2, 5.4, 5.6, 5.8, 6.0]

values                 = [0.996, 0.983, 0.984, 0.969, 0.926, 0.718]

err_up                 = None

err_down               = None

err_up2                = [None, None, None, 0.013, 0.032, 0.102]

err_down2              = [None, None, None, 0.017, 0.169, 0.157]

upper_lim              = False

lower_lim              = [True, True, True, False, False, False]

limit_confidence_level = [0.95, 0.95, 0.95, None, None, None]
