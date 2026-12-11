dictionary_tag         = "Robertson et al. 2023"

reference              = "Robertson, Johnson, Tacchella, Eisenstein, Hainline, Arribas, et al.; ApJ 970, 31 (2024)"

url                    = "https://iopscience.iop.org/article/10.3847/1538-4357/ad463d"

description            = \
"""
Data from 14-filter JWST/NIRCam photometry of the JADES Origins Field, the deepest JWST imaging at publication time.
Identifies 9 main-sample galaxy candidates at 11.5 < z < 15. Step-wise UV luminosity function values from Table 5.
"""

data_structure         = "points" #grid or points

extracted              = False

ndim                   = 2

dimensions_descriptors = ["redshift", "M_UV"]

axes                   = [[12.5, -18.5], [12.5, -18.0], [12.5, -17.6], [14.25, -20.8], [14.25, -18.4], [14.25, -18.1]]

values                 = [-3.91364017, -3.49485002, -3.81247928, -4.43062609, -3.59176003, -4.10623824]

err_up                 = [0.24809392, 0.24766645, 0.24704818, 0.29275747, 0.29246375, 0.29291211]

err_down               = [0.6392018, 0.63591826, 0.63121822, 1.42324587, 1.40823997, 1.43136376]

err_left               = [[1.0, 0.48], [1.0, 0.18], [1.0, 0.19], [0.75, 0.32], [0.75, 0.50], [0.75, 0.23]]

err_right              = [[1.0, 0.18], [1.0, 0.14], [1.0, 0.65], [0.75, 2.12], [0.75, 0.16], [0.75, 1.13]]

upper_lim              = False

lower_lim              = False
