dictionary_tag         = "Bouwens et al. 2017"

reference              = "Bouwens, Oesch, Illingworth, Ellis, Stefanon; ApJ. 843, 129 (2017)"

url                    = "https://iopscience.iop.org/article/10.3847/1538-4357/aa70a4"

description            = \
"""
Constraints based on a sample of z~6 lensed galaxies from the Hubble Frontier Fields.
"""

data_structure         = "grid" #grid or points

extracted              = False

ndim                   = 2

dimensions_descriptors = ["redshift", "M_UV"]

axes                   = [[6.0], [-20.75, -20.25, -19.75, -19.25, -18.75, -18.25, -17.75, -17.25,
                           -16.75, -16.25, -15.75, -15.25, -14.75, -14.25, -13.75, -13.25,
                           -12.75]]

values                 = [[-3.69897   , -3.04575749, -3.15490196, -2.74472749, -2.4436975 ,
                           -2.22184875, -2.14874165, -1.95467702, -1.76955108, -1.84771166,
                           -1.3819519 , -1.22257318, -1.08777794, -0.97798426, -0.89448982,
                           -0.83445892, -0.80024482]]

err_up                 = [[0.30103   , 0.15970084, 0.19629465, 0.12493874, 0.09691001,
                           0.07918125, 0.28546222, 0.03817964, 0.29459589, 0.34325599,
                           0.26787824, 0.35483287, 0.09089366, 0.78861996, 1.14378603,
                           1.58134989, 2.10047281]]

err_down               = [[None, 0.25527251, 0.36797679, 0.17609126, 0.12493874,
                           0.09691001, 0.09538349, 0.00869408, 0.11317763, 0.20780567,
                           0.078972  , 0.0845799 , 0.12903337, 0.23102726, 0.38287626,
                           0.57783011, 0.81773813]]

upper_lim              = [[True, False, False, False, False, False, False, False, False,
                           False, False, False, False, False, False, False, False]]

lower_lim              = False
