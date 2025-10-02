# config.py
import os

# =============================================
# CONFIGURACIÓN COMPLETA DE RUTAS DE IMÁGENES
# =============================================

RUTAS_IMAGENES = {
    # PUNTO 1 - Figuras para momentos y centroides
    'figura_1a': r"C:\Users\User\Desktop\Proyect_1interfaces\a.png",
    'figura_1b': r"C:\Users\User\Desktop\Proyect_1interfaces\b.png", 
    'figura_1c': r"C:\Users\User\Desktop\Proyect_1interfaces\c.png",
    
    # PUNTO 2 - Imagen para histograma PIL
    'figura_2a': r"C:\Users\User\Desktop\Proyect_1interfaces\mono.png",
    
    # PUNTO 3 - Imagen para planos RGB
    'figura_3b': r"C:\Users\User\Desktop\Proyect_1interfaces\flores.png",
    
    # PUNTO 4 - Imágenes para efectos
    'efectos_01': r"C:\Users\User\Desktop\Proyect_1interfaces\pla_01.jpg",
    'efectos_02': r"C:\Users\User\Desktop\Proyect_1interfaces\pla_02.jpg",
    'efectos_03': r"C:\Users\User\Desktop\Proyect_1interfaces\pla_03.jpg",
    'efectos_04': r"C:\Users\User\Desktop\Proyect_1interfaces\pla_04.jpg",
    
    # PUNTO 5 - Imagen para planos y áreas
    'figura_5': r"C:\Users\User\Desktop\Proyect_1interfaces\flores.png",
    
    # PUNTO 6 - Imagen para histograma RGB
    'figura_6': r"C:\Users\User\Desktop\Proyect_1interfaces\flores.png",
    
    # PUNTO 7 - Imagen gris para aplicar color
    'figura_7': r"C:\Users\User\Desktop\Proyect_1interfaces\sea.jpg",
    
    # IMÁGENES ADICIONALES PARA EFECTOS ESPECÍFICOS
    'fig_00': r"C:\Users\User\Desktop\Proyect_1interfaces\fig_00.jpg",
    'fig_01': r"C:\Users\User\Desktop\Proyect_1interfaces\fig_01.jpg",
    'fig_02': r"C:\Users\User\Desktop\Proyect_1interfaces\fig_02.jpg",
    'fig_03': r"C:\Users\User\Desktop\Proyect_1interfaces\fig_03.jpg",
    'fig_04': r"C:\Users\User\Desktop\Proyect_1interfaces\fig_04.jpg",
    'fig_05': r"C:\Users\User\Desktop\Proyect_1interfaces\fig_05.jpg",
    'sea': r"C:\Users\User\Desktop\Proyect_1interfaces\sea.jpg",
}

def verificar_imagenes():
    """Verifica qué imágenes existen"""
    print("=== VERIFICACIÓN COMPLETA DE IMÁGENES ===")
    imagenes_encontradas = 0
    imagenes_faltantes = 0
    
    for nombre, ruta in RUTAS_IMAGENES.items():
        if os.path.exists(ruta):
            print(f"✅ {nombre}: {os.path.basename(ruta)}")
            imagenes_encontradas += 1
        else:
            print(f"❌ {nombre}: NO ENCONTRADO - {ruta}")
            imagenes_faltantes += 1
    
    print(f"\n📊 RESUMEN: {imagenes_encontradas} encontradas, {imagenes_faltantes} faltantes")
    
    # Mostrar imágenes disponibles para cada punto
    print("\n🎯 IMÁGENES POR PUNTO:")
    puntos_imagenes = {
        'PUNTO 1': ['figura_1a', 'figura_1b', 'figura_1c'],
        'PUNTO 2': ['figura_2a'],
        'PUNTO 3': ['figura_3b'],
        'PUNTO 4': ['efectos_01', 'efectos_02', 'efectos_03', 'efectos_04', 'fig_00', 'fig_01', 'fig_02', 'fig_03', 'fig_04', 'fig_05', 'sea'],
        'PUNTO 5': ['figura_5'],
        'PUNTO 6': ['figura_6'],
        'PUNTO 7': ['figura_7']
    }
    
    for punto, imagenes in puntos_imagenes.items():
        disponibles = []
        for img in imagenes:
            if os.path.exists(RUTAS_IMAGENES[img]):
                disponibles.append(img)
        print(f"  {punto}: {len(disponibles)}/{len(imagenes)} disponibles")
    
    print()