import corecon as crc
import numpy as np
import pytest


def test_swap_limits():
    uvlf = crc.get("UVLF")
    h23 = uvlf["Harikane et al. 2023"]
    
    h23.swap_limits()
    assert np.all( h23.lower_lim == [True, True, False, False, False, False, True, True, False, False, False, False, True, False]),\
           "Problem detected in DataEntry.swap_limit"

def test_swap_errors():
    uvlf = crc.get("UVLF")
    b17 = uvlf["Bouwens et al. 2017"]
    
    b17.swap_errors()
    assert np.all(b17.err_down == [0.30103   , 0.15970084, 0.19629465, 0.12493874, 0.09691001, 0.07918125, 0.28546222, 0.03817964, 
                                   0.29459589, 0.34325599, 0.26787824, 0.35483287, 0.09089366, 0.78861996, 1.14378603, 1.58134989, 2.10047281] ), \
           "Problem detected in DataEntry.swap_errors"

def test_nan_to_values_all_fields():
    uvlf = crc.get("UVLF")
    k22 = uvlf["Kauffmann et al. 2022"]
    
    k22.nan_to_values("all", 1e-10)
    assert np.all(k22.err_down == [1.0000000e-10, 3.5139073e-01, 3.4584234e-01, 4.0866387e-01, 5.4104580e-01, 1.0000000e-10]),\
           "Problem detected in DataEntry.nan_to_vals using 'all' as first argument"
    assert np.all(k22.err_up == [1.0000000e-10, 1.9165904e-01, 1.9005692e-01, 2.0676008e-01, 2.3357745e-01, 3.4987856e-01]),\
           "Problem detected in DataEntry.nan_to_vals using 'all' as first argument"

def test_nan_to_values_one_field():
    uvlf = crc.get("UVLF")
    k22 = uvlf["Kauffmann et al. 2022"]
    
    k22.nan_to_values("err_down", 1e-10)
    assert np.all(k22.err_down == [1.0000000e-10, 3.5139073e-01, 3.4584234e-01, 4.0866387e-01, 5.4104580e-01, 1.0000000e-10]),\
           "Problem detected in DataEntry.nan_to_vals using a single field as first argument"

def test_nan_to_values_list_fields():
    uvlf = crc.get("UVLF")
    k22 = uvlf["Kauffmann et al. 2022"]
    
    k22.nan_to_values(["err_down", "err_up"], 1e-10)
    assert np.all(k22.err_down == [1.0000000e-10, 3.5139073e-01, 3.4584234e-01, 4.0866387e-01, 5.4104580e-01, 1.0000000e-10]),\
           "Problem detected in DataEntry.nan_to_vals using a list of fields as first argument"
    assert np.all(k22.err_up == [1.0000000e-10, 1.9165904e-01, 1.9005692e-01, 2.0676008e-01, 2.3357745e-01, 3.4987856e-01]),\
           "Problem detected in DataEntry.nan_to_vals using a list of fields as first argument"


def test_equality_with_numeric_and_text_extras():
    bolan = crc.get("x_HII/Bolan et al. 2022")
    assert bolan == bolan
    copy = crc.get("x_HII/Bolan et al. 2022")
    assert bolan == copy
    copy.err_up2[-1] += 1e-8
    assert bolan != copy

    wold = crc.get("x_HII/Wold et al. 2022")
    copy = crc.get("x_HII/Wold et al. 2022")
    assert wold == copy
    copy.observational_constraints[0] = "Other"
    assert wold != copy


def test_nan_to_values_all_preserves_text_and_updates_confidence():
    wold = crc.get("x_HII/Wold et al. 2022")
    text = wold.observational_constraints.copy()
    wold.nan_to_values("all", 0)
    np.testing.assert_array_equal(wold.observational_constraints, text)
    np.testing.assert_array_equal(wold.err_up, [0, 0, 0])

    bolan = crc.get("x_HII/Bolan et al. 2022")
    bolan.nan_to_values("all", 0)
    np.testing.assert_array_equal(bolan.limit_confidence_level, [0.68, 0.95, 0])
    np.testing.assert_array_equal(bolan.err_up2, [0, 0, 0.21])


def test_nan_to_values_validates_all_targets_before_editing():
    wold = crc.get("x_HII/Wold et al. 2022")
    with pytest.raises(TypeError, match="observational_constraints"):
        wold.nan_to_values(["err_up", "observational_constraints"], 0)
    assert np.isnan(wold.err_up).all()

    bolan = crc.get("x_HII/Bolan et al. 2022")
    with pytest.raises(ValueError):
        bolan.nan_to_values(["err_up", "limit_confidence_level"], [0, 0])
    assert np.isnan(bolan.err_up[:2]).all()


def test_set_lim_errors():
    uvlf = crc.get("UVLF")
    h23 = uvlf["Harikane et al. 2023"]

    h23.set_lim_errors(5, frac_of_values=False)
    assert np.all(h23.err_up == [5.0000000e+00, 5.0000000e+00, 5.2569252e-01, 5.2542593e-01, 3.4821760e-02, 3.9757000e-03, 
                                 5.0000000e+00, 5.0000000e+00, 5.2009033e-01, 3.6845013e-01, 2.9921665e-01, 3.7791135e-01, 
                                 5.0000000e+00, 3.6835150e-01]),\
           "Problem detected in DataEntry.set_lim_errors using frac_of_values=False"

def test_set_lim_errors_frac():
    uvlf = crc.get("UVLF")
    h23 = uvlf["Harikane et al. 2023"]

    h23.set_lim_errors(0.5, frac_of_values=True)
    assert np.all(h23.err_up == [-2.0790076 , -2.05760232,  0.52569252,  0.52542593,  0.03482176, 0.0039757 , -2.616422065, 
                                 -2.596910015,  0.52009033,  0.36845013, 0.29921665,  0.37791135, -2.808092315,  0.3683515 ]),\
           "Problem detected in DataEntry.set_lim_errors using frac_of_values=True"

def test_list_attributes():
    uvlf = crc.get("UVLF")
    h23 = uvlf["Harikane et al. 2023"]

    assert np.all(h23.list_attributes() == ['ndim', 'description','reference','parent_field','url','dimensions_descriptors',
                                            'extracted','axes','values','err_up','err_down','upper_lim','lower_lim','limit_confidence_level', 'extra_data',
                                            'err_right','err_left','UV_luminosity_function', 'dimensions_descriptors_internal','redshift','M_UV']),\
            "Problem detected in DataEntry.list_attributes"


def test_named_attributes_follow_values_and_one_dimensional_axes():
    constraint = "HII_fraction/Bolan et al. 2022"
    entry = crc.get(constraint)
    original = crc.get(constraint)
    entry.values = entry.values + 0.1
    np.testing.assert_array_equal(entry.HII_fraction, entry.values)

    entry.HII_fraction = entry.values + 0.1
    entry.HII_fraction[0] = 0.8
    assert entry.values[0] == 0.8

    entry.axes = entry.axes + 1
    np.testing.assert_array_equal(entry.redshift, entry.axes)
    entry.redshift = entry.axes + 1
    entry.redshift[0] = 12
    assert entry.axes[0] == 12

    fresh = crc.get(constraint)
    np.testing.assert_array_equal(fresh.values, original.values)
    np.testing.assert_array_equal(fresh.axes, original.axes)


def test_named_attributes_follow_filtered_two_dimensional_axes():
    field = crc.get("UVLF")
    key = "Harikane et al. 2023"
    filtered = field.filter_by_redshift_range(0, 20)[key]
    redshift_index = filtered.dimensions_descriptors_internal.index("redshift")
    magnitude_index = filtered.dimensions_descriptors_internal.index("M_UV")
    original_redshift = field[key].redshift.copy()

    filtered.axes = filtered.axes.copy()
    filtered.axes[:, magnitude_index] = -21
    np.testing.assert_array_equal(filtered.M_UV, -21)
    filtered.redshift = filtered.redshift + 1
    filtered.redshift[0] = 99
    assert filtered.axes[0, redshift_index] == 99
    np.testing.assert_array_equal(filtered.M_UV, -21)
    np.testing.assert_array_equal(field[key].redshift, original_redshift)

    filtered.UV_luminosity_function[0] = 123
    assert filtered.values[0] == 123
    assert field[key].values[0] != 123
    assert "M_UV" in dir(filtered)
