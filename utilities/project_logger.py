#!/usr/bin/env python3
"""
Sistema de Logging Automático para el Proyecto AWS Bootcamp
Permite registrar actividades y mantener seguimiento del progreso
"""

import json
import os
from datetime import datetime
from typing import Dict, List

class ProjectLogger:
    def __init__(self, log_file="PROJECT_LOG.md", data_file="data/project_status.json"):
        self.log_file = log_file
        self.data_file = data_file
        self.load_status()
    
    def load_status(self):
        """Cargar estado actual del proyecto"""
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r', encoding='utf-8') as f:
                self.status = json.load(f)
        else:
            self.status = {
                "modulos_completados": 2,
                "clases_desarrolladas": 0,
                "herramientas_funcionales": 4,
                "ultima_actividad": "",
                "proxima_tarea": "",
                "actividades": []
            }
    
    def save_status(self):
        """Guardar estado actual"""
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(self.status, f, indent=2, ensure_ascii=False)
    
    def log_activity(self, activity: str, category: str = "desarrollo", priority: str = "normal"):
        """Registrar nueva actividad"""
        timestamp = datetime.now().strftime("%d/%m/%Y - %H:%M")
        
        activity_record = {
            "timestamp": timestamp,
            "activity": activity,
            "category": category,
            "priority": priority
        }
        
        self.status["actividades"].append(activity_record)
        self.status["ultima_actividad"] = activity
        
        # Actualizar log markdown
        self.update_log_file(activity_record)
        self.save_status()
        
        print(f"✅ Actividad registrada: {activity}")
    
    def update_log_file(self, activity_record):
        """Actualizar archivo de log markdown"""
        timestamp = activity_record["timestamp"]
        activity = activity_record["activity"]
        category = activity_record["category"]
        
        # Leer contenido actual
        if os.path.exists(self.log_file):
            with open(self.log_file, 'r', encoding='utf-8') as f:
                content = f.read()
        else:
            content = ""
        
        # Buscar sección de actividades completadas
        if "## 🎯 **TAREAS COMPLETADAS**" in content:
            # Insertar nueva actividad después de la fecha actual
            today = datetime.now().strftime("%d/%m/%Y")
            new_entry = f"\n- **{timestamp}** - {activity} ✅"
            
            # Insertar en la posición correcta
            lines = content.split('\n')
            insert_pos = -1
            
            for i, line in enumerate(lines):
                if f"#### **{today}" in line:
                    # Encontrar la posición después de la fecha de hoy
                    insert_pos = i + 1
                    break
            
            if insert_pos > 0:
                lines.insert(insert_pos, new_entry)
                content = '\n'.join(lines)
            else:
                # Si no existe la fecha de hoy, agregar nueva sección
                content = content.replace(
                    "### **Agosto 2025**",
                    f"### **Agosto 2025**\n\n#### **{today} - Actividades de Desarrollo** ✅{new_entry}"
                )
        
        # Actualizar métricas de progreso
        content = self.update_metrics_in_content(content)
        
        # Actualizar timestamp final
        timestamp_final = datetime.now().strftime("%d/%m/%Y %H:%M PM")
        content = content.replace(
            "*Log actualizado automáticamente: 04/08/2025 12:30 PM*",
            f"*Log actualizado automáticamente: {timestamp_final}*"
        )
        
        # Guardar archivo actualizado
        with open(self.log_file, 'w', encoding='utf-8') as f:
            f.write(content)
    
    def update_metrics_in_content(self, content: str) -> str:
        """Actualizar métricas en el contenido del log"""
        # Actualizar módulos completados
        content = content.replace(
            "- ✅ **Módulo 1**: 100%",
            f"- ✅ **Módulo 1**: 100% (Completado)"
        )
        content = content.replace(
            "- ✅ **Módulo 2**: 100%",
            f"- ✅ **Módulo 2**: 100% (Completado)"
        )
        
        return content
    
    def set_next_task(self, task: str):
        """Establecer próxima tarea"""
        self.status["proxima_tarea"] = task
        self.save_status()
        print(f"🎯 Próxima tarea establecida: {task}")
    
    def show_status(self):
        """Mostrar estado actual del proyecto"""
        print("\n📊 ESTADO ACTUAL DEL PROYECTO")
        print("=" * 50)
        print(f"📚 Módulos completados: {self.status['modulos_completados']}/11")
        print(f"🎓 Clases desarrolladas: {self.status['clases_desarrolladas']}/64")
        print(f"🔧 Herramientas funcionales: {self.status['herramientas_funcionales']}")
        print(f"📝 Última actividad: {self.status['ultima_actividad']}")
        print(f"🎯 Próxima tarea: {self.status['proxima_tarea']}")
        print("\n📋 ÚLTIMAS 5 ACTIVIDADES:")
        
        for activity in self.status["actividades"][-5:]:
            print(f"  {activity['timestamp']} - {activity['activity']}")
    
    def complete_module(self, module_num: int):
        """Marcar módulo como completado"""
        self.status["modulos_completados"] = max(self.status["modulos_completados"], module_num)
        self.log_activity(f"Completado Módulo {module_num} con información oficial", "modulos", "alta")
    
    def complete_class(self, module_num: int, class_num: int):
        """Marcar clase como completada"""
        self.status["clases_desarrolladas"] += 1
        self.log_activity(f"Desarrollada Clase {module_num}.{class_num} con contenido completo", "clases", "alta")

def main():
    """Función principal para uso interactivo"""
    logger = ProjectLogger()
    
    print("=== SISTEMA DE LOGGING DEL PROYECTO AWS BOOTCAMP ===")
    print("Opciones disponibles:")
    print("1. Ver estado actual")
    print("2. Registrar actividad")
    print("3. Completar módulo")
    print("4. Completar clase")
    print("5. Establecer próxima tarea")
    print("0. Salir")
    
    while True:
        try:
            option = input("\nSelecciona opción (0-5): ").strip()
            
            if option == "0":
                break
            elif option == "1":
                logger.show_status()
            elif option == "2":
                activity = input("Describe la actividad realizada: ").strip()
                if activity:
                    category = input("Categoría (desarrollo/modulos/clases/herramientas) [desarrollo]: ").strip() or "desarrollo"
                    priority = input("Prioridad (alta/normal/baja) [normal]: ").strip() or "normal"
                    logger.log_activity(activity, category, priority)
            elif option == "3":
                module_num = int(input("Número de módulo completado (1-11): "))
                if 1 <= module_num <= 11:
                    logger.complete_module(module_num)
                else:
                    print("❌ Número de módulo inválido")
            elif option == "4":
                module_num = int(input("Número de módulo (1-11): "))
                class_num = int(input("Número de clase: "))
                logger.complete_class(module_num, class_num)
            elif option == "5":
                task = input("Próxima tarea a realizar: ").strip()
                if task:
                    logger.set_next_task(task)
            else:
                print("❌ Opción inválida")
                
        except KeyboardInterrupt:
            print("\n👋 Saliendo del sistema de logging...")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
