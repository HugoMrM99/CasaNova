# scratch/sample_aura_colors.py
from PIL import Image

im = Image.open('scratch/aura_Silla-ND-0962-NogalVerde-Northdeco-Lateral_6ad7abe1-ee52-4351-8912-cc4c819b74b0.jpg').convert('RGB')
w, h = im.size

# Sample backrest
backrest_crop = im.crop((int(w*0.35), int(h*0.30), int(w*0.65), int(h*0.38)))
pixels_b = list(backrest_crop.getdata())
avg_b = tuple(sum(p[i] for p in pixels_b)//len(pixels_b) for i in range(3))
print(f"Backrest fabric color: RGB {avg_b} -> #{avg_b[0]:02X}{avg_b[1]:02X}{avg_b[2]:02X}")

# Sample seat cushion
seat_crop = im.crop((int(w*0.35), int(h*0.50), int(w*0.65), int(h*0.56)))
pixels_s = list(seat_crop.getdata())
avg_s = tuple(sum(p[i] for p in pixels_s)//len(pixels_s) for i in range(3))
print(f"Seat fabric color: RGB {avg_s} -> #{avg_s[0]:02X}{avg_s[1]:02X}{avg_s[2]:02X}")

# Sample walnut leg
leg_crop = im.crop((int(w*0.40), int(h*0.65), int(w*0.45), int(h*0.80)))
pixels_l = list(leg_crop.getdata())
avg_l = tuple(sum(p[i] for p in pixels_l)//len(pixels_l) for i in range(3))
print(f"Leg walnut color: RGB {avg_l} -> #{avg_l[0]:02X}{avg_l[1]:02X}{avg_l[2]:02X}")
