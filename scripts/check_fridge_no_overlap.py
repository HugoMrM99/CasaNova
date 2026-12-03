# Check kitchen overlap math
fridge_x1 = 5.747
fridge_x2 = 6.580
cabinets_x1 = 6.620
cabinets_x2 = 7.220

print(f"Fridge X: [{fridge_x1}, {fridge_x2}]")
print(f"Cabinets X: [{cabinets_x1}, {cabinets_x2}]")
assert fridge_x2 < cabinets_x1, "Fridge must not overlap cabinets!"
print(f"Clearance between fridge and cabinets: {(cabinets_x1 - fridge_x2)*100:.1f} cm")

door_x1 = 4.820
door_x2 = 5.707
wall_fridge_x1 = 5.707
wall_fridge_x2 = 6.620
wall_cab_x1 = 6.620
wall_cab_x2 = 7.220

print(f"Door opening: {door_x1} -> {door_x2} (width: {(door_x2 - door_x1)*100:.1f} cm)")
print(f"Fridge wall: {wall_fridge_x1} -> {wall_fridge_x2} (width: {(wall_fridge_x2 - wall_fridge_x1)*100:.1f} cm)")
print(f"Cabinets wall: {wall_cab_x1} -> {wall_cab_x2} (width: {(wall_cab_x2 - wall_cab_x1)*100:.1f} cm)")
total_w = (door_x2 - door_x1) + (wall_fridge_x2 - wall_fridge_x1) + (wall_cab_x2 - wall_cab_x1)
print(f"Total wall width: {total_w:.3f} m (matches 2.400m)")
assert abs(total_w - 2.400) < 1e-6, "Total width must equal 2.400m"

print("All assertions passed!")
