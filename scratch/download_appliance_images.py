import os
import urllib.request
import urllib.parse

output_dir = r"c:\Users\Investigador\Documents\Nova Casa\imagens_eletrodomesticos"
os.makedirs(output_dir, exist_ok=True)

images_to_download = {
    # TVs
    "tv-lg-oled-c4": {
        "url": "https://www.lg.com/content/dam/channel/wcms/pt/he/infill-oleds/c4/1044-2024_65_C4_A_1_Infill_USP.jpg",
        "referer": "https://www.lg.com/pt/tvs-e-soundbars/oled-evo/oled65c44la/"
    },
    "tv-samsung-s90d": {
        "url": "https://images.samsung.com/is/image/samsung/p6pim/pt/tq55s90daexxc/gallery/pt-oled-tv-tq55s90daexxc-front-black-542681900?$1164_776_PNG$",
        "referer": "https://www.samsung.com/pt/"
    },
    "tv-sony-a80l": {
        "url": "https://sony.scene7.com/is/image/sonyglobalsolutions/TVFY23_A80L_65_WW_11_btyl_M?$productIntroPlatemobile$&fmt=png-alpha",
        "referer": "https://www.sony.pt/"
    },
    "tv-tcl-c805": {
        "url": "https://aws-obg-image-lb-3.tcl.com/content/dam/brandsite/region/europe/products/tv/c-series/c805/id-image/55-85/tcl-55-c80-hero-front.png?w=800",
        "referer": "https://www.tcl.com/"
    },
    "tv-tcl-c655": {
        "url": "https://aws-obg-image-lb-5.tcl.com/content/dam/brandsite/product/tv/c/c655/reddot-update/85-reddot.png?w=800",
        "referer": "https://www.tcl.com/"
    },
    "tv-samsung-q60d": {
        "url": "https://images.samsung.com/is/image/samsung/p6pim/pt/tq55q60dauxxc/gallery/pt-qled-tv-tq55q60dauxxc-front-gray-543529433?$1164_776_PNG$",
        "referer": "https://www.samsung.com/pt/"
    },

    # Fornos
    "oven-bosch-serie6": {
        "url": "https://media3.bsh-group.com/Product_Shots/5120x/MCSA01970696_HBA578BS0_FullSizeOven_Bosch_STP_EOX5_def.webp",
        "referer": "https://www.bosch-home.pt/"
    },
    "oven-bosch-serie4": {
        "url": "https://media3.bsh-group.com/Product_Shots/5120x/MCSA01970696_HBA578BS0_FullSizeOven_Bosch_STP_EOX5_def.webp",
        "referer": "https://www.bosch-home.pt/"
    },
    "oven-siemens-iq500": {
        "url": "https://media3.bsh-group.com/Product_Shots/5120x/MCSA01973400_HB578GBS0Y_Siemens_STP_FullSizeOven__EOX5_def.webp",
        "referer": "https://www.siemens-home.bsh-group.com/pt/"
    },
    "oven-balay-pirolitico": {
        "url": "https://media3.bsh-group.com/Product_Shots/5120x/MCSA02417885_3HB4840X0_FullSizeOven_Balay_STP_EOX5_def.webp",
        "referer": "https://www.balay.pt/"
    },

    # Placas
    "hob-balay-3eb865": {
        "url": "https://media3.bsh-group.com/Product_Shots/5120x/23615099_3EB865FR_PGA1_def.webp",
        "referer": "https://www.balay.pt/"
    },
    "hob-bosch-combizone": {
        "url": "https://media3.bsh-group.com/Product_Shots/5120x/MCSA02542868_PVS651FC5E_ElectricHob_Bosch_STP_def.webp",
        "referer": "https://www.bosch-home.pt/"
    },
    "hob-bosch-puj631": {
        "url": "https://media3.bsh-group.com/Product_Shots/5120x/19838194_PUJ631BB5E_PGA1_def.webp",
        "referer": "https://www.bosch-home.pt/"
    },
    "hob-siemens-combizone": {
        "url": "https://media3.bsh-group.com/Product_Shots/5120x/MCSA02542868_PVS651FC5E_ElectricHob_Bosch_STP_def.webp",
        "referer": "https://www.siemens-home.bsh-group.com/pt/"
    },

    # Frigoríficos
    "fridge-bosch-kgn39": {
        "url": "https://media3.bsh-group.com/Product_Shots/5120x/22745062_KGN39VIBT_PGA1_def.webp",
        "referer": "https://www.bosch-home.pt/"
    },
    "fridge-balay-3kfe": {
        "url": "https://media3.bsh-group.com/Product_Shots/5120x/27609384_3KFE551MI_STP_def.webp",
        "referer": "https://www.balay.pt/"
    },
    "fridge-samsung-spacemax": {
        "url": "https://images.samsung.com/is/image/samsung/p6pim/pt/rb38c7b6as9-ef/gallery/pt-bespoke-rb7300-wifi-twin-cooling-rb38c7b6as9-ef-551358348?$1164_776_PNG$",
        "referer": "https://www.samsung.com/pt/"
    },
    "fridge-hisense-rb390": {
        "url": "https://www.hisense.pt/wp-content/uploads/2024/12/RB390N4CCD.jpg",
        "referer": "https://www.hisense.pt/"
    }
}

for name, info in images_to_download.items():
    ext = ".webp" if ".webp" in info["url"] else (".png" if ".png" in info["url"] else ".jpg")
    dest_path = os.path.join(output_dir, name + ext)
    if os.path.exists(dest_path) and os.path.getsize(dest_path) > 1000:
        print(f"Already exists: {name}{ext}")
        continue
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36',
        'Accept': 'image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8',
        'Referer': info.get("referer", "https://google.com/")
    }
    req = urllib.request.Request(info["url"], headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = resp.read()
            with open(dest_path, "wb") as f:
                f.write(data)
            print(f"Downloaded: {name}{ext} ({len(data)} bytes)")
    except Exception as e:
        print(f"Failed {name}: {e}")
