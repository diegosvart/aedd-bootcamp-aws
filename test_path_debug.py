#!/usr/bin/env python3
"""
Script de prueba para diagnosticar el problema de rutas en Windows
"""

from pathlib import Path

# Ruta problemática reportada por el usuario
test_path = '"C:\\Users\\moral\\Downloads\\Ejercicios Conceptos generales de escalabilidad en arquitecturas monolíticas.pdf"'

print("🔍 DIAGNÓSTICO DE RUTA")
print("=" * 50)
print(f"Ruta original: {repr(test_path)}")

# Paso 1: Limpiar espacios
cleaned = test_path.strip()
print(f"Después de strip(): {repr(cleaned)}")

# Paso 2: Eliminar comillas
cleaned = cleaned.strip('"').strip("'")
print(f"Después de quitar comillas: {repr(cleaned)}")

# Paso 3: Crear Path object
try:
    path_obj = Path(cleaned)
    print(f"Path object: {path_obj}")
    print(f"Es absoluto: {path_obj.is_absolute()}")
    
    # Resolver ruta
    resolved = path_obj.resolve()
    print(f"Ruta resuelta: {resolved}")
    
    # Verificar existencia
    exists = resolved.exists()
    print(f"¿Existe?: {exists}")
    
    if not exists:
        print("\n🔬 ANÁLISIS DETALLADO:")
        print(f"Directorio padre: {resolved.parent}")
        print(f"¿Padre existe?: {resolved.parent.exists()}")
        
        if resolved.parent.exists():
            print("\nArchivos en el directorio padre:")
            files = list(resolved.parent.glob("*.pdf"))
            for i, f in enumerate(files[:10]):
                print(f"  {i+1}. {f.name}")
                
            print(f"\nBuscando archivos que contengan 'Ejercicios':")
            similar = list(resolved.parent.glob("*Ejercicios*"))
            for f in similar:
                print(f"  - {f.name}")
    else:
        print("✅ ¡Archivo encontrado correctamente!")
        print(f"Tamaño: {resolved.stat().st_size} bytes")
        
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 50)
print("FIN DEL DIAGNÓSTICO")
