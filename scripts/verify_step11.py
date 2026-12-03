import sys
sys.stdout.reconfigure(encoding='utf-8')

# 1. Kitchen Wall and Door
# Kitchen West: X = 4.82
# Kitchen East: X = 7.22
# Total Kitchen width: 2.40m
# Fridge width: 0.833m (83.3 cm)
# Wall for fridge: 0.833 + 0.08 = 0.913m (91.3 cm)
fridge_w = 0.833
wall_w = fridge_w + 0.08
wall_x1 = 7.22 - wall_w # 6.307
wall_x2 = 7.22

# Door encostada à esquerda:
door_x1 = 4.82
door_x2 = wall_x1 # 6.307
door_w = door_x2 - door_x1 # 1.487m

print(f"=== KITCHEN GEOMETRY ===")
print(f"Kitchen total width: 7.22 - 4.82 = {7.22 - 4.82:.3f} m")
print(f"Door opening: {door_x1:.3f} -> {door_x2:.3f} (width: {door_w:.3f} m, encostada à esquerda)")
print(f"Fridge wall: {wall_x1:.3f} -> {wall_x2:.3f} (width: {wall_w:.3f} m = {wall_w*100:.1f} cm)")
print(f"Total check: door ({door_w:.3f}) + wall ({wall_w:.3f}) = {door_w + wall_w:.3f} m (matches 2.400m exactly!)")

# Fridge placement:
fridge_x1 = wall_x1 + 0.04 # 6.347
fridge_x2 = fridge_x1 + fridge_w # 7.180
print(f"Fridge X: {fridge_x1:.3f} -> {fridge_x2:.3f} (left margin: {fridge_x1 - wall_x1:.3f}m, right margin: {wall_x2 - fridge_x2:.3f}m)")

print("\nVerification OK!")
