import fitz

# Scale calibration between PDF and 3D world:
# In 3D:
# Suite West wall is X=0.0 (in PDF x=154.5)
# East wall is X=9.54 (in PDF x=436.3)
# DX = 9.54 / (436.3 - 154.5) = 9.54 / 281.8 = 0.03385 m/pt

# North exterior wall is Z=0.0 (in PDF y=173.0)
# South living room wall is Z=14.43 (in PDF y=595.1)
# DZ = 14.43 / (595.1 - 173.0) = 14.43 / 422.1 = 0.03418 m/pt

def pdf_to_world(px, py):
    wx = (px - 154.5) * 0.03385
    wz = (py - 173.0) * 0.03418
    return wx, wz

print("=== Feature 1: (276.7, 334.3) to (277.3, 338.3) ===")
wx1, wz1 = pdf_to_world(276.7, 334.3)
wx2, wz2 = pdf_to_world(277.3, 338.3)
print(f"X: {wx1:.2f} -> {wx2:.2f}, Z: {wz1:.2f} -> {wz2:.2f}")

print("=== Feature 2: (301.6, 334.3) to (302.2, 338.3) ===")
wx1, wz1 = pdf_to_world(301.6, 334.3)
wx2, wz2 = pdf_to_world(302.2, 338.3)
print(f"X: {wx1:.2f} -> {wx2:.2f}, Z: {wz1:.2f} -> {wz2:.2f}")

print("=== Feature 3: (288.6, 380.2) to (298.8, 389.3) ===")
wx1, wz1 = pdf_to_world(288.6, 380.2)
wx2, wz2 = pdf_to_world(298.8, 389.3)
print(f"X: {wx1:.2f} -> {wx2:.2f}, Z: {wz1:.2f} -> {wz2:.2f}")

print("=== Feature 4: (338.5, 396.7) to (339.1, 401.8) ===")
wx1, wz1 = pdf_to_world(338.5, 396.7)
wx2, wz2 = pdf_to_world(339.1, 401.8)
print(f"X: {wx1:.2f} -> {wx2:.2f}, Z: {wz1:.2f} -> {wz2:.2f}")
