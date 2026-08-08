'''Info Header Start
Name : extExposeableExtension
Author : Wieland PlusPlusOne@AMB-ZEPH15
Saveorigin : Project.toe
Saveversion : 2023.12480
Info Header End'''

# Otherwise TouchDesigner specific calls might throw an error on direct import
from td import * # pyright: ignore[reportMissingImports]

# Needs to be this way to acount for the TouchDesigner way of importing things.
if __package__ is None:
	# We ar ein TouchDesigner world.
	import some_relative_data
else:
	# We are importing this module directly and not via touchdesigner.
	from . import some_relative_data

class extExposeableExtension:
	"""
	extExposeableExtension description
	"""
	def __init__(self, ownerComp:COMP):
		# The component to which this extension is attached
		self.ownerComp = ownerComp
		debug( some_relative_data.important_value )

	
