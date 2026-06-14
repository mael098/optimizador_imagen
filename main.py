from PIL import Image
import os
import glob

# 1. Corregido el '=' para el valor por defecto
def optimizar_a_webp(carpeta, calidad=80): 
    # 3. Buscamos tanto .jpg como .jpeg para que no se escape ninguna
    imagenes = glob.glob(os.path.join(carpeta, '*.jpeg')) + glob.glob(os.path.join(carpeta, '*.jpg'))

    if not imagenes:
        print("No se encontraron imágenes JPG/JPEG en esta carpeta.")
        return
        
    for ruta_jpeg in imagenes:
        with Image.open(ruta_jpeg) as img:
            ruta_base, _ = os.path.splitext(ruta_jpeg)
            ruta_webp = ruta_base + '.webp'
            
            # 2. Corregido 'optimize=True' (sin llaves)
            img.save(ruta_webp, 'WEBP', quality=calidad, optimize=True)
            print(f"Convertida con éxito: {os.path.basename(ruta_webp)}")
            os.remove(ruta_jpeg)

# Ejecutamos el script apuntando a tu carpeta de pasteles
optimizar_a_webp('')