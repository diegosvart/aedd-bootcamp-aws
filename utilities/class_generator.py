#!/usr/bin/env python3
"""
Generador de Clases Dinámico para Bootcamp AWS
Crea clases con estructura completa: contenidos, actividades, práctica, imágenes + laboratorio, recursos, tareas
"""

import os
import json
from datetime import datetime
from pathlib import Path

class ClassGenerator:
    def __init__(self, base_path="bootcamp"):
        self.base_path = Path(base_path)
        
        # Estructura estándar de una clase
        self.class_structure = {
            "contenidos": {
                "description": "Material teórico y conceptual de la clase",
                "files": ["README.md"]
            },
            "actividades": {
                "description": "Ejercicios y actividades de aprendizaje",
                "files": ["README.md"]
            },
            "practica": {
                "description": "Ejercicios prácticos y aplicaciones",
                "files": ["README.md"]
            },
            "imagenes": {
                "description": "Recursos visuales y diagramas",
                "files": ["README.md"]
            }
        }
        
        # Estructura adicional del módulo
        self.module_structure = {
            "laboratorio": {
                "subdirs": ["nombre", "imagenes", "contenido"],
                "description": "Actividades prácticas y laboratorios"
            },
            "recursos": {
                "subdirs": ["archivos_complementarios"],
                "description": "Archivos complementarios y recursos adicionales"
            },
            "tareas": {
                "subdirs": ["nombre", "imagenes", "contenido"],
                "description": "Tareas y asignaciones"
            }
        }
    
    def find_available_modules(self):
        """Encuentra todos los módulos disponibles"""
        modules = []
        for item in self.base_path.iterdir():
            if item.is_dir() and item.name.startswith("modulo-"):
                modules.append({
                    "path": item,
                    "name": item.name,
                    "display_name": item.name.replace("-", " ").title()
                })
        return sorted(modules, key=lambda x: x["name"])
    
    def get_next_class_number(self, module_path):
        """Determina el próximo número de clase disponible"""
        existing_classes = []
        for item in module_path.iterdir():
            if item.is_dir() and item.name.startswith("clase-"):
                try:
                    class_num = int(item.name.split("-")[1])
                    existing_classes.append(class_num)
                except ValueError:
                    continue
        
        if not existing_classes:
            return 1
        else:
            return max(existing_classes) + 1
    
    def create_class_structure(self, class_path):
        """Crea la estructura básica de directorios de la clase"""
        created_items = []
        
        # Crear estructura básica de clase
        for dir_name, config in self.class_structure.items():
            dir_path = class_path / dir_name
            dir_path.mkdir(exist_ok=True)
            created_items.append(str(dir_path))
            
            # Crear archivos README
            for file_name in config["files"]:
                readme_path = dir_path / file_name
                if not readme_path.exists():
                    readme_content = f"""# {dir_name.title()}

{config['description']}

## Contenido de la clase
*Este directorio contiene el material específico para esta sección.*

### Tipos de archivo soportados:
- Documentos: `.md`, `.txt`, `.docx`, `.pdf`
- Imágenes: `.jpg`, `.png`, `.gif`, `.svg`
- Presentaciones: `.pptx`, `.pdf`
- Código: `.py`, `.js`, `.html`, `.css`

### Estructura recomendada:
- Organizar archivos por tema o subtema
- Usar nombres descriptivos
- Incluir fechas si es relevante

---
*Generado automáticamente - {datetime.now().strftime("%Y-%m-%d %H:%M")}*
"""
                    with open(readme_path, 'w', encoding='utf-8') as f:
                        f.write(readme_content)
                    created_items.append(str(readme_path))
        
        return created_items
    
    def create_module_extensions(self, class_path):
        """Crea la estructura adicional del módulo en la clase"""
        created_items = []
        
        for main_dir, config in self.module_structure.items():
            main_path = class_path / main_dir
            main_path.mkdir(exist_ok=True)
            created_items.append(str(main_path))
            
            # Crear subdirectorios
            for subdir in config["subdirs"]:
                sub_path = main_path / subdir
                sub_path.mkdir(exist_ok=True)
                created_items.append(str(sub_path))
            
            # Crear README específico para la clase
            readme_file = main_path / "README.md"
            if not readme_file.exists():
                readme_content = f"""# {main_dir.title()} - Clase Específica

{config['description']} específicos para esta clase.

## Estructura:
"""
                for subdir in config["subdirs"]:
                    readme_content += f"- `{subdir}/`: {'Material específico' if subdir == 'contenido' else subdir.title()}\n"
                
                readme_content += f"""
## Relación con estructura del módulo:
Esta estructura complementa la estructura general del módulo, permitiendo contenido específico por clase.

### Flujo de navegación:
1. **Módulo General**: `../../../{main_dir}/` - Contenido general del módulo
2. **Clase Específica**: `./{main_dir}/` - Contenido específico de esta clase

## Tipos de archivo soportados:
- Documentos: `.md`, `.txt`, `.docx`, `.pdf`  
- Imágenes: `.jpg`, `.png`, `.gif`, `.svg`
- Archivos de práctica: según necesidades

---
*Generado automáticamente para clase específica - {datetime.now().strftime("%Y-%m-%d %H:%M")}*
"""
                
                with open(readme_file, 'w', encoding='utf-8') as f:
                    f.write(readme_content)
                created_items.append(str(readme_file))
        
        return created_items
    
    def create_class_overview(self, class_path, class_name, creation_date):
        """Crea el archivo de descripción general de la clase"""
        overview_content = f"""# {class_name}

**Fecha de creación**: {creation_date}  
**Estado**: En desarrollo  

## Descripción de la clase
*[Agregar descripción detallada del contenido y objetivos de esta clase]*

## Estructura de navegación

### 📚 Contenido Básico de la Clase:
```
{class_path.name}/
├── contenidos/          # Material teórico y conceptual
├── actividades/         # Ejercicios y actividades de aprendizaje  
├── practica/            # Ejercicios prácticos y aplicaciones
└── imagenes/            # Recursos visuales y diagramas
```

### 🔬 Extensiones Específicas de la Clase:
```
{class_path.name}/
├── laboratorio/         # Laboratorios específicos de esta clase
│   ├── nombre/          # Identificación de labs
│   ├── imagenes/        # Recursos visuales para labs
│   └── contenido/       # Material de laboratorio
├── recursos/            # Recursos adicionales de la clase
│   └── archivos_complementarios/ # Material de apoyo específico
└── tareas/              # Tareas específicas de esta clase
    ├── nombre/          # Identificación de tareas
    ├── imagenes/        # Recursos visuales para tareas
    └── contenido/       # Material de tareas
```

## Flujo de trabajo recomendado

1. **Preparación**: Revisar contenido general del módulo en `../contenido-modulo.md`
2. **Desarrollo**: 
   - Crear material teórico en `contenidos/`
   - Diseñar actividades en `actividades/`
   - Preparar ejercicios prácticos en `practica/`
3. **Recursos**: Añadir material complementario en `recursos/`
4. **Evaluación**: Crear laboratorios y tareas específicas
5. **Visualización**: Incluir imágenes y diagramas en `imagenes/`

## Integración con el módulo

Esta clase forma parte del módulo principal y puede acceder a:
- **Laboratorios generales**: `../laboratorio/`
- **Recursos generales**: `../recursos/`  
- **Tareas generales**: `../tareas/`

Al mismo tiempo, proporciona contenido específico que complementa la estructura general.

---
*Clase generada automáticamente el {creation_date}*
"""
        
        overview_file = class_path / "clase-overview.md"
        with open(overview_file, 'w', encoding='utf-8') as f:
            f.write(overview_content)
        
        return str(overview_file)
    
    def generate_class(self, module_path, class_name=None):
        """Genera una nueva clase completa"""
        if not class_name:
            class_number = self.get_next_class_number(module_path)
            class_name = f"clase-{class_number:02d}"
        
        creation_date = datetime.now().strftime("%Y-%m-%d %H:%M")
        class_path = module_path / class_name
        
        print(f"\n🔧 Creando clase: {class_name}")
        print(f"📍 Ubicación: {class_path}")
        print(f"📅 Fecha: {creation_date}")
        
        # Crear directorio de la clase
        class_path.mkdir(exist_ok=True)
        
        # Crear estructura básica
        class_items = self.create_class_structure(class_path)
        print(f"📚 Estructura básica creada: {len(class_items)} elementos")
        
        # Crear extensiones del módulo
        module_items = self.create_module_extensions(class_path)
        print(f"🔬 Extensiones del módulo creadas: {len(module_items)} elementos")
        
        # Crear archivo de overview
        overview_file = self.create_class_overview(class_path, class_name, creation_date)
        print(f"📋 Overview creado: {overview_file}")
        
        # Generar reporte
        report = {
            "class_name": class_name,
            "module": module_path.name,
            "creation_date": creation_date,
            "total_items_created": len(class_items) + len(module_items) + 1,
            "class_structure": list(self.class_structure.keys()),
            "module_extensions": list(self.module_structure.keys()),
            "overview_file": overview_file
        }
        
        return report

def interactive_class_generator():
    """Interfaz interactiva para generar clases"""
    print("=== GENERADOR DE CLASES DINÁMICO - BOOTCAMP AWS ===")
    print("Crea clases completas con estructura estándar + extensiones del módulo\n")
    
    generator = ClassGenerator()
    modules = generator.find_available_modules()
    
    if not modules:
        print("❌ No se encontraron módulos disponibles")
        return
    
    # Mostrar módulos disponibles
    print("📚 Módulos disponibles:")
    for i, module in enumerate(modules, 1):
        print(f"  {i}. {module['display_name']}")
    
    # Selección de módulo
    try:
        choice = int(input(f"\nSelecciona módulo (1-{len(modules)}): ")) - 1
        if choice < 0 or choice >= len(modules):
            print("❌ Selección inválida")
            return
    except ValueError:
        print("❌ Por favor ingresa un número válido")
        return
    
    selected_module = modules[choice]
    print(f"\n✅ Módulo seleccionado: {selected_module['display_name']}")
    
    # Verificar próximo número de clase
    next_class_num = generator.get_next_class_number(selected_module['path'])
    suggested_name = f"clase-{next_class_num:02d}"
    
    print(f"💡 Próxima clase sugerida: {suggested_name}")
    
    # Opción de nombre personalizado
    custom_name = input("¿Usar nombre personalizado? (Enter para usar sugerido, o escribe nombre): ").strip()
    class_name = custom_name if custom_name else suggested_name
    
    # Generar la clase
    try:
        report = generator.generate_class(selected_module['path'], class_name)
        
        print(f"\n🎉 CLASE CREADA EXITOSAMENTE!")
        print(f"📊 Reporte de creación:")
        print(f"   • Nombre: {report['class_name']}")
        print(f"   • Módulo: {report['module']}")
        print(f"   • Fecha: {report['creation_date']}")
        print(f"   • Elementos creados: {report['total_items_created']}")
        print(f"   • Overview: {os.path.basename(report['overview_file'])}")
        
        print(f"\n🚀 La clase está lista para usar en:")
        print(f"   {selected_module['path'] / class_name}")
        
    except Exception as e:
        print(f"❌ Error al crear la clase: {str(e)}")

if __name__ == "__main__":
    interactive_class_generator()
