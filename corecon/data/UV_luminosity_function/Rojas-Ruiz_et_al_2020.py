dictionary_tag         = "Rojas-Ruiz et al. 2020"

reference              = "Rojas-Ruiz S., Finkelstein S. L., Bagley M. B., Stevans M., Finkelstein K. D.,  et al., 2020, ApJ, 891, 146"

url                    = "https://iopscience.iop.org/article/10.3847/1538-4357/ab7659"

description            = \
"""
From the BoRG dataset, which consists of pure-parallel imaging in ~90 different lines of sight that sum up to an area of ~420 arcmin^2.
All values and uncertainties are MCMC posterior medians and 68% confidence intervals from Table 3 (including the N = 0 bin at
z = 9.7, M_UV = -23, which is plotted as an upper limit in Figure 10), with magnitude bin width Delta M_UV = 1 mag.
"""

data_structure         = "points" #grid or points

extracted              = False

ndim                   = 2

dimensions_descriptors = ["redshift", "M_UV"]

axes                   = [[9.7, -23], [9.7, -22], [9.7, -21], [7.7, -23], [7.7, -22], [7.7, -21]]

values                 = [-5.99246558, -5.53542104, -4.74637127, -5.2448572 , -5.15256308, -4.39441485]

err_up                 = [0.56874933, 0.50411875, 0.48435066, 0.47208554, 0.46327338, 0.47935557]

err_down               = [0.12415693, 0.1755254 , 0.22693207, 0.23961335, 0.24637696, 0.27266216]

err_left               = [[1.3, 0.5], [1.3, 0.5], [1.3, 0.5], [0.7, 0.5], [0.7, 0.5], [0.7, 0.5]]

err_right              = [[1.3, 0.5], [1.3, 0.5], [1.3, 0.5], [0.7, 0.5], [0.7, 0.5], [0.7, 0.5]]

upper_lim              = [False, False, False, False, False, False]

lower_lim              = False
