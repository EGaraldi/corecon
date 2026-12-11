dictionary_tag         = "Makan et al. 2022"

reference              = "Makan, Worseck, Davies, Hennawi, Prochaska, Richter; ApJ. 927, 175 (2022)"

url                    = "https://ui.adsabs.harvard.edu/abs/2022ApJ...927..175M/abstract"

description            = \
"""From archival high-resolution (R = λ/Δλ ≃ 12,500-18,000) far-UV spectra of eight He II-transparent quasars observed using HST/COS.
These 33 measurements are taken from Table 3 and correspond specifically to detected absorption troughs of length L >= 10 cMpc between transmission spikes (selection-biased toward higher optical depths relative to uniform redshift bins).
"""

data_structure         = "points" #grid or points

extracted              = False

ndim                   = 1

dimensions_descriptors = ["redshift"]

axes                   = [2.7065, 2.7285, 2.794 , 2.784 , 2.893 , 2.9355, 3.0395, 3.128 ,
                          2.6785, 2.7705, 2.7985, 2.9005, 3.0405, 3.0605, 3.114 , 3.171 ,
                          3.3155, 3.056 , 3.1095, 3.149 , 3.1095, 3.6705, 2.749 , 2.595 , 
                          2.6145, 2.804 , 2.7595, 2.7785, 2.8425, 3.212 , 3.2335, 3.4275, 
                          3.359]

err_left               = [0.0155,  0.0055,  0.005 ,  0.005 ,  0.032 ,  0.0095,  0.0085,
                          0.072 ,  0.0055,  0.0215,  0.0055,  0.0335,  0.0115,  0.0065,
                          0.045 ,  0.008 ,  0.0135,  0.03  ,  0.0215,  0.017 ,  0.0255,
                          0.0865,  0.008 ,  0.005 ,  0.0045,  0.006 ,  0.0075,  0.0095, 
                          0.0175,  0.01  ,  0.0455,  0.2605,  0.221 ]

err_right              = [0.0155,  0.0055,  0.005 ,  0.005 ,  0.032 ,  0.0095,  0.0085,
                          0.072 ,  0.0055,  0.0215,  0.0055,  0.0335,  0.0115,  0.0065,
                          0.045 ,  0.008 ,  0.0135,  0.03  ,  0.0215,  0.017 ,  0.0255,
                          0.0865,  0.008 ,  0.005 ,  0.0045,  0.006 ,  0.0075,  0.0095, 
                          0.0175,  0.01  ,  0.0455,  0.2605,  0.221]

values                 = [3.87,2.99,5.96,2.91,4.11,4.71,3.30,5.63,3.70,3.64,3.96,6.05,3.78,
                          3.82,4.90,4.76,5.22,5.49,4.78,5.30,5.37,5.76,4.84,3.52,3.97,5.88,
                          7.63,8.02,8.56,5.05,6.31,6.83,6.57]

err_up                 = [0.46,0.27,0.20,0.27,0.22,1.02,0.17,0.58,1.13,0.20,0.57,4.26,0.23,
                          0.28,0.32,0.67,1.30,0.67,0.33,0.75,1.28,2.23, None, None, None, 
                          None, None, None, None, None, None, None, None]

err_down               = [0.31,0.21,0.16,0.21,0.18,0.50,0.14,0.37,0.52,0.17,0.36,0.66,0.18,
                          0.22,0.24,0.39,0.57,0.39,0.25,0.42,0.54,0.65, None, None, None, 
                          None, None, None, None, None, None, None, None]

upper_lim              = False

lower_lim              = [False, False, False, False, False, False, False, False, False,
                          False, False, False, False, False, False, False, False, False,
                          False, False, False, False, True,  True,  True,  True,  True,  
                          True,  True,  True,  True,  True,  True]
