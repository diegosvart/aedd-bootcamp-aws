#!/usr/bin/env python3
"""
Script para remover iconos/emojis de archivos de código
Utilidad para limpiar código que contiene emojis decorativos
"""
import re
import sys
import os
from pathlib import Path
import argparse
import shutil
from datetime import datetime

class IconRemover:
    def __init__(self):
        # Patrón regex para detectar emojis Unicode
        self.emoji_pattern = re.compile(
            "["
            "\U0001F600-\U0001F64F"  # emoticons
            "\U0001F300-\U0001F5FF"  # symbols & pictographs
            "\U0001F680-\U0001F6FF"  # transport & map symbols
            "\U0001F1E0-\U0001F1FF"  # flags (iOS)
            "\U00002702-\U000027B0"  # dingbats
            "\U000024C2-\U0001F251"  # enclosed characters
            "\U0001F900-\U0001F9FF"  # supplemental symbols
            "\U0001FA70-\U0001FAFF"  # symbols and pictographs extended
            "]+", 
            flags=re.UNICODE
        )
        
        # Patrones específicos comunes en código
        self.common_icons = [
            '📊', '📚', '🔬', '📄', '📁', '✅', '❌', '🎉', '🔍', '📝',
            '📋', '📖', '🔧', '⚙️', '🚀', '💡', '⭐', '🎯', '🔥', '💻',
            '📱', '🌟', '🎨', '🔒', '🔓', '🛠️', '📈', '📉', '🔄', '⚡',
            '🎪', '🏗️', '🎭', '🎬', '🎪', '🎨', '🎯', '🎲', '🎰', '🎳'
        ]
    
    def remove_icons_from_text(self, text):
        """Remover todos los iconos/emojis de un texto"""
        # Usar regex para remover emojis Unicode
        cleaned_text = self.emoji_pattern.sub('', text)
        
        # Remover iconos específicos comunes
        for icon in self.common_icons:
            cleaned_text = cleaned_text.replace(icon, '')
        
        # Limpiar espacios extra que quedan después de remover iconos
        # Remover espacios múltiples
        cleaned_text = re.sub(r' +', ' ', cleaned_text)
        
        # Remover espacios al inicio de líneas que contenían solo iconos
        lines = cleaned_text.split('\n')
        cleaned_lines = []
        
        for line in lines:
            # Si la línea quedó solo con espacios después de remover iconos, mantener estructura
            if line.strip() == '':
                cleaned_lines.append('')
            else:
                # Remover espacios extra al inicio y final pero mantener indentación
                stripped = line.rstrip()
                if stripped:
                    cleaned_lines.append(stripped)
                else:
                    cleaned_lines.append('')
        
        return '\n'.join(cleaned_lines)
    
    def process_file(self, file_path, backup=False, in_place=True):
        """Procesar un archivo removiendo iconos"""
        file_path = Path(file_path)
        
        if not file_path.exists():
            print(f"ERROR: Archivo no encontrado: {file_path}")
            return False
        
        try:
            # Leer archivo original
            with open(file_path, 'r', encoding='utf-8') as f:
                original_content = f.read()
            
            # Remover iconos
            cleaned_content = self.remove_icons_from_text(original_content)
            
            # Verificar si hubo cambios
            if original_content == cleaned_content:
                print(f"Sin cambios necesarios en: {file_path.name}")
                return True
            
            # Crear backup si se solicita
            if backup:
                backup_path = file_path.with_suffix(f'.backup_{datetime.now().strftime("%Y%m%d_%H%M%S")}{file_path.suffix}')
                shutil.copy2(file_path, backup_path)
                print(f"Backup creado: {backup_path.name}")
            
            # Siempre sobrescribir el archivo original
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(cleaned_content)
            
            # Contar iconos removidos
            icon_count = len(original_content) - len(cleaned_content)
            if icon_count > 0:
                print(f"Procesado: {file_path.name}")
                print(f"   Caracteres removidos: {icon_count}")
                print(f"   Archivo actualizado sin iconos")
            
            return True
            
        except Exception as e:
            print(f"ERROR procesando {file_path.name}: {e}")
            return False
    
    def process_directory(self, directory_path, file_patterns=['*.py', '*.js', '*.ts', '*.md', '*.txt'], recursive=True, backup=True, in_place=False):
        """Procesar todos los archivos en un directorio"""
        directory_path = Path(directory_path)
        
        if not directory_path.exists():
            print(f"❌ ERROR: Directorio no encontrado: {directory_path}")
            return False
        
        processed_count = 0
        error_count = 0
        
        print(f"🔍 Procesando directorio: {directory_path}")
        print(f"📁 Patrones de archivo: {', '.join(file_patterns)}")
        print(f"🔄 Recursivo: {'Sí' if recursive else 'No'}")
        print("=" * 50)
        
        # Encontrar archivos que coincidan con los patrones
        files_to_process = []
        
        for pattern in file_patterns:
            if recursive:
                files_to_process.extend(directory_path.rglob(pattern))
            else:
                files_to_process.extend(directory_path.glob(pattern))
        
        # Remover duplicados
        files_to_process = list(set(files_to_process))
        
        if not files_to_process:
            print("ℹ️  No se encontraron archivos que coincidan con los patrones especificados")
            return True
        
        print(f"📋 Archivos encontrados: {len(files_to_process)}")
        print()
        
        # Procesar cada archivo
        for file_path in sorted(files_to_process):
            if self.process_file(file_path, backup=backup, in_place=in_place):
                processed_count += 1
            else:
                error_count += 1
        
        print()
        print("=" * 50)
        print(f"📊 RESUMEN DEL PROCESAMIENTO:")
        print(f"   ✅ Archivos procesados: {processed_count}")
        print(f"   ❌ Errores: {error_count}")
        print(f"   📁 Total archivos: {len(files_to_process)}")
        
        return error_count == 0
    
    def preview_changes(self, file_path):
        """Mostrar preview de los cambios que se harían a un archivo"""
        file_path = Path(file_path)
        
        if not file_path.exists():
            print(f"❌ ERROR: Archivo no encontrado: {file_path}")
            return False
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                original_content = f.read()
            
            cleaned_content = self.remove_icons_from_text(original_content)
            
            if original_content == cleaned_content:
                print(f"ℹ️  No se detectaron iconos en: {file_path.name}")
                return True
            
            print(f"🔍 PREVIEW DE CAMBIOS PARA: {file_path.name}")
            print("=" * 60)
            
            original_lines = original_content.split('\n')
            cleaned_lines = cleaned_content.split('\n')
            
            changes_count = 0
            for i, (orig, clean) in enumerate(zip(original_lines, cleaned_lines)):
                if orig != clean:
                    changes_count += 1
                    print(f"Línea {i+1}:")
                    print(f"  ANTES: {repr(orig)}")
                    print(f"  DESPUÉS: {repr(clean)}")
                    print()
                    
                    if changes_count >= 10:  # Limitar preview
                        remaining = sum(1 for o, c in zip(original_lines[i+1:], cleaned_lines[i+1:]) if o != c)
                        if remaining > 0:
                            print(f"... y {remaining} cambios más ...")
                        break
            
            icon_count = len(original_content) - len(cleaned_content)
            print(f"📊 Total caracteres a remover: {icon_count}")
            
            return True
            
        except Exception as e:
            print(f"❌ ERROR en preview de {file_path.name}: {e}")
            return False

def main():
    parser = argparse.ArgumentParser(
        description="Remover iconos/emojis de archivos de código",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos de uso:
  python remove_icons.py archivo.py                    # Preview de cambios
  python remove_icons.py archivo.py --in-place         # Modificar archivo original
  python remove_icons.py archivo.py --output clean.py  # Crear archivo limpio
  python remove_icons.py --directory . --recursive     # Procesar directorio recursivamente
  python remove_icons.py --directory scripts --patterns "*.py" "*.md"  # Patrones específicos
        """
    )
    
    # Grupo mutuamente exclusivo para archivo o directorio
    input_group = parser.add_mutually_exclusive_group(required=True)
    input_group.add_argument('file', nargs='?', help='Archivo a procesar')
    input_group.add_argument('--directory', '-d', help='Directorio a procesar')
    
    parser.add_argument('--output', '-o', help='Archivo de salida (solo para archivos individuales)')
    parser.add_argument('--in-place', '-i', action='store_true', help='Modificar archivos en su lugar')
    parser.add_argument('--no-backup', action='store_true', help='No crear backup cuando se usa --in-place')
    parser.add_argument('--preview', '-p', action='store_true', help='Solo mostrar preview de cambios sin modificar archivos')
    parser.add_argument('--recursive', '-r', action='store_true', help='Procesar directorios recursivamente')
    parser.add_argument('--patterns', nargs='+', default=['*.py', '*.js', '*.ts', '*.md', '*.txt'], 
                       help='Patrones de archivos a procesar (para directorios)')
    
    args = parser.parse_args()
    
    remover = IconRemover()
    
    if args.file:
        # Procesar archivo individual
        if args.preview:
            remover.preview_changes(args.file)
        else:
            if args.output:
                # Crear archivo de salida específico
                file_path = Path(args.file)
                original_content = file_path.read_text(encoding='utf-8')
                cleaned_content = remover.remove_icons_from_text(original_content)
                
                output_path = Path(args.output)
                output_path.write_text(cleaned_content, encoding='utf-8')
                
                icon_count = len(original_content) - len(cleaned_content)
                print(f"✅ Archivo procesado: {args.file}")
                print(f"📊 Caracteres removidos: {icon_count}")
                print(f"💾 Guardado en: {args.output}")
            else:
                backup = not args.no_backup
                remover.process_file(args.file, backup=backup, in_place=args.in_place)
    
    elif args.directory:
        # Procesar directorio
        if args.preview:
            print("🔍 MODO PREVIEW - Solo mostrando archivos que contengan iconos:")
            print("=" * 60)
            directory_path = Path(args.directory)
            
            files_to_check = []
            for pattern in args.patterns:
                if args.recursive:
                    files_to_check.extend(directory_path.rglob(pattern))
                else:
                    files_to_check.extend(directory_path.glob(pattern))
            
            files_with_icons = 0
            for file_path in sorted(set(files_to_check)):
                try:
                    content = file_path.read_text(encoding='utf-8')
                    cleaned = remover.remove_icons_from_text(content)
                    if content != cleaned:
                        files_with_icons += 1
                        icon_count = len(content) - len(cleaned)
                        print(f"📄 {file_path.name} - {icon_count} caracteres a remover")
                except:
                    continue
            
            if files_with_icons == 0:
                print("ℹ️  No se encontraron archivos con iconos")
            else:
                print(f"\n📊 Total archivos con iconos: {files_with_icons}")
        else:
            backup = not args.no_backup
            remover.process_directory(
                args.directory, 
                file_patterns=args.patterns,
                recursive=args.recursive,
                backup=backup,
                in_place=args.in_place
            )

if __name__ == "__main__":
    main()
