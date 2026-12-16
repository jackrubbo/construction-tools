# Concrete Slab Calculator
# Estimates how much concrete you need for a flat slab.
# How to run: install Python, open a terminal in this folder, and type:
#     python concrete_calculator.py

import math

# One 80 lb bag of premixed concrete makes about 0.6 cubic feet.
# Check the label on your bag, since brands differ.
CUBIC_FEET_PER_80LB_BAG = 0.6


def ask_number(prompt, default=None):
    """Keep asking until the user types a number above zero."""
    while True:
        text = input(prompt).strip()
        if text == "" and default is not None:
            return default
        try:
            value = float(text)
            if value > 0:
                return value
        except ValueError:
            pass
        print("Please enter a number above zero, like 12 or 4.5.")


print("Concrete Slab Calculator")
print("------------------------")

length_ft = ask_number("Slab length (feet): ")
width_ft = ask_number("Slab width (feet): ")
thickness_in = ask_number("Slab thickness (inches): ")
waste_pct = ask_number("Extra for waste in percent (press Enter for 10): ", default=10)

# Turn inches into feet, then find the volume in cubic feet.
cubic_feet = length_ft * width_ft * (thickness_in / 12)

# Add the waste allowance.
cubic_feet_with_waste = cubic_feet * (1 + waste_pct / 100)

# There are 27 cubic feet in one cubic yard.
cubic_yards = cubic_feet_with_waste / 27

# Round bags up, since you can't buy part of a bag.
bags = math.ceil(cubic_feet_with_waste / CUBIC_FEET_PER_80LB_BAG)

print()
print(f"Volume with {waste_pct:g}% waste: {cubic_feet_with_waste:.1f} cubic feet")
print(f"That's about {cubic_yards:.2f} cubic yards")
print(f"Or about {bags} bags of 80 lb premix")
print()
print("This is a quick estimate. Always check it against the plans.")
