# GESTIÓN DE ENUNCIADOS - ACTIVIDADES Y LABORATORIOS

## 🎯 Opciones para Crear Enunciados

El sistema de gestión de clases permite dos modalidades para definir enunciados de actividades:

### **Opción 1: 💬 Escribir Texto del Enunciado**
Crear el enunciado directamente en el sistema mediante texto interactivo.

#### **Ventajas:**
- ✅ Rápido y directo
- ✅ Formato markdown automático  
- ✅ Template con estructura predefinida
- ✅ Metadata automática (fecha, tipo de actividad)

#### **Flujo de uso:**
1. Seleccionar "Escribir texto del enunciado"
2. Introducir descripción de la actividad línea por línea
3. Terminar con "END" para finalizar o "CANCEL" para cancelar
4. El sistema genera archivo `enunciado.md` con estructura completa

#### **Template generado automáticamente:**
```markdown
# Enunciado: [nombre-actividad]

**Tipo**: [tipo-actividad]  
**Fecha**: [fecha-actual]

## Descripción de la actividad
[texto-introducido-por-usuario]

## Entregables esperados
*[Especificar qué debe entregar el estudiante]*

## Criterios de evaluación
*[Definir cómo se evaluará la actividad]*
```

---

### **Opción 2: 📎 Subir Archivo con el Enunciado**
Importar un archivo existente que contenga el enunciado completo.

#### **Ventajas:**
- ✅ Reutilización de material existente
- ✅ Formato complejo con imágenes, tablas, etc.
- ✅ Colaboración con otros instructores
- ✅ Backup automático de versiones anteriores

#### **Formatos soportados:**
- **📝 Markdown**: `.md` (recomendado para GitHub/Git)
- **📄 Texto plano**: `.txt` (compatible universal)
- **📄 Word**: `.docx` (formato empresarial)
- **📄 PDF**: `.pdf` (formato final, inmutable)

#### **Flujo de uso:**
1. Seleccionar "Subir archivo con el enunciado"
2. Usar navegador de archivos integrado
3. Seleccionar archivo desde sistema de archivos
4. El sistema copia el archivo y crea metadata automática

#### **Metadata generada:**
```markdown
# Metadata del Enunciado

**Actividad**: [nombre-actividad]  
**Tipo**: [tipo-actividad]  
**Fecha**: [fecha-actual]  
**Archivo original**: [nombre-archivo-original]

## Información adicional
*[Agregar cualquier contexto adicional sobre el enunciado]*
```

---

## 📁 Estructura de Archivos Resultante

Independientemente de la opción elegida, la estructura es consistente:

```
actividad-nombre/
├── enunciado/
│   ├── enunciado.md          # Enunciado principal (opción 1)
│   ├── [archivo-subido]      # Archivo original (opción 2)
│   ├── metadata.md           # Metadata (solo opción 2)
│   └── ...
├── imagenes/
├── contenido/
└── activity-config.json     # Configuración de la actividad
```

---

## 🎯 Casos de Uso Recomendados

### **📝 Usar "Escribir Texto" cuando:**
- Crear enunciados simples y directos
- Necesitas el template automático con estructura pedagógica
- Es una actividad nueva sin material previo
- Quieres mantener formato markdown consistente

**Ejemplo:** Ejercicios de práctica, tareas cortas, preguntas de reflexión

### **📎 Usar "Subir Archivo" cuando:**
- Tienes material existente bien desarrollado
- El enunciado incluye elementos complejos (diagramas, tablas)
- Colaboras con otros instructores que usan formatos específicos
- Necesitas reutilizar enunciados de módulos anteriores

**Ejemplo:** Laboratorios detallados, proyectos complejos, evaluaciones formales

---

## ✨ Mejores Prácticas

### **Para Enunciados de Texto:**
1. **Ser específico** en la descripción de tareas
2. **Incluir contexto** del problema o situación
3. **Definir entregables claros** y medibles
4. **Establecer criterios** de evaluación objetivos

### **Para Archivos Subidos:**
1. **Usar nombres descriptivos** para los archivos
2. **Incluir versión** en el nombre si es relevante
3. **Verificar formato** antes de subir
4. **Mantener respaldo** del archivo original

### **General:**
- **Revisar ortografía** y gramática
- **Usar lenguaje claro** y profesional
- **Incluir recursos** de apoyo cuando sea necesario
- **Establecer plazos** realistas

---

## 🔄 Navegación y Cancelación

En cualquier momento durante la creación del enunciado:

- **"0"** o **"CANCEL"**: Cancelar y volver al menú anterior
- **"END"**: Finalizar creación (solo para texto)
- **Navegador de archivos**: Opción "← Cancelar" disponible

El sistema **mantiene el estado** de la actividad, por lo que cancelar la creación del enunciado no elimina la estructura de la actividad ya creada.

---

## 📊 Ejemplo de Flujo Completo

```
🎓 Crear actividad "Diseño de Arquitectura"
  ├── 📋 Crear enunciado
  │   ├── Opción 1: Escribir texto ← Usuario selecciona
  │   │   ├── "Los estudiantes deben diseñar..." 
  │   │   ├── "Contexto: TechCorp Solutions..."
  │   │   └── "END" 
  │   └── ✅ enunciado.md creado con template
  ├── 🖼️ Añadir imágenes (opcional)
  ├── 📄 Añadir contenido (opcional) 
  └── ✅ Actividad completa
```

Este sistema flexible permite adaptar el flujo de trabajo a diferentes estilos de enseñanza y tipos de contenido, manteniendo siempre la consistencia en la estructura final.
