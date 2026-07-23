'''Info Header Start
Name : __init__
Author : Wieland PlusPlusOne@AMB-ZEPH15
Saveorigin : Project.toe
Saveversion : 2023.12480
Info Header End'''

# Required so we can inline import using module on demand.
from . import ExposeableTox

# Futureproofing
__minimum_td_version__ = "2023.1200"

# Optional attribute for futureproofing, currently no real usecase. Should be omitted when more then one toxfile is present.
__is_singelton = "ExposeableTox"

# In use for TDP-Browser to list all available toxfiles.
_ToxFiles = {
    "ExposeableTox" : ExposeableTox.ToxFile
}
