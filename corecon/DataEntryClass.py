import numpy as np
import os
import copy

from .InternalFunctions import _insert_blank_spaces, _get_str_from_array1d, _get_str_from_multiarray, _get_str_from_array#, _compare_arrays

###################
# DataEntry CLASS #
###################


class DataEntry:
    """Class representing a single constraint.

    The parent field name and dimension names are writable aliases for
    values and the corresponding axes.
    """

    def __init__(self, 
                 ndim                   = None,  
                 description            = None,  
                 reference              = None,
                 parent_field           = None,
                 url                    = None,
                 dimensions_descriptors = None,  
                 extracted              = None,
                 axes                   = None,  
                 values                 = None,  
                 err_up                 = None,  
                 err_down               = None,  
                 upper_lim              = None,  
                 lower_lim              = None,
                 limit_confidence_level = None,
                 extra_data             = None,
                 *, constraint_type     = None ):
        """construct method
        """
        is_range = constraint_type == "range"
        if is_range:
            if (err_up is not None or err_down is not None
                    or {"err_up", "err_down"}.intersection(extra_data or {})):
                raise ValueError("Range constraints do not support err_up or err_down")
            values = np.asarray(values, dtype=float)
            if values.ndim != 2 or values.shape[1] != 2:
                raise ValueError("Range values must have shape (n_points, 2)")
            if not np.isfinite(values).all() or (values[:, 0] > values[:, 1]).any():
                raise ValueError("Range values must contain finite lower and upper bounds in order")
        self.ndim                   = ndim                  
        self.description            = description           
        self.reference              = reference              
        self.parent_field           = parent_field             
        self.url                    = url                   
        self.dimensions_descriptors = dimensions_descriptors
        self.extracted              = extracted
        self.axes                   = axes                  
        self.values                 = values                
        if constraint_type is not None:
            self.constraint_type = constraint_type
        if not is_range:
            self.err_up = err_up
            self.err_down = err_down
        self.upper_lim              = upper_lim             
        self.lower_lim              = lower_lim             
        self.limit_confidence_level = limit_confidence_level
        self.extra_data = []
        if extra_data is not None:
            for k in extra_data.keys():
                setattr(self, k, extra_data[k])
                self.extra_data.append(k)
        self.extra_data = np.array(self.extra_data)

        self.dimensions_descriptors_internal = []
        for descr in dimensions_descriptors:
            descr = descr.replace(" ", "_")
            descr = "".join(ch for ch in descr if ch.isalnum() or ch == "_")
            self.dimensions_descriptors_internal.append(descr)

    def __getattr__(self, name):
        # Read aliases from the current arrays so they never hold stale data.
        dimensions = self.__dict__.get("dimensions_descriptors_internal", ())
        if name in dimensions:
            if self.ndim == 1:
                return self.axes
            return self.axes[:, dimensions.index(name)]
        if name == self.__dict__.get("parent_field"):
            return self.values
        raise AttributeError(f"{type(self).__name__!r} object has no attribute {name!r}")

    def __setattr__(self, name, value):
        # Assign through aliases to the backing arrays.
        dimensions = self.__dict__.get("dimensions_descriptors_internal")
        if dimensions is not None and name not in self.__dict__:
            if name in dimensions:
                if self.ndim == 1:
                    self.axes = value
                else:
                    self.axes[:, dimensions.index(name)] = value
                return
            if name == self.parent_field:
                self.values = value
                return
        super().__setattr__(name, value)

    def __dir__(self):
        return sorted(set(super().__dir__()) | set(self.list_attributes()))

    def __repr__(self):
        """string describing the class
        """
        return "corecon DataEntry class"

    def __str__(self):
        """output of print
        """

        ostr=""
        ostr +=                       "ndim                   = %i\n"%self.ndim                  
        ostr +=                       "description            = %s\n"%_insert_blank_spaces(self.description, 25)
        ostr +=                       "reference              = %s\n"%self.reference             
        ostr +=                       "parent_field           = %s\n"%self.parent_field             
        ostr +=                       "url                    = %s\n"%self.url                   
        ostr +=                       "extracted              = %s\n"%self.extracted             
        ostr += _get_str_from_array1d("dimensions_descriptors = ", self.dimensions_descriptors)
        ostr += _get_str_from_array  ("axes                   = ", self.axes     )
        constraint_type = getattr(self, "constraint_type", None)
        if constraint_type is not None:
            ostr += f"constraint_type        = {constraint_type}\n"
        if constraint_type == "range":
            ostr += _get_str_from_array("values                 = ", self.values)
        else:
            ostr += _get_str_from_array1d("values                 = ", self.values)
            ostr += _get_str_from_array1d("err_up                 = ", self.err_up)
            ostr += _get_str_from_array1d("err_down               = ", self.err_down)
        ostr += _get_str_from_array1d("upper_lim              = ", self.upper_lim)
        ostr += _get_str_from_array1d("lower_lim              = ", self.lower_lim)
        ostr += _get_str_from_array1d("limit_confidence_level = ", self.limit_confidence_level)
        for ed in self.extra_data:
            ostr += _get_str_from_array1d(ed+" "*max(0,23-len(ed))+"= ", getattr(self, ed) )
        return ostr

    def __eq__(self,other):
        """custom equality definition
        """
        constraint_type = getattr(self, "constraint_type", None)
        if constraint_type != getattr(other, "constraint_type", None):
            return False
        is_range = constraint_type == "range"
        if is_range and self.values.shape != other.values.shape:
            return False

        #need to check extra_fields here
        if len(self.extra_data) != len(other.extra_data):
            return False
        else:
            for s,o in zip(self.extra_data, other.extra_data):
                if s != o:
                    return False
                lhs = np.asarray(getattr(self, s))
                rhs = np.asarray(getattr(other, o))
                numeric = np.issubdtype(lhs.dtype, np.number) and np.issubdtype(rhs.dtype, np.number)
                if not np.array_equal(lhs, rhs, equal_nan=numeric):
                    return False
            #all ok for extra_data, now check the rest
            return(
                               (self.ndim                   == other.ndim                                     ) & \
                               (self.description            == other.description                              ) & \
                               (self.reference              == other.reference                                ) & \
                               (self.parent_field           == other.parent_field                             ) & \
                               (self.url                    == other.url                                      ) & \
                               (self.extracted              == other.extracted                                ) & \
                    np.all     (self.dimensions_descriptors == other.dimensions_descriptors                   ) & \
                    np.all     (self.axes                   == other.axes                                     ) & \
                    np.allclose(self.values                 ,  other.values                 , equal_nan=True  ) & \
                    (is_range or (np.allclose(self.err_up, other.err_up, equal_nan=True) and
                                  np.allclose(self.err_down, other.err_down, equal_nan=True))) & \
                    np.all     (self.upper_lim              == other.upper_lim                                ) & \
                    np.all     (self.lower_lim              == other.lower_lim                                ) & \
                    np.allclose(self.limit_confidence_level ,  other.limit_confidence_level , equal_nan=True  ) )

    def swap_limits(self):
        """Swap upper and lower limits. Useful when computing a derived quantity.
        """
        ul_copy = copy.deepcopy(self.upper_lim)
        self.upper_lim = copy.deepcopy(self.lower_lim)
        self.lower_lim = copy.deepcopy(ul_copy)

    def swap_errors(self):
        """Swap upper and lower errors. Useful when computing a derived quantity.
        """
        if getattr(self, "constraint_type", None) == "range":
            raise ValueError("Range constraints have no vertical errors to swap")
        eu_copy = copy.deepcopy(self.err_up)
        self.err_up   = copy.deepcopy(self.err_down)
        self.err_down = copy.deepcopy(eu_copy)

    #def none_to_value(self, value):
    #    for f in [self.values, self.err_up, self.err_down]:
    #        w = (f == None)
    #        f[w] = value

    #def none_to_nan(self):
    #    self.none_to_value(np.nan)
    
    def nan_to_values(self, array, new_vals):
        """Replaces all NaN with values.

        :param array: Name or sequence of names of numeric arrays. Use 'all' for values, errors, confidence levels, and numeric extra arrays.
        :type array: (list of) str
        :param new_vals: value(s) to replace the NaNs with. If a np.array, it should have the correct dimension, i.e. the same as the number of NaNs.
        :type new_vals: float or np.array
        """
        replace_all = isinstance(array, str) and array == "all"
        if isinstance(array, str):
            if replace_all:
                names = ("values", "err_up", "err_down", "limit_confidence_level", *self.extra_data)
            else:
                names = [array]
        elif (isinstance(array, list) or isinstance(array, tuple)):
            names = array
        else:
            print("ERROR: the argument 'array' should be a string or a list/tuple of strings!")
            return

        updates = []
        for name in names:
            values = getattr(self, name, None) if replace_all else getattr(self, name)
            if not isinstance(values, np.ndarray) or not np.issubdtype(values.dtype, np.number):
                if replace_all:
                    continue
                raise TypeError(f"{name!r} must be a numeric NumPy array")
            if not values.flags.writeable:
                raise ValueError(f"{name!r} must be writable")
            mask = np.isnan(values)
            # Validate the replacement shape and dtype before updating any target.
            replacement = values[mask]
            replacement[:] = new_vals
            updates.append((values, mask, replacement))

        for values, mask, replacement in updates:
            values[mask] = replacement

    def set_lim_errors(self, newval, frac_of_values=False):
        """Set the value of error arrays for upper and lower limits.

        :param newval: value to assign to the error arrays.
        :type newval: float
        :param frac_of_values: if True, newval \\*= values.
        :type frac_of_values: bool, optional
        """
        if getattr(self, "constraint_type", None) == "range":
            raise ValueError("Range constraints have no vertical errors to set")
        w = (self.upper_lim|self.lower_lim)
        if frac_of_values:
            newval *= self.values[w]
        self.err_up   [w] = newval
        self.err_down [w] = newval

    def list_attributes(self):
        """List the attributes for the current entry.
        """
        names = list(self.__dict__)
        descriptors = "dimensions_descriptors_internal"
        if descriptors in self.__dict__:
            index = names.index(descriptors)
            names[index:index + 1] = [
                self.parent_field, descriptors, *self.dimensions_descriptors_internal,
            ]
        return list(dict.fromkeys(names))
