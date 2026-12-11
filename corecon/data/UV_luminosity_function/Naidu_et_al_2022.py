dictionary_tag         = "Naidu et al. 2022"

reference              = "Naidu, Oesch, van Dokkum, Nelson, Suess, Whitaker, Allen, et al.; ApJL 940, L14 (2022)"

url                    = "https://iopscience.iop.org/article/10.3847/2041-8213/ac9b22"

description            = \
"""
Based on a search for luminous z > 10 galaxies with JWST/NIRCam photometry spanning
~1-5 um and covering 49 arcmin^2 from the public JWST Early Release Science programs (CEERS
and GLASS). This resulted in 2 candidates (GL-z10 at z ~ 10.4 and GL-z12 at z ~ 12.4) with
M_UV ~ -21, used to estimate the UV luminosity function across z = 10-13 (mean z ~ 11.5).
"""

data_structure         = "points" #grid or points

extracted              = False

ndim                   = 2

dimensions_descriptors = ["redshift", "M_UV"]

axes                   = [[11.5, -21.0]]

values                 = [-5.05]

err_up                 = [0.37]

err_down               = [0.45]

upper_lim              = False

lower_lim              = False
