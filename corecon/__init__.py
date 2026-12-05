"""
.. moduleauthor:: Enrico Garaldi <egaraldi@mpa-garching.mpg.de>
"""

__author__ = "Enrico Garaldi"

__license__ = "GPLv3"

__description__ ="""
CoReCon
=======

CoReCon is an open collection of constraints on various physical quantities linked to the Epoch of Reionization (EoR).

It is built to be easily complemented by contribution from the scientific community, thanks to a simple data form that 
supports two different ways of input data.

CoReCon takes care of loading and interpreting the data, and presenting them in an organic and ready-to-use way. It also 
implement simple slicing capabilities, which allow to perform simple data filtering.

DISCLAIMER
^^^^^^^^^^
This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program.  If not, see <http://www.gnu.org/licenses/>.
"""


import numpy as np
import os.path
import os
import copy
from collections.abc import Mapping
from threading import Lock
import yaml

from .FieldClass import Field
from .DataEntryClass import DataEntry
from .check_updates import _check_data_updates, _load_cached_data
from .loaders import _LoadAllVariables, _LoadArchive

#get version number
with open(os.path.join(os.path.dirname(__file__), 'version.py')) as f:  exec(f.read())

#get fields info
with open(os.path.join(os.path.dirname(__file__), 'fields_info.py')) as f:  exec(f.read())

       

__fields__ = list( __fields_info__.keys() )

#build synonyms->key map
__synonym_to_key__ = {}
for f in __fields__:
    __synonym_to_key__[f] = f
    for s in __fields_info__[f]["synonyms"]:
        __synonym_to_key__[s] = f

def _load_catalog(archive=None):
    catalog = {}
    for field in __fields__:
        entry = Field()
        info = __fields_info__[field]
        entry.field_symbol = info["symbol"]
        entry.field_description = info["description"]
        entry.field_units = info["units"]
        entry.field_remarks = info["remarks"]
        catalog[field] = entry

    if archive is None:
        _LoadAllVariables(__fields__, catalog)
    else:
        _LoadArchive(archive, __fields__, catalog)
    return catalog


_update_lock = Lock()


####################
# PUBLIC FUNCTIONS #
####################


def get_fields():
    """List all available fields, i.e. physical quantities with available constraints.

    :return: A list of physical quantities with available constraints.
    :rtype: list of strings.
    """
    return copy.deepcopy(__fields__)

def get_field_synonyms(field):
    """List all available synonyms for a field.
    
    :param field: name of the physical parameter to retrieve the synonyms of.
    :type field: str.
    
    :return: A list of physical quantities with available constraints.
    :rtype: list of strings.
    """
    return copy.deepcopy(__fields_info__[__synonym_to_key__[field]]["synonyms"])

def get_all_dicts():
    """Returns all constraints dictionaries.
    
    :return: A list of all availabl dictionaries with constraints.
    :rtype: list of dict.
    """
    return copy.deepcopy(__dicts__)

def get_field(field):
    """Retrieve constraints for a single physical quantity (Field).
    
    :param field: name of the physical parameter to retrieve limits from.
    :type field: str.
    :return: A dictionary of constraints.
    :rtype: Field
    :raises KeyError: The field name or alias is unknown.
    """
    return copy.deepcopy(__dicts__[__synonym_to_key__[field]])

def get_dataentry(field):
    """Retrieve constraints for a single constraints set (DataEntry).
    
    :param field: name of the physical parameter to retrieve limits from, in the form 'Field/DataEntry'
    :type field: str.
    :return: The selected constraint.
    :rtype: DataEntry
    :raises ValueError: The identifier is missing its field or study name.
    :raises KeyError: The field name or study is unknown.
    """
    realfield, _, dataentry = field.partition("/")
    if not realfield or not dataentry:
        raise ValueError(f"Expected a 'Field/DataEntry' identifier, got {field!r}.")
    try:
        entry = __dicts__[__synonym_to_key__[realfield]][dataentry]
        return copy.deepcopy(entry)
    except KeyError:
        raise KeyError(f"Unknown constraint {field!r}.") from None

def get(field):
    """Retrieve constraints for a single physical quantity (field) or single entry, depending
    on the structure of the string passed. If it is in the form 'Field/DataEntry', it will return a 
    single DataEntry instance, if it's in the form 'Field' it will return the entire Field class.
    
    
    :param field: name of the physical parameter or constraints set to retrieve.
    :type field: str.
    :return: The selected field or constraint.
    :rtype: Field or DataEntry
    :raises KeyError: The field name or study is unknown.
    """

    if "/" in field:
        return get_dataentry(field)
    else:
        return get_field(field)

def print_all_entries():
    """Prints all entries available in corecon.
    """
    for field in __fields__:
        for k in __dicts__[field].keys():
            #if k=="description": continue
            print(field, ' > ', k)

def get_data_entry_template():
    """Returns a string containing the data entry template for adding new constraints.

    :return: a string containing the data entry template.
    :rtype: str.
    """
    datapath = os.path.join(os.path.dirname(__file__), 'data')
    filepath = os.path.join(datapath, 'data_entry_template.py')
    with open(filepath, 'r') as tf:
        fstring = tf.read()
    return(fstring)

def update_data():
    """Checks for updates in the available constraints (not of the package itself!) and 
    downloads them if available. Requires internet connection to the CoReCon's repository.
    """
    global __dicts__
    with _update_lock:
        catalog = _check_data_updates(_load_catalog, force=True)
        if catalog is not None:
            __dicts__ = catalog
            print("done!")


def get_constraint_set_from_dict(set_dict):
    """
    Load constraints from a dictionary and retrieve specified constraints using the get_dataentry function.

    The input dictionary should have the following format:
        {
            "Field1": ["DataEntry1", "DataEntry2", ...],
            "Field2": ["DataEntry3", "DataEntry4", ...],
            ...
        }

    :param set_dict: Dictionary containing the constraints to retrieve.
    :type set_dict: dict.

    :return: A dictionary where keys are section names from the input dictionary and values are the corresponding
             constraints retrieved using the get_dataentry function.
    :rtype: dict.
    :raises ValueError: The input does not map field names to lists of study names.
    :raises KeyError: A field name or study is unknown.
    """
    if not isinstance(set_dict, Mapping):
        raise ValueError("Expected a mapping from field names to lists of study names.")

    constraint_set = {}
    for section, entries in set_dict.items():
        if not isinstance(section, str) or not section:
            raise ValueError(f"Expected a nonempty field name, got {section!r}.")
        if not isinstance(entries, list) or any(not isinstance(entry, str) or not entry for entry in entries):
            raise ValueError(f"Expected a list of nonempty study names for {section!r}.")
        if section not in __synonym_to_key__:
            raise KeyError(f"Unknown field {section!r}.")
        constraint_set[section] = {entry: get_dataentry(f"{section}/{entry}") for entry in entries}
    return constraint_set


def get_constraint_set_from_yaml(yaml_file_path):
    """
    Load constraints from a YAML file and retrieve specified constraints using the get_dataentry function.

    :param yaml_file_path: Path to the YAML file containing the constraints to retrieve.
    :type yaml_file_path: str.

    :return: A dictionary where keys are section names from the YAML file and values are the corresponding
             constraints retrieved using the get_dataentry function.
    :rtype: dict.
    :raises ValueError: The YAML cannot be parsed or does not map field names to lists of study names.
    :raises KeyError: A field name or study is unknown.
    """
    def _strip_semicolon_comment(line):
        in_single_quote = False
        in_double_quote = False
        for idx, char in enumerate(line):
            if char == "'" and not in_double_quote:
                in_single_quote = not in_single_quote
            elif char == '"' and not in_single_quote:
                in_double_quote = not in_double_quote
            elif char == ";" and not in_single_quote and not in_double_quote:
                line_ending = ""
                if line.endswith("\r\n"):
                    line_ending = "\r\n"
                elif line.endswith("\n"):
                    line_ending = "\n"
                return line[:idx] + line_ending
        return line

    try:
        with open(yaml_file_path, 'r') as yaml_file:
            sanitized_content = "".join(
                _strip_semicolon_comment(line) for line in yaml_file
            )
            yaml_data = yaml.safe_load(sanitized_content)
    except FileNotFoundError:
        raise FileNotFoundError(f"The file {yaml_file_path} does not exist.")
    except yaml.YAMLError as e:
        raise ValueError(f"Error parsing YAML file: {e}")

    return get_constraint_set_from_dict(yaml_data)



__dicts__ = _check_data_updates(_load_catalog, silent=True)
if __dicts__ is None:
    __dicts__ = _load_cached_data(_load_catalog)
