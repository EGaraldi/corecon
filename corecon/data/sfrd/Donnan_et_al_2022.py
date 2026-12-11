dictionary_tag         = "Donnan et al. 2022"

reference              = "Donnan, McLeod, Dunlop, McLure, Carnall, Begley, Cullen, et al.; MNRAS 518, 6011 (2023)"

url                    = "https://arxiv.org/pdf/2207.12356.pdf"

description            = \
"""
Based on a combination of COSMOS/UltraVISTA DR5 and JWST ERO/ERS NIRCam imaging (SMACS0723, GLASS, and CEERS),
resulting in 61 galaxy candidates at 8 < z < 15 (including 45 JWST candidates and 6 at z >= 12).
Derived from integrating the best-fitting double power-law UV luminosity functions down to M_UV = -17
with K_UV = 1.15e-28 Msun yr^-1 / (erg s^-1 Hz^-1). Data extracted from Figure 12 (Section 5.3) of
MNRAS 518, 6011 (2023) / arXiv:2207.12356v3.
"""

data_structure         = "points" #grid or points

extracted              = True

ndim                   = 1

dimensions_descriptors = ["redshift"]

axes                   = [8.0, 9.0, 10.5, 13.25]

values                 = [-2.3068, -2.5187, -2.8040, -3.6223]

err_up                 = [0.0577, 0.0795, 0.1369, 0.1579]

err_down               = [0.0665, 0.0974, 0.2010, 0.2506]

err_left               = [0.5, 0.5, 1.0, 1.75]

err_right              = [0.5, 0.5, 1.0, 1.75]

upper_lim              = False

lower_lim              = False
