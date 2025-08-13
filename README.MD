# AWS CLOUD ARCHITECTURE BOOTCAMP

Sistema de gestión y seguimiento para el bootcamp profesional de **Fundamentos de Arquitectura Cloud con AWS** - Programa certificado de 162 horas académicas.

## 🎓 Sistema de Generación de Clases

### **Generador Dinámico de Clases**
Herramienta interactiva para crear clases completas con estructura estándar:

```bash
# Generar nueva clase
python utilities/class_generator.py
```

### **Características del Generador:**
- ✅ **Selección interactiva** de módulos disponibles
- ✅ **Numeración automática** (clase-01, clase-02, ...)
- ✅ **Nombres personalizados** según temática específica
- ✅ **Estructura completa** con documentación automática
- ✅ **Fecha de creación** registrada automáticamente

### **Estructura Generada por Clase:**
```
clase-XX/
├── clase-overview.md      # 📊 Guía de navegación y objetivos
├── contenidos/            # 📖 Material teórico y conceptual
├── actividades/           # 🎯 Ejercicios de aprendizaje
├── practica/              # 🛠️ Ejercicios prácticos
├── imagenes/              # 🖼️ Recursos visuales
├── laboratorio/           # 🔬 Laboratorios específicos
├── recursos/              # 📚 Material complementario específico
└── tareas/                # 📝 Asignaciones específicas
```

### **Flujo de Navegación:**
1. **📋 Inicio**: Leer `clase-overview.md` para objetivos
2. **📚 Teoria**: Estudiar material en `contenidos/`  
3. **🎯 Práctica guiada**: Resolver `actividades/`
4. **🛠️ Aplicación**: Implementar en `practica/`
5. **🔬 Laboratorios**: Experimentar hands-on
6. **📝 Evaluación**: Completar `tareas/`

**📖 Documentación completa:** [`docs/metodologia/flujo-navegacion-sistema.md`](docs/metodologia/flujo-navegacion-sistema.md)

---

## Programa Académico Oficial

**Duración Total:** 162 horas académicas  
**Modalidad:** Teórico-práctica con laboratorios hands-on  
**Certificación:** Fundamentos de Arquitectura Cloud - AWS Solutions Architect  

## Módulos del Programa

### **MÓDULO 1: ORIENTACIÓN, PERFIL Y METODOLOGÍA** (9 horas)
**Competencia:** Análisis de competencias profesionales y metodología de aprendizaje para arquitectura cloud.

### **MÓDULO 2: ROL DEL ARQUITECTO EN EL CICLO DE VIDA DEL SOFTWARE** (12 horas)
**Competencia:** Valorar el ámbito del arquitecto y pilares fundamentales del proceso de arquitecturación.

### **MÓDULO 3: CARACTERÍSTICAS Y PATRONES ARQUITECTÓNICOS** (30 horas)
**Competencia:** Identificar características y patrones arquitectónicos para aplicar la arquitectura correcta según contexto.

### **MÓDULO 4: INTRODUCCIÓN AL CLOUD COMPUTING** (15 horas)
**Competencia:** Aplicar fundamentos de cloud computing y valorar servicios y modelos de distribución cloud.

### **MÓDULO 5: SERVICIOS DE COMPUTE DE AWS** (24 horas)
**Competencia:** Utilizar servicios de compute de AWS para resolver problemáticas de negocio.

### **MÓDULO 6: SERVICIOS DE STORAGE Y DATABASE DE AWS** (21 horas)
**Competencia:** Utilizar servicios de storage y database para resolver problemáticas de almacenamiento y gestión de datos.

### **MÓDULO 7: SERVICIOS DE NETWORKING DE AWS** (18 horas)
**Competencia:** Utilizar servicios de networking para resolver problemáticas de conectividad y redes.

### **MÓDULO 8: DISEÑO DE ARQUITECTURAS RESILIENTES** (21 horas)
**Competencia:** Diseñar arquitecturas resilientes aplicando principios de alta disponibilidad y recuperación ante desastres.

### **MÓDULO 9: SEGURIDAD Y COMPLIANCE** (18 horas)
**Competencia:** Implementar estrategias de seguridad y compliance aplicando defensa en profundidad y marcos regulatorios.

### **MÓDULO 10: OPTIMIZACIÓN DE COSTOS** (15 horas)
**Competencia:** Implementar estrategias de optimización de costos usando rightsizing y modelos de pricing.

### **MÓDULO 11: DESARROLLO DE EMPLEABILIDAD** (9 horas)
**Competencia:** Desarrollar habilidades de empleabilidad para el mercado laboral de arquitectura cloud.

## Estructura del Proyecto

```
bootcamp-aws/
 README.MD                                           # Documentación principal
 docs/                                              # Documentación técnica y curricular
    metodologia/                                   # Metodología y estructura pedagógica
       metodologia_bootcamp.md                    # Metodología educativa oficial
       estructura_pedagogica.md                   # Estructura pedagógica completa
    MEJORAS-ANALISIS-INTELIGENTE.md               # Análisis y mejoras del sistema
    modulos_fundamentos_arquitectura_cloud.md     # Curriculum oficial completo
 data/                                              # Datos y configuraciones
    tracking.json                                 # Seguimiento de progreso académico
 utilities/                                         # Herramientas de gestión educativa
    file_manager.py                              # Gestión y limpieza de contenidos
    pdf_content_parser.py                        # Procesador inteligente de PDFs
    process_module.py                            # Actualizador de módulos
    remove_icons.py                              # Limpieza de elementos visuales
    README.md                                    # Documentación de herramientas
 scripts/                                          # Scripts de automatización académica
    tracker.py                                   # Sistema de seguimiento de progreso
    __init__.py
 bootcamp/                                         # CONTENIDO EDUCATIVO (11 MÓDULOS, 64 CLASES)
     modulo-01-orientacion-perfil-metodologia/     # 9h - 3 clases
        contenido-modulo.md                      # Descripción oficial del módulo
        clase-01/
           contenidos/                          # Material teórico
           imagenes/                            # Apoyo visual
           actividades/                         # Tareas estudiantiles
           practica/                            # Aplicación práctica
        clase-02/ [misma estructura]
        clase-03/ [misma estructura]
     modulo-02-rol-arquitecto-ciclo-vida/          # 12h - 4 clases
     modulo-03-caracteristicas-patrones-arquitectonicos/ # 30h - 10 clases
     modulo-04-introduccion-cloud-computing/       # 15h - 5 clases
     modulo-05-servicios-compute-aws/              # 24h - 8 clases
     modulo-06-servicios-storage-database-aws/    # 21h - 7 clases
     modulo-07-servicios-networking-aws/          # 18h - 6 clases
     modulo-08-diseno-arquitecturas-resilientes/  # 21h - 7 clases
     modulo-09-seguridad-compliance/              # 18h - 6 clases
     modulo-10-optimizacion-costos/               # 15h - 5 clases
     modulo-11-desarrollo-empleabilidad/          # 9h - 3 clases
```

## Estructura Pedagógica

Cada **clase** (3 horas aprox.) está organizada en 4 componentes:

### **contenidos/**
Material teórico estructurado, conceptos fundamentales, frameworks y mejores prácticas.

### **imagenes/**
Apoyo visual: diagramas, infografías, screenshots, mapas mentales y material multimedia.

### **actividades/**
Tareas y ejercicios para estudiantes: autoevaluaciones, análisis de casos, investigaciones.

### **practica/**
Aplicación práctica: laboratorios hands-on, configuraciones, implementaciones y proyectos.

## Metodología y Marco Pedagógico

Este bootcamp implementa una **metodología de aprendizaje activo** diseñada específicamente para la formación profesional en arquitectura cloud:

### **Documentación Metodológica**
- **[Metodología Bootcamp](docs/metodologia/metodologia_bootcamp.md)** - Marco pedagógico completo, principios de aprendizaje activo y estrategias de enseñanza
- **[Estructura Pedagógica](docs/metodologia/estructura_pedagogica.md)** - Organización curricular detallada, secuenciación de contenidos y progresión académica

### **Principios Fundamentales**
- **Aprendizaje Basado en Proyectos:** Cada módulo incluye implementaciones prácticas reales
- **Metodología Hands-On:** 60% práctica, 40% teoría para maximizar la retención
- **Progresión Incremental:** Construcción gradual de competencias complejas
- **Evaluación Continua:** Seguimiento constante del progreso mediante tracking automatizado

### **Sistema de Seguimiento**
- **Tracking automático** de horas académicas y progreso por módulo
- **Dashboard visual** del avance curricular y competencias adquiridas
- **Métricas de desempeño** para optimización del proceso de aprendizaje

## Tutorial de Inicio Rápido

### Paso 1: Preparar el Entorno

Antes de comenzar, asegúrate de tener:
- **Windows con PowerShell 5.1+** (incluido en Windows 10/11)
- **Python 3.7 o superior** ([Descargar aquí](https://python.org))

### Paso 2: Configurar Permisos de PowerShell

Abre PowerShell como administrador y ejecuta:
```powershell
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Paso 3: Acceder al Sistema

Navega a la carpeta del proyecto y ejecuta el menú principal:
```powershell
# Cambiar a la carpeta del proyecto
cd "c:\Users\moral\OneDrive\Documentos\repos\bootcamp-aws"

# Ejecutar el menu interactivo
.\menu.ps1
```

### Paso 4: Primera Validación

Cuando se abra el menú, selecciona la opción **[V] Validar configuración del entorno** para verificar que todo esté correcto.

### Paso 5: Flujo Básico de Uso

Una vez validado el entorno, sigue este flujo típico:

1. **Ver Estado:** Opción [1] - Verifica el progreso actual
2. **Iniciar Clase:** Opción [2] - Comenzar una nueva sesión de estudio
3. **Cargar Contenido:** Opción [4] - Si tienes material de clases anteriores
4. **Finalizar Clase:** Opción [3] - Terminar la sesión y registrar tiempo
5. **Generar Docs:** Opción [6] - Crear documentación automática
6. **Ver Dashboard:** Opción [7] - Revisar tu progreso general

### Ejemplo Práctico: Tu Primera Clase

```powershell
# 1. Ejecutar el menu
.\menu.ps1

# 2. En el menu, seleccionar opciones en este orden:
# [V] - Validar entorno (primera vez)
# [1] - Ver estado actual
# [2] - Iniciar sesión (elegir clase-01)
# [4] - Cargar contenido (usar archivo de ejemplo)
# [3] - Finalizar sesión después de estudiar
# [8] - Actualizar dashboard
# [7] - Ver progreso actualizado
```

### ¿Qué Hace Cada Componente?

- ** Dashboard:** Muestra tu progreso visual con estadísticas
- **Tracking:** Registra automáticamente tiempo de estudio
- ** Análisis:** Extrae conceptos clave de material anterior
- ** Generación:** Crea documentación estructurada automáticamente
- ** Validación:** Verifica que todo funcione correctamente

### Si Encuentras Problemas

1. **Error de permisos:** Ejecuta `Set-ExecutionPolicy RemoteSigned -Scope CurrentUser`
2. **Python no encontrado:** Instala Python desde [python.org](https://python.org)
3. **Archivos faltantes:** Ejecuta la opción [V] para diagnóstico
4. **Dudas generales:** Usa la opción [H] para ver ayuda completa

---

## Indice de Contenido

### Modulos del Bootcamp
1. [Módulo 1: Fundamentos de AWS](./bootcamp/modulo-01-fundamentos/)
2. [Módulo 2: Servicios de Computación](./bootcamp/modulo-02-computacion/)
3. [Módulo 3: Almacenamiento y Bases de Datos](./bootcamp/modulo-03-almacenamiento/)
4. [Módulo 4: Redes y Seguridad](./bootcamp/modulo-04-redes-seguridad/)
5. [Módulo 5: Monitoreo y Optimización](./bootcamp/modulo-05-monitoreo-optimizacion/)

### Documentación Detallada
- [Dashboard Interactivo](./docs/dashboard.md) - Vista rápida del progreso
- [Progreso del Bootcamp](./docs/progreso.md) - Seguimiento detallado de avance
- [Enlaces Útiles](./bootcamp/recursos-adicionales/enlaces-utiles.md) - Referencias importantes
- [Plantilla de Clase](./bootcamp/recursos-adicionales/plantilla-clase.md) - Formato estándar

### Sistema de Seguimiento
- [Archivo de Tracking](./data/tracking.json) - Datos de sesiones y progreso
- [Scripts de Gestión](./scripts/) - Herramientas para seguimiento automático
- [Analizador de Contenido](./scripts/content-analyzer.ps1) - Carga y análisis de clases anteriores

### Guías de Uso
- [Referencia Rápida](./docs/REFERENCIA-RAPIDA.md) - Comandos y opciones principales
- [Guía de Seguimiento](./bootcamp/recursos-adicionales/guia-seguimiento.md) - Cómo usar el sistema de tracking
- [Guía de Análisis](./bootcamp/recursos-adicionales/guia-analisis-contenido.md) - Carga de documentación anterior
- [Instrucciones de Prueba](./docs/TESTING.md) - Cómo probar el sistema completo### Scripts de Prueba y Validación
- [Validador de Entorno](./scripts/validate-environment.ps1) - Verificar configuración
- [Suite de Pruebas](./scripts/run-tests.ps1) - Pruebas automatizadas
- [Demostración](./scripts/demo-system.ps1) - Demo interactiva del sistema

### Clases por Módulo

#### Modulo 1: Fundamentos
- [Clase 1: Introducción a Cloud Computing y AWS](./bootcamp/modulo-01-fundamentos/clase-01-introduccion-cloud-aws/)
- [Clase 2: Consola de AWS y CLI](./bootcamp/modulo-01-fundamentos/clase-02-consola-cli-aws/)

#### Modulo 2: Computacion
- [Clase 3: Amazon EC2](./bootcamp/modulo-02-computacion/)
- [Clase 4: Amazon ECS y EKS](./bootcamp/modulo-02-computacion/)

#### Modulo 3: Almacenamiento
- [Clase 5: Amazon S3](./bootcamp/modulo-03-almacenamiento/)
- [Clase 6: Amazon RDS y DynamoDB](./bootcamp/modulo-03-almacenamiento/)

#### Modulo 4: Redes y Seguridad
- [Clase 7: Amazon VPC](./bootcamp/modulo-04-redes-seguridad/)
- [Clase 8: IAM y Seguridad](./bootcamp/modulo-04-redes-seguridad/)

#### Modulo 5: Monitoreo
- [Clase 9: CloudWatch y CloudTrail](./bootcamp/modulo-05-monitoreo-optimizacion/)
- [Clase 10: Cost Management](./bootcamp/modulo-05-monitoreo-optimizacion/)

## Estructura del Repositorio

```
bootcamp-aws/
 README.MD # Este archivo - Documentación principal del sistema
 menu.ps1 # Acceso rápido al menú interactivo
 
 bootcamp/ # CONTENIDO EDUCATIVO DEL BOOTCAMP
    modulo-01-fundamentos/
       README.md # Información del módulo
       clase-01-introduccion-cloud-aws/
          README.md # Información de la clase
          contenido-teorico/ # Presentaciones, documentos teóricos
          recursos-visuales/ # Diagramas, imágenes, capturas
          actividades/ # Ejercicios y tareas para estudiantes
          laboratorio/ # Guías prácticas paso a paso
          evaluacion/ # Criterios y rúbricas de evaluación
          material-fuente/ # Archivos originales para análisis
       clase-02-consola-cli-aws/
           [misma estructura]
    modulo-02-computacion/
    modulo-03-almacenamiento/
    modulo-04-redes-seguridad/
    modulo-05-monitoreo-optimizacion/
    proyectos-finales/ # Proyectos integradores
    certificaciones/ # Material para certificaciones AWS
    recursos-adicionales/ # Enlaces, guías generales
 
 docs/ # DOCUMENTACIÓN DEL SISTEMA
    dashboard.md # Dashboard interactivo de progreso
    progreso.md # Seguimiento de progreso
    REFERENCIA-RAPIDA.md # Comandos y opciones principales
    MEJORAS-ANALISIS-INTELIGENTE.md # Documentación de mejoras
    SOLUCION-PASO4-PDF.md # Solución para procesamiento PDF
    TESTING.md # Instrucciones de prueba
 
 data/ # DATOS DEL SISTEMA
    tracking.json # Datos de sesiones y progreso
 
 scripts/ #  HERRAMIENTAS DE GESTIÓN
    menu-principal.ps1 # Menú interactivo principal
    tracker.ps1 # Script PowerShell principal
    tracker.py # Script Python alternativo
    content-analyzer.ps1 # Analizador de contenido
    generate-dashboard.ps1 # Generador de dashboard
    validate-environment.ps1 # Validador de entorno
    run-tests.ps1 # Suite de pruebas
    demo-system.ps1 # Demostración interactiva
 
 utilities/ # UTILIDADES DEL SISTEMA
 ejemplos/ # CONTENIDO DE EJEMPLO PARA PRUEBAS
 evidencias/ #  CAPTURAS Y COMPROBANTES DEL PROGRESO
```

## Objetivos de Aprendizaje

- [ ] Comprender los fundamentos de AWS y cloud computing
- [ ] Dominar los servicios principales de AWS
- [ ] Implementar arquitecturas escalables y seguras
- [ ] Obtener certificación AWS Cloud Practitioner
- [ ] Desarrollar proyectos prácticos end-to-end
- [ ] Aplicar mejores prácticas de seguridad y costos

## Progreso Actual

- **Clases completadas:** 0/10
- **Laboratorios realizados:** 0
- **Proyectos finalizados:** 0
- **Horas de estudio:** 0

## Herramientas y Tecnologías

- **Cloud Provider:** Amazon Web Services (AWS)
- **CLI:** AWS CLI v2
- **IaC:** AWS CloudFormation, Terraform
- **Containerización:** Docker, Amazon ECS/EKS
- **Monitoreo:** CloudWatch, CloudTrail
- **Código:** Python, Node.js, Bash
- **Documentación:** Markdown

## Certificaciones Objetivo

- [ ] **AWS Certified Cloud Practitioner** (Foundational)
- [ ] **AWS Certified Solutions Architect Associate**
- [ ] **AWS Certified Developer Associate**

## Información del Bootcamp

- **Instructor:** [Nombre del instructor]
- **Duración:** [Duración del bootcamp]
- **Modalidad:** [Presencial/Virtual]
- **Inicio:** Agosto 2025

### Comandos Alternativos (Sin Menú)

Si prefieres usar comandos directos en lugar del menú interactivo:

```powershell
# Validar configuración
.\scripts\validate-environment.ps1

# Ver estado actual
.\scripts\content-analyzer.ps1 status

# Iniciar sesión de clase
.\scripts\content-analyzer.ps1 start clase-01

# Cargar contenido anterior
.\scripts\content-analyzer.ps1 load clase-01 "ejemplos\clase-01-contenido.txt"

# Finalizar sesión
.\scripts\content-analyzer.ps1 end clase-01

# Generar documentación
.\scripts\content-analyzer.ps1 generate clase-01

# Actualizar dashboard
.\scripts\generate-dashboard.ps1

# Ejecutar pruebas
.\scripts\run-tests.ps1 -RunAll
```

- **Instructor:** [Nombre del instructor]
- **Duración:** [Duración del bootcamp]
- **Modalidad:** [Presencial/Virtual]
- **Inicio:** Agosto 2025

## Log de Actividades y Seguimiento del Proyecto

### 📋 **[LOG COMPLETO DE ACTIVIDADES](PROJECT_LOG.md)**
**Archivo de seguimiento detallado** con:
- ✅ **Tareas completadas** con fechas y horarios específicos
- 🚧 **Tareas pendientes** organizadas por prioridad
- 📊 **Métricas de progreso** de módulos y clases
- 🎯 **Próximas actividades** recomendadas para continuar

### 🎯 **ESTADO ACTUAL DEL PROYECTO**
- **Última actividad:** Reorganización de archivos metodológicos (04/08/2025)
- **Módulos completados:** 2/11 (Módulo 1 y 2 con información oficial)
- **Clases desarrolladas:** 0/64 (estructura creada, contenido pendiente)
- **Próxima tarea:** Procesar Módulo 3 con información del PDF

### 🚧 **TAREAS PENDIENTES CRÍTICAS**

#### **Alta Prioridad - Contenido de Módulos**
- [ ] **Módulos 3-11**: Procesar información oficial del PDF (9 módulos restantes)
- [ ] **Validación de estructura**: Verificar integridad de todos los archivos base
- [ ] **Backup del proyecto**: Implementar sistema de respaldo automático

#### **Alta Prioridad - Desarrollo de Clases**
- [ ] **Clases 1.1-1.3**: Crear contenido completo del Módulo 1 (orientación profesional)
- [ ] **Clases 2.1-2.4**: Desarrollar material del Módulo 2 (rol del arquitecto) 
- [ ] **Template de clase**: Establecer formato estándar para todas las clases

#### **Media Prioridad - Herramientas**
- [ ] **Generador de contenido**: Script para crear material automáticamente
- [ ] **Procesador PDF mejorado**: Manejo avanzado de tablas complejas
- [ ] **Sistema de evaluación**: Rúbricas y criterios para cada módulo

### 📊 **PROGRESO DETALLADO**
- **Estructura base:** ✅ 100% (11 módulos, 64 clases, 256 directorios)
- **Información oficial:** ✅ 18% (2 módulos completados)
- **Contenido educativo:** ❌ 0% (pendiente desarrollo)
- **Herramientas de gestión:** ⚠️ 70% (funcional, mejoras pendientes)

### **Agosto 2025**
- **01/08/2025:** Inicio del proyecto - Configuración inicial del repositorio
- **02/08/2025:** Creación de estructura completa (11 módulos, 64 clases, 256 directorios)
- **03/08/2025:** Desarrollo de herramientas de procesamiento PDF y limpieza de contenido
- **04/08/2025:** Procesamiento completo de Módulos 1 y 2 con información oficial
- **04/08/2025:** Reorganización metodológica y creación de sistema de logging

### **Estado Actual (04/08/2025)**
- **Módulos procesados:** 2/11 ✅
- **Información oficial integrada:** Módulo 1 (MB00171) y Módulo 2 (MA03725)
- **Próxima sesión:** Procesar Módulo 3 con contenido del PDF oficial
- **Herramientas funcionales:** Procesador PDF, limpiador de contenido, tracking automático

---

*Última actualización: 04 de Agosto de 2025 - 12:45 PM*
*Sistema de logging automático implementado - Ver [PROJECT_LOG.md](PROJECT_LOG.md) para seguimiento detallado*