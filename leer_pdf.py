# -*- coding: utf-8 -*-
import fitz  # PyMuPDF
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

# Buscar el PDF
for f in os.listdir('.'):
    if f.endswith('.pdf'):
        print(f'Archivo: {f}')
        doc = fitz.open(f)
        print(f'Paginas: {len(doc)}')
        
        # Extraer texto de cada pagina
        for i, page in enumerate(doc):
            print(f'\n=== PAGINA {i+1} ===')
            text = page.get_text()
            print(text[:4000] if len(text) > 4000 else text)
        
        # Extraer imagenes
        print('\n=== IMAGENES ENCONTRADAS ===')
        for i, page in enumerate(doc):
            images = page.get_images()
            print(f'Pagina {i+1}: {len(images)} imagenes')
            for img_idx, img in enumerate(images):
                xref = img[0]
                try:
                    base = doc.extract_image(xref)
                    w = base['width']
                    h = base['height']
                    ext = base['ext']
                    print(f'  - Imagen {img_idx+1}: {w}x{h} ({ext})')
                    # Guardar imagen
                    fname = f'pdf_image_p{i+1}_{img_idx+1}.{ext}'
                    with open(fname, 'wb') as imgf:
                        imgf.write(base['image'])
                    print(f'    Guardada: {fname}')
                except Exception as e:
                    print(f'  Error extrayendo imagen: {e}')
