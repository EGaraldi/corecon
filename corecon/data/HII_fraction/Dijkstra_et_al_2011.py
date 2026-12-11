dictionary_tag = "Dijkstra et al. 2011"

reference   = "Dijkstra, Mesinger, Wyithe; MNRAS 414, 2139 (2011)"

url         = "https://academic.oup.com/mnras/article/414/3/2139/1037521"

description = \
"""
Constraints modeling the PDF of Ly-alpha photons in the IGM using seminumerical simulations.
Based on the Stark et al. (2010, 2011) upper limit on the z = 7 LAE fraction, explaining the z = 6 to z = 7 drop
conservatively requires <x_HI> >= 0.5 at z = 7, reported here as an upper limit x_HII <= 0.5.
"""

data_structure         = "grid" #grid or points

extracted              = False

ndim                   = 1

dimensions_descriptors = ["redshift"]

axes                   = [7.0]

values      = [0.5]

err_up      = None

err_down    = None

err_up2     = None

err_down2   = None

upper_lim     = [True]

lower_lim     = [False]
