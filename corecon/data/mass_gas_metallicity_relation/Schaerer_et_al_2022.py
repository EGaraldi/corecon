dictionary_tag         = "Schaerer et al. 2022"

reference              = "Schaerer, Marques-Chaves, Barrufet, Oesch, Izotov, et al.; A&A 665, L4 (2022)"

url                    = "https://ui.adsabs.harvard.edu/abs/2022A%26A...665L...4S/abstract"

description            = \
"""
From the ERO JWST observations of SMACS J0723.3-7327 with NIRSpec. Based on two galaxies at z=7.7 and one at z=8.5.
NOTE: The authors provide 3 determinations of O/H. We use as fiducial value the "direct" method when available and the "strong line" 
when not. The upper/lower error encloses the range of values obtained with the three methods.
"""

data_structure         = "points" #grid or points

extracted              = False

ndim                   = 2

dimensions_descriptors = ["redshift", "log stellar mass [Msun]"]

axes                   = [[8.495, 8.1024], [7.664, 8.9696], [7.660, 8.6696]]

values                 = [7.39, 7.86, 7.88]

err_up                 = [0.11, 0.0, 0.12]

err_down               = [0.0, 0.10, 0.0]

upper_lim              = False

lower_lim              = False
