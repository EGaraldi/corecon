dictionary_tag         = "Bolton et al. 2010"

reference              = "Bolton, Becker, Wyithe, Haehnelt, Sargent; MNRAS 406, 612 (2010)"  

url                    = "https://academic.oup.com/mnras/article/406/1/612/1077683"

description            = \
"""
Obtained from Doppler widths of Ly-alpha absorption lines in the proximity zone of the z = 6 quasar SDSS J0818+1722,
combining an R = 40000 Keck/HIRES spectrum with hydrodynamical simulations. Note that this constraint probes the
locally He II photo-heated quasar proximity zone rather than the general IGM. 68% (95%) confidence intervals are
stored in err_up/err_down (err_up2/err_down2).
"""

data_structure         = "grid" #grid or points

extracted              = False

ndim                   = 1

dimensions_descriptors = ["redshift"]

axes                   = [6.0]

values                 = [23600]

err_up                 = [5000]

err_down               = [6900]

err_up2                = [9200]

err_down2              = [9300]

upper_lim              = [False]

lower_lim              = [False]
