# punto4_efectos.py
import cv2
import numpy as np
from config import RUTAS_IMAGENES
from utils import cargar_imagen
import os

def aplicar_plantilla(imagen, plantilla_path):
    """
    Aplica una plantilla para recortar la imagen y superponerla
    """
    # Cargar la plantilla
    plantilla = cv2.imread(plantilla_path, cv2.IMREAD_UNCHANGED)
    if plantilla is None:
        print(f"Error: No se pudo cargar la plantilla {plantilla_path}")
        return imagen
    
    # Redimensionar plantilla al tamaño de la imagen
    plantilla = cv2.resize(plantilla, (imagen.shape[1], imagen.shape[0]))
    
    # Crear una imagen resultante
    resultado = imagen.copy()
    
    # Si la plantilla tiene canal alpha (transparencia)
    if plantilla.shape[2] == 4:
        # Crear máscara desde el canal alpha
        mascara = plantilla[:, :, 3]
        
        # Invertir la máscara para obtener las áreas transparentes
        mascara_invertida = cv2.bitwise_not(mascara)
        
        # Recortar la imagen original usando la máscara
        imagen_recortada = cv2.bitwise_and(imagen, imagen, mask=mascara)
        
        # Aplicar la plantilla (parte visible) sobre el fondo
        plantilla_rgb = plantilla[:, :, :3]
        plantilla_visible = cv2.bitwise_and(plantilla_rgb, plantilla_rgb, mask=mascara)
        
        # Combinar la imagen recortada con la plantilla
        fondo = cv2.bitwise_and(resultado, resultado, mask=mascara_invertida)
        resultado = cv2.add(imagen_recortada, fondo)
        resultado = cv2.add(resultado, plantilla_visible)
    
    return resultado

def procesar_con_todas_plantillas():
    """
    Procesa la imagen con todas las plantillas disponibles
    """
    # Cargar imagen original
    imagen = cargar_imagen(RUTAS_IMAGENES['fig_00'])
    if imagen is None:
        print("Error: No se pudo cargar la imagen original")
        return
    
    # Lista de rutas a las plantillas
    rutas_plantillas = [
        RUTAS_IMAGENES['efectos_01'],
        RUTAS_IMAGENES['efectos_02'],
        RUTAS_IMAGENES['efectos_03'],
        RUTAS_IMAGENES['efectos_04']
    ]
    
    resultados = []
    
    for i, plantilla_path in enumerate(rutas_plantillas):
        try:
            if os.path.exists(plantilla_path):
                resultado = aplicar_plantilla(imagen.copy(), plantilla_path)
                resultados.append((f"Plantilla {i+1}", resultado))
        except Exception as e:
            print(f"Error procesando plantilla {plantilla_path}: {e}")
    
    # Mostrar resultados
    cv2.imshow('Imagen Original', imagen)
    
    for nombre, resultado in resultados:
        cv2.imshow(nombre, resultado)
        cv2.waitKey(500)  # Pequeña pausa entre imágenes
    
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    
    # Guardar resultados (opcional)
    for nombre, resultado in resultados:
        nombre_archivo = f"resultado_{nombre.lower().replace(' ', '_')}.jpg"
        cv2.imwrite(nombre_archivo, resultado)
        print(f"Resultado guardado como: {nombre_archivo}")
    
    return resultados

def ejecutar_punto_4():
    """Ejecuta todo el punto 4"""
    print("\n" + "=" * 60)
    print("PUNTO 4 - EFECTOS ESPECÍFICOS")
    print("=" * 60)
    
    return procesar_con_todas_plantillas()