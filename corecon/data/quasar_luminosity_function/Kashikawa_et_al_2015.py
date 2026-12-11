dictionary_tag         = "Kashikawa et al. 2015"

reference              = "Kashikawa, Ishizaki, Willott, Onoue, Im, Furusawa, Toshikawa, et al.; ApJ. 798, 28 (2015)"

url                    = "https://iopscience.iop.org/article/10.1088/0004-637X/798/1/28"

description            = \
"""
Data from Subaru/Suprime-Cam wide-field imaging + follow-up spectroscopy (Section 6 text).
The two entries represent two mutually exclusive interpretations of the same faint z ~ 6 bin
(Delta M_1450 = 1.0 mag), distinguished by the series axis: 'Case 1 (1 QSO)' assumes only
VIMOS2911001793 is a quasar (M_1450 = -23.10 +/- 0.5, Phi = (6.4 +/- 6.4) x 10^-8 Mpc^-3 mag^-1),
whereas 'Case 2 (2 QSOs)' assumes both VIMOS2911001793 and ELAIS109100446 are quasars
(M_1450 = -22.84 +/- 0.5, Phi = (1.4 +/- 0.97) x 10^-7 Mpc^-3 mag^-1). Note: Case 1 has a linear
lower error bound reaching zero and is therefore stored with err_down = None and flagged as an
upper limit (upper_lim = True) per CoReCon convention.
"""

data_structure         = "points" #grid or points

extracted              = False

ndim                   = 3

dimensions_descriptors = ["redshift", "M_1450", "series"]

axes                   = [[6.0, -23.10, "Case 1 (1 QSO)"], [6.0, -22.84, "Case 2 (2 QSOs)"]]

values                 = [-7.19382003, -6.85387196]

err_up                 = [0.30103000, 0.22862031]

err_down               = [None, 0.51265958]

err_up2                = None

err_down2              = None

upper_lim              = [True, False]

lower_lim              = [False, False]
