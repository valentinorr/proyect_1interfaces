# punto5_areas.py
import cv2
import numpy as np
import matplotlib.pyplot as plt
from config import RUTAS_IMAGENES
from utils import cargar_imagen
import os

def separar_planos_calcular_areas_completo(imagen_path):
    """PUNTO 5: Separar planos y calcular áreas"""
    img = cargar_imagen(imagen_path)
    if img is None:
        return None, None, None
    
    b, g, r = cv2.split(img)
    area_r = np.count_nonzero(r)
    area_g = np.count_nonzero(g) 
    area_b = np.count_nonzero(b)
    
    altura, ancho = img.shape[:2]
    area_total = altura * ancho
    
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    print("=== PUNTO 5 - ÁREAS DE PLANOS RGB ===")
    print(f"Dimensiones: {ancho} x {altura} píxeles")
    print(f"Área total: {area_total:,} píxeles")
    print(f"Plano Rojo: {area_r:,} px ({area_r/area_total*100:.1f}%)")
    print(f"Plano Verde: {area_g:,} px ({area_g/area_total*100:.1f}%)") 
    print(f"Plano Azul: {area_b:,} px ({area_b/area_total*100:.1f}%)")
    
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    
    axes[0, 0].imshow(img_rgb)
    axes[0, 0].set_title('Imagen Original', fontsize=12)
    axes[0, 0].axis('off')
    
    axes[0, 1].imshow(r, cmap='Reds')
    axes[0, 1].set_title(f'Plano Rojo\n{area_r:,} px ({area_r/area_total*100:.1f}%)', fontsize=12)
    axes[0, 1].axis('off')
    
    axes[0, 2].imshow(g, cmap='Greens')
    axes[0, 2].set_title(f'Plano Verde\n{area_g:,} px ({area_g/area_total*100:.1f}%)', fontsize=12)
    axes[0, 2].axis('off')
    
    axes[1, 0].imshow(b, cmap='Blues')
    axes[1, 0].set_title(f'Plano Azul\n{area_b:,} px ({area_b/area_total*100:.1f}%)', fontsize=12)
    axes[1, 0].axis('off')
    
    areas = [area_r, area_g, area_b]
    colores = ['red', 'green', 'blue']
    etiquetas = ['Rojo', 'Verde', 'Azul']
    
    axes[1, 1].bar(etiquetas, areas, color=colores, alpha=0.7)
    axes[1, 1].set_title('Distribución de Áreas por Plano', fontsize=12)
    axes[1, 1].set_ylabel('Píxeles No Cero')
    
    porcentajes = [area_r/area_total*100, area_g/area_total*100, area_b/area_total*100]
    axes[1, 2].pie(porcentajes, labels=etiquetas, colors=colores, autopct='%1.1f%%', startangle=90)
    axes[1, 2].set_title('Porcentaje por Plano', fontsize=12)
    
    plt.suptitle('PUNTO 5 - SEPARACIÓN DE PLANOS RGB Y CÁLCULO DE ÁREAS', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.show()
    
    return area_r, area_g, area_b

def ejecutar_punto_5():
    """Ejecuta todo el punto 5"""
    print("\n" + "=" * 60)
    print("PUNTO 5 - SEPARAR PLANOS Y CALCULAR ÁREAS")
    print("=" * 60)
    
    if os.path.exists(RUTAS_IMAGENES['figura_5']):
        return separar_planos_calcular_areas_completo(RUTAS_IMAGENES['figura_5'])
    return None, None, None