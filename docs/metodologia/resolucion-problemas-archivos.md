# RESOLUCIÓN DE PROBLEMAS - SISTEMA DE ARCHIVOS

## 🔍 Problema: "Archivo no encontrado" a pesar de ruta correcta

### Causas Comunes:

#### 1. **Espacios en la ruta**
```
❌ Problemático: C:\Users\moral\OneDrive\Documentos\mi archivo.pdf
✅ Solución: "C:\Users\moral\OneDrive\Documentos\mi archivo.pdf" (con comillas)
```

#### 2. **Separadores de ruta incorrectos**
```
❌ Problemático: C:/Users/moral/file.pdf (en Windows)
✅ Correcto: C:\Users\moral\file.pdf 
✅ También funciona: C:\\Users\\moral\\file.pdf
```

#### 3. **Rutas relativas vs absolutas**
```
❌ Problemático: documents\file.pdf
✅ Mejor: C:\Users\moral\OneDrive\Documentos\file.pdf
```

#### 4. **Caracteres especiales**
```
❌ Problemático: C:\Users\moral\file (1).pdf
✅ Mejor: C:\Users\moral\file_1.pdf
```

### Mejoras Implementadas en el Sistema:

#### ✅ **Limpieza Automática de Rutas**
- Elimina comillas dobles y simples automáticamente
- Normaliza separadores de ruta
- Resuelve rutas absolutas

#### ✅ **Diagnóstico Mejorado**
```
🔍 Buscando archivo en: C:\Users\moral\OneDrive\Documentos\test-file.md
✅ Archivo copiado: test-file.md
📍 Ubicación: bootcamp\modulo-XX\clase-YY\contenido\test-file.md
```

#### ✅ **Sugerencias Inteligentes**
Cuando no encuentra un archivo, muestra archivos similares:
```
❌ Archivo no encontrado: C:\Users\moral\test.md
💡 Archivos similares encontrados:
   - C:\Users\moral\test-file.md
   - C:\Users\moral\testing.md
```

#### ✅ **Navegador de Archivos Integrado**
```
📁 Navegador de archivos para contenido de clase
Opciones:
  1. Escribir ruta completa
  2. Buscar en directorio actual  
  3. Buscar en directorio específico
```

### Flujo Recomendado de Uso:

#### **Opción 1: Ruta Directa (Expertos)**
1. Copiar ruta completa desde el explorador de archivos
2. Pegar en el sistema (se limpia automáticamente)

#### **Opción 2: Navegador Integrado (Recomendado)**
1. Seleccionar "2. Buscar en directorio actual" 
2. El sistema muestra archivos disponibles
3. Seleccionar por número

#### **Opción 3: Buscar en Directorio**
1. Especificar directorio donde buscar
2. Ver lista de archivos disponibles
3. Seleccionar archivo deseado

### Casos de Uso Típicos:

#### **Subir Presentación:**
```
Archivo: presentacion-modulo-3.pptx
Ubicación típica: C:\Users\[usuario]\OneDrive\Documentos\presentaciones\
Destino: bootcamp\modulo-03\clase-01\contenido\
```

#### **Añadir Imagen:**
```
Archivo: diagrama-arquitectura.png
Ubicación típica: C:\Users\[usuario]\Pictures\diagramas\
Destino: bootcamp\modulo-XX\clase-YY\actividades\ejercicio-1\imagenes\
```

#### **Documento PDF:**
```
Archivo: manual-aws-s3.pdf
Ubicación típica: C:\Users\[usuario]\Downloads\
Destino: bootcamp\modulo-XX\clase-YY\contenido\
```

## 🛠️ Resolución de Problemas Paso a Paso:

### **Si el archivo no se encuentra:**

1. **Verificar existencia:**
   ```bash
   # En PowerShell
   Test-Path "C:\Users\moral\mi-archivo.pdf"
   ```

2. **Usar navegador integrado:**
   - Opción más segura
   - Evita errores de tipeo
   - Muestra archivos realmente disponibles

3. **Verificar permisos:**
   - El archivo debe ser legible
   - No debe estar abierto en otra aplicación

4. **Revisar ruta:**
   - Sin caracteres especiales problemáticos
   - Longitud de ruta < 260 caracteres (Windows)

### **Formatos Soportados por Tipo:**

#### **Contenido:**
- Documentos: `.md`, `.txt`, `.pdf`, `.docx`
- Presentaciones: `.pptx`, `.pdf`

#### **Imágenes:**
- Formatos: `.jpg`, `.png`, `.gif`, `.svg`
- Tamaño recomendado: < 5MB

#### **Otros:**
- Código: `.py`, `.js`, `.html`, `.css`
- Datos: `.json`, `.csv`, `.xlsx`

---

## 🎯 **CONSEJO PRINCIPAL**

**Usa el navegador integrado del sistema** en lugar de escribir rutas manualmente. Es más confiable y evita errores de tipeo.

```
Opción recomendada: "2. Buscar en directorio actual"
```
