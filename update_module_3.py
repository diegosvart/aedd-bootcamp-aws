#!/usr/bin/env python3
"""Script para registrar la finalización del Módulo 3"""

import json
import os
from datetime import datetime

def update_module_3_completion():
    """Actualiza el estado del Módulo 3 como completado"""
    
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
    
    # Actualizar contador de módulos (de 2 a 3)
    data["modules_completed"] = 3
    
    # Registrar la actividad
    activity = {
        "timestamp": datetime.now().isoformat(),
        "type": "module_completion",
        "description": "Módulo 3 completado con información oficial del PDF",
        "details": {
            "module": "Módulo 3: FUNDAMENTOS DE LA ARQUITECTURA CLOUD",
            "method": "Integración manual de contenido oficial PDF",
            "components_updated": [
                "Título y competencia del módulo",
                "5 aprendizajes esperados oficiales", 
                "20 criterios de evaluación detallados",
                "5 secciones de contenidos completas"
            ]
        }
    }
    
    data["activity_history"].append(activity)
    
    # Guardar estado actualizado
    os.makedirs("data", exist_ok=True)
    with open(status_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Estado actualizado: {data['modules_completed']}/11 módulos completados")
    print("🔥 Módulo 3 'FUNDAMENTOS DE LA ARQUITECTURA CLOUD' finalizado con éxito")
    print(f"📝 Actividad registrada: {activity['timestamp']}")

if __name__ == "__main__":
    update_module_3_completion()
