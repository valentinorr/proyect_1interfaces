# punto3_planos_rgb.py
import cv2
import matplotlib.pyplot as plt
from config import RUTAS_IMAGENES
from utils import cargar_imagen
import os

def separar_planos_rgb_matplotlib(imagen_path):
    """PUNTO 3: Planos RGB con MatPlotLib"""
    img = cargar_imagen(imagen_path)
    if img is None:
        return None, None, None, None
        
    try:
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        
        r_plane = img_rgb[:, :, 0]
        g_plane = img_rgb[:, :, 1]
        b_plane = img_rgb[:, :, 2]
        img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        fig, axes = plt.subplots(2, 3, figsize=(18, 12))
        
        axes[0, 0].imshow(img_rgb)
        axes[0, 0].set_title('Original RGB', fontsize=14)
        axes[0, 0].axis('off')
        
        axes[0, 1].imshow(r_plane, cmap='Reds')
        axes[0, 1].set_title('Plano Rojo', fontsize=14)
        axes[0, 1].axis('off')
        
        axes[0, 2].imshow(g_plane, cmap='Greens')
        axes[0, 2].set_title('Plano Verde', fontsize=14)
        axes[0, 2].axis('off')
        
        axes[1, 0].imshow(b_plane, cmap='Blues')
        axes[1, 0].set_title('Plano Azul', fontsize=14)
        axes[1, 0].axis('off')
        
        axes[1, 1].imshow(img_gray, cmap='gray')
        axes[1, 1].set_title('Escala de Grises', fontsize=14)
        axes[1, 1].axis('off')
        
        axes[1, 2].axis('off')
        
        plt.tight_layout()
        plt.show()
        
        return r_plane, g_plane, b_plane, img_gray
        
    except Exception as e:
        print(f"❌ Error con matplotlib: {e}")
        return None, None, None, None

def ejecutar_punto_3():
    """Ejecuta todo el punto 3"""
    print("\n" + "=" * 60)
    print("PUNTO 3 - PLANOS RGB CON MATPLOTLIB")
    print("=" * 60)
    
    if os.path.exists(RUTAS_IMAGENES['figura_3b']):
        return separar_planos_rgb_matplotlib(RUTAS_IMAGENES['figura_3b'])
    return None, None, None, None
