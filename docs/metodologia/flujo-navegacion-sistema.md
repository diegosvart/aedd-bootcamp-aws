# FLUJO DE NAVEGACIÓN DEL SISTEMA - BOOTCAMP AWS

## 🎯 Concepto General

El sistema funciona con una **estructura híbrida** que combina:
1. **Contenido general del módulo** (compartido)
2. **Clases específicas** (contenido individual por clase)
3. **Generación dinámica** de clases según necesidades

## 🏗️ Arquitectura del Sistema

```
bootcamp/
├── modulo-XX-nombre/
│   ├── contenido-modulo.md           # 📋 Información oficial del módulo
│   ├── laboratorio/                  # 🔬 Recursos generales del módulo
│   │   ├── nombre/
│   │   ├── imagenes/
│   │   └── contenido/
│   ├── recursos/                     # 📚 Material complementario general
│   │   └── archivos_complementarios/
│   ├── tareas/                       # 📝 Asignaciones generales
│   │   ├── nombre/
│   │   ├── imagenes/
│   │   └── contenido/
│   └── clase-XX/                     # 🎓 CLASES DINÁMICAS (generadas bajo demanda)
│       ├── clase-overview.md         # 📊 Descripción y navegación de la clase
│       ├── contenidos/               # 📖 Material teórico específico
│       ├── actividades/              # 🎯 Ejercicios de aprendizaje
│       ├── practica/                 # 🛠️ Ejercicios prácticos
│       ├── imagenes/                 # 🖼️ Recursos visuales específicos
│       ├── laboratorio/              # 🔬 Labs específicos de la clase
│       │   ├── nombre/
│       │   ├── imagenes/
│       │   └── contenido/
│       ├── recursos/                 # 📚 Recursos específicos de la clase
│       │   └── archivos_complementarios/
│       └── tareas/                   # 📝 Tareas específicas de la clase
│           ├── nombre/
│           ├── imagenes/
│           └── contenido/
```

## 🚀 Flujo de Uso del Sistema

### **Paso 1: Punto de Entrada**
```bash
python utilities/class_generator.py
```

### **Paso 2: Selección de Módulo**
El sistema muestra todos los módulos disponibles:
```
📚 Módulos disponibles:
  1. Modulo 01 Orientacion Perfil Metodologia
  2. Modulo 02 Rol Arquitecto Ciclo Vida  
  3. Modulo 03 Caracteristicas Patrones Arquitectonicos
  4. ...
```

### **Paso 3: Generación de Clase**
- **Automático**: Sistema sugiere `clase-01`, `clase-02`, etc.
- **Personalizado**: Usuario puede especificar nombre custom
- **Con fecha**: Se registra automáticamente la fecha de creación

### **Paso 4: Estructura Generada**
```
🎉 CLASE CREADA EXITOSAMENTE!
📊 Reporte de creación:
   • Nombre: clase-01
   • Módulo: modulo-03-caracteristicas-patrones-arquitectonicos  
   • Fecha: 2025-08-12 23:30
   • Elementos creados: 25
   • Overview: clase-overview.md
```

## 📋 Flujo de Navegación por Tipo de Usuario

### **🎓 Para Estudiantes:**

1. **Inicio de clase**: 
   ```
   modulo-XX/clase-YY/clase-overview.md  # Leer objetivos y estructura
   ```

2. **Material teórico**: 
   ```
   modulo-XX/clase-YY/contenidos/        # Estudiar conceptos
   ```

3. **Práctica guiada**: 
   ```
   modulo-XX/clase-YY/actividades/       # Realizar ejercicios
   ```

4. **Aplicación práctica**: 
   ```
   modulo-XX/clase-YY/practica/          # Implementar soluciones
   ```

5. **Laboratorios**: 
   ```
   modulo-XX/clase-YY/laboratorio/       # Experimentos específicos
   modulo-XX/laboratorio/                # Labs generales del módulo
   ```

6. **Recursos adicionales**: 
   ```
   modulo-XX/clase-YY/recursos/          # Material específico
   modulo-XX/recursos/                   # Material general
   ```

7. **Evaluación**: 
   ```
   modulo-XX/clase-YY/tareas/            # Tareas específicas
   modulo-XX/tareas/                     # Tareas generales
   ```

### **👨‍🏫 Para Instructores:**

1. **Planificación**: 
   ```
   modulo-XX/contenido-modulo.md         # Revisar objetivos oficiales
   ```

2. **Crear nueva clase**: 
   ```bash
   python utilities/class_generator.py   # Generar estructura
   ```

3. **Desarrollo de contenido**: 
   ```
   modulo-XX/clase-YY/contenidos/        # Crear material teórico
   modulo-XX/clase-YY/actividades/       # Diseñar ejercicios  
   modulo-XX/clase-YY/practica/          # Preparar prácticas
   ```

4. **Recursos complementarios**: 
   ```
   modulo-XX/clase-YY/recursos/          # Añadir material específico
   modulo-XX/recursos/                   # Material general del módulo
   ```

5. **Evaluaciones**: 
   ```
   modulo-XX/clase-YY/laboratorio/       # Labs específicos
   modulo-XX/clase-YY/tareas/            # Tareas específicas
   ```

## 🔄 Patrones de Navegación

### **Navegación Vertical (Dentro de una clase):**
```
clase-overview.md → contenidos/ → actividades/ → practica/ → laboratorio/ → tareas/
```

### **Navegación Horizontal (Entre niveles):**
```
Específico de clase:  clase-XX/laboratorio/
                           ↕ complementa
General del módulo:   modulo-XX/laboratorio/
```

### **Navegación Temporal:**
```
clase-01 → clase-02 → clase-03 → ... → evaluación final
```

## 📊 Beneficios del Sistema

### **✅ Flexibilidad:**
- Genera clases bajo demanda
- Estructura consistente pero adaptable
- Separación clara entre contenido general y específico

### **✅ Escalabilidad:**
- Ilimitadas clases por módulo
- Estructura reutilizable
- Sistema de backup automático

### **✅ Organización:**
- Jerarquía clara de navegación
- Documentación automática
- Flujo de trabajo definido

### **✅ Mantenibilidad:**
- Generación automatizada
- Consistencia en nomenclatura
- Trazabilidad de cambios

## 🎯 Casos de Uso Típicos

### **Caso 1: Clase Teórica**
```
contenidos/     # ← Material principal
actividades/    # ← Ejercicios conceptuales
recursos/       # ← Referencias adicionales
imagenes/       # ← Diagramas y gráficos
```

### **Caso 2: Clase Práctica**
```
practica/       # ← Material principal  
laboratorio/    # ← Experimentos hands-on
contenidos/     # ← Fundamentos teóricos
tareas/         # ← Evaluación práctica
```

### **Caso 3: Clase Mixta**
```
clase-overview.md  # ← Planificación completa
contenidos/        # ← Base teórica
actividades/       # ← Ejercicios guiados
practica/          # ← Implementación
laboratorio/       # ← Validación experimental
tareas/            # ← Evaluación integral
```

---

## 🚀 **INICIO RÁPIDO**

**Para generar tu primera clase:**
```bash
cd bootcamp-aws
python utilities/class_generator.py
```

**El sistema te guiará paso a paso para crear una estructura completa y comenzar a desarrollar contenido inmediatamente.**
