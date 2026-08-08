'''Info Header Start
Name : __init__
Author : WielandHilkerPlusPlu@AzureAD
Saveorigin : Project.toe
Saveversion : 2025.32820
Info Header End'''

# Which version of the tdp spec this one follows.
TDP_SPEC_VERSION = 2

# Required so we can inline import using module on demand.
from . import ExposeableTox

ExposeableTox.__name__

# Futureproofing
Minimum_TD_Version = "2023.1200"

# Optional attribute for futureproofing, currently no real usecase. Should be omitted or None when more then one toxfile is present.
Is_Singleton = "ExposeableTox"

# A tuple containing all modules to be iterable/accessable from a defined space.
Modules = ( ExposeableTox )

__all__ = [ "Minimum_TD_Version", "Is_Singleton", "Modules"]