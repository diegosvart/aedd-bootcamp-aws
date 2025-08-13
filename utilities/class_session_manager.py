#!/usr/bin/env python3
"""
Gestor de Sesión de Clase - Sistema completo de gestión de clases
Maneja creación, estructuración y población de contenido de clases
"""

import os
import json
from datetime import datetime
from pathlib import Path

class ClassSessionManager:
    def __init__(self, base_path="bootcamp"):
        self.base_path = Path(base_path)
        
        # Estructura principal de clase
        self.main_sections = {
            "contenido": {
                "description": "Documentación y recursos teóricos",
                "types": ["material_teorico", "presentacion", "documento_referencia"]
            },
            "actividades": {
                "description": "Tareas, ejercicios, prácticas e informes",
                "types": ["tarea", "ejercicio", "practica", "informe"]
            },
            "laboratorio": {
                "description": "Actividades prácticas hands-on",
                "types": ["experimento", "demo", "simulacion"]
            }
        }
        
        # Componentes de cada actividad
        self.activity_components = {
            "enunciado": {
                "description": "Descripción de qué hacer o realizar",
                "file_type": "md",
                "required": True
            },
            "imagenes": {
                "description": "Recursos visuales de apoyo",
                "file_types": ["jpg", "png", "gif", "svg"],
                "required": False
            },
            "contenido": {
                "description": "Documentación y material complementario",
                "file_types": ["md", "txt", "pdf", "docx"],
                "required": False
            }
        }
    
    def find_available_modules(self):
        """Encuentra módulos disponibles"""
        modules = []
        for item in self.base_path.iterdir():
            if item.is_dir() and item.name.startswith("modulo-"):
                modules.append({
                    "path": item,
                    "name": item.name,
                    "display_name": item.name.replace("-", " ").title()
                })
        return sorted(modules, key=lambda x: x["name"])
    
    def get_existing_classes(self, module_path):
        """Obtiene clases existentes en un módulo"""
        classes = []
        for item in module_path.iterdir():
            if item.is_dir() and (item.name.startswith("clase-") or not item.name in ["laboratorio", "recursos", "tareas"]):
                if item.name not in ["laboratorio", "recursos", "tareas"]:
                    classes.append({
                        "path": item,
                        "name": item.name,
                        "is_standard": item.name.startswith("clase-")
                    })
        return classes
    
    def create_class_base_structure(self, class_path):
        """Crea la estructura base de la clase"""
        created_items = []
        
        # Crear directorios principales
        for section in self.main_sections.keys():
            section_path = class_path / section
            section_path.mkdir(exist_ok=True)
            created_items.append(section_path)
        
        # Crear overview
        overview_content = f"""# {class_path.name}

**Fecha de creación**: {datetime.now().strftime("%Y-%m-%d %H:%M")}  
**Estado**: En desarrollo  

## Estructura de la clase

### 📚 Contenido
Documentación y recursos teóricos de la clase.

### 🎯 Actividades  
Tareas, ejercicios, prácticas e informes de aprendizaje.

### 🔬 Laboratorio
Actividades prácticas hands-on y experimentales.

---
*Creado con ClassSessionManager*
"""
        
        overview_file = class_path / "clase-overview.md"
        with open(overview_file, 'w', encoding='utf-8') as f:
            f.write(overview_content)
        created_items.append(overview_file)
        
        return created_items
    
    def create_activity_structure(self, activity_path, activity_name, activity_type):
        """Crea la estructura de una actividad específica"""
        activity_path.mkdir(exist_ok=True)
        created_items = [activity_path]
        
        # Crear subdirectorios para componentes
        for component in self.activity_components.keys():
            component_path = activity_path / component
            component_path.mkdir(exist_ok=True)
            created_items.append(component_path)
        
        # Crear archivo de configuración de la actividad
        activity_config = {
            "name": activity_name,
            "type": activity_type,
            "created": datetime.now().isoformat(),
            "status": "created",
            "components": {
                "enunciado": {"status": "pending", "files": []},
                "imagenes": {"status": "pending", "files": []},
                "contenido": {"status": "pending", "files": []}
            }
        }
        
        config_file = activity_path / "activity-config.json"
        with open(config_file, 'w', encoding='utf-8') as f:
            json.dump(activity_config, f, indent=2, ensure_ascii=False)
        created_items.append(config_file)
        
        return created_items, activity_config
    
    def browse_for_file(self, file_type="archivo"):
        """Ayuda al usuario a encontrar un archivo"""
        while True:
            print(f"\n📁 Navegador de archivos para {file_type}")
            print("Opciones:")
            print("  1. Escribir ruta completa")
            print("  2. Buscar en directorio actual")
            print("  3. Buscar en directorio específico")
            print("  0. ← Cancelar")
            
            choice = input("Selecciona opción (0-3): ").strip()
            
            if choice == "0":
                return None  # Cancelar
            
            elif choice == "1":
                file_path = input("Ruta completa del archivo (0 para cancelar): ").strip()
                if file_path == "0":
                    continue
                return file_path
            
            elif choice == "2":
                # Buscar en directorio actual
                current_dir = Path.cwd()
                files = [f for f in current_dir.glob("*") if f.is_file()]
                
                if not files:
                    print("❌ No se encontraron archivos en el directorio actual")
                    input("Presiona Enter para continuar...")
                    continue
                    
                while True:
                    print(f"\n📂 Archivos en {current_dir}:")
                    for i, file in enumerate(files[:20], 1):  # Mostrar máximo 20
                        print(f"  {i}. {file.name}")
                    
                    if len(files) > 20:
                        print(f"... y {len(files) - 20} más")
                    
                    print("  0. ← Volver a opciones")
                    
                    try:
                        file_choice = input(f"Selecciona archivo (0-{min(20, len(files))}): ").strip()
                        if file_choice == "0":
                            break  # Volver al menú principal
                        
                        file_idx = int(file_choice) - 1
                        if 0 <= file_idx < min(20, len(files)):
                            return str(files[file_idx])
                        else:
                            print("❌ Selección inválida")
                    except ValueError:
                        print("❌ Por favor ingresa un número válido")
            
            elif choice == "3":
                # Buscar en directorio específico
                while True:
                    dir_path = input("Ruta del directorio (0 para cancelar): ").strip()
                    if dir_path == "0":
                        break
                    
                    try:
                        search_dir = Path(dir_path).resolve()
                        if search_dir.exists() and search_dir.is_dir():
                            files = [f for f in search_dir.glob("*") if f.is_file()]
                            
                            if not files:
                                print(f"❌ No se encontraron archivos en {search_dir}")
                                continue
                            
                            while True:
                                print(f"\n📂 Archivos en {search_dir}:")
                                for i, file in enumerate(files[:20], 1):
                                    print(f"  {i}. {file.name}")
                                
                                if len(files) > 20:
                                    print(f"... y {len(files) - 20} más")
                                
                                print("  0. ← Cambiar directorio")
                                
                                try:
                                    file_choice = input(f"Selecciona archivo (0-{min(20, len(files))}): ").strip()
                                    if file_choice == "0":
                                        break  # Cambiar directorio
                                    
                                    file_idx = int(file_choice) - 1
                                    if 0 <= file_idx < min(20, len(files)):
                                        return str(files[file_idx])
                                    else:
                                        print("❌ Selección inválida")
                                except ValueError:
                                    print("❌ Por favor ingresa un número válido")
                            
                            if file_choice == "0":
                                continue  # Pedir nueva ruta de directorio
                            
                        else:
                            print(f"❌ Directorio no encontrado: {dir_path}")
                            continue
                    except Exception as e:
                        print(f"❌ Error: {str(e)}")
                        continue
                    
                    break  # Salir del bucle interno si todo va bien
                
                # Si llegamos aquí y dir_path era "0", continuar el bucle principal
                if dir_path == "0":
                    continue
            
            else:
                print("❌ Opción inválida")

    def add_content_file(self, target_path, content_type, file_name=None, content=None, source_path=None):
        """Añade un archivo de contenido"""
        created_files = []
        
        if source_path:
            # Copiar archivo existente
            import shutil
            import re
            
            # Limpiar y normalizar la ruta de manera más exhaustiva
            original_path = source_path
            print(f"🔍 Ruta original recibida: {repr(original_path)}")
            
            # Paso 1: Eliminar espacios al inicio y final
            source_path = source_path.strip()
            
            # Paso 2: Eliminar comillas dobles y simples
            source_path = source_path.strip('"').strip("'")
            
            # Paso 3: Manejar caracteres especiales en el nombre del archivo
            # No necesitamos hacer nada aquí, Path() maneja bien los espacios
            
            print(f"🔧 Ruta procesada: {repr(source_path)}")
            
            # Convertir a Path y resolver ruta absoluta
            try:
                source = Path(source_path)
                
                # Verificar si la ruta es relativa y convertirla a absoluta
                if not source.is_absolute():
                    source = Path.cwd() / source
                
                source = source.resolve()
                print(f"🎯 Ruta absoluta final: {source}")
                print(f"� Directorio padre: {source.parent}")
                print(f"📄 Nombre del archivo: {source.name}")
                
                if source.exists():
                    print("✅ Archivo encontrado!")
                    
                    # Verificar que es un archivo (no directorio)
                    if source.is_file():
                        # Crear nombre de destino seguro (sin caracteres problemáticos)
                        safe_name = self.create_safe_filename(source.name)
                        destination = target_path / safe_name
                        
                        print(f"📋 Copiando desde: {source}")
                        print(f"📋 Hacia: {destination}")
                        
                        # Crear directorio destino si no existe
                        try:
                            print(f"🔧 Creando directorio destino: {target_path}")
                            target_path.mkdir(parents=True, exist_ok=True)
                            
                            # Verificar que el directorio se creó correctamente
                            if not target_path.exists():
                                print(f"❌ No se pudo crear el directorio destino: {target_path}")
                                return created_files
                            
                            print(f"✅ Directorio destino verificado: {target_path}")
                            
                            # Verificar que el archivo destino no existe o puede ser sobrescrito
                            if destination.exists():
                                print(f"ℹ️  El archivo ya existe, será sobrescrito: {destination}")
                            
                            # Realizar la copia
                            print("🔄 Iniciando copia del archivo...")
                            shutil.copy2(source, destination)
                            
                            # Verificar que la copia fue exitosa
                            if destination.exists() and destination.is_file():
                                created_files.append(destination)
                                print(f"✅ Archivo copiado exitosamente: {safe_name}")
                                print(f"📍 Ubicación final: {destination}")
                                print(f"📊 Tamaño: {destination.stat().st_size} bytes")
                                
                                # Si el nombre cambió, informar al usuario
                                if safe_name != source.name:
                                    print(f"ℹ️  Nombre adaptado: '{source.name}' → '{safe_name}'")
                            else:
                                print(f"❌ La copia falló - el archivo destino no se creó correctamente")
                                
                        except PermissionError as e:
                            print(f"❌ Error de permisos: {str(e)}")
                            print("💡 Verifica que tienes permisos de escritura en el directorio destino")
                        except OSError as e:
                            print(f"❌ Error del sistema operativo: {str(e)}")
                            print("💡 Verifica que la ruta es válida y accesible")
                        except Exception as e:
                            print(f"❌ Error inesperado durante la copia: {str(e)}")
                            import traceback
                            print(f"🔍 Detalle: {traceback.format_exc()}")
                            
                    else:
                        print(f"❌ La ruta es un directorio, no un archivo: {source}")
                else:
                    print(f"❌ Archivo no encontrado: {source}")
                    
                    # Análisis detallado para ayudar al usuario
                    print("\n� Análisis detallado:")
                    print(f"   • Directorio padre existe: {source.parent.exists()}")
                    if source.parent.exists():
                        print(f"   • Archivos en el directorio:")
                        files_in_dir = list(source.parent.glob("*"))[:10]
                        for f in files_in_dir:
                            if f.is_file():
                                print(f"     - {f.name}")
                        
                        # Buscar archivos similares (ignorando espacios y caracteres especiales)
                        search_pattern = re.sub(r'[^\w\s-]', '*', source.stem.lower())
                        similar_files = []
                        for f in source.parent.glob("*"):
                            if f.is_file() and search_pattern.replace('*', '') in f.stem.lower():
                                similar_files.append(f)
                        
                        if similar_files:
                            print(f"\n💡 Archivos similares encontrados:")
                            for similar in similar_files[:5]:
                                print(f"     - {similar.name}")
                    else:
                        print(f"   • El directorio padre no existe: {source.parent}")
                    
            except Exception as e:
                print(f"❌ Error procesando la ruta: {str(e)}")
                print(f"🔍 Ruta original: {repr(original_path)}")
                print(f"🔍 Ruta procesada: {repr(source_path)}")
                import traceback
                print(f"🔍 Detalle del error: {traceback.format_exc()}")
        
        elif content and file_name:
            # Crear archivo con contenido proporcionado
            if not file_name.endswith('.md'):
                file_name += '.md'
            
            file_path = target_path / file_name
            target_path.mkdir(parents=True, exist_ok=True)
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            created_files.append(file_path)
            print(f"✅ Archivo creado: {file_name}")
        
        return created_files
    
    def count_component_files(self, activity_path):
        """Cuenta los archivos en cada componente de una actividad"""
        counts = {
            'enunciado': 0,
            'imagenes': 0,
            'contenido': 0
        }
        
        # Contar archivos en enunciado
        enunciado_path = activity_path / "enunciado"
        if enunciado_path.exists():
            counts['enunciado'] = len([f for f in enunciado_path.iterdir() if f.is_file()])
        
        # Contar archivos en imágenes
        imagenes_path = activity_path / "imagenes"
        if imagenes_path.exists():
            counts['imagenes'] = len([f for f in imagenes_path.iterdir() if f.is_file()])
        
        # Contar archivos en contenido
        contenido_path = activity_path / "contenido"
        if contenido_path.exists():
            counts['contenido'] = len([f for f in contenido_path.iterdir() if f.is_file()])
        
        return counts
    
    def list_component_files(self, activity_path, component):
        """Lista los archivos de un componente específico"""
        component_path = activity_path / component
        if not component_path.exists():
            return []
        
        files = [f for f in component_path.iterdir() if f.is_file()]
        return sorted(files)
    
    def delete_component_file(self, file_path):
        """Elimina un archivo de componente"""
        try:
            if file_path.exists():
                file_path.unlink()
                return True
        except Exception as e:
            print(f"❌ Error al eliminar archivo: {str(e)}")
        return False
        """Crea un nombre de archivo seguro eliminando/reemplazando caracteres problemáticos"""
        import re
        # Mantener caracteres alfanuméricos, espacios, guiones, puntos y paréntesis
        safe_name = re.sub(r'[<>:"/\\|?*]', '_', filename)
        # Limitar longitud si es necesario (Windows tiene límite de 260 caracteres total)
        if len(safe_name) > 200:
            name_part = safe_name.rsplit('.', 1)[0][:190]
            ext_part = safe_name.rsplit('.', 1)[1] if '.' in safe_name else ''
            safe_name = f"{name_part}.{ext_part}" if ext_part else name_part
        return safe_name
    
    def update_activity_config(self, activity_path, component, files_added):
        """Actualiza la configuración de la actividad"""
        config_file = activity_path / "activity-config.json"
        
        if config_file.exists():
            with open(config_file, 'r', encoding='utf-8') as f:
                config = json.load(f)
            
            # Actualizar estado del componente
            config["components"][component]["files"].extend([str(f) for f in files_added])
            config["components"][component]["status"] = "completed" if files_added else "pending"
            config["last_updated"] = datetime.now().isoformat()
            
            with open(config_file, 'w', encoding='utf-8') as f:
                json.dump(config, f, indent=2, ensure_ascii=False)

def interactive_class_session():
    """Sesión interactiva completa de gestión de clase"""
    print("=== GESTOR DE SESIÓN DE CLASE - BOOTCAMP AWS ===")
    print("Sistema completo: Crear → Estructurar → Poblar contenido\n")
    
    manager = ClassSessionManager()
    
    while True:  # Bucle principal para permitir reiniciar
        # Paso 1: Selección de módulo
        modules = manager.find_available_modules()
        if not modules:
            print("❌ No se encontraron módulos disponibles")
            return
        
        print("📚 Módulos disponibles:")
        for i, module in enumerate(modules, 1):
            print(f"  {i}. {module['display_name']}")
        print("  0. Salir del sistema")
        
        try:
            choice = input(f"\nSelecciona módulo (0-{len(modules)}): ").strip()
            if choice == "0":
                print("👋 Saliendo del sistema")
                return
            
            choice = int(choice) - 1
            if choice < 0 or choice >= len(modules):
                print("❌ Selección inválida")
                continue
        except ValueError:
            print("❌ Por favor ingresa un número válido")
            continue
        
        selected_module = modules[choice]
        print(f"\n✅ Módulo seleccionado: {selected_module['display_name']}")
        
        # Paso 2: Bucle de gestión de clase
        while True:
            # Crear o seleccionar clase
            existing_classes = manager.get_existing_classes(selected_module['path'])
            
            print(f"\n🎓 Opciones de clase en '{selected_module['display_name']}':")
            print("  1. Crear nueva clase")
            
            if existing_classes:
                print("  2. Usar clase existente")
                for i, cls in enumerate(existing_classes, 3):
                    print(f"  {i}. {cls['name']}")
                print("  ---")
                print("  🔧 Gestión de clases:")
                print("  97. ✏️ Renombrar clase")
                print("  98. 🗑️ Eliminar clase")
                print("  99. 📋 Ver detalles de clase")
            
            print("  0. ← Volver a selección de módulos")
            
            class_choice = input("\nSelecciona opción: ").strip()
            
            if class_choice == "0":
                break  # Volver al menú de módulos
            
            elif class_choice == "1":
                # Crear nueva clase
                while True:
                    class_base_name = input("\nNombre base de la nueva clase (0 para cancelar): ").strip()
                    if class_base_name == "0":
                        break
                    if not class_base_name:
                        print("❌ Nombre de clase requerido")
                        continue
                    
                    # Agregar fecha y hora de creación
                    from datetime import datetime
                    timestamp = datetime.now().strftime("%d-%m-%Y %H:%M")
                    class_name = f"{class_base_name} [{timestamp}]"
                    
                    class_path = selected_module['path'] / class_name
                    
                    print(f"\n🔧 Creando clase: {class_name}")
                    created_items = manager.create_class_base_structure(class_path)
                    print(f"✅ Estructura base creada: {len(created_items)} elementos")
                    break
                
                if class_base_name == "0":
                    continue  # Volver al menú de clase
            
            elif class_choice in [str(i) for i in range(3, 3 + len(existing_classes))]:
                # Seleccionar clase existente
                try:
                    cls_idx = int(class_choice) - 3
                    if 0 <= cls_idx < len(existing_classes):
                        class_path = existing_classes[cls_idx]['path']
                        print(f"\n✅ Clase seleccionada: {class_path.name}")
                        
                        # Mostrar estado detallado inmediatamente
                        show_detailed_class_status(class_path)
                    else:
                        print("❌ Selección inválida")
                        continue
                except (ValueError, IndexError):
                    print("❌ Selección inválida")
                    continue
            
            elif class_choice == "97" and existing_classes:
                # Renombrar clase
                manage_class_rename(manager, selected_module['path'], existing_classes)
                continue  # Volver al menú de clases
            
            elif class_choice == "98" and existing_classes:
                # Eliminar clase
                manage_class_delete(manager, selected_module['path'], existing_classes)
                continue  # Volver al menú de clases
            
            elif class_choice == "99" and existing_classes:
                # Ver detalles de clase
                manage_class_details(manager, existing_classes)
                continue  # Volver al menú de clases
            
            else:
                print("❌ Opción inválida")
                continue
            
            # Paso 3: Bucle principal de gestión de contenido (solo si se seleccionó una clase válida)
            if 'class_path' in locals() and class_path is not None:
                while True:
                    print(f"\n🎯 ¿Qué deseas hacer en la clase '{class_path.name}'?")
                    print("  1. 📁 Explorar contenido y archivos de la clase")
                    print("  2. ➕ Agregar contenido de la clase")
                    print("  3. 🎯 Crear una actividad")  
                    print("  4. 🧪 Crear un laboratorio")
                    print("  5. 📊 Ver estado detallado de la clase")
                    print("  0. ← Volver a selección de clases")
                    
                    action = input("\nSelecciona opción (0-5): ").strip()
                    
                    if action == "0":
                        break  # Volver al menú de clases
                    
                    elif action == "1":
                        # Explorar contenido y archivos
                        explore_class_content(manager, class_path)
                        
                    elif action == "2":
                        # Agregar contenido general
                        if not manage_content_addition(manager, class_path):
                            continue  # Usuario canceló, volver al menú principal
                    
                    elif action in ["3", "4"]:
                        # Crear actividad o laboratorio
                        if not manage_activity_creation(manager, class_path, action):
                            continue  # Usuario canceló, volver al menú principal
                    
                    elif action == "5":
                        # Ver estado detallado de la clase
                        show_detailed_class_status(class_path)
                    
                    else:
                        print("❌ Opción inválida")

def manage_content_addition(manager, class_path):
    """Maneja la adición de contenido con navegación hacia atrás"""
    content_path = class_path / "contenido"
    content_path.mkdir(exist_ok=True)
    
    while True:
        print(f"\n📚 Agregar contenido a: {content_path.name}")
        print("  1. Subir archivo existente")
        print("  2. Crear archivo con texto")
        print("  0. ← Cancelar y volver")
        
        content_choice = input("Selecciona opción (0-2): ").strip()
        
        if content_choice == "0":
            return True  # Cancelar operación
        
        elif content_choice == "1":
            file_path = manager.browse_for_file("contenido de clase")
            if file_path:
                manager.add_content_file(content_path, "content", source_path=file_path)
                return True  # Operación completada
            # Si browse_for_file devuelve None, continuar el bucle
        
        elif content_choice == "2":
            while True:
                file_name = input("\nNombre del archivo (sin extensión, 0 para cancelar): ").strip()
                if file_name == "0":
                    break
                if not file_name:
                    print("❌ Nombre de archivo requerido")
                    continue
                
                print("Introduce el contenido (termina con una línea que contenga solo 'END'):")
                lines = []
                while True:
                    line = input()
                    if line.strip() == "END":
                        break
                    lines.append(line)
                content = "\n".join(lines)
                manager.add_content_file(content_path, "content", file_name=file_name, content=content)
                return True
            
            if file_name == "0":
                continue  # Volver al menú de contenido
        
        else:
            print("❌ Opción inválida")

def manage_activity_creation(manager, class_path, action):
    """Maneja la creación de actividades con navegación hacia atrás"""
    section_name = "actividades" if action == "2" else "laboratorio"
    section_path = class_path / section_name
    section_path.mkdir(exist_ok=True)
    
    while True:
        activity_name = input(f"\nNombre de la {section_name[:-1]} (0 para cancelar): ").strip()
        if activity_name == "0":
            return True  # Cancelar
        if not activity_name:
            print("❌ Nombre requerido")
            continue
        break
    
    # Seleccionar tipo
    types = manager.main_sections[section_name]["types"]
    while True:
        print(f"\nTipos disponibles para '{activity_name}':")
        for i, t in enumerate(types, 1):
            print(f"  {i}. {t}")
        print("  0. ← Cancelar")
        
        try:
            type_input = input(f"Selecciona tipo (0-{len(types)}): ").strip()
            if type_input == "0":
                return True  # Cancelar
            
            type_choice = int(type_input) - 1
            if 0 <= type_choice < len(types):
                activity_type = types[type_choice]
                break
            else:
                print("❌ Selección inválida")
        except ValueError:
            print("❌ Por favor ingresa un número válido")
    
    # Crear estructura de actividad
    activity_path = section_path / activity_name
    created_items, config = manager.create_activity_structure(activity_path, activity_name, activity_type)
    print(f"✅ {section_name[:-1].title()} '{activity_name}' creada: {len(created_items)} elementos")
    
    # Poblar componentes de la actividad
    while True:
        # Contar archivos en cada componente
        file_counts = manager.count_component_files(activity_path)
        
        print(f"\n📝 Componentes de '{activity_name}':")
        print(f"  1. Enunciado ({file_counts['enunciado']}) {'✅' if file_counts['enunciado'] > 0 else '❌'}")
        print(f"  2. Imágenes de apoyo ({file_counts['imagenes']}) {'🖼️' if file_counts['imagenes'] > 0 else '📷'}")
        print(f"  3. Contenido/documentación ({file_counts['contenido']}) {'📄' if file_counts['contenido'] > 0 else '📝'}")
        print("  4. 🔧 Gestionar archivos existentes")
        print("  0. ← Terminar y volver")
        
        comp_choice = input("Selecciona componente (0-4): ").strip()
        
        if comp_choice == "0":
            return True  # Terminar actividad
        
        elif comp_choice == "1":
            # Enunciado
            if not manage_enunciado_creation(manager, activity_path, activity_name, activity_type):
                continue  # Usuario canceló, volver al menú de componentes
        
        elif comp_choice == "2":
            # Imágenes
            if not manage_image_addition(manager, activity_path):
                continue  # Usuario canceló
        
        elif comp_choice == "3":
            # Contenido adicional
            if not manage_additional_content(manager, activity_path):
                continue  # Usuario canceló
        
        elif comp_choice == "4":
            # Gestionar archivos existentes
            if not manage_existing_files(manager, activity_path, activity_name, file_counts):
                continue  # Usuario canceló
        
        else:
            print("❌ Opción inválida")

def manage_enunciado_creation(manager, activity_path, activity_name, activity_type):
    """Maneja la creación del enunciado con opción de cancelar"""
    enunciado_path = activity_path / "enunciado"
    
    while True:
        print(f"\n📋 Crear enunciado para '{activity_name}'")
        print("Opciones para el enunciado:")
        print("  1. Escribir texto del enunciado")
        print("  2. Subir archivo con el enunciado")
        print("  0. ← Cancelar")
        
        choice = input("Selecciona opción (0-2): ").strip()
        
        if choice == "0":
            print("❌ Creación de enunciado cancelada")
            return False
        
        elif choice == "1":
            # Crear enunciado escribiendo texto
            print(f"\n✍️ Escribir enunciado para '{activity_name}'")
            print("Describe qué debe hacer o realizar el estudiante:")
            print("(Termina con una línea que contenga solo 'END', o escribe 'CANCEL' para cancelar)")
            
            lines = []
            while True:
                line = input()
                if line.strip() == "END":
                    break
                elif line.strip() == "CANCEL":
                    break  # Volver al menú de opciones
                lines.append(line)
            
            if line.strip() == "CANCEL":
                continue  # Volver al menú de opciones
            
            if not lines:
                print("❌ Enunciado vacío")
                continue
            
            enunciado_content = f"""# Enunciado: {activity_name}

**Tipo**: {activity_type}  
**Fecha**: {datetime.now().strftime("%Y-%m-%d")}

## Descripción de la actividad

{chr(10).join(lines)}

## Entregables esperados

*[Especificar qué debe entregar el estudiante]*

## Criterios de evaluación

*[Definir cómo se evaluará la actividad]*

---
*Generado automáticamente*
"""
            files_added = manager.add_content_file(enunciado_path, "enunciado", 
                                                 file_name="enunciado.md", 
                                                 content=enunciado_content)
            manager.update_activity_config(activity_path, "enunciado", files_added)
            return True
        
        elif choice == "2":
            # Subir archivo con enunciado
            print(f"\n📎 Subir archivo de enunciado para '{activity_name}'")
            file_path = manager.browse_for_file("archivo de enunciado")
            
            if file_path:
                # Verificar que el archivo subido existe y es válido
                try:
                    # Usar el mismo procesamiento de rutas que add_content_file
                    cleaned_path = file_path.strip().strip('"').strip("'")
                    source_file = Path(cleaned_path)
                    
                    # Si no es absoluta, convertir a absoluta
                    if not source_file.is_absolute():
                        source_file = Path.cwd() / source_file
                    
                    source_file = source_file.resolve()
                    
                    print(f"🔍 Validando archivo: {source_file}")
                    
                    if source_file.exists() and source_file.is_file():
                        files_added = manager.add_content_file(enunciado_path, "enunciado", source_path=file_path)
                        if files_added:
                            manager.update_activity_config(activity_path, "enunciado", files_added)
                            
                            # Opcionalmente, crear un archivo adicional con metadata
                            metadata_content = f"""# Metadata del Enunciado

**Actividad**: {activity_name}  
**Tipo**: {activity_type}  
**Fecha**: {datetime.now().strftime("%Y-%m-%d")}  
**Archivo original**: {source_file.name}

## Información adicional

*[Agregar cualquier contexto adicional sobre el enunciado]*

---
*Metadata generada automáticamente*
"""
                            manager.add_content_file(enunciado_path, "metadata", 
                                                   file_name="metadata.md", 
                                                   content=metadata_content)
                            
                            print(f"✅ Enunciado subido exitosamente: {source_file.name}")
                            return True
                        else:
                            print("❌ Error al subir el archivo")
                            continue
                    else:
                        print("❌ El archivo especificado no existe o no es válido")
                        continue
                except Exception as e:
                    print(f"❌ Error procesando el archivo: {str(e)}")
                    continue
            else:
                continue  # Usuario canceló la selección de archivo, volver al menú
        
        else:
            print("❌ Opción inválida")
    return True

def manage_image_addition(manager, activity_path):
    """Maneja la adición de imágenes con opción de cancelar"""
    imagenes_path = activity_path / "imagenes"
    
    while True:
        print(f"\n🖼️ Añadir imagen de apoyo")
        print("  1. Buscar archivo de imagen")
        print("  0. ← Cancelar")
        
        choice = input("Selecciona opción (0-1): ").strip()
        
        if choice == "0":
            return True  # Cancelar
        elif choice == "1":
            file_path = manager.browse_for_file("imagen de apoyo")
            if file_path:
                files_added = manager.add_content_file(imagenes_path, "imagen", source_path=file_path)
                manager.update_activity_config(activity_path, "imagenes", files_added)
                return True
            # Si no se seleccionó archivo, continuar el bucle
        else:
            print("❌ Opción inválida")

def manage_additional_content(manager, activity_path):
    """Maneja contenido adicional con opciones de cancelar"""
    contenido_path = activity_path / "contenido"
    
    while True:
        print(f"\n📄 Añadir contenido/documentación adicional")
        print("  1. Subir archivo")
        print("  2. Crear documento")
        print("  0. ← Cancelar")
        
        sub_choice = input("Selecciona opción (0-2): ").strip()
        
        if sub_choice == "0":
            return True  # Cancelar
        
        elif sub_choice == "1":
            file_path = manager.browse_for_file("archivo de contenido")
            if file_path:
                files_added = manager.add_content_file(contenido_path, "contenido", source_path=file_path)
                manager.update_activity_config(activity_path, "contenido", files_added)
                return True
            # Si no se seleccionó archivo, continuar el bucle
        
        elif sub_choice == "2":
            while True:
                file_name = input("\nNombre del documento (0 para cancelar): ").strip()
                if file_name == "0":
                    break
                if not file_name:
                    print("❌ Nombre de documento requerido")
                    continue
                
                print("Contenido del documento (termina con 'END' o 'CANCEL' para cancelar):")
                lines = []
                while True:
                    line = input()
                    if line.strip() == "END":
                        break
                    elif line.strip() == "CANCEL":
                        print("❌ Creación cancelada")
                        return False
                    lines.append(line)
                
                if lines:
                    content = "\n".join(lines)
                    files_added = manager.add_content_file(contenido_path, "contenido", 
                                                         file_name=file_name, content=content)
                    manager.update_activity_config(activity_path, "contenido", files_added)
                    return True
                else:
                    print("❌ Documento vacío")
            
            if file_name == "0":
                continue  # Volver al menú de contenido adicional
        
        else:
            print("❌ Opción inválida")

def show_detailed_class_status(class_path):
    """Muestra el estado detallado de la clase al ser seleccionada"""
    print(f"\n" + "="*60)
    print(f"📊 ESTADO DETALLADO DE LA CLASE")
    print(f"   '{class_path.name}'")
    print("="*60)
    
    # Información general
    import os
    from datetime import datetime
    
    try:
        # Fechas de la clase
        created_time = os.path.getctime(class_path)
        modified_time = os.path.getmtime(class_path)
        print(f"📅 Creada: {datetime.fromtimestamp(created_time).strftime('%d-%m-%Y %H:%M')}")
        print(f"🕒 Modificada: {datetime.fromtimestamp(modified_time).strftime('%d-%m-%Y %H:%M')}")
    except:
        pass
    
    print(f"📂 Ubicación: {class_path}")
    
    # Análisis por secciones
    sections_data = {}
    total_files = 0
    total_size = 0
    
    for section in ["contenido", "actividades", "laboratorio"]:
        section_path = class_path / section
        section_data = {
            'exists': section_path.exists(),
            'directories': 0,
            'files': 0,
            'size': 0,
            'items': []
        }
        
        if section_path.exists():
            # Contar archivos y directorios recursivamente
            all_items = list(section_path.rglob('*'))
            section_data['files'] = sum(1 for item in all_items if item.is_file())
            section_data['directories'] = sum(1 for item in all_items if item.is_dir())
            
            # Calcular tamaño
            for item in all_items:
                if item.is_file():
                    try:
                        size = item.stat().st_size
                        section_data['size'] += size
                        total_size += size
                    except:
                        pass
            
            total_files += section_data['files']
            
            # Para actividades y laboratorios, obtener detalles específicos
            if section in ['actividades', 'laboratorio']:
                direct_items = [item for item in section_path.iterdir() if item.is_dir()]
                for item in direct_items:
                    item_info = {
                        'name': item.name,
                        'type': 'unknown',
                        'status': '🔄',
                        'files': 0,
                        'size': 0
                    }
                    
                    # Buscar configuración
                    config_file = item / "activity-config.json"
                    if config_file.exists():
                        try:
                            import json
                            with open(config_file, 'r', encoding='utf-8') as f:
                                config = json.load(f)
                            item_info['type'] = config.get('type', 'unknown')
                            if any(c.get("status") == "completed" for c in config.get("components", {}).values()):
                                item_info['status'] = '✅'
                        except:
                            pass
                    
                    # Contar archivos del item
                    item_files = list(item.rglob('*'))
                    item_info['files'] = sum(1 for f in item_files if f.is_file())
                    item_info['size'] = sum(f.stat().st_size for f in item_files if f.is_file() and f.exists())
                    
                    section_data['items'].append(item_info)
        
        sections_data[section] = section_data
    
    # Mostrar resumen por sección
    print(f"\n📋 RESUMEN POR SECCIONES:")
    
    for section, data in sections_data.items():
        section_name = section.upper()
        if data['exists']:
            size_kb = data['size'] / 1024
            size_mb = size_kb / 1024
            size_str = f"{size_kb:.1f} KB" if size_mb < 1 else f"{size_mb:.2f} MB"
            
            print(f"\n📁 {section_name}")
            print(f"   📄 Archivos: {data['files']}")
            print(f"   📂 Directorios: {data['directories']}")
            print(f"   💾 Tamaño: {size_str}")
            
            # Mostrar items específicos para actividades y laboratorios
            if section in ['actividades', 'laboratorio'] and data['items']:
                print(f"   📋 Elementos:")
                for item in data['items'][:10]:  # Máximo 10 items
                    item_size = item['size'] / 1024
                    item_size_str = f"{item_size:.1f} KB" if item_size >= 1 else f"{item['size']} B"
                    print(f"      {item['status']} {item['name']} ({item['type']}) - {item['files']} archivos, {item_size_str}")
                
                if len(data['items']) > 10:
                    print(f"      ... y {len(data['items']) - 10} elementos más")
            
            # Para contenido, mostrar archivos directos
            elif section == 'contenido' and data['files'] > 0:
                content_files = [f for f in section_path.rglob('*') if f.is_file()][:5]
                if content_files:
                    print(f"   📄 Archivos principales:")
                    for f in content_files:
                        try:
                            f_size = f.stat().st_size / 1024
                            f_size_str = f"{f_size:.1f} KB" if f_size >= 1 else f"{f.stat().st_size} B"
                            print(f"      📄 {f.name} ({f_size_str})")
                        except:
                            print(f"      📄 {f.name}")
                
                if len([f for f in section_path.rglob('*') if f.is_file()]) > 5:
                    remaining = len([f for f in section_path.rglob('*') if f.is_file()]) - 5
                    print(f"      ... y {remaining} archivos más")
        else:
            print(f"\n📁 {section_name}: ❌ No existe")
    
    # Resumen total
    total_size_mb = total_size / (1024*1024)
    print(f"\n" + "-"*60)
    print(f"📈 RESUMEN TOTAL:")
    print(f"   📄 Total archivos: {total_files}")
    print(f"   💾 Tamaño total: {total_size_mb:.2f} MB")
    
    if total_files == 0:
        print(f"   ⚠️  Esta clase está vacía")
    elif total_files < 5:
        print(f"   ℹ️  Clase con poco contenido")
    else:
        print(f"   ✅ Clase con buen contenido")
    
    print("-"*60)

def show_class_status(class_path):
    """Muestra el estado de la clase"""
    print(f"\n📊 Estado de la clase '{class_path.name}':")
    
    for section in ["contenido", "actividades", "laboratorio"]:
        section_path = class_path / section
        if section_path.exists():
            items = list(section_path.iterdir())
            print(f"  📁 {section}: {len(items)} elementos")
            
            for item in items:
                if item.is_dir():
                    config_file = item / "activity-config.json"
                    if config_file.exists():
                        with open(config_file, 'r', encoding='utf-8') as f:
                            config = json.load(f)
                        status = "✅" if any(c["status"] == "completed" for c in config["components"].values()) else "🔄"
                        print(f"    {status} {item.name} ({config['type']})")
    
    input("\n📋 Presiona Enter para continuar...")

def manage_existing_files(manager, activity_path, activity_name, file_counts):
    """Gestiona archivos existentes en una actividad"""
    while True:
        print(f"\n🔧 Gestionar archivos de '{activity_name}':")
        
        # Mostrar componentes con archivos
        components_with_files = []
        if file_counts['enunciado'] > 0:
            components_with_files.append(('enunciado', 'Enunciado', file_counts['enunciado']))
        if file_counts['imagenes'] > 0:
            components_with_files.append(('imagenes', 'Imágenes de apoyo', file_counts['imagenes']))
        if file_counts['contenido'] > 0:
            components_with_files.append(('contenido', 'Contenido/documentación', file_counts['contenido']))
        
        if not components_with_files:
            print("  ℹ️  No hay archivos para gestionar")
            input("📋 Presiona Enter para continuar...")
            return True
        
        # Mostrar opciones
        for i, (comp_key, comp_name, count) in enumerate(components_with_files, 1):
            print(f"  {i}. {comp_name} ({count} archivo{'s' if count != 1 else ''})")
        print("  0. ← Volver")
        
        choice = input("Selecciona componente a gestionar (0-{}): ".format(len(components_with_files))).strip()
        
        if choice == "0":
            return True
        
        try:
            choice_idx = int(choice) - 1
            if 0 <= choice_idx < len(components_with_files):
                comp_key, comp_name, count = components_with_files[choice_idx]
                if not manage_component_files(manager, activity_path, comp_key, comp_name):
                    continue  # Usuario canceló
                # Actualizar contadores después de la gestión
                file_counts.update(manager.count_component_files(activity_path))
            else:
                print("❌ Opción inválida")
        except ValueError:
            print("❌ Opción inválida")

def manage_component_files(manager, activity_path, component_key, component_name):
    """Gestiona archivos de un componente específico"""
    while True:
        files = manager.list_component_files(activity_path, component_key)
        
        if not files:
            print(f"  ℹ️  No hay archivos en {component_name}")
            return True
        
        print(f"\n📁 Archivos en {component_name}:")
        for i, file_path in enumerate(files, 1):
            size_kb = file_path.stat().st_size / 1024
            print(f"  {i}. {file_path.name} ({size_kb:.1f} KB)")
        print("  0. ← Volver")
        
        choice = input(f"Selecciona archivo a gestionar (0-{len(files)}): ").strip()
        
        if choice == "0":
            return True
        
        try:
            choice_idx = int(choice) - 1
            if 0 <= choice_idx < len(files):
                file_path = files[choice_idx]
                if not manage_single_file(manager, file_path):
                    continue  # Usuario canceló o archivo eliminado
            else:
                print("❌ Opción inválida")
        except ValueError:
            print("❌ Opción inválida")

def manage_single_file(manager, file_path):
    """Gestiona un archivo individual"""
    while True:
        print(f"\n📄 Gestionar: {file_path.name}")
        print("  1. 👁️  Ver información del archivo")
        print("  2. 📝 Abrir en explorador de archivos")
        print("  3. 🗑️  Eliminar archivo")
        print("  0. ← Volver")
        
        choice = input("Selecciona acción (0-3): ").strip()
        
        if choice == "0":
            return True
        
        elif choice == "1":
            # Ver información
            try:
                stat = file_path.stat()
                size_bytes = stat.st_size
                size_kb = size_bytes / 1024
                size_mb = size_kb / 1024
                
                from datetime import datetime
                modified_time = datetime.fromtimestamp(stat.st_mtime)
                
                print(f"\n📊 Información del archivo:")
                print(f"  📁 Nombre: {file_path.name}")
                print(f"  📏 Tamaño: {size_bytes} bytes ({size_kb:.1f} KB)")
                if size_mb >= 1:
                    print(f"          {size_mb:.2f} MB")
                print(f"  📅 Modificado: {modified_time.strftime('%Y-%m-%d %H:%M:%S')}")
                print(f"  📂 Ubicación: {file_path.parent}")
                print(f"  🔗 Ruta completa: {file_path}")
                
                input("\n📋 Presiona Enter para continuar...")
                
            except Exception as e:
                print(f"❌ Error obteniendo información: {str(e)}")
        
        elif choice == "2":
            # Abrir en explorador
            import subprocess
            import sys
            try:
                if sys.platform == "win32":
                    subprocess.run(["explorer", "/select,", str(file_path)], check=True)
                    print("✅ Archivo abierto en explorador")
                else:
                    print("💡 Ruta del archivo copiada al portapapeles (funcionalidad no disponible en este sistema)")
                    print(f"   {file_path}")
            except Exception as e:
                print(f"❌ Error abriendo explorador: {str(e)}")
                print(f"💡 Ruta manual: {file_path}")
        
        elif choice == "3":
            # Eliminar archivo
            print(f"\n⚠️  ¿Estás seguro de que quieres eliminar '{file_path.name}'?")
            print("  Esta acción NO se puede deshacer")
            confirm = input("  Escribe 'ELIMINAR' para confirmar: ").strip()
            
            if confirm == "ELIMINAR":
                if manager.delete_component_file(file_path):
                    print(f"✅ Archivo '{file_path.name}' eliminado exitosamente")
                    return False  # Archivo eliminado, volver al listado
                else:
                    print("❌ No se pudo eliminar el archivo")
            else:
                print("❌ Eliminación cancelada")
        
        else:
            print("❌ Opción inválida")

def manage_class_rename(manager, module_path, existing_classes):
    """Gestiona el renombrado de clases"""
    if not existing_classes:
        print("ℹ️  No hay clases para renombrar")
        return True
    
    print("\n✏️ Renombrar clase:")
    for i, cls in enumerate(existing_classes, 1):
        print(f"  {i}. {cls['name']}")
    print("  0. ← Cancelar")
    
    choice = input("Selecciona clase a renombrar (0-{}): ".format(len(existing_classes))).strip()
    
    if choice == "0":
        return True
    
    try:
        cls_idx = int(choice) - 1
        if 0 <= cls_idx < len(existing_classes):
            old_class = existing_classes[cls_idx]
            old_name = old_class['name']
            old_path = old_class['path']
            
            print(f"\n📝 Clase actual: {old_name}")
            new_base_name = input("Nuevo nombre base (0 para cancelar): ").strip()
            
            if new_base_name == "0":
                return True
            
            if not new_base_name:
                print("❌ Nombre requerido")
                return False
            
            # Agregar timestamp al nuevo nombre
            from datetime import datetime
            timestamp = datetime.now().strftime("%d-%m-%Y %H:%M")
            new_name = f"{new_base_name} [{timestamp}]"
            new_path = module_path / new_name
            
            if new_path.exists():
                print(f"❌ Ya existe una clase con nombre similar")
                return False
            
            # Confirmar el cambio
            print(f"\n📋 Cambio propuesto:")
            print(f"  De: {old_name}")
            print(f"  A:  {new_name}")
            confirm = input("\n¿Confirmar renombrado? (s/N): ").strip().lower()
            
            if confirm == 's':
                try:
                    old_path.rename(new_path)
                    print(f"✅ Clase renombrada exitosamente")
                    print(f"   {old_name} → {new_name}")
                    return True
                except Exception as e:
                    print(f"❌ Error renombrando clase: {str(e)}")
                    return False
            else:
                print("❌ Renombrado cancelado")
                return True
        else:
            print("❌ Selección inválida")
            return False
    except ValueError:
        print("❌ Selección inválida")
        return False

def manage_class_delete(manager, module_path, existing_classes):
    """Gestiona la eliminación de clases"""
    if not existing_classes:
        print("ℹ️  No hay clases para eliminar")
        return True
    
    print("\n🗑️ Eliminar clase:")
    for i, cls in enumerate(existing_classes, 1):
        print(f"  {i}. {cls['name']}")
    print("  0. ← Cancelar")
    
    choice = input("Selecciona clase a eliminar (0-{}): ".format(len(existing_classes))).strip()
    
    if choice == "0":
        return True
    
    try:
        cls_idx = int(choice) - 1
        if 0 <= cls_idx < len(existing_classes):
            class_to_delete = existing_classes[cls_idx]
            class_name = class_to_delete['name']
            class_path = class_to_delete['path']
            
            # Mostrar información de la clase
            total_files = sum(1 for _ in class_path.rglob('*') if _.is_file())
            total_dirs = sum(1 for _ in class_path.rglob('*') if _.is_dir())
            
            print(f"\n⚠️  ELIMINAR CLASE: {class_name}")
            print(f"   📁 Directorios: {total_dirs}")
            print(f"   📄 Archivos: {total_files}")
            print(f"   📍 Ubicación: {class_path}")
            print("\n   🚨 ESTA ACCIÓN NO SE PUEDE DESHACER 🚨")
            
            # Triple confirmación para eliminación
            print(f"\n🔐 Confirmación requerida:")
            print(f"   Escribe exactamente: ELIMINAR {class_name}")
            confirm = input("   Confirmación: ").strip()
            
            expected_confirm = f"ELIMINAR {class_name}"
            if confirm == expected_confirm:
                try:
                    import shutil
                    import stat
                    
                    # Función para manejar errores de permisos
                    def handle_remove_readonly(func, path, exc):
                        """Maneja archivos de solo lectura durante la eliminación"""
                        if exc[1].errno == 13:  # Permission denied
                            import os
                            os.chmod(path, stat.S_IWRITE)
                            func(path)
                        else:
                            raise
                    
                    print(f"🗑️ Eliminando clase...")
                    
                    # Intentar eliminación con manejo de archivos de solo lectura
                    try:
                        shutil.rmtree(class_path, onerror=handle_remove_readonly)
                        print(f"✅ Clase '{class_name}' eliminada exitosamente")
                        return True
                    except PermissionError as e:
                        print(f"❌ Error de permisos: {str(e)}")
                        print("💡 Intentando método alternativo...")
                        
                        # Método alternativo: cambiar permisos recursivamente
                        import os
                        try:
                            for root, dirs, files in os.walk(class_path):
                                # Cambiar permisos de archivos
                                for file in files:
                                    file_path = os.path.join(root, file)
                                    try:
                                        os.chmod(file_path, stat.S_IWRITE)
                                    except:
                                        pass
                                
                                # Cambiar permisos de directorios
                                for dir in dirs:
                                    dir_path = os.path.join(root, dir)
                                    try:
                                        os.chmod(dir_path, stat.S_IWRITE)
                                    except:
                                        pass
                            
                            # Intentar eliminación nuevamente
                            shutil.rmtree(class_path, onerror=handle_remove_readonly)
                            print(f"✅ Clase '{class_name}' eliminada exitosamente (método alternativo)")
                            return True
                            
                        except Exception as e2:
                            print(f"❌ Error en método alternativo: {str(e2)}")
                            print("💡 Posibles soluciones:")
                            print("   - Cierra cualquier archivo abierto de esta clase")
                            print("   - Ejecuta como administrador")
                            print("   - Elimina manualmente desde el explorador")
                            print(f"   📂 Ubicación: {class_path}")
                            return False
                    
                except Exception as e:
                    print(f"❌ Error eliminando clase: {str(e)}")
                    print("💡 Información de diagnóstico:")
                    print(f"   📂 Ruta: {class_path}")
                    print(f"   📁 Existe: {class_path.exists()}")
                    
                    if class_path.exists():
                        try:
                            import os
                            # Verificar permisos
                            access_read = os.access(class_path, os.R_OK)
                            access_write = os.access(class_path, os.W_OK)
                            access_exec = os.access(class_path, os.X_OK)
                            
                            print(f"   🔐 Permisos - Lectura: {access_read}, Escritura: {access_write}, Ejecución: {access_exec}")
                            
                            # Listar primeros archivos problemáticos
                            problematic_files = []
                            for root, dirs, files in os.walk(class_path):
                                for file in files[:3]:  # Solo primeros 3
                                    file_path = os.path.join(root, file)
                                    if not os.access(file_path, os.W_OK):
                                        problematic_files.append(file_path)
                            
                            if problematic_files:
                                print("   📄 Archivos con problemas de permisos:")
                                for pf in problematic_files[:3]:
                                    print(f"      - {pf}")
                        except:
                            pass
                    
                    return False
            else:
                print("❌ Confirmación incorrecta. Eliminación cancelada.")
                return True
        else:
            print("❌ Selección inválida")
            return False
    except ValueError:
        print("❌ Selección inválida")
        return False

def manage_class_details(manager, existing_classes):
    """Muestra detalles de las clases"""
    if not existing_classes:
        print("ℹ️  No hay clases disponibles")
        return True
    
    print("\n📋 Ver detalles de clase:")
    for i, cls in enumerate(existing_classes, 1):
        print(f"  {i}. {cls['name']}")
    print("  0. ← Volver")
    
    choice = input("Selecciona clase (0-{}): ".format(len(existing_classes))).strip()
    
    if choice == "0":
        return True
    
    try:
        cls_idx = int(choice) - 1
        if 0 <= cls_idx < len(existing_classes):
            class_info = existing_classes[cls_idx]
            class_name = class_info['name']
            class_path = class_info['path']
            
            print(f"\n📊 Detalles de '{class_name}':")
            print(f"📍 Ubicación: {class_path}")
            
            # Analizar contenido
            sections = ['contenido', 'actividades', 'laboratorio']
            total_files = 0
            total_size = 0
            
            for section in sections:
                section_path = class_path / section
                if section_path.exists():
                    files = list(section_path.rglob('*'))
                    files_count = sum(1 for f in files if f.is_file())
                    dirs_count = sum(1 for f in files if f.is_dir())
                    
                    section_size = 0
                    for f in files:
                        if f.is_file():
                            try:
                                section_size += f.stat().st_size
                            except:
                                pass
                    
                    total_files += files_count
                    total_size += section_size
                    
                    print(f"📁 {section.title()}:")
                    print(f"   📄 Archivos: {files_count}")
                    print(f"   📂 Directorios: {dirs_count}")
                    print(f"   💾 Tamaño: {section_size / 1024:.1f} KB")
                    
                    # Mostrar actividades/laboratorios específicos
                    if section in ['actividades', 'laboratorio'] and dirs_count > 0:
                        activities = [d for d in section_path.iterdir() if d.is_dir()]
                        for act in sorted(activities)[:5]:  # Mostrar máximo 5
                            config_file = act / 'activity-config.json'
                            if config_file.exists():
                                try:
                                    import json
                                    with open(config_file, 'r', encoding='utf-8') as f:
                                        config = json.load(f)
                                    status = "✅" if any(c.get("status") == "completed" for c in config.get("components", {}).values()) else "🔄"
                                    print(f"      {status} {act.name} ({config.get('type', 'unknown')})")
                                except:
                                    print(f"      📁 {act.name}")
                        
                        if len(activities) > 5:
                            print(f"      ... y {len(activities) - 5} más")
            
            print(f"\n📈 Resumen total:")
            print(f"   📄 Archivos: {total_files}")
            print(f"   💾 Tamaño total: {total_size / 1024:.1f} KB ({total_size / (1024*1024):.2f} MB)")
            
            # Información de fechas
            try:
                import os
                from datetime import datetime
                created_time = os.path.getctime(class_path)
                modified_time = os.path.getmtime(class_path)
                
                print(f"   📅 Creado: {datetime.fromtimestamp(created_time).strftime('%d-%m-%Y %H:%M')}")
                print(f"   🕒 Modificado: {datetime.fromtimestamp(modified_time).strftime('%d-%m-%Y %H:%M')}")
            except:
                pass
            
            input("\n📋 Presiona Enter para continuar...")
            return True
        else:
            print("❌ Selección inválida")
            return False
    except ValueError:
        print("❌ Selección inválida")
        return False

def explore_class_content(manager, class_path):
    """Explora interactivamente el contenido de una clase"""
    while True:
        print(f"\n📁 EXPLORADOR DE CONTENIDO - {class_path.name}")
        print("="*60)
        
        # Mostrar estructura principal
        sections = []
        for section_name in ["contenido", "actividades", "laboratorio"]:
            section_path = class_path / section_name
            if section_path.exists():
                files_count = sum(1 for f in section_path.rglob('*') if f.is_file())
                dirs_count = sum(1 for f in section_path.rglob('*') if f.is_dir())
                sections.append((section_name, section_path, files_count, dirs_count))
        
        if not sections:
            print("  ⚠️  Esta clase no tiene contenido creado aún")
            print("  💡 Usa las opciones de creación para agregar contenido")
            input("\n📋 Presiona Enter para continuar...")
            return
        
        # Mostrar opciones
        for i, (section_name, section_path, files, dirs) in enumerate(sections, 1):
            icon = {"contenido": "📄", "actividades": "🎯", "laboratorio": "🧪"}
            print(f"  {i}. {icon.get(section_name, '📁')} {section_name.title()} ({files} archivos, {dirs} directorios)")
        
        print("  ---")
        print("  97. 📊 Resumen completo")
        print("  98. 🗂️ Exportar estructura a archivo")
        print("  0. ← Volver")
        
        choice = input(f"\nSelecciona sección a explorar (0-{len(sections)}, 97-98): ").strip()
        
        if choice == "0":
            return
        
        elif choice == "97":
            # Resumen completo
            show_complete_class_summary(class_path)
        
        elif choice == "98":
            # Exportar estructura
            export_class_structure(class_path)
        
        else:
            try:
                choice_idx = int(choice) - 1
                if 0 <= choice_idx < len(sections):
                    section_name, section_path, files, dirs = sections[choice_idx]
                    explore_section_content(section_name, section_path)
                else:
                    print("❌ Opción inválida")
            except ValueError:
                print("❌ Opción inválida")

def explore_section_content(section_name, section_path):
    """Explora el contenido de una sección específica"""
    while True:
        print(f"\n📂 SECCIÓN: {section_name.upper()}")
        print(f"📍 {section_path}")
        print("-"*50)
        
        # Listar elementos
        items = []
        if section_path.exists():
            # Archivos directos en la sección
            direct_files = [f for f in section_path.iterdir() if f.is_file()]
            for f in direct_files:
                items.append(('file', f.name, f, f.stat().st_size))
            
            # Directorios (actividades/laboratorios)
            direct_dirs = [d for d in section_path.iterdir() if d.is_dir()]
            for d in direct_dirs:
                files_in_dir = sum(1 for f in d.rglob('*') if f.is_file())
                items.append(('dir', d.name, d, files_in_dir))
        
        if not items:
            print("  📭 Esta sección está vacía")
            input("\n📋 Presiona Enter para volver...")
            return
        
        # Mostrar items
        for i, (item_type, name, path, extra_info) in enumerate(items, 1):
            if item_type == 'file':
                size_kb = extra_info / 1024
                size_str = f"{size_kb:.1f} KB" if size_kb >= 1 else f"{extra_info} B"
                print(f"  {i}. 📄 {name} ({size_str})")
            else:  # directory
                file_count = extra_info
                print(f"  {i}. 📁 {name} ({file_count} archivos)")
        
        print("  ---")
        print("  97. 🔍 Ver todos los archivos (recursivo)")
        print("  98. 📊 Estadísticas de la sección")
        print("  0. ← Volver")
        
        choice = input(f"\nSelecciona elemento (0-{len(items)}, 97-98): ").strip()
        
        if choice == "0":
            return
        
        elif choice == "97":
            # Ver todos los archivos recursivamente
            show_all_section_files(section_name, section_path)
        
        elif choice == "98":
            # Estadísticas de la sección
            show_section_statistics(section_name, section_path)
        
        else:
            try:
                choice_idx = int(choice) - 1
                if 0 <= choice_idx < len(items):
                    item_type, name, path, extra_info = items[choice_idx]
                    
                    if item_type == 'file':
                        show_file_details(path)
                    else:  # directory
                        explore_directory_content(path)
                else:
                    print("❌ Opción inválida")
            except ValueError:
                print("❌ Opción inválida")

def show_all_section_files(section_name, section_path):
    """Muestra todos los archivos de una sección recursivamente"""
    print(f"\n🗂️ TODOS LOS ARCHIVOS EN {section_name.upper()}")
    print("="*60)
    
    all_files = list(section_path.rglob('*'))
    files_only = [f for f in all_files if f.is_file()]
    
    if not files_only:
        print("  📭 No hay archivos en esta sección")
        input("\n📋 Presiona Enter para continuar...")
        return
    
    # Agrupar por directorio
    by_directory = {}
    for file_path in files_only:
        rel_dir = file_path.parent.relative_to(section_path)
        rel_dir_str = str(rel_dir) if str(rel_dir) != '.' else 'raíz'
        
        if rel_dir_str not in by_directory:
            by_directory[rel_dir_str] = []
        by_directory[rel_dir_str].append(file_path)
    
    # Mostrar archivos agrupados
    for dir_name in sorted(by_directory.keys()):
        files_in_dir = by_directory[dir_name]
        print(f"\n📁 {dir_name}:")
        
        for file_path in sorted(files_in_dir):
            try:
                size = file_path.stat().st_size
                size_kb = size / 1024
                size_str = f"{size_kb:.1f} KB" if size_kb >= 1 else f"{size} B"
                
                # Tipo de archivo
                ext = file_path.suffix.lower()
                icon = {
                    '.md': '📝', '.txt': '📄', '.pdf': '📋',
                    '.jpg': '🖼️', '.jpeg': '🖼️', '.png': '🖼️', '.gif': '🖼️',
                    '.json': '⚙️', '.yml': '⚙️', '.yaml': '⚙️'
                }.get(ext, '📄')
                
                print(f"  {icon} {file_path.name} ({size_str})")
            except:
                print(f"  📄 {file_path.name}")
    
    print(f"\n📈 Resumen: {len(files_only)} archivos totales")
    input("\n📋 Presiona Enter para continuar...")

def show_section_statistics(section_name, section_path):
    """Muestra estadísticas detalladas de una sección"""
    print(f"\n📊 ESTADÍSTICAS - {section_name.upper()}")
    print("="*50)
    
    if not section_path.exists():
        print("  ❌ La sección no existe")
        input("\n📋 Presiona Enter para continuar...")
        return
    
    # Recopilar estadísticas
    all_items = list(section_path.rglob('*'))
    files = [f for f in all_items if f.is_file()]
    dirs = [d for d in all_items if d.is_dir()]
    
    total_size = sum(f.stat().st_size for f in files if f.exists())
    
    # Estadísticas por tipo de archivo
    file_types = {}
    for f in files:
        ext = f.suffix.lower() or 'sin extensión'
        if ext not in file_types:
            file_types[ext] = {'count': 0, 'size': 0}
        file_types[ext]['count'] += 1
        try:
            file_types[ext]['size'] += f.stat().st_size
        except:
            pass
    
    # Mostrar estadísticas
    print(f"📁 Directorios: {len(dirs)}")
    print(f"📄 Archivos: {len(files)}")
    print(f"💾 Tamaño total: {total_size / (1024*1024):.2f} MB")
    
    if file_types:
        print(f"\n📈 Por tipo de archivo:")
        for ext, data in sorted(file_types.items(), key=lambda x: x[1]['count'], reverse=True):
            size_kb = data['size'] / 1024
            print(f"  {ext}: {data['count']} archivos ({size_kb:.1f} KB)")
    
    # Archivos más grandes
    if files:
        large_files = sorted(files, key=lambda f: f.stat().st_size if f.exists() else 0, reverse=True)[:5]
        print(f"\n📊 Archivos más grandes:")
        for f in large_files:
            try:
                size_mb = f.stat().st_size / (1024*1024)
                if size_mb >= 1:
                    print(f"  📄 {f.name}: {size_mb:.2f} MB")
                else:
                    size_kb = f.stat().st_size / 1024
                    print(f"  📄 {f.name}: {size_kb:.1f} KB")
            except:
                print(f"  📄 {f.name}: tamaño desconocido")
    
    input("\n📋 Presiona Enter para continuar...")

def show_file_details(file_path):
    """Muestra detalles de un archivo específico"""
    print(f"\n📄 DETALLES DEL ARCHIVO")
    print("="*40)
    print(f"📁 Nombre: {file_path.name}")
    print(f"📂 Directorio: {file_path.parent}")
    print(f"🔗 Ruta completa: {file_path}")
    
    try:
        stat = file_path.stat()
        size = stat.st_size
        size_kb = size / 1024
        size_mb = size_kb / 1024
        
        from datetime import datetime
        modified = datetime.fromtimestamp(stat.st_mtime)
        
        print(f"📏 Tamaño: {size} bytes")
        if size_kb >= 1:
            print(f"         {size_kb:.1f} KB")
        if size_mb >= 1:
            print(f"         {size_mb:.2f} MB")
        
        print(f"📅 Modificado: {modified.strftime('%d-%m-%Y %H:%M:%S')}")
        print(f"📝 Extensión: {file_path.suffix or 'sin extensión'}")
        
        # Si es un archivo de texto, mostrar vista previa
        if file_path.suffix.lower() in ['.md', '.txt', '.json', '.yml', '.yaml'] and size < 10000:
            print(f"\n👁️ Vista previa (primeras líneas):")
            print("-" * 30)
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    lines = f.readlines()[:10]
                    for i, line in enumerate(lines, 1):
                        print(f"{i:2d}| {line.rstrip()}")
                
                if len(lines) >= 10:
                    print("   ... (archivo continúa)")
            except Exception as e:
                print(f"❌ No se pudo leer el archivo: {e}")
    
    except Exception as e:
        print(f"❌ Error obteniendo detalles: {e}")
    
    # Opciones adicionales
    print(f"\n⚙️ Opciones:")
    print("  1. 🗂️ Abrir en explorador de archivos")
    print("  2. 📋 Copiar ruta al portapapeles")
    print("  0. ← Volver")
    
    choice = input("Selecciona opción (0-2): ").strip()
    
    if choice == "1":
        import subprocess
        import sys
        try:
            if sys.platform == "win32":
                subprocess.run(["explorer", "/select,", str(file_path)], check=True)
                print("✅ Archivo abierto en explorador")
            else:
                print(f"💡 Ruta del archivo: {file_path}")
        except Exception as e:
            print(f"❌ Error abriendo explorador: {e}")
    
    elif choice == "2":
        print(f"📋 Ruta copiada:")
        print(f"   {file_path}")
        print("💡 Selecciona y copia manualmente la ruta de arriba")

def explore_directory_content(directory_path):
    """Explora el contenido de un directorio específico"""
    print(f"\n📁 DIRECTORIO: {directory_path.name}")
    print(f"📍 {directory_path}")
    print("-"*40)
    
    if not directory_path.exists():
        print("❌ El directorio no existe")
        input("\n📋 Presiona Enter para continuar...")
        return
    
    # Listar contenido
    items = list(directory_path.iterdir())
    files = [f for f in items if f.is_file()]
    dirs = [d for d in items if d.is_dir()]
    
    if not items:
        print("📭 El directorio está vacío")
        input("\n📋 Presiona Enter para continuar...")
        return
    
    print(f"📊 Contenido: {len(files)} archivos, {len(dirs)} directorios")
    
    # Mostrar archivos
    if files:
        print(f"\n📄 Archivos:")
        for f in sorted(files):
            try:
                size_kb = f.stat().st_size / 1024
                size_str = f"{size_kb:.1f} KB" if size_kb >= 1 else f"{f.stat().st_size} B"
                ext_icon = {
                    '.md': '📝', '.txt': '📄', '.pdf': '📋',
                    '.jpg': '🖼️', '.jpeg': '🖼️', '.png': '🖼️'
                }.get(f.suffix.lower(), '📄')
                print(f"  {ext_icon} {f.name} ({size_str})")
            except:
                print(f"  📄 {f.name}")
    
    # Mostrar directorios
    if dirs:
        print(f"\n📁 Directorios:")
        for d in sorted(dirs):
            try:
                sub_files = sum(1 for _ in d.rglob('*') if _.is_file())
                print(f"  📁 {d.name}/ ({sub_files} archivos)")
            except:
                print(f"  📁 {d.name}/")
    
    input("\n📋 Presiona Enter para continuar...")

def show_complete_class_summary(class_path):
    """Muestra un resumen completo de la clase"""
    print(f"\n" + "="*70)
    print(f"📈 RESUMEN COMPLETO DE LA CLASE")
    print(f"   {class_path.name}")
    print("="*70)
    
    total_files = 0
    total_size = 0
    
    for section_name in ["contenido", "actividades", "laboratorio"]:
        section_path = class_path / section_name
        if section_path.exists():
            files = list(section_path.rglob('*'))
            section_files = [f for f in files if f.is_file()]
            section_size = sum(f.stat().st_size for f in section_files if f.exists())
            
            total_files += len(section_files)
            total_size += section_size
            
            print(f"\n📁 {section_name.upper()}:")
            print(f"   📄 {len(section_files)} archivos")
            print(f"   💾 {section_size / (1024*1024):.2f} MB")
    
    print(f"\n" + "="*70)
    print(f"📊 TOTAL GENERAL:")
    print(f"   📄 {total_files} archivos")
    print(f"   💾 {total_size / (1024*1024):.2f} MB")
    print("="*70)
    
    input("\n📋 Presiona Enter para continuar...")

def export_class_structure(class_path):
    """Exporta la estructura de la clase a un archivo"""
    print(f"\n📤 EXPORTAR ESTRUCTURA DE CLASE")
    print(f"Generando reporte de: {class_path.name}")
    
    report_file = class_path / f"estructura_{class_path.name.replace(' ', '_')}.txt"
    
    try:
        with open(report_file, 'w', encoding='utf-8') as f:
            from datetime import datetime
            f.write(f"ESTRUCTURA DE CLASE: {class_path.name}\n")
            f.write(f"Generado: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\n")
            f.write("="*60 + "\n\n")
            
            # Generar estructura
            for section_name in ["contenido", "actividades", "laboratorio"]:
                section_path = class_path / section_name
                if section_path.exists():
                    f.write(f"{section_name.upper()}\n")
                    f.write("-" * 30 + "\n")
                    
                    for root, dirs, files in section_path.walk():
                        level = len(root.parts) - len(section_path.parts)
                        indent = "  " * level
                        
                        rel_path = root.relative_to(section_path)
                        if str(rel_path) != '.':
                            f.write(f"{indent}📁 {rel_path}/\n")
                        
                        for file in files:
                            file_path = root / file
                            try:
                                size = file_path.stat().st_size / 1024
                                size_str = f"{size:.1f} KB"
                            except:
                                size_str = "? KB"
                            f.write(f"{indent}  📄 {file} ({size_str})\n")
                    
                    f.write("\n")
        
        print(f"✅ Estructura exportada exitosamente")
        print(f"📄 Archivo: {report_file}")
        
    except Exception as e:
        print(f"❌ Error exportando estructura: {e}")
    
    input("\n📋 Presiona Enter para continuar...")

if __name__ == "__main__":
    interactive_class_session()
