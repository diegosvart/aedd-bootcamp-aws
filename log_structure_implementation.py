#!/usr/bin/env python3
"""Script para registrar la implementación de estructura de módulos"""

import json
import os
from datetime import datetime

def update_structure_implementation():
    """Registra la implementación de estructura estándar de módulos"""
    
    # Leer el estado actual
    status_file = "data/project_status.json"
    if os.path.exists(status_file):
        with open(status_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
    else:
        data = {
            "modules_completed": 0,
            "classes_developed": 0,
            "activity_history": []
        }
    
    # Asegurar que existe la clave activity_history
    if "activity_history" not in data:
        data["activity_history"] = []
    
    # Registrar la actividad de implementación de estructura
    activity = {
        "timestamp": datetime.now().isoformat(),
        "type": "infrastructure_implementation",
        "description": "Implementación de estructura estándar de directorios en todos los módulos",
        "details": {
            "modules_processed": 11,
            "structure_implemented": {
                "laboratorio": ["nombre", "imagenes", "contenido"],
                "recursos": ["archivos_complementarios"],
                "tareas": ["nombre", "imagenes", "contenido"]
            },
            "directories_created_per_module": 13,
            "total_directories_created": 143,
            "backup_system": "Implementado (no se necesitó backup)",
            "documentation": "README.md generado automáticamente en cada directorio principal"
        }
    }
    
    data["activity_history"].append(activity)
    
    # Guardar estado actualizado
    os.makedirs("data", exist_ok=True)
    with open(status_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Actividad de infraestructura registrada")
    print("🏗️ Estructura estándar implementada en 11 módulos")
    print(f"📁 Total: 143 directorios creados (13 por módulo)")
    print(f"📝 Timestamp: {activity['timestamp']}")

if __name__ == "__main__":
    update_structure_implementation()
