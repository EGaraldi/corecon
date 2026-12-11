dictionary_tag         = "Yang et al. 2020"

reference              = "Yang, Wang, Fan, Hennawi, Davies, Yue, Eilers, Farina, et al.; ApJ 904, 26 (2020)"

url                    = "https://ui.adsabs.harvard.edu/abs/2020ApJ...904...26Y/abstract"

description            = \
"""
From Table 2 of Yang et al. (2020): 158 measurements in 50 cMpc/h bins from a sample of 32 quasars at
6.308 < z < 7.00 with deep optical spectra from VLT, Keck, Gemini, LBT, and MMT.
Asymmetric 1-sigma errors on detections are err_up = -ln(1 - sigma_<F>/<F>) and
err_down = ln(1 + sigma_<F>/<F>). Following the authors, if the detected flux is less than twice its
estimated error, we report the datapoint as a 2-sigma lower limit of tau_eff = -ln(2*sigma_<F>).
"""

data_structure         = "points" #grid or points

extracted              = False    #False if the original paper provides number, True if extracted from plots

ndim                   = 1

dimensions_descriptors = ["redshift"]

axes                   = [6.09, 6.27, 6.45, 6.64, 5.79, 5.95, 6.12, 6.3, 6.48, 5.78,
                          5.95, 6.12, 6.3, 6.48, 5.77, 5.93, 6.1, 6.28, 6.46, 5.75,
                          5.92, 6.08, 6.26, 6.44, 5.73, 5.9, 6.07, 6.24, 6.42, 5.71,
                          5.87, 6.04, 6.21, 6.4, 5.69, 5.85, 6.02, 6.2, 6.38, 5.68,
                          5.85, 6.01, 6.19, 6.37, 5.66, 5.82, 5.98, 6.16, 6.33, 5.65,
                          5.81, 5.98, 6.15, 6.33, 5.64, 5.8, 5.97, 6.14, 6.32, 5.64,
                          5.8, 5.96, 6.14, 6.31, 5.63, 5.79, 5.96, 6.13, 6.31, 5.61,
                          5.77, 5.93, 6.11, 6.28, 5.61, 5.76, 5.93, 6.1, 6.28, 5.58,
                          5.74, 5.9, 6.07, 6.25, 5.58, 5.74, 5.9, 6.07, 6.25, 5.58,
                          5.74, 5.9, 6.07, 6.24, 5.55, 5.7, 5.86, 6.03, 6.21, 5.55,
                          5.7, 5.86, 6.03, 6.21, 5.53, 5.69, 5.85, 6.02, 6.19, 5.49,
                          5.65, 5.81, 5.97, 6.14, 5.47, 5.62, 5.78, 5.94, 6.11, 5.45,
                          5.6, 5.76, 5.92, 6.09, 5.43, 5.58, 5.74, 5.9, 5.41, 5.57,
                          5.72, 5.89, 6.05, 5.4, 5.55, 5.71, 5.87, 6.04, 5.38, 5.53,
                          5.69, 5.85, 6.02, 5.38, 5.53, 5.68, 5.85, 6.01, 5.37, 5.52,
                          5.68, 5.84, 6.0, 5.35, 5.5, 5.66, 5.82, 5.98]

values                 = [5.11599581, 5.14989736, 5.38169898, 4.85363155, 4.73300356, 4.06867682,
                          4.87960703, 4.90627528, 5.18498868, 3.61191841, 4.42284863, 4.90627528,
                          4.14774534, 4.90627528, 3.66516293, 4.53751154, 4.93367425, 4.45675018,
                          4.71053070, 3.43889925, 4.40631933, 4.49184150, 4.28308669, 4.40631933,
                          3.21887582, 3.92207334, 4.29768549, 3.90207267, 4.19970508, 3.34104346,
                          3.68091128, 3.92713664, 3.73806970, 4.50081017, 4.87960703, 4.50986001,
                          4.73300356, 4.49184150, 4.50986001, 3.99540461, 4.56594947, 4.68855179,
                          4.42284863, 4.37405847, 3.14888345, 4.34280592, 4.34280592, 3.97389841,
                          4.12274404, 3.35813789, 3.87762158, 4.85363155, 5.14989736, 4.73300356,
                          4.57561138, 5.22135633, 5.29831737, 5.14989736, 5.18498868, 3.27544618,
                          3.68091128, 4.96184513, 4.90627528, 4.54690128, 4.71053070, 4.60517019,
                          4.60517019, 4.58536756, 4.54690128, 3.78980537, 3.40520540, 4.69948087,
                          3.84904821, 4.02855682, 4.12274404, 4.96184513, 4.82831374, 4.66704559,
                          4.60517019, 2.53074119, 3.36390160, 3.27809518, 5.57275421, 5.68397985,
                          3.78539035, 6.11929792, 4.99083267, 5.87813586, 5.65499231, 2.96811711,
                          2.91139113, 3.41124772, 4.06284590, 4.60517019, 2.34444930, 3.93734081,
                          5.09946651, 6.11929792, 6.03228654, 3.60453831, 4.31250057, 3.49991335,
                          4.08637639, 3.82584531, 3.21887582, 5.25909665, 5.18498868, 5.25909665,
                          4.85363155, 3.13729584, 3.28341435, 4.93367425, 4.96184513, 4.02295457,
                          2.82009970, 5.25909665, 4.61522052, 5.14989736, 5.22135633, 2.83872852,
                          3.59721227, 4.11047394, 5.05145729, 4.09234656, 3.66907683, 3.98998455,
                          5.42615074, 6.16581793, 3.15121718, 3.78099474, 5.71383281, 4.79149976,
                          5.68397985, 4.28308669, 4.28308669, 4.56594947, 4.24052707, 4.14774534,
                          2.10455424, 3.68887945, 3.58993951, 4.00085422, 5.57275421, 2.92807363,
                          3.27544618, 4.64599218, 4.05704878, 5.47267075, 2.03332161, 2.83702058,
                          4.24749574, 6.03228654, 5.74460447, 2.22100511, 2.78709341, 3.41124772,
                          3.97389841, 6.81244510]

err_up                 = [None, None, None, None, 0.41689380, 0.20002113,
                          None, None, None, 0.19574458, None, None,
                          None, None, 0.16528009, 0.54569445, None, None,
                          None, 0.19171130, None, None, None, None,
                          0.17733402, None, None, None, None, 0.09164459,
                          0.11332869, 0.10705400, 0.09699227, 0.17693071, None, None,
                          None, None, None, 0.22450317, None, None,
                          None, None, 0.18092393, None, None, None,
                          None, 0.10599929, 0.16223480, 0.44468582, 0.65924563, 0.52609310,
                          0.27802016, None, None, None, None, 0.12076366,
                          0.16345307, None, 0.69314718, None, None, None,
                          None, None, None, 0.12723017, 0.09470795, 0.36772478,
                          0.16279513, 0.17783724, 0.30010459, None, None, None,
                          None, 0.08381867, 0.08124767, 0.07717327, None, None,
                          0.10194004, None, 0.26826399, None, 0.61090908, 0.14190431,
                          0.10863384, 0.19697383, 0.39390429, None, 0.08143401, 0.08561375,
                          0.26072626, None, None, 0.48183809, None, 0.45815359,
                          None, None, 0.11372877, 0.48550782, None, None,
                          None, 0.09923492, 0.08628437, 0.40546511, 0.41985385, 0.18343950,
                          0.09497467, None, 0.27763174, None, None, 0.09873484,
                          0.12833117, 0.18721154, None, 0.24279649, 0.08167803, 0.07286135,
                          0.07061757, 0.15415068, 0.09297646, 0.10633565, 0.45198512, 0.25995752,
                          None, None, None, None, None, None,
                          0.08202717, 0.11878354, 0.08701138, 0.13431234, None, 0.08990426,
                          0.09134978, 0.19490034, 0.13601176, None, 0.07946992, 0.06887099,
                          0.05756985, 0.08701138, 0.06453852, 0.08058049, 0.07061757, 0.06252036,
                          0.06029223, 0.45198512]

err_down               = [None, None, None, None, 0.29334781, 0.16660414,
                          None, None, None, 0.16362942, None, None,
                          None, None, 0.14179791, 0.35105169, None, None,
                          None, 0.16080406, None, None, None, None,
                          0.15057286, None, None, None, None, 0.08394642,
                          0.10178269, 0.09669362, 0.08841096, 0.15028220, None, None,
                          None, None, None, 0.18322694, None, None,
                          None, None, 0.15315118, None, None, None,
                          None, 0.09583251, 0.13955188, 0.30673027, 0.39390429, 0.34294475,
                          0.21730128, None, None, None, None, 0.10773864,
                          0.14045184, None, 0.40546511, None, None, None,
                          None, None, None, 0.11285449, 0.08650924, 0.26826399,
                          0.13996604, 0.15093524, 0.23052366, None, None, None,
                          None, 0.07733320, 0.07513964, 0.07164188, None, None,
                          0.09250288, None, 0.21130909, None, 0.37647757, 0.12424718,
                          0.09798041, 0.16448669, 0.28185115, None, 0.07529898, 0.07885857,
                          0.20661425, None, None, 0.32378708, None, 0.31302058,
                          None, None, 0.10210522, 0.32542240, None, None,
                          None, 0.09027027, 0.07942713, 0.28768207, 0.29479954, 0.15494845,
                          0.08673170, None, 0.21706451, None, None, 0.08985633,
                          0.11371964, 0.15762894, None, 0.19521217, 0.07550755, 0.06791121,
                          0.06595797, 0.13353139, 0.08506244, 0.09610731, 0.31015493, 0.20613221,
                          None, None, None, None, None, None,
                          0.07580582, 0.10616020, 0.08004271, 0.11839002, None, 0.08248401,
                          0.08369902, 0.16303963, 0.11970796, None, 0.07361675, 0.06443186,
                          0.05443521, 0.08004271, 0.06062462, 0.07456870, 0.06595797, 0.05884050,
                          0.05686286, 0.31015493]

upper_lim              = False

lower_lim              = [True, True, True, True, False, False, True, True, True,
                          False, True, True, True, True, False, False, True, True,
                          True, False, True, True, True, True, False, True, True,
                          True, True, False, False, False, False, False, True, True,
                          True, True, True, False, True, True, True, True, False,
                          True, True, True, True, False, False, False, False, False,
                          False, True, True, True, True, False, False, True, False,
                          True, True, True, True, True, True, False, False, False,
                          False, False, False, True, True, True, True, False, False,
                          False, True, True, False, True, False, True, False, False,
                          False, False, False, True, False, False, False, True, True,
                          False, True, False, True, True, False, False, True, True,
                          True, False, False, False, False, False, False, True, False,
                          True, True, False, False, False, True, False, False, False,
                          False, False, False, False, False, False, True, True, True,
                          True, True, True, False, False, False, False, True, False,
                          False, False, False, True, False, False, False, False, False,
                          False, False, False, False, False]

limit_confidence_level = [0.95, 0.95, 0.95, 0.95, None, None, 0.95, 0.95, 0.95,
                          None, 0.95, 0.95, 0.95, 0.95, None, None, 0.95, 0.95,
                          0.95, None, 0.95, 0.95, 0.95, 0.95, None, 0.95, 0.95,
                          0.95, 0.95, None, None, None, None, None, 0.95, 0.95,
                          0.95, 0.95, 0.95, None, 0.95, 0.95, 0.95, 0.95, None,
                          0.95, 0.95, 0.95, 0.95, None, None, None, None, None,
                          None, 0.95, 0.95, 0.95, 0.95, None, None, 0.95, None,
                          0.95, 0.95, 0.95, 0.95, 0.95, 0.95, None, None, None,
                          None, None, None, 0.95, 0.95, 0.95, 0.95, None, None,
                          None, 0.95, 0.95, None, 0.95, None, 0.95, None, None,
                          None, None, None, 0.95, None, None, None, 0.95, 0.95,
                          None, 0.95, None, 0.95, 0.95, None, None, 0.95, 0.95,
                          0.95, None, None, None, None, None, None, 0.95, None,
                          0.95, 0.95, None, None, None, 0.95, None, None, None,
                          None, None, None, None, None, None, 0.95, 0.95, 0.95,
                          0.95, 0.95, 0.95, None, None, None, None, 0.95, None,
                          None, None, None, 0.95, None, None, None, None, None,
                          None, None, None, None, None]
