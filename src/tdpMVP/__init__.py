'''Info Header Start
Name : __init__
Author : Wieland PlusPlusOne@AMB-ZEPH15
Saveorigin : Project.toe
Saveversion : 2023.12480
Info Header End'''

TDP_SPEC_VERSION = 2

# Required so we can inline import using module on demand.
from . import ExposeableTox

# No longer using _ and __ for actual public members. That was kinda stupid.

# Futureproofing
Minimum_TD_Version = "2023.1200"

# Optional attribute for futureproofing, currently no real usecase. Should be omitted or None when more then one toxfile is present.
Is_Singleton = "ExposeableTox"

# A tuple containing all modules to be iterable/accessable from a defined space.
Modules = ( ExposeableTox )

# In use for TDP-Browser to list all available toxfiles.
ToxFiles = {
    "ExposeableTox" : ExposeableTox.File
}

__all__ = [ "Minimum_TD_Version", "Is_Singleton", "Modules", "ToxFiles"]