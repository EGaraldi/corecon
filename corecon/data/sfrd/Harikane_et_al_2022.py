dictionary_tag         = "Harikane et al. 2022"

reference              = "Harikane, Ouchi, Oguri, Ono, Nakajima, Isobe, Umeda, Mawatari, Zhang; ApJS 265, 5 (2023)"

url                    = "https://arxiv.org/pdf/2208.01612.pdf"

description            = \
"""
Based on 23 dropout galaxy candidates at z ~ 9-16 identified in 90 arcmin^2 JWST/NIRCam images taken by the early release
observations (ERO) and early release science (ERS) programs. Derived by integrating the best-fit double power-law UV
luminosity functions down to M_UV = -17 mag with K_UV = 1.15e-28 Msun yr^-1 / (erg s^-1 Hz^-1) (Salpeter IMF).
Values are dust-corrected log10(rho_SFR) and values_no_dust_correction are log10(rho_SFR,UV) without dust extinction
correction; errors are 1-sigma. Data taken from Section 4.3 and Table 9 of ApJS 265, 5 (2023) / arXiv:2208.01612v3.
"""

data_structure         = "points" #grid or points

extracted              = False

ndim                   = 1

dimensions_descriptors = ["redshift"]

axes                   = [9, 12, 16]

values                 = [-2.61, -3.23, -3.59]

err_up                 = [0.18, 0.29, 0.33]

err_down               = [0.16, 0.27, 2.83]

upper_lim              = False

lower_lim              = False

values_no_dust_correction = [-2.65, -3.33, -3.70]

err_up_no_dust_correction = [0.19, 0.26, 0.33]

err_down_no_dust_correction = [0.16, 0.26, 2.83]
