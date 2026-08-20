# tdp MVP
### TDP stands for TouchDesignerPackage
This repository demonstrates a project that can be packaged, uploaded and installed to and from PyPi using PIP, uv or similar and be used in TouchDesigner.

## Naming
Packages start with __tdp-__ to be easily identifiable and searchable on the package index.

The TopLevel-Module omits the dash in favor no-seperator at all.

__Package-Name:__ tdp-MVP

__TopLevel Module Name:__ tdpMVP

TDP implements a number of required members to be working. They do not follow default python naming and use CamelCase instead to adhere to the default TouchDesigner naming conventions.

## pyproject.toml
Add "TouchDesignerPackage" to keywords.
```
[project]
name = "projecttemplate-touchdesigner"
keywords = [ "TouchDesigner", "TouchDesignerPackage"]
```

To allow for tox-files to be part of the project, make sure that .tox files are included in the settings of your buildsystem. In case of setuptools:
```
[build-system]
requires = [ "setuptools>=61.0",]
build-backend = "setuptools.build_meta"

[tool.setuptools.package-data]
"*" = [ "*.tox", ]
```

## Comp Package
```python
from pathlib import Path


# Tox, CustomOp 
Style = "Tox" 

# The __init__.py file needs to be located next to the toxfile.
File = Path( Path(  __file__ ).parent, "ExposeableTox.tox" )

# If several components want to instanciate this ToxFile, but only one is required in the project,
# this member allows for a clearly defined global op shortcut.
# Using an UUID is not the worst approach, so there are now conflicts. 
# But usng something like PACKAGE_COMP name is also totaly apropiate.

Default_Global_Op_Shortcut = "A897a62dd86534febb0b8-94070756566d"


from typing import TYPE_CHECKING
if TYPE_CHECKING:
  # This allows for importing Typing without having to import and instanciate the object an additional time.
  # Defining the typing as classes allows for te use of opex().asType which is a big improvement.
    from .extExposeableExtension import extExposeableExtension
    class Typing(baseCOMP, extExposeableExtension):
        pass
else:
    class Typing:
        pass

# Make sure to only export required members.
__all__ = ["File", "Typing", "Default_Global_Op_Shortcut"]


```
## Comp Collection

Make sure to import all sub-componente-modules in the root ```__init__.py```  file and add the following members.
```python

# Which version of the tdp spec this one follows.
TDP_SPEC_VERSION = 2

# Required so we can inline import using module on demand.
from . import ExposeableTox, SecondExposeableTox

# Futureproofing
Minimum_TD_Version = "2025.32820"

# Optional attribute for futureproofing, currently no real usecase. Should be omitted or None when more then one toxfile is present.
Is_Singleton = None # "ExposeableTox"

# A tuple containing all modules to be iterable/accessable from a defined space.
Modules = ( ExposeableTox, SecondExposeableTox )

__all__ = [ "Minimum_TD_Version", "Is_Singleton", "Modules" ]
```

This allows the use of TouchDesigner ```mod``` functionality, otherwise you would  not be able to refference submodules.


## Usage
To install a TDP you simply use your package manager of choice (PIP, uv, poetry, conda). The concept is fully agnostic as it relies on defined python standarts.
```
uv add tdp-MVP
uv add git+https://github.com/PlusPlusOneGmbH/tdp-MVP
pip install git+https://github.com/PlusPlusOneGmbH/tdp-MVP
etc...

```

In TouchDesigner itself you can either rely on the [TDP Browser](https://github.com/PlusPlusOneGmbH/tdp-tdpbrowser) or set the path to the external file in the externaltox path of any COMP to fetch the path by hand: ```mod.tdmvp.ExposeableTox.File``` 

## Notes
Make sure that your Components are set to __Relative to External COMP File (.tox)__ and the paths to external files are aso set acordingly.

Keep as much of your python externalised in .py files to alow for good typehinting.

TouchDesigner and Python behave differently when importing. If you require relative imports to work in TD and to be importable, you will need to do the following check:
```python
if __package__ is None:
  # This means we are in TouchDesigner and we use the TD-Based rules of importing.
  # https://docs.derivative.ca/MOD_Class
	import DatNextToThis
else:
  # We are in package-world. Here we need to specificy that we want to import from a file relative to our current position.
	from . import DatNextToThis
```

## Examples for tdp-spec version 1

https://github.com/PlusPlusOneGmbH/tdp-QrCodeCOMP

https://github.com/PlusPlusOneGmbH/TauCeti





