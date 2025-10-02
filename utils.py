# utils.py
import cv2
import numpy as np
import os

def redimensionar_imagen_cv2(imagen, ancho_deseado=800):
    """Redimensiona imagen manteniendo aspect ratio"""
    h, w = imagen.shape[:2]
    ratio = ancho_deseado / w
    nuevo_ancho = ancho_deseado
    nuevo_alto = int(h * ratio)
    return cv2.resize(imagen, (nuevo_ancho, nuevo_alto))

def cargar_imagen(ruta, modo=cv2.IMREAD_COLOR):
    """Carga una imagen y verifica si existe"""
    if not os.path.exists(ruta):
        print(f"❌ No se encuentra: {ruta}")
        return None
    imagen = cv2.imread(ruta, modo)
    if imagen is None:
        print(f"❌ Error al cargar: {ruta}")
    return imagen