# This file imports from another file (module)

from importlib import import_module

# Import the functions from 09_modules_example
module = import_module("09_modules_example")

print("Using functions from another file:")
print("Area:", module.calculate_area(8, 4))
print("Perimeter:", module.calculate_perimeter(8, 4))