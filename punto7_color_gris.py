# punto7_color_gris.py
import cv2
import numpy as np
import matplotlib.pyplot as plt
from config import RUTAS_IMAGENES
from utils import cargar_imagen
import os

def aplicar_color_azul(imagen_gris_path):
    """PUNTO 7: Aplicar solo color azul a imagen en escala de grises"""
    
    # Cargar imagen en escala de grises
    img_gris = cargar_imagen(imagen_gris_path, cv2.IMREAD_GRAYSCALE)
    if img_gris is None:
        print(f"❌ No se pudo cargar la imagen en escala de grises: {imagen_gris_path}")
        return False
    
    print(f"✅ Imagen cargada: {img_gris.shape[1]} x {img_gris.shape[0]} píxeles")
    
    # Crear imagen en color azul
    # Convertir la imagen gris a BGR y luego aplicar filtro azul
    img_color = cv2.cvtColor(img_gris, cv2.COLOR_GRAY2BGR)
    
    # Aplicar color azul: mantener el canal azul y reducir rojo y verde
    # Basado en la intensidad del gris, asignamos diferentes tonos de azul
    img_color[:, :, 0] = img_gris  # Canal Azul (B) - mantener intensidad
    img_color[:, :, 1] = img_gris * 0.3  # Canal Verde (G) - reducir
    img_color[:, :, 2] = img_gris * 0.1  # Canal Rojo (R) - reducir más
    
    # Alternativa más simple: solo canal azul, otros en cero
    # img_color[:, :, 0] = img_gris  # Azul
    # img_color[:, :, 1] = 0         # Verde
    # img_color[:, :, 2] = 0         # Rojo
    
    img_color_rgb = cv2.cvtColor(img_color, cv2.COLOR_BGR2RGB)
    
    # Mostrar comparación
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    
    # Imagen original en escala de grises
    axes[0].imshow(img_gris, cmap='gray')
    axes[0].set_title('IMAGEN ORIGINAL\n(Escala de Grises)', fontsize=12, fontweight='bold')
    axes[0].axis('off')
    
    # Imagen coloreada en azul
    axes[1].imshow(img_color_rgb)
    axes[1].set_title('IMAGEN COLOREDA\n(Color Azul)', fontsize=12, fontweight='bold')
    axes[1].axis('off')
    
    plt.suptitle('PUNTO 7 - APLICACIÓN DE COLOR AZUL A IMAGEN EN ESCALA DE GRISES', 
                 fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.show()
    
    # Guardar resultado
    cv2.imwrite('resultado_azul.jpg', img_color)
    print("💾 Resultado guardado como: 'resultado_azul.jpg'")
    
    return True

def aplicar_color_azul_simple(imagen_gris_path):
    """Versión más simple - solo azul puro"""
    
    img_gris = cargar_imagen(imagen_gris_path, cv2.IMREAD_GRAYSCALE)
    if img_gris is None:
        return False
    
    # Crear imagen azul pura
    img_azul = np.zeros((img_gris.shape[0], img_gris.shape[1], 3), dtype=np.uint8)
    
    # Asignar valores de gris al canal azul, otros canales en cero
    img_azul[:, :, 0] = img_gris  # Canal Azul
    img_azul[:, :, 1] = 0         # Canal Verde 
    img_azul[:, :, 2] = 0         # Canal Rojo
    
    img_azul_rgb = cv2.cvtColor(img_azul, cv2.COLOR_BGR2RGB)
    
    # Mostrar resultados
    plt.figure(figsize=(10, 4))
    
    plt.subplot(1, 2, 1)
    plt.imshow(img_gris, cmap='gray')
    plt.title('Figura Original en Gris', fontsize=12, fontweight='bold')
    plt.axis('off')
    
    plt.subplot(1, 2, 2)
    plt.imshow(img_azul_rgb)
    plt.title('Figura Coloreada - Azul', fontsize=12, fontweight='bold')
    plt.axis('off')
    
    plt.tight_layout()
    plt.show()
    
    return True

def aplicar_tonos_azul(imagen_gris_path):
    """Aplica diferentes tonos de azul basados en la intensidad"""
    
    img_gris = cargar_imagen(imagen_gris_path, cv2.IMREAD_GRAYSCALE)
    if img_gris is None:
        return False
    
    # Crear imagen con tonos de azul
    img_azul_tonos = np.zeros((img_gris.shape[0], img_gris.shape[1], 3), dtype=np.uint8)
    
    # Mapear intensidades de gris a tonos de azul
    # Gris oscuro -> Azul oscuro, Gris claro -> Azul claro
    img_azul_tonos[:, :, 0] = img_gris  # Canal Azul - intensidad completa
    img_azul_tonos[:, :, 1] = img_gris // 2  # Un poco de verde para azules más vivos
    img_azul_tonos[:, :, 2] = img_gris // 4  # Muy poco rojo
    
    img_azul_tonos_rgb = cv2.cvtColor(img_azul_tonos, cv2.COLOR_BGR2RGB)
    
    # Mostrar
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    
    axes[0].imshow(img_gris, cmap='gray')
    axes[0].set_title('ORIGINAL\nEscala de Grises', fontsize=12)
    axes[0].axis('off')
    
    axes[1].imshow(img_azul_tonos_rgb)
    axes[1].set_title('COLOREADA\nTonos de Azul', fontsize=12)
    axes[1].axis('off')
    
    plt.tight_layout()
    plt.show()
    
    return True

def ejecutar_punto_7():
    """Ejecuta el punto 7 - Aplicar color azul a imagen gris"""
    print("\n" + "=" * 60)
    print("PUNTO 7 - APLICAR COLOR AZUL A IMAGEN EN ESCALA DE GRISES")
    print("=" * 60)
    
    if os.path.exists(RUTAS_IMAGENES['figura_7']):
        print("🔵 Aplicando color azul a imagen en escala de grises...")
        
        # Usar la versión simple (azul puro)
        aplicar_color_azul_simple(RUTAS_IMAGENES['figura_7'])
        
        print("✅ Punto 7 completado - Color azul aplicado exitosamente")
        return True
        
    else:
        print(f"❌ No se encuentra la imagen: {RUTAS_IMAGENES['figura_7']}")
        return False

# Función para probar diferentes versiones
def probar_diferentes_azules():
    """Para probar diferentes efectos de color azul"""
    if os.path.exists(RUTAS_IMAGENES['figura_7']):
        print("\n🎨 Probando diferentes efectos de azul:")
        
        print("1. Azul puro...")
        aplicar_color_azul_simple(RUTAS_IMAGENES['figura_7'])
        
        print("2. Tonos de azul...")
        aplicar_tonos_azul(RUTAS_IMAGENES['figura_7'])
        
        print("3. Azul con variaciones...")
        aplicar_color_azul(RUTAS_IMAGENES['figura_7'])
        
        return True
    return False