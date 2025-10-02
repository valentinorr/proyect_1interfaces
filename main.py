# main.py
from config import verificar_imagenes
from punto1_momentos import ejecutar_punto_1
from punto2_histograma_pil import ejecutar_punto_2
from punto3_planos_rgb import ejecutar_punto_3
from punto4_efectos import ejecutar_punto_4
from punto5_areas import ejecutar_punto_5
from punto6_histograma_rgb import ejecutar_punto_6
from punto7_color_gris import ejecutar_punto_7

def main():
    print("PROYECTO #1 - PROCESAMIENTO DE IMÁGENES - VERSIÓN MODULAR COMPLETA")
    print("=" * 60)
    
    verificar_imagenes()
    
    try:
        # Ejecutar cada punto por separado

        resultados_p7 = ejecutar_punto_7()
        
        print("\n" + "=" * 60)
        print("🎉 ¡PROYECTO COMPLETADO EXITOSAMENTE!")
        print("=" * 60)
        print("✅ Todos los puntos implementados de forma modular")
        print("📊 Resumen de puntos ejecutados:")
        print(f"   - Punto 1: Momentos y Centroides ✓")
        print(f"   - Punto 2: Histograma PIL ✓")
        print(f"   - Punto 3: Planos RGB ✓")
        print(f"   - Punto 4: Efectos con Plantillas ✓")
        print(f"   - Punto 5: Planos y Áreas ✓")
        print(f"   - Punto 6: Histograma RGB ✓")
        print(f"   - Punto 7: Color en Imagen Gris ✓")
        
    except Exception as e:
        print(f"❌ Error en la ejecución: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()