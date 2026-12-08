.. _DataEntryTemplate:

Data Entry Template
===================

::

  dictionary_tag         = ""
  
  reference              = ""

  url                    = ""
          
  description            = \
  """
  """
  
  data_structure         = "grid" # grid, points, or range

  extracted              = True #False if the original paper provides number, True if extracted from plots
  
  ndim                   = 
  
  dimensions_descriptors = []
  
  axes                   = []
  
  values                 = []
  
  err_up                 = []
  
  err_down               = []
  
  upper_lim              = []
  
  lower_lim              = []


Fields description
^^^^^^^^^^^^^^^^^^

*dictionary_tag*: 
  a string which defines the name of the dictionary entry. Should correspond to a text 
  citation of the data paper, e.g. Garaldi et al. 2020.

*reference*: 
  a string containing the full reference to the data paper.

*url*:
  a string with the url of the data paper.

*description*: 
  a string containig a short description of the data contained in the file, and how they were obtained.

*extracted*:
  a boolean variable which is True when the data were manually extracted (e.g. from plots), and is False when
  the data were provided by the authors (e.g. in a table, in a repository, etc.)

*data_structure*:
  one of ``"grid"``, ``"points"``, or ``"range"``. See :ref:`InputDataLayout`.

*ndim*: 
  an integer containing the number of dimension each data point depends on (i.e. the number of independent variables). 

*dimensions_descriptors*: 
  a list of strings describing the independent variables.

*axes*: 
  the values of the independent variable(s). If ``data_structure=='grid'``, this should be a collection of ndim lists, 
  each containing the values of one independent variable. If ``data_structure=='points'``, this should be a list of ndim-long lists,
  each containing the values of the independent variable(s) for a specific datapoint.

*values*: 
  the values of the dependent variable. If ``data_structure=='grid'``, this should be a ndim-dimensional array such that
  ``values[i,j,k,..]`` corresponds to ``(axes[0][i], axes[1][j], axes[2][k], ...)``. ``None`` can be used to fill in gaps (i. e. 
  grid points with no associated data). They will be removed during the reading process. If ``data_structure=='points'``, this should be a
  1-dimensional array of value, such that ``values[i]`` corresponds to ``axes[i]``.

*err_up*: 
  same as values, but containing the upper error. Array entries will be converted to float (hence, ``None`` become numpy.nan). 
  If ``None``, it will be expanded to the right shape.

*err_down*: 
  same as values, but containing the lower error. Array entries will be converted to float (hence, ``None`` become numpy.nan). 
  If ``None``, it will be expanded to the right shape.  

*upper_lim*: 
  same as values, but containing a boolean value that signals if a data point is an upper limit. If ``False`` or
  ``True``, it will be expanded to the right shape.  

*lower_lim*: 
  same as values, but containing a boolean value that signals if a data point is an lowe limit. If ``False`` or
  ``True``, it will be expanded to the right shape.

*limit_confidence_level*: 
  confidence level of the upper/lower limits provided, if known. Defaults to np.nan. If 1-dimensional, it will be expanded to the right shape.

*additional data*:
  additional non-standard fields can be included. They will be processed as any other **numerical array** data (i.e. like values, err_up, etc.) 
  and therefore need to have the same shape as other array fields in the same file (or be a unique value, which will be automatically expanded). They
  can be retrieved in the same way as any other field. An extra field called *extra_data* is automatically created and contains the names of the extra field.

Range constraints
^^^^^^^^^^^^^^^^^

Set ``data_structure = "range"`` to supply a lower and an upper bound for every
point in the file. For example, a one-dimensional entry with two redshifts can use
``values = [[0.2, 0.4], [0.5, 0.7]]``. Use ``values = [[0.2, 0.4]]`` for a
zero-dimensional entry. For a grid, use the grid axes and append a two-element
dimension to the usual grid shape so each cell contains ``[lower, upper]``.
For a one-dimensional grid, wrap the axis in a list, for example ``axes = [[7, 8]]``.

Only range constraints use this trailing dimension. Both bounds must be finite,
and the lower bound can equal the upper bound. Use ``[None, None]`` to omit a
grid cell. CoReCon exposes range values as an array of shape ``(Npts, 2)`` with
``data_structure == "range"`` on the loaded entry.
Plots show each pair as a vertical interval.

Omit ``err_up`` and ``err_down``. Other fields follow their usual format, with
one value per point for limit flags, confidence levels, and scalar metadata.
Horizontal errors such as ``err_left`` and ``err_right`` keep their usual layout.

.. _InputDataLayout:

Input Data Layout
^^^^^^^^^^^^^^^^^

Data files can use ``grid``, ``points``, or ``range``. CoReCon exposes loaded data
as rows of points, with a pair of bounds per row for ranges.

The ``points`` layout is the most straightforward one, but also the most verbose. Each point is described by a unique combination of 
independent variables, and a single value for the dependent one. Hence, the ``axes`` array consist of a list of ndim-long tuples, i.e.
``shape(axes) = (Npts, ndim)``. For scalar constraints, ``values`` and the error
arrays each contain ``Npts`` values.
For one-dimensional points, both a flat list and a list of single-coordinate rows are
accepted. The loaded axes are always flat for one-dimensional data. For multidimensional
points, extra arrays such as coordinate uncertainties can carry multiple columns
with one row per point.

The ``grid`` layout is suitable for data points organized in a ndim-dimensional grid. In this case, the ``axes`` variable descibres each
dimension using a list of grid points, i.e. ``shape(axes) = (ndim, ?)`` where the ``?`` indicates that each entry can have a different 
length. For scalar constraints, the values and error arrays have shape
``(len(axes[0]), len(axes[1]), len(axes[2]), ...)``.

