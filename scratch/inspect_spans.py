import pymupdf

doc = pymupdf.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

for block in page.get_text('dict')['blocks']:
    if 'lines' in block:
        for line in block['lines']:
            for span in line['spans']:
                if 320 <= span['bbox'][0] <= 420 and 430 <= span['bbox'][1] <= 600:
                    print(f"'{span['text']}' bbox: ({span['bbox'][0]:.1f}, {span['bbox'][1]:.1f}, {span['bbox'][2]:.1f}, {span['bbox'][3]:.1f}) origin: {span.get('origin')}")
