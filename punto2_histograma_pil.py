# punto2_histograma_pil.py
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
from config import RUTAS_IMAGENES
import os

def calcular_histograma_pil(imagen_path):
    """PUNTO 2: Histograma usando PIL"""
    if not os.path.exists(imagen_path):
        print(f"❌ No se encuentra: {imagen_path}")
        return None
        
    try:
        img = Image.open(imagen_path)
        print(f"✅ Imagen cargada con PIL: {img.size} - {img.mode}")
        
        if img.mode != 'L':
            img_gray = img.convert('L')
        else:
            img_gray = img
        
        histogram = img_gray.histogram()
        
        plt.figure(figsize=(14, 6))
        plt.subplot(1, 2, 1)
        plt.imshow(img_gray, cmap='gray')
        plt.title('Imagen - PIL', fontsize=14)
        plt.axis('off')
        
        plt.subplot(1, 2, 2)
        plt.plot(histogram, color='black', linewidth=1.5)
        plt.title('Histograma - PIL', fontsize=14)
        plt.xlabel('Intensidad', fontsize=12)
        plt.ylabel('Frecuencia', fontsize=12)
        plt.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.show()
        
        print("=== HISTOGRAMA CON PIL ===")
        print(f"Valor más frecuente: {np.argmax(histogram)}")
        
        return histogram
        
    except Exception as e:
        print(f"❌ Error con PIL: {e}")
        return None

def ejecutar_punto_2():
    """Ejecuta todo el punto 2"""
    print("\n" + "=" * 60)
    print("PUNTO 2 - HISTOGRAMA CON PIL")
    print("=" * 60)
    
    if os.path.exists(RUTAS_IMAGENES['figura_2a']):
        return calcular_histograma_pil(RUTAS_IMAGENES['figura_2a'])
    return None