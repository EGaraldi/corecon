dictionary_tag = 'Weibel et al. 2026 (PANORAMIC UV-derived SFR density)'
reference = "Weibel, Oesch, Williams, Jespersen, Shuntov, Whitaker, et al.; ApJ 1002, 136 (2026)"
url = 'https://arxiv.org/html/2507.06292'
description = (
    "Log10 SFR density obtained by applying the authors' UV-to-SFR factor of 1.15e-28 Msun "
    'yr\\(^{-1}\\) per (erg s\\(^{-1}\\) Hz\\(^{-1}\\)). The ultraviolet density comes from a '
    'double-power-law fit integrated to M\\_UV=-17. The upper limit at z=17 follows the luminosity- '
    'function nondetections. Shares observations with the binned UV luminosity functions. '
    'Data taken from Table 2 and Figure 8.'
)
data_structure = 'points'
extracted = False
ndim = 1
dimensions_descriptors = ['redshift']
axes = [9.7, 12.6, 17.0]
values = [-2.629, -3.799, -4.389]
err_up = [0.1, 0.62, None]
err_down = [0.19, 0.3, None]
upper_lim = [False, False, True]
lower_lim = False
limit_confidence_level = [None, None, 0.97725]
magnitude_limit = -17
log10_UV_density = [25.31, 24.14, 23.55]
