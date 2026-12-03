# Verification script for the 12 fridges in comparador_eletrodomesticos.html
models = [
    {"id": "fridge-lg-inverter", "name": "LG Série GBB72 / GBP62 NatureFRESH", "w": 59.5, "d": 67.5, "h": 203.0, "type": "Combinado 60cm"},
    {"id": "fridge-bosch-kgn39", "name": "Bosch Série 4 KGN39VLEB", "w": 60.0, "d": 66.0, "h": 203.0, "type": "Combinado 60cm"},
    {"id": "fridge-samsung-spacemax", "name": "Samsung Série RB38 SpaceMax", "w": 59.5, "d": 65.8, "h": 203.0, "type": "Combinado 60cm"},
    {"id": "fridge-haier-3d", "name": "Haier 3D 60 Série 5 HTW5620", "w": 59.5, "d": 66.7, "h": 205.0, "type": "Combinado 60cm"},
    {"id": "fridge-balay-3kfe", "name": "Balay 3KFE551MI Total No Frost", "w": 60.0, "d": 66.0, "h": 186.0, "type": "Combinado 60cm"},
    {"id": "fridge-hisense-rb390", "name": "Hisense RB390N4CCD Total No Frost", "w": 59.5, "d": 59.0, "h": 186.0, "type": "Combinado 60cm"},
    {"id": "fridge-haier-hcr79", "name": "Haier FD 4 Portas HCR79F18CHMB", "w": 90.5, "d": 73.8, "h": 182.5, "type": "French Door 4P"},
    {"id": "fridge-lg-gsle91", "name": "LG GSLE91MBAC UVnano DoorCooling+", "w": 91.3, "d": 73.5, "h": 179.0, "type": "Side-by-Side"},
    {"id": "fridge-bosch-kgp86", "name": "Bosch Série 8 KGP86AXB0N XXL", "w": 86.0, "d": 81.0, "h": 186.0, "type": "Combinado XXL"},
    {"id": "fridge-siemens-kf96", "name": "Siemens iQ700 KF96DPXEA MultiDoor", "w": 90.5, "d": 73.1, "h": 183.0, "type": "French Door 4P"},
    {"id": "fridge-samsung-rf48", "name": "Samsung RF48A401EM9 French Door 4P", "w": 83.3, "d": 74.0, "h": 179.3, "type": "French Door 4P"},
    {"id": "fridge-samsung-rf59", "name": "Samsung RF59C70TES9 French Door 4P", "w": 91.2, "d": 72.3, "h": 177.9, "type": "French Door 4P"}
]

print("SCRUB REPORT:")
for m in models:
    fits_w = m["w"] <= 93.0
    fits_d_strict = m["d"] <= 60.0
    fits_d_cabinet = m["d"] <= 67.0 # typical counter depth allowance
    print(f"{m['name']}: {m['w']}x{m['d']}cm -> Largura: {'OK' if fits_w else 'FAIL'}, Prof. Estrita: {'OK' if fits_d_strict else 'EXCEDE (' + str(round(m['d']-60, 1)) + 'cm)'}")
