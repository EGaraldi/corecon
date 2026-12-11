dictionary_tag         = "Lidz et al. 2010"

reference              = "Lidz, Faucher-Giguere, Dall'Aglio, McQuinn, Fechner, Zaldarriaga, Hernquist, Dutta; ApJ. 718, 199 (2010)"  

url                    = "https://iopscience.iop.org/article/10.1088/0004-637X/718/1/199"

description            = \
"""
Analysis using the Morlet wavelet filter of the Ly-alpha forest in 40 VLT QSO spectra.
Values and asymmetric 2-sigma uncertainties are extracted from Figure 26 (marginalized over
mean transmitted flux and gamma; redshift bin half-widths Delta z = 0.2). The paper reports
only 2-sigma marginalized T_0 uncertainties, stored in err_up2 and err_down2 with err_up and
err_down set to None.
"""

data_structure         = "grid" #grid or points

extracted              = True

ndim                   = 1

dimensions_descriptors = ["redshift"]

axes                   = [2.2, 2.6, 3. , 3.4, 4.2]

values                 = [20812., 15529., 19580., 26077., 19580.]

err_up                 = None

err_down               = None

err_up2                = [6740., 6030., 6815., 4705., 9559.]

err_down2              = [7935., 6012., 4462., 5620., 10268.]

upper_lim              = [False, False, False, False, False]

lower_lim              = [False, False, False, False, False]
