dictionary_tag         = "Atek et al. 2018"

reference              = "Atek, Richard, Kneib, Schaerer; MNRAS 479, 5184 (2018)"

url                    = "https://academic.oup.com/mnras/article/479/4/5184/5050078"

description            = \
"""
Based on all six Hubble Frontier Fields clusters and focused on assessing the uncertainties of the lensing models.
Values and symmetric 1-sigma uncertainties are taken directly from Table 2 (combining 7 bright-end Bouwens et al. 2015
bins at M_UV = -21.86 to -18.61 with 11 HFF bins at M_UV = -18.25 to -13.25).
"""

data_structure         = "grid" #grid or points

extracted              = False

ndim                   = 2

dimensions_descriptors = ["redshift", "M_UV"]

axes                   = [[6.0],
                          [-21.86, -21.36, -20.86, -20.36, -19.86, -19.36,
                           -18.61, -18.25, -17.75, -17.25, -16.75, -16.25,
                           -15.75, -15.25, -14.75, -14.25, -13.75, -13.25]
                         ]

values                 = [[-4.58, -4.57, -4.03, -3.64, -3.32, -3.05,
                           -2.69, -2.42, -2.22, -1.98, -1.81, -1.71,
                           -1.54, -1.36, -1.39, -1.38, -1.47, -1.56]]

err_up                 = [[ 0.15,  0.19,  0.12,  0.09,  0.08,  0.08,
                            0.08,  0.09,  0.08,  0.08,  0.20,  0.15,
                            0.36,  0.37,  0.71,  0.53,  0.73,  1.40]]

err_down               = [[ 0.15,  0.19,  0.12,  0.09,  0.08,  0.08,
                            0.08,  0.09,  0.08,  0.08,  0.20,  0.15,
                            0.36,  0.37,  0.71,  0.53,  0.73,  1.40]]

upper_lim              = False

lower_lim              = False
