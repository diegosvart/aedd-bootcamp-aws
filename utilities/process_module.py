#!/usr/bin/env python3
"""
Procesador simple de módulos PDF - Sin entrada interactiva
"""

import re
import sys
from pathlib import Path

def parse_module_content(raw_text):
    """Parsea contenido de módulo desde texto crudo"""
    
    # Extraer información básica
    module_info = {}
    
    # Número de módulo
    match = re.search(r'MÓDULO FORMATIVO N°\s*(\d+)', raw_text, re.IGNORECASE)
    if match:
        module_info['numero'] = match.group(1)
    
    # Nombre
    match = re.search(r'Nombre\s+([A-ZÁÉÍÓÚÑ\s]+?)(?=N°|Código)', raw_text, re.IGNORECASE)
    if match:
        module_info['nombre'] = match.group(1).strip()
    
    # Horas
    match = re.search(r'(\d+[,.]?\d*)\s*horas?', raw_text, re.IGNORECASE)
    if match:
        module_info['horas'] = match.group(1).replace(',', '.')
    
    # Competencia
    match = re.search(r'Competencia\s*del\s*módulo\s*([A-ZÁÉÍÓÚÑ][^.]*\.)', raw_text, re.IGNORECASE | re.DOTALL)
    if match:
        module_info['competencia'] = match.group(1).strip()
    
    return module_info

def create_module_file(module_info, target_module):
    """Crear archivo de módulo basado en template"""
    
    # Determinar ruta del archivo
    module_name = f"modulo-{target_module:02d}"
    module_path = Path(f"bootcamp/{module_name}")
    
    # Verificar si existe la estructura
    if module_path.exists():
        content_file = module_path / "contenido-modulo.md"
        
        print(f"✅ Encontrado: {module_path}")
        print(f"📝 Archivo objetivo: {content_file}")
        
        # Aquí podrías actualizar el archivo
        return str(content_file)
    else:
        print(f"❌ No encontrado: {module_path}")
        return None

def main():
    """Función principal simplificada"""
    print("=== PROCESADOR SIMPLE DE MÓDULOS ===")
    
    if len(sys.argv) > 1:
        # Leer desde archivo
        input_file = sys.argv[1]
        try:
            with open(input_file, 'r', encoding='utf-8') as f:
                content = f.read()
            print(f"✅ Contenido leído desde: {input_file}")
        except Exception as e:
            print(f"❌ Error leyendo archivo: {e}")
            return
    else:
        print("📋 Pega el contenido del módulo y presiona Enter dos veces:")
        print("(O usa: python process_module.py archivo.txt)")
        print()
        
        lines = []
        empty_count = 0
        
        while empty_count < 2:  # Termina con dos líneas vacías
            try:
                line = input()
                if line.strip() == "":
                    empty_count += 1
                else:
                    empty_count = 0
                lines.append(line)
            except EOFError:
                break
        
        content = '\n'.join(lines)
    
    if not content.strip():
        print("❌ No hay contenido para procesar")
        return
    
    # Procesar contenido
    module_info = parse_module_content(content)
    
    print("\n=== INFORMACIÓN EXTRAÍDA ===")
    for key, value in module_info.items():
        print(f"{key}: {value}")
    
    # Preguntar número de módulo objetivo
    try:
        target = int(input("\n¿Número de módulo a actualizar (1-11)? "))
        if 1 <= target <= 11:
            result = create_module_file(module_info, target)
            if result:
                print(f"✅ Listo para actualizar: {result}")
        else:
            print("❌ Número de módulo inválido (1-11)")
    except ValueError:
        print("❌ Ingrese un número válido")

if __name__ == "__main__":
    main()
