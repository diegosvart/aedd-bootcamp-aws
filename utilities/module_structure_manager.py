#!/usr/bin/env python3
"""
Script para implementar estructura estándar de directorios en módulos del bootcamp
Genera backup automático si existe contenido previo
"""

import os
import shutil
import json
from datetime import datetime
from pathlib import Path

class ModuleStructureManager:
    def __init__(self, base_path="bootcamp"):
        self.base_path = Path(base_path)
        self.backup_path = Path("backups")
        self.backup_path.mkdir(exist_ok=True)
        
        # Estructura estándar para cada módulo
        self.standard_structure = {
            "laboratorio": {
                "subdirs": ["nombre", "imagenes", "contenido"],
                "description": "Actividades prácticas y laboratorios del módulo"
            },
            "recursos": {
                "subdirs": ["archivos_complementarios"],
                "description": "Archivos complementarios y recursos adicionales"
            },
            "tareas": {
                "subdirs": ["nombre", "imagenes", "contenido"],
                "description": "Tareas y asignaciones del módulo"
            }
        }
    
    def find_modules_with_content(self):
        """Encuentra todos los módulos que tienen contenido-modulo.md"""
        modules = []
        for item in self.base_path.iterdir():
            if item.is_dir() and item.name.startswith("modulo-"):
                content_file = item / "contenido-modulo.md"
                if content_file.exists():
                    modules.append(item)
        return modules
    
    def backup_existing_content(self, module_path):
        """Crea backup de contenido existente si es necesario"""
        module_name = module_path.name
        backup_needed = False
        backup_info = []
        
        for main_dir in self.standard_structure.keys():
            target_dir = module_path / main_dir
            if target_dir.exists():
                # Verificar si tiene contenido
                has_content = any(target_dir.rglob("*"))
                if has_content:
                    backup_needed = True
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    backup_dir = self.backup_path / f"{module_name}_backup_{timestamp}"
                    backup_dir.mkdir(exist_ok=True)
                    
                    # Copiar contenido existente
                    backup_target = backup_dir / main_dir
                    shutil.copytree(target_dir, backup_target)
                    backup_info.append({
                        "original": str(target_dir),
                        "backup": str(backup_target),
                        "files_count": len(list(target_dir.rglob("*")))
                    })
        
        return backup_needed, backup_info
    
    def create_directory_structure(self, module_path):
        """Crea la estructura estándar de directorios"""
        created_dirs = []
        
        for main_dir, config in self.standard_structure.items():
            main_path = module_path / main_dir
            main_path.mkdir(exist_ok=True)
            created_dirs.append(str(main_path))
            
            # Crear subdirectorios
            for subdir in config["subdirs"]:
                sub_path = main_path / subdir
                sub_path.mkdir(exist_ok=True)
                created_dirs.append(str(sub_path))
            
            # Crear archivo README en cada directorio principal
            readme_file = main_path / "README.md"
            if not readme_file.exists():
                readme_content = f"""# {main_dir.title()}

{config['description']}

## Estructura:
"""
                for subdir in config["subdirs"]:
                    readme_content += f"- `{subdir}/`: {'Contenido específico' if subdir == 'contenido' else subdir.title()}\n"
                
                readme_content += f"""
## Tipos de archivo soportados:
- Documentos: `.md`, `.txt`, `.docx`, `.pdf`  
- Imágenes: `.jpg`, `.png`, `.gif`, `.svg`
- Otros: Según necesidades del módulo

---
*Generado automáticamente por ModuleStructureManager*
"""
                
                with open(readme_file, 'w', encoding='utf-8') as f:
                    f.write(readme_content)
                created_dirs.append(str(readme_file))
        
        return created_dirs
    
    def generate_module_report(self, module_path, backup_info, created_dirs):
        """Genera reporte de la implementación para un módulo"""
        module_name = module_path.name
        report = {
            "module": module_name,
            "timestamp": datetime.now().isoformat(),
            "backup_created": len(backup_info) > 0,
            "backup_details": backup_info,
            "directories_created": created_dirs,
            "structure_implemented": list(self.standard_structure.keys())
        }
        return report
    
    def implement_structure_for_module(self, module_path):
        """Implementa la estructura para un módulo específico"""
        print(f"\n🔧 Procesando módulo: {module_path.name}")
        
        # 1. Crear backup si es necesario
        backup_needed, backup_info = self.backup_existing_content(module_path)
        if backup_needed:
            print(f"📦 Backup creado para contenido existente ({len(backup_info)} directorios)")
            for backup in backup_info:
                print(f"   ↳ {backup['files_count']} archivos respaldados en: {backup['backup']}")
        
        # 2. Crear estructura estándar
        created_dirs = self.create_directory_structure(module_path)
        print(f"📁 Estructura implementada: {len(created_dirs)} elementos creados")
        
        # 3. Generar reporte
        report = self.generate_module_report(module_path, backup_info, created_dirs)
        
        return report
    
    def implement_all_modules(self):
        """Implementa la estructura en todos los módulos con contenido"""
        modules = self.find_modules_with_content()
        if not modules:
            print("❌ No se encontraron módulos con contenido-modulo.md")
            return []
        
        print(f"🎯 Encontrados {len(modules)} módulos con contenido para procesar")
        
        all_reports = []
        for module_path in modules:
            try:
                report = self.implement_structure_for_module(module_path)
                all_reports.append(report)
            except Exception as e:
                print(f"❌ Error procesando {module_path.name}: {str(e)}")
        
        # Guardar reporte general
        self.save_implementation_report(all_reports)
        
        return all_reports
    
    def save_implementation_report(self, reports):
        """Guarda reporte completo de la implementación"""
        report_file = Path("data") / "module_structure_implementation.json"
        report_file.parent.mkdir(exist_ok=True)
        
        summary_report = {
            "implementation_date": datetime.now().isoformat(),
            "modules_processed": len(reports),
            "total_backups_created": sum(1 for r in reports if r["backup_created"]),
            "standard_structure": self.standard_structure,
            "detailed_reports": reports
        }
        
        with open(report_file, 'w', encoding='utf-8') as f:
            json.dump(summary_report, f, indent=2, ensure_ascii=False)
        
        print(f"\n📊 Reporte completo guardado en: {report_file}")
        print(f"✅ Implementación completada: {len(reports)} módulos procesados")

def main():
    """Función principal"""
    print("=== IMPLEMENTADOR DE ESTRUCTURA DE MÓDULOS ===")
    print("Implementa estructura estándar: laboratorio/ recursos/ tareas/")
    
    manager = ModuleStructureManager()
    reports = manager.implement_all_modules()
    
    if reports:
        print(f"\n🎉 Estructura implementada exitosamente en {len(reports)} módulos")
        print("📁 Directorios creados en cada módulo:")
        print("   ├── laboratorio/")
        print("   │   ├── nombre/")
        print("   │   ├── imagenes/") 
        print("   │   └── contenido/")
        print("   ├── recursos/")
        print("   │   └── archivos_complementarios/")
        print("   └── tareas/")
        print("       ├── nombre/")
        print("       ├── imagenes/")
        print("       └── contenido/")

if __name__ == "__main__":
    main()
