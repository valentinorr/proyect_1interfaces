import cv2
import numpy as np
import matplotlib.pyplot as plt
from config import RUTAS_IMAGENES
from utils import cargar_imagen
import os

def procesar_figura_1a(imagen_path):
    """PUNTO 1a: Área, centroide y momentos"""
    img = cargar_imagen(imagen_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        return None, None, None
        
    _, binary_img = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)
    moments = cv2.moments(binary_img)
    
    area = moments['m00']
    
    if moments['m00'] != 0:
        cx = moments['m10'] / moments['m00']
        cy = moments['m01'] / moments['m00']
    else:
        cx, cy = 0, 0
    
    print("=== FIGURA 1a - RESULTADOS COMPLETOS ===")
    print(f"Área: {area:.2f} píxeles²")
    print(f"Centroide: ({cx:.2f}, {cy:.2f})")
    print(f"Momento m00: {moments['m00']}")
    print(f"Momento m10: {moments['m10']}")
    print(f"Momento m01: {moments['m01']}")
    
    # Visualización con matplotlib
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    
    axes[0].imshow(img, cmap='gray')
    axes[0].set_title('Imagen Original - Figura 1a', fontsize=12)
    axes[0].axis('off')
    
    axes[1].imshow(img, cmap='gray')
    axes[1].plot(cx, cy, 'r+', markersize=15, markeredgewidth=3, label='Centroide')
    axes[1].set_title(f'Centroide: ({cx:.1f}, {cy:.1f})', fontsize=12)
    axes[1].legend()
    axes[1].axis('off')
    
    plt.tight_layout()
    plt.show()
    
    return area, (cx, cy), moments

def procesar_figura_1b(imagen_path):
    """PUNTO 1b: Momentos de orden (2,3)"""
    img = cargar_imagen(imagen_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        return None, None, None
        
    _, binary_img = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)
    moments = cv2.moments(binary_img)
    
    p, q = 2, 3
    
    m23 = moments.get(f'm{p}{q}', 0)
    mu23 = moments.get(f'mu{p}{q}', 0)
    
    if moments['m00'] != 0:
        gamma = 1 + (p + q) / 2
        nu23 = mu23 / (moments['m00'] ** gamma)
    else:
        nu23 = 0
    
    print("=== FIGURA 1b - MOMENTOS ESPECÍFICOS ===")
    print(f"Momento m({p},{q}): {m23:.6f}")
    print(f"Momento central μ({p},{q}): {mu23:.6f}")
    print(f"Momento normalizado ν({p},{q}): {nu23:.6f}")
    
    plt.figure(figsize=(8, 6))
    plt.imshow(img, cmap='gray')
    plt.title(f'Figura 1b - Momentos m({p},{q})', fontsize=14)
    plt.axis('off')
    
    text_str = f'm({p},{q}) = {m23:.4f}\nμ({p},{q}) = {mu23:.4f}\nν({p},{q}) = {nu23:.4f}'
    plt.figtext(0.5, 0.01, text_str, ha='center', fontsize=10, 
                bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8))
    
    plt.tight_layout()
    plt.show()
    
    return m23, mu23, nu23

def calcular_momentos_hu(imagen_path):
    """PUNTO 1c: Momentos de Hu"""
    img = cargar_imagen(imagen_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        return None
        
    _, binary_img = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)
    moments = cv2.moments(binary_img)
    hu_moments = cv2.HuMoments(moments)
    
    hu_moments_log = [-np.sign(h[0]) * np.log10(abs(h[0])) if h[0] != 0 else 0 for h in hu_moments]
    
    h1, h2, h3 = hu_moments[0][0], hu_moments[1][0], hu_moments[2][0]
    
    print("=== FIGURA 1c - MOMENTOS DE HU ===")
    for i in range(7):
        print(f"H{i+1}: {hu_moments[i][0]:.6e} | Log: {hu_moments_log[i]:.2f}")
    
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    
    axes[0].imshow(img, cmap='gray')
    axes[0].set_title('Figura 1c - Original', fontsize=12)
    axes[0].axis('off')
    
    momentos_indices = range(1, 8)
    axes[1].bar(momentos_indices, hu_moments_log, color='skyblue', alpha=0.7)
    axes[1].set_title('Momentos de Hu (Escala Logarítmica)', fontsize=12)
    axes[1].set_xlabel('Momento Hu')
    axes[1].set_ylabel('Valor (log10)')
    axes[1].grid(True, alpha=0.3)
    
    for i in range(3):
        axes[1].bar(i+1, hu_moments_log[i], color='red', alpha=0.8)
    
    plt.tight_layout()
    plt.show()
    
    return h1, h2, h3

def ejecutar_punto_1():
    """Ejecuta todo el punto 1"""
    print("\n" + "=" * 60)
    print("PUNTO 1 - MOMENTOS Y CENTROIDES")
    print("=" * 60)
    
    resultados = {}
    
    if os.path.exists(RUTAS_IMAGENES['figura_1a']):
        print("🖼️  Procesando Figura 1a...")
        resultados['1a'] = procesar_figura_1a(RUTAS_IMAGENES['figura_1a'])
    
    if os.path.exists(RUTAS_IMAGENES['figura_1b']):
        print("🖼️  Procesando Figura 1b...")
        resultados['1b'] = procesar_figura_1b(RUTAS_IMAGENES['figura_1b'])
    
    if os.path.exists(RUTAS_IMAGENES['figura_1c']):
        print("🖼️  Procesando Figura 1c...")
        resultados['1c'] = calcular_momentos_hu(RUTAS_IMAGENES['figura_1c'])
    
    return resultados