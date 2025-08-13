# Herramientas de Gestión del Bootcamp AWS

Este directorio contiene herramientas especializadas para el desarrollo y gestión del bootcamp de Fundamentos de Arquitectura Cloud.

## 🛠️ **HERRAMIENTAS PRINCIPALES**

### 📋 **project_logger.py** - Sistema de Logging del Proyecto
**Propósito:** Registrar y seguir todas las actividades del desarrollo del bootcamp

**Uso:**
```bash
python utilities/project_logger.py
```

**Funciones:**
- ✅ Registro automático de actividades con timestamp
- 📊 Seguimiento de progreso de módulos y clases  
- 📝 Actualización automática del `PROJECT_LOG.md`
- 📈 Métricas de desarrollo en tiempo real
- 🎯 Gestión de próximas tareas y prioridades

### 🔄 **pdf_content_parser.py** - Procesador Inteligente de PDFs
**Propósito:** Reorganizar contenido desordenado de PDFs en estructura académica

**Características:**
- 🧠 Parsing inteligente de tablas PDF complejas
- 📚 Extracción automática de Aprendizajes Esperados
- ✅ Organización de Criterios de Evaluación
- 📖 Estructuración de Contenidos por módulo
- 🎨 Generación de markdown pedagógico profesional

### 🔧 **process_module.py** - Actualizador de Módulos
**Propósito:** Procesar y actualizar contenido de módulos específicos

**Uso:**
```bash
python utilities/process_module.py                    # Modo interactivo
python utilities/process_module.py archivo.txt       # Desde archivo
```

### 🧹 **file_manager.py** - Gestión y Limpieza de Contenidos  
**Propósito:** Limpiar iconos y elementos visuales de archivos markdown

**Uso:**
```bash
python utilities/file_manager.py
```

**Funciones:**
- 🚫 Remoción de iconos/emojis decorativos
- 📁 Procesamiento recursivo de directorios
- 💾 Backup automático antes de cambios
- 🔍 Detección inteligente de patrones Unicode

---

## 🚀 **FLUJO DE TRABAJO RECOMENDADO**

### **Para Continuar el Desarrollo:**
1. **📊 Ver estado actual**
   ```bash
   python utilities/project_logger.py
   # Seleccionar opción 1: Ver estado actual
   ```

2. **� Procesar próximo módulo**
   - Copiar contenido del PDF del módulo
   - Pegar directamente en chat con IA
   - Sistema procesará automáticamente

3. **✅ Registrar progreso**
   ```bash
   python utilities/project_logger.py
   # Seleccionar opción 2: Registrar actividad
   ```

4. **🎯 Establecer siguiente tarea**
   ```bash
   python utilities/project_logger.py
   # Seleccionar opción 5: Establecer próxima tarea
   ```

### **Para Desarrollo de Clases:**
1. Navegar a `bootcamp/modulo-XX/clase-XX/`
2. Desarrollar contenido en carpetas: `contenidos/`, `imagenes/`, `actividades/`, `practica/`
3. Registrar clase como completada usando `project_logger.py`
4. Actualizar próxima tarea en el sistema

---

## 📖 **INSTRUCCIONES ESPECÍFICAS**

### **Procesamiento de PDFs:**

### 🐍 `remove_icons.py`
Script principal en Python con funcionalidad completa para remover iconos/emojis de archivos de código.

**Características:**
- Soporte para múltiples formatos: `.py`, `.js`, `.ts`, `.md`, `.txt`, `.ps1`
- Procesamiento de archivos individuales o directorios completos
- Modo preview para ver cambios antes de aplicarlos
- Creación automática de backups
- Procesamiento recursivo de directorios
- Detección inteligente de emojis Unicode

### ⚡ `Remove-Icons.ps1`
Script de PowerShell equivalente para usuarios que prefieren PowerShell.

**Características:**
- Funcionalidad similar al script de Python
- Integración nativa con Windows
- Soporte para patrones de archivos personalizados
- Colores en la salida para mejor legibilidad

### 🚀 `clean-icons.bat`
Script batch que actúa como wrapper y detecta automáticamente si usar Python o PowerShell.

**Características:**
- Detección automática de Python
- Fallback a PowerShell si Python no está disponible
- Interfaz simplificada de línea de comandos
- Ayuda integrada

## 🛠️ Uso

### Usar el Script Batch (Recomendado)

```batch
# Ver ayuda
clean-icons.bat

# Limpiar un archivo específico (crea archivo_clean.ext)
clean-icons.bat archivo.py

# Limpiar un archivo en su lugar (modifica el original)
clean-icons.bat archivo.py -i

# Solo preview de cambios
clean-icons.bat archivo.py -p

# Procesar directorio completo
clean-icons.bat -d scripts -r

# Procesar directorio en su lugar
clean-icons.bat -d . -r -i
```

### Usar Python Directamente

```bash
# Ayuda completa
python remove_icons.py --help

# Ejemplos básicos
python remove_icons.py archivo.py                    # Preview de cambios
python remove_icons.py archivo.py --in-place         # Modificar archivo original
python remove_icons.py archivo.py --output clean.py  # Crear archivo limpio
python remove_icons.py --directory . --recursive     # Procesar directorio recursivamente
python remove_icons.py --directory scripts --patterns "*.py" "*.md"  # Patrones específicos
```

### Usar PowerShell Directamente

```powershell
# Ejemplos básicos
.\Remove-Icons.ps1 -FilePath 'archivo.py'
.\Remove-Icons.ps1 -FilePath 'archivo.py' -InPlace
.\Remove-Icons.ps1 -FilePath 'archivo.py' -OutputPath 'limpio.py'
.\Remove-Icons.ps1 -DirectoryPath '.' -Recursive
.\Remove-Icons.ps1 -DirectoryPath 'scripts' -FilePatterns '*.py','*.md'
.\Remove-Icons.ps1 -FilePath 'archivo.py' -Preview
```

## 📋 Iconos Detectados y Removidos

El script detecta y remueve los siguientes tipos de iconos:

### Iconos Comunes en Código
- **Documentación:** 📊 📚 📄 📁 📝 📋 📖
- **Estado:** ✅ ❌ 🎉 ℹ️ ⭐ 🔥
- **Herramientas:** 🔍 🔧 ⚙️ 🛠️ 💻 📱
- **Procesos:** 🚀 💡 🎯 🔄 ⚡ 🏗️
- **Datos:** 📈 📉 📦 🔒 🔓 📌

### Rangos Unicode
- Emoticons (U+1F600-U+1F64F)
- Símbolos y pictogramas (U+1F300-U+1F5FF)
- Transporte y mapas (U+1F680-U+1F6FF)
- Dingbats (U+2702-U+27B0)
- Símbolos suplementarios (U+1F900-U+1F9FF)

## 🔧 Opciones Avanzadas

### Patrones de Archivos Personalizados
```bash
python remove_icons.py --directory src --patterns "*.jsx" "*.tsx" "*.vue"
```

### Sin Backup
```bash
python remove_icons.py archivo.py --in-place --no-backup
```

### Solo Preview
```bash
python remove_icons.py --directory . --recursive --preview
```

## ⚠️ Consideraciones

### Backups Automáticos
- Por defecto, cuando se usa `--in-place`, se crean backups automáticos
- Los backups tienen formato: `archivo.backup_YYYYMMDD_HHMMSS.ext`
- Use `--no-backup` para desactivar esta funcionalidad

### Codificación de Archivos
- Los scripts asumen codificación UTF-8
- El script de Python intenta múltiples codificaciones como fallback
- Archivos binarios son ignorados automáticamente

### Rendimiento
- El procesamiento es rápido para archivos de texto normales
- Directorios grandes pueden tomar tiempo con `--recursive`
- Use `--preview` para evaluar el alcance antes del procesamiento

## 📊 Ejemplo de Salida

```
🧹 REMOVEDOR DE ICONOS EN CÓDIGO
================================

🔍 Procesando directorio: ./scripts
📁 Patrones de archivo: *.py, *.md
🔄 Recursivo: Sí
==================================================

📋 Archivos encontrados: 3

✅ Procesado: tracker.py
   📊 Caracteres removidos: 127
   💾 Guardado en: tracker_clean.py

✅ Procesado: menu-principal.ps1
   📊 Caracteres removidos: 89
   💾 Guardado en: menu-principal_clean.ps1

ℹ️  Sin cambios necesarios en: README.md

==================================================
📊 RESUMEN DEL PROCESAMIENTO:
   ✅ Archivos procesados: 3
   ❌ Errores: 0
   📁 Total archivos: 3
```

## 🚀 Casos de Uso

### Limpieza de Código para Producción
```batch
clean-icons.bat -d src -r -i -nb
```

### Preparar Archivos para Documentación Técnica
```batch
clean-icons.bat -d docs -r
```

### Verificar Qué Archivos Contienen Iconos
```batch
clean-icons.bat -d . -r -p
```

### Limpiar un Solo Archivo de Script
```batch
clean-icons.bat script.py -i
```

## 🔍 Troubleshooting

### Error: "Python no encontrado"
- Instale Python desde python.org
- O use el script de PowerShell directamente

### Error: "Execution Policy"
- Ejecute: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`
- O use el script batch que maneja esto automáticamente

### Archivos No Procesados
- Verifique que los patrones de archivo sean correctos
- Use `--preview` para ver qué archivos serían procesados
- Algunos archivos pueden estar bloqueados por otros procesos

## 📝 Notas de Desarrollo

- Los scripts mantienen la estructura y indentación original del código
- Solo se remueven los iconos/emojis, no se modifica otra funcionalidad
- Los scripts son seguros y crean backups por defecto
- Probado con archivos de hasta varios MB sin problemas de rendimiento
