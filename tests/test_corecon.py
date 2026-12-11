import corecon as crc
import numpy as np
import os
import tempfile
from unittest.mock import patch

import pytest
import yaml

def test_get_fields():
    
    #We test that *at least* the following fields are returned. In this way, we do not have to update this test every time a 
    # new constraint field is added
    fields = ['HII_fraction', 'HeIII_fraction', 'Lya_flux_power_spectrum', 'mean_free_path', 'effective_optical_depth_HI_Lya',
              'effective_optical_depth_HeII_Lya', 'HeII_to_HI_column_density_ratio', 'quasar_luminosity_function',
              'UV_luminosity_function','IGM_temperature_mean_density','optical_depth_CMB','sfrd',
              'Lya_spike_galaxy_correlation','mass_stellar_metallicity_relation','mass_gas_metallicity_relation',
              'galaxy_main_sequence','UV_slope','ionizing_photons_production_efficiency','HI_photoionization_rate',
              'ionizing_photons_emission_rate','reionization_midpoint','UV_luminosity_density']


    crc_fields = crc.get_fields()
    
    assert len(set(fields).difference(crc_fields))==0, "Problem detected in CoReCon.get_fields"
    


def test_get_field_synonyms():
    #We test that *at least* the following synonyms are returned. In this way, we do not have to update this test every time a 
    # new one is added
    synonyms = ['ionized_fraction', 'x_HII', 'f_HII', 'x_ion', 'f_ion', 'ion_frac']

    crc_syn = crc.get_field_synonyms("HII_fraction")
    
    assert len(set(synonyms).difference(crc_syn))==0, "Problem detected in CoReCon.get_field_synonym"



def test_get_constraint_set_from_yaml():
    yaml_content = {
        "HII_fraction": ["Fan et al. 2006", "Tilvi et al. 2014"],
        "HeIII_fraction": ["Worseck et al. 2016", "Worseck et al. 2019"]
    }

    with tempfile.NamedTemporaryFile(delete=False, mode='w', suffix='.yaml') as temp_yaml:
        yaml.dump(yaml_content, temp_yaml)
        temp_yaml_path = temp_yaml.name

    try:
        result = crc.get_constraint_set_from_yaml(temp_yaml_path)

        # Add assertions based on the expected output of get_dataentry
        assert "HII_fraction" in result
        assert "HeIII_fraction" in result
        
        assert "Fan et al. 2006" in result["HII_fraction"]
        assert "Tilvi et al. 2014" in result["HII_fraction"]
    finally:
        os.remove(temp_yaml_path)



def test_get_constraint_set_from_dict():
    constraints_dict = {
        "HII_fraction": ["Fan et al. 2006", "Tilvi et al. 2014"],
        "HeIII_fraction": ["Worseck et al. 2016", "Worseck et al. 2019"]
    }

    result = crc.get_constraint_set_from_dict(constraints_dict)

    # Add assertions based on the expected output of get_dataentry
    assert "HII_fraction" in result
    assert "HeIII_fraction" in result

    assert "Fan et al. 2006" in result["HII_fraction"]
    assert "Tilvi et al. 2014" in result["HII_fraction"]
    assert "Worseck et al. 2016" in result["HeIII_fraction"]
    assert "Worseck et al. 2019" in result["HeIII_fraction"]


@pytest.mark.parametrize(
    "selection",
    [None, [], {1: []}, {"HII_fraction": "Fan et al. 2006"}, {"HII_fraction": [2022]}],
)
def test_constraint_selection_rejects_invalid_shape(selection):
    with pytest.raises(ValueError, match="Expected"):
        crc.get_constraint_set_from_dict(selection)


def test_constraint_selection_reports_unknown_names():
    with pytest.raises(KeyError, match="unknown_field"):
        crc.get_constraint_set_from_dict({"unknown_field": []})
    with pytest.raises(KeyError, match="x_HII/unknown_study"):
        crc.get_constraint_set_from_dict({"x_HII": ["unknown_study"]})
    with pytest.raises(KeyError, match="unknown_field/Fan et al. 2006"):
        crc.get_dataentry("unknown_field/Fan et al. 2006")
    with pytest.raises(KeyError, match="unknown_field"):
        crc.get_field("unknown_field")
    with pytest.raises(ValueError, match="Field/DataEntry"):
        crc.get_dataentry("x_HII/")


def test_get_dataentry_copies_only_the_selected_study():
    study = "Fan et al. 2006"
    catalog_entry = crc.__dicts__["HII_fraction"][study]
    with patch.object(crc, "copy", wraps=crc.copy) as copy_module:
        entry = crc.get(f"x_HII/{study}")
    copy_module.deepcopy.assert_called_once()
    assert copy_module.deepcopy.call_args.args[0] is catalog_entry

    expected = entry.values[0]
    entry.values[0] = -1
    crc.get_field("x_HII")[study].values[0] = -2
    assert crc.get_dataentry(f"HII_fraction/{study}").values[0] == expected


def test_constraint_yaml_accepts_alias_and_comments_but_rejects_empty_document(tmp_path):
    selection = tmp_path / "selection.yaml"
    selection.write_text(
        '; Legacy comment\nx_HII:\n  - "Fan et al. 2006" ; Keep this entry\n', encoding="utf-8"
    )
    result = crc.get_constraint_set_from_yaml(selection)
    assert list(result["x_HII"]) == ["Fan et al. 2006"]

    selection.write_text("; No selections\n", encoding="utf-8")
    with pytest.raises(ValueError, match="mapping from field names"):
        crc.get_constraint_set_from_yaml(selection)

