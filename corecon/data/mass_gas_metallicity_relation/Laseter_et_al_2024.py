dictionary_tag = 'Laseter et al. (2024), JADES and ERO direct oxygen abundances'
reference = "Laseter, Maseda, Curti, Maiolino, D'Eugenio, Cameron, et al.; A\\&A 681, A70 (2024)"
url = 'https://arxiv.org/html/2306.03120'
description = (
    'JADES matches use coordinates and published spectroscopic redshifts. ERO matches use target '
    'IDs and lensing-corrected masses. JADES GS-8083 has a broad-line AGN and uses the decomposed '
    'stellar mass of the host, confirmed by NIRSpec ID and position. The redshift is from Laseter '
    'et al. and matches the narrow-line redshift reported by Maiolino et al. (2024). The published '
    'sample retains the z=4.23 detection with auroral-line S/N=2.9. Other analyses of the same '
    'galaxies and spectra may give different O/H estimates. Verified stellar mass matches for 11 of '
    '13 eligible galaxies. Unmatched target IDs are JADES- GS+53.16002-27.77107, '
    'JADES-GS+53.15608-27.76766. '
    'Data taken from Table 2, with stellar masses from the cross-matched sources listed in this '
    'dataset.'
)
data_structure = 'points'
extracted = False
ndim = 2
dimensions_descriptors = ['redshift', 'log stellar mass [Msun]']
axes = [(9.43, 8.05), (8.496, 7.75), (7.665, 8.72), (7.658, 8.08), (6.33, 8.07), (5.94, 7.71),
 (4.77, 7.86), (4.65, 8.73), (4.23, 7.76), (3.6, 7.75), (3.59, 7.39)]
values = [7.03, 7.23, 8.14, 7.77, 7.58, 7.54, 7.73, 8.04, 7.34, 7.28, 7.41]
err_up = [0.1, 0.11, 0.06, 0.07, 0.12, 0.06, 0.1, 0.06, 0.23, 0.12, 0.13]
err_down = [0.1, 0.11, 0.06, 0.07, 0.12, 0.06, 0.1, 0.06, 0.23, 0.12, 0.13]
upper_lim = False
lower_lim = False
metallicity_definition = '12+log10(O/H)'
metallicity_method = 'direct electron temperature'
target_id = ['JADES-GS+53.11243-27.77461', 'ERO 4590', 'ERO 6355', 'ERO 10612', 'JADES-GS+53.13492-27.77271',
 'JADES-GS+53.12175-27.79763', 'JADES-GS+53.16718-27.77462', 'JADES-GS+53.13284-27.80186',
 'JADES-GS+53.15002-27.80250', 'JADES-GS+53.16609-27.77126', 'JADES-GS+53.11434-27.81549']
stellar_mass_err_up = [0.03, 0.07, 0.04, 0.04, 0.03, 0.0, 0.03, 0.38, 0.03, 0.02, 0.07]
stellar_mass_err_down = [0.03, 0.07, 0.04, 0.04, 0.03, 0.0, 0.03, 0.38, 0.03, 0.02, 0.07]
stellar_mass_reference = ['Curti et al. (2024), Table C.1, https://uhra.herts.ac.uk/id/eprint/10994/1/aa46698-23.pdf',
 'Curti et al. (2023), Table 2, demagnified, https://arxiv.org/html/2207.12375',
 'Curti et al. (2023), Table 2, demagnified, https://arxiv.org/html/2207.12375',
 'Curti et al. (2023), Table 2, demagnified, https://arxiv.org/html/2207.12375',
 'Curti et al. (2024), Table C.1, https://uhra.herts.ac.uk/id/eprint/10994/1/aa46698-23.pdf',
 'Curti et al. (2024), Table C.1, https://uhra.herts.ac.uk/id/eprint/10994/1/aa46698-23.pdf',
 'Curti et al. (2024), Table C.1, https://uhra.herts.ac.uk/id/eprint/10994/1/aa46698-23.pdf',
 'Juod\\v{z}balis et al. (2026), Table 5, ForcePho-decomposed host, '
 'https://doi.org/10.1093/mnras/stag086',
 'Curti et al. (2024), Table C.1, https://uhra.herts.ac.uk/id/eprint/10994/1/aa46698-23.pdf',
 'Curti et al. (2024), Table C.1, https://uhra.herts.ac.uk/id/eprint/10994/1/aa46698-23.pdf',
 'Curti et al. (2024), Table C.1, https://uhra.herts.ac.uk/id/eprint/10994/1/aa46698-23.pdf']
agn_identification = [None, None, None, None, None, None, None, True, None, None, None]
