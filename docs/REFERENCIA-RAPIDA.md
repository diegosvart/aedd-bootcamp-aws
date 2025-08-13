# REFERENCIA RAPIDA - Bootcamp AWS System

## Iniciar el Sistema
```powershell
# Opcion 1: Menu interactivo (RECOMENDADO)
.\menu.ps1

# Opcion 2: Comando directo de validacion
.\scripts\validate-environment.ps1
```

## Menu Principal - Opciones Principales

| Opcion | Descripcion | Cuando Usar |
|--------|-------------|-------------|
| **[1]** | Ver estado actual | Al comenzar el dia |
| **[2]** | Iniciar nueva sesion | Antes de estudiar una clase |
| **[3]** | Finalizar sesion | Despues de estudiar |
| **[4]** | Cargar documentacion anterior | Si tienes material previo |
| **[5]** | Analizar contenido | Para extraer conceptos clave |
| **[6]** | Generar documentacion | Crear notas estructuradas |
| **[7]** | Ver dashboard | Revisar progreso general |
| **[8]** | Actualizar dashboard | Despues de cambios |

## Menu Principal - Herramientas de Sistema

| Opcion | Descripcion | Cuando Usar |
|--------|-------------|-------------|
| **[T]** | Ejecutar pruebas | Si hay problemas |
| **[V]** | Validar entorno | Primera vez o errores |
| **[D]** | Demo interactiva | Para aprender el sistema |
| **[H]** | Ayuda completa | Dudas o referencia |
| **[Q]** | Salir | Terminar sesion |

## Flujo Tipico de Uso

### Sesion Nueva (Primera Vez)
1. `.\menu.ps1` → **[V]** Validar entorno
2. **[1]** Ver estado actual
3. **[2]** Iniciar sesion (ej: clase-01)
4. **[4]** Cargar contenido si tienes material
5. *[Estudiar la clase]*
6. **[3]** Finalizar sesion
7. **[6]** Generar documentacion
8. **[8]** Actualizar dashboard

### Sesion Continua (Dia a Dia)
1. `.\menu.ps1` → **[1]** Ver estado
2. **[2]** Iniciar nueva clase
3. *[Estudiar]*
4. **[3]** Finalizar sesion
5. **[8]** Actualizar dashboard

### Recuperar Clases Anteriores
1. `.\menu.ps1` → **[4]** Cargar documentacion
2. Seleccionar clase (ej: clase-03)
3. Elegir archivo de contenido
4. **[6]** Generar documentacion
5. **[7]** Ver resultado en dashboard

## Comandos Directos (Sin Menu)

### Gestion Basica
```powershell
# Estado actual
.\scripts\content-analyzer.ps1 status

# Iniciar clase
.\scripts\content-analyzer.ps1 start clase-01

# Finalizar clase
.\scripts\content-analyzer.ps1 end clase-01
```

### Analisis de Contenido
```powershell
# Cargar y generar documentacion completa
.\scripts\content-analyzer.ps1 load clase-02 "ruta\archivo.txt"

# Solo analizar (sin generar docs)
.\scripts\content-analyzer.ps1 analyze clase-02 "ruta\archivo.txt"

# Generar documentacion de clase existente
.\scripts\content-analyzer.ps1 generate clase-02
```

### Dashboard y Reportes
```powershell
# Actualizar dashboard
.\scripts\generate-dashboard.ps1

# Ver detalles de clase especifica
.\scripts\content-analyzer.ps1 details clase-01
```

### Pruebas y Validacion
```powershell
# Validar entorno completo
.\scripts\validate-environment.ps1

# Pruebas completas
.\scripts\run-tests.ps1 -RunAll

# Demo automatica
.\scripts\demo-system.ps1 -AutoRun
```

## Solucion de Problemas Comunes

### "No se puede ejecutar scripts"
```powershell
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### "Python no encontrado"
1. Instalar Python desde https://python.org
2. Reiniciar PowerShell
3. Ejecutar: `.\scripts\validate-environment.ps1`

### "Archivo no encontrado"
1. Verificar que estas en la carpeta correcta del proyecto
2. Ejecutar: `.\menu.ps1` desde la raiz
3. Usar opcion **[V]** para validar

### "Error de permisos"
1. Ejecutar PowerShell como administrador
2. Configurar politica: `Set-ExecutionPolicy RemoteSigned -Scope CurrentUser`
3. Reiniciar PowerShell normal

### "Sistema no responde"
1. Presionar Ctrl+C para cancelar
2. Ejecutar: `.\scripts\validate-environment.ps1`
3. Si persiste: `.\scripts\run-tests.ps1 -RunAll`

## Archivos Importantes

| Archivo | Descripcion |
|---------|-------------|
| `tracking.json` | Base de datos de sesiones y progreso |
| `dashboard.md` | Dashboard visual actualizado |
| `clases/clase-XX/` | Documentacion generada por clase |
| `ejemplos/` | Archivos de contenido de muestra |
| `scripts/` | Todas las herramientas del sistema |

## Enlaces Rapidos de Documentacion

- [README.MD](./README.MD) - Documentacion completa
- [TESTING.md](./TESTING.md) - Instrucciones de prueba detalladas
- [recursos/guia-seguimiento.md](./recursos/guia-seguimiento.md) - Guia del sistema de tracking
- [recursos/guia-analisis-contenido.md](./recursos/guia-analisis-contenido.md) - Como cargar clases anteriores

---
*Referencia rapida del sistema. Para ayuda completa usar: `.\menu.ps1` → [H]*
