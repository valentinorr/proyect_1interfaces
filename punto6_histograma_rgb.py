# punto6_histograma_rgb.py
import cv2
import numpy as np
import matplotlib.pyplot as plt
from config import RUTAS_IMAGENES
from utils import cargar_imagen
import os

def analizar_histograma_rgb_completo(imagen_path):
    """PUNTO 6: Análisis completo de histogramas RGB"""
    img = cargar_imagen(imagen_path)
    if img is None:
        return None
    
    canales = ['Azul', 'Verde', 'Rojo']
    colores = ['blue', 'green', 'red']
    tonalidades_max = []
    
    plt.figure(figsize=(18, 12))
    
    for i, (canal, color) in enumerate(zip(canales, colores)):
        histograma = cv2.calcHist([img], [i], None, [256], [0, 256])
        tonalidad_max = np.argmax(histograma)
        tonalidades_max.append(tonalidad_max)
        
        plt.subplot(2, 3, i+1)
        plt.plot(histograma, color=color, linewidth=2, alpha=0.8)
        plt.fill_between(range(256), histograma.flatten(), alpha=0.3, color=color)
        plt.title(f'Histograma {canal}\nTonalidad más frecuente: {tonalidad_max}', fontsize=12, fontweight='bold')
        plt.xlabel('Tonalidad (0-255)', fontsize=10)
        plt.ylabel('Frecuencia', fontsize=10)
        plt.grid(True, alpha=0.3)
        plt.xlim(0, 255)
        
        plt.axvline(x=tonalidad_max, color='black', linestyle='--', alpha=0.7)
        plt.text(tonalidad_max+5, np.max(histograma)*0.9, f'Max: {tonalidad_max}', 
                fontsize=9, bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8))
        
        print(f"{canal}: Tonalidad más frecuente = {tonalidad_max}")
    
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    plt.subplot(2, 3, 4)
    plt.imshow(img_rgb)
    plt.title('Imagen Original', fontsize=12, fontweight='bold')
    plt.axis('off')
    
    img_gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    hist_gris = cv2.calcHist([img_gris], [0], None, [256], [0, 256])
    tonalidad_max_gris = np.argmax(hist_gris)
    
    plt.subplot(2, 3, 5)
    plt.imshow(img_gris, cmap='gray')
    plt.title('Imagen en Escala de Grises', fontsize=12, fontweight='bold')
    plt.axis('off')
    
    plt.subplot(2, 3, 6)
    plt.plot(hist_gris, color='black', linewidth=2, alpha=0.8)
    plt.fill_between(range(256), hist_gris.flatten(), alpha=0.3, color='gray')
    plt.title(f'Histograma Gris\nTonalidad más frecuente: {tonalidad_max_gris}', 
              fontsize=12, fontweight='bold')
    plt.xlabel('Tonalidad (0-255)', fontsize=10)
    plt.ylabel('Frecuencia', fontsize=10)
    plt.grid(True, alpha=0.3)
    plt.xlim(0, 255)
    
    plt.axvline(x=tonalidad_max_gris, color='red', linestyle='--', alpha=0.7)
    plt.text(tonalidad_max_gris+5, np.max(hist_gris)*0.9, f'Max: {tonalidad_max_gris}', 
            fontsize=9, bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8))
    
    plt.suptitle('PUNTO 6 - ANÁLISIS COMPLETO DE HISTOGRAMAS RGB', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.show()
    
    print("\n" + "="*60)
    print("CONCLUSIONES - ANÁLISIS DE HISTOGRAMAS")
    print("="*60)
    print(f"1. TONALIDADES PREDOMINANTES:")
    for canal, tonalidad in zip(canales, tonalidades_max):
        print(f"   - {canal}: {tonalidad} ({'Oscura' if tonalidad < 128 else 'Clara'})")
    
    print(f"2. ESCALA DE GRISES:")
    print(f"   - Tonalidad predominante: {tonalidad_max_gris}")
    print(f"   - Interpretación: La imagen tiende hacia tonos {'oscuros' if tonalidad_max_gris < 128 else 'claros'}")
    
    print("3. DISTRIBUCIÓN DE COLOR:")
    print("   - Las tonalidades más frecuentes indican los colores base de la imagen")
    print("   - Una distribución equilibrada sugiere buena variedad de colores")
    print("   - Picos pronunciados indican colores dominantes")
    
    print("4. CONVERSIÓN A GRISES:")
    print("   - Permite analizar la luminosidad sin influencia del color")
    print("   - Útil para detectar contraste y distribución tonal general")
    
    return tonalidades_max, tonalidad_max_gris

def ejecutar_punto_6():
    """Ejecuta todo el punto 6"""
    print("\n" + "=" * 60)
    print("PUNTO 6 - HISTOGRAMA RGB COMPLETO")
    print("=" * 60)
    
    if os.path.exists(RUTAS_IMAGENES['figura_6']):
        return analizar_histograma_rgb_completo(RUTAS_IMAGENES['figura_6'])
    return None, None