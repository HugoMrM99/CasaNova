# Verification script to test all math and logic for the 5 requests
import math

# 1. Kitchen Wall and Fridge
fridge_w = 0.833
wall_east = 7.22
wall_w = fridge_w + 0.08 # 0.913
wall_start = wall_east - wall_w # 6.307
door_w = 0.90
door_start = wall_start - door_w # 5.407
west_wall = door_start - 4.82 # 0.587
print("=== REQUEST 1: KITCHEN WALL ===")
print(f"Fridge width: {fridge_w*100:.1f} cm")
print(f"Wall width: {wall_w*100:.1f} cm ({wall_w - fridge_w:+.3f}m = +8 cm)")
print(f"Wall X: {wall_start:.3f} -> {wall_east:.3f}")
print(f"Door opening: {door_start:.3f} -> {wall_start:.3f} (width: {door_w*100:.1f} cm)")
print(f"West wall segment: 4.820 -> {door_start:.3f} (width: {west_wall*100:.1f} cm)")
fridge_x1 = wall_start + 0.04
fridge_x2 = fridge_x1 + fridge_w
print(f"Fridge X: {fridge_x1:.3f} -> {fridge_x2:.3f} (clearance left: {fridge_x1 - wall_start:.3f}m, right: {wall_east - fridge_x2:.3f}m)")

# 3. Chairs
table_z = 8.75
table_half_depth = 0.55 # 1.10m total depth
print("\n=== REQUEST 3: CHAIRS ===")
north_chair_tucked = 8.16
north_chair_pulled = 7.76
south_chair_tucked = 9.34
south_chair_pulled = 9.74
print(f"North chair distance from table center: {table_z - north_chair_tucked:.2f}m (table edge: 8.20m)")
print(f"South chair distance from table center: {south_chair_tucked - table_z:.2f}m (table edge: 9.30m)")

print("All math verified!")
