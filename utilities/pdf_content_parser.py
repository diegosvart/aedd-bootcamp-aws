#!/usr/bin/env python3
"""
Analizador Inteligente de Contenido PDF para Módulos de Bootcamp
Reorganiza texto desordenado de tablas PDF en estructura académica correcta
"""

import re
import json
from typing import Dict, List, Tuple
from dataclasses import dataclass

@dataclass
class ModuloInfo:
    """Estructura de datos para información de módulo"""
    numero: int
    nombre: str
    horas: float
    codigo: str = ""
    competencia: str = ""
    aprendizajes_esperados: List[str] = None
    criterios_evaluacion: List[str] = None
    contenidos: List[str] = None
    
    def __post_init__(self):
        if self.aprendizajes_esperados is None:
            self.aprendizajes_esperados = []
        if self.criterios_evaluacion is None:
            self.criterios_evaluacion = []
        if self.contenidos is None:
            self.contenidos = []

class PDFContentParser:
    """Parseador inteligente de contenido PDF desordenado"""
    
    def __init__(self):
        # Patrones para identificar secciones
        self.patterns = {
            'modulo_header': r'MÓDULO FORMATIVO N°\s*(\d+)',
            'nombre': r'Nombre\s+([A-ZÁÉÍÓÚÑ\s]+?)(?=N°|Código|$)',
            'horas': r'N°\s*de\s*horas[^0-9]*(\d+[,.]?\d*)',
            'codigo': r'Código\s*Módulo\s*([A-Z0-9]+)',
            'competencia': r'Competencia\s*del\s*módulo\s*([A-ZÁÉÍÓÚÑ][^.]*\.)',
            'aprendizaje_num': r'^(\d+)\.\s*([A-ZÁÉÍÓÚÑ][^.]*\.)',
            'criterio_num': r'^(\d+\.\d+)\s*([A-ZÁÉÍÓÚÑ][^.]*\.)',
            'contenido_num': r'^(\d+)\.\s*([A-ZÁÉÍÓÚÑ][^:]*:)'
        }
    
    def clean_text(self, text: str) -> str:
        """Limpia el texto eliminando espacios extras y caracteres problemáticos"""
        # Reemplazar múltiples espacios con uno solo
        text = re.sub(r'\s+', ' ', text)
        # Limpiar saltos de línea extra
        text = re.sub(r'\n\s*\n', '\n', text)
        # Eliminar espacios al inicio y final
        text = text.strip()
        return text
    
    def extract_basic_info(self, text: str) -> Dict[str, str]:
        """Extrae información básica del módulo"""
        info = {}
        
        # Número de módulo
        match = re.search(self.patterns['modulo_header'], text, re.IGNORECASE)
        if match:
            info['numero'] = int(match.group(1))
        
        # Nombre del módulo
        match = re.search(self.patterns['nombre'], text, re.IGNORECASE)
        if match:
            info['nombre'] = match.group(1).strip()
        
        # Horas
        match = re.search(self.patterns['horas'], text, re.IGNORECASE)
        if match:
            horas_str = match.group(1).replace(',', '.')
            info['horas'] = float(horas_str)
        
        # Código
        match = re.search(self.patterns['codigo'], text, re.IGNORECASE)
        if match:
            info['codigo'] = match.group(1).strip()
        
        # Competencia
        match = re.search(self.patterns['competencia'], text, re.IGNORECASE | re.DOTALL)
        if match:
            info['competencia'] = self.clean_text(match.group(1))
        
        return info
    
    def parse_aprendizajes_esperados(self, text: str) -> List[str]:
        """Extrae y organiza los aprendizajes esperados"""
        aprendizajes = []
        
        # Buscar sección de aprendizajes esperados
        ae_match = re.search(r'APRENDIZAJES\s*ESPERADOS[:\s]*(.*?)(?=CRITERIOS|CONTENIDOS|$)', 
                           text, re.IGNORECASE | re.DOTALL)
        
        if ae_match:
            ae_text = ae_match.group(1)
            
            # Buscar patrones numerados (1., 2., 3., etc.)
            pattern = r'(\d+)\.\s*([A-ZÁÉÍÓÚÑ][^.]*(?:\.[^.]*)*\.)'
            matches = re.findall(pattern, ae_text, re.MULTILINE | re.IGNORECASE)
            
            for num, content in matches:
                aprendizaje = self.clean_text(content)
                aprendizajes.append(f"{num}. {aprendizaje}")
        
        return aprendizajes
    
    def parse_criterios_evaluacion(self, text: str) -> List[str]:
        """Extrae y organiza los criterios de evaluación"""
        criterios = []
        
        # Buscar sección de criterios
        ce_match = re.search(r'CRITERIOS\s*DE\s*EVALUACIÓN[:\s]*(.*?)(?=CONTENIDOS|$)', 
                           text, re.IGNORECASE | re.DOTALL)
        
        if ce_match:
            ce_text = ce_match.group(1)
            
            # Buscar patrones con decimales (1.1, 1.2, 2.1, etc.)
            pattern = r'(\d+\.\d+)\s*([A-ZÁÉÍÓÚÑ][^.]*(?:\.[^.]*)*\.?)'
            matches = re.findall(pattern, ce_text, re.MULTILINE | re.IGNORECASE)
            
            for codigo, content in matches:
                criterio = self.clean_text(content)
                # Asegurar que termine con punto
                if not criterio.endswith('.'):
                    criterio += '.'
                criterios.append(f"{codigo} {criterio}")
        
        return criterios
    
    def parse_contenidos(self, text: str) -> List[str]:
        """Extrae y organiza los contenidos"""
        contenidos = []
        
        # Buscar sección de contenidos
        cont_match = re.search(r'CONTENIDOS[:\s]*(.*?)(?=PERFIL\s*DEL\s*FACILITADOR|$)', 
                             text, re.IGNORECASE | re.DOTALL)
        
        if cont_match:
            cont_text = cont_match.group(1)
            
            # Buscar patrones numerados con dos puntos
            pattern = r'(\d+)\.\s*([A-ZÁÉÍÓÚÑ][^:]*:.*?)(?=\d+\.|$)'
            matches = re.findall(pattern, cont_text, re.MULTILINE | re.IGNORECASE | re.DOTALL)
            
            for num, content in matches:
                contenido = self.clean_text(content)
                contenidos.append(f"{num}. {contenido}")
        
        return contenidos
    
    def parse_modulo(self, raw_text: str) -> ModuloInfo:
        """Parsea un módulo completo desde texto desordenado"""
        # Limpiar texto inicial
        text = self.clean_text(raw_text)
        
        # Extraer información básica
        basic_info = self.extract_basic_info(text)
        
        # Crear objeto ModuloInfo
        modulo = ModuloInfo(
            numero=basic_info.get('numero', 0),
            nombre=basic_info.get('nombre', ''),
            horas=basic_info.get('horas', 0.0),
            codigo=basic_info.get('codigo', ''),
            competencia=basic_info.get('competencia', '')
        )
        
        # Extraer secciones específicas
        modulo.aprendizajes_esperados = self.parse_aprendizajes_esperados(text)
        modulo.criterios_evaluacion = self.parse_criterios_evaluacion(text)
        modulo.contenidos = self.parse_contenidos(text)
        
        return modulo
    
    def generate_markdown(self, modulo: ModuloInfo) -> str:
        """Genera archivo markdown bien estructurado"""
        md_content = f"""# MÓDULO FORMATIVO N° {modulo.numero}
**Nombre:** {modulo.nombre}  
**N° de horas asociadas al módulo:** {modulo.horas}  
**Competencia del módulo:** {modulo.competencia}

## APRENDIZAJES ESPERADOS:

"""
        
        # Agregar aprendizajes esperados
        for aprendizaje in modulo.aprendizajes_esperados:
            md_content += f"### {aprendizaje}\n\n"
        
        # Agregar criterios de evaluación
        md_content += "## CRITERIOS DE EVALUACIÓN:\n\n"
        
        current_section = ""
        for criterio in modulo.criterios_evaluacion:
            # Extraer número de sección (1.1 -> 1, 2.1 -> 2, etc.)
            match = re.match(r'(\d+)\.', criterio)
            if match:
                section_num = match.group(1)
                if section_num != current_section:
                    current_section = section_num
                    md_content += f"\n### {section_num}. [Relacionado con Aprendizaje Esperado {section_num}]\n\n"
            
            md_content += f"**{criterio}**\n\n"
        
        # Agregar contenidos
        md_content += "## CONTENIDOS:\n\n"
        
        for contenido in modulo.contenidos:
            md_content += f"### {contenido}\n\n"
        
        # Agregar información adicional
        if modulo.codigo:
            md_content += f"""
## Información Adicional del Módulo
- **Código Módulo:** {modulo.codigo}
- **Modalidad:** Presencial/Online (adaptable)
- **Adaptabilidad:** Este módulo puede ser adaptado por el ejecutor para desarrollo online

## Objetivos de Aprendizaje
"""
            # Generar objetivos basados en aprendizajes esperados
            for aprendizaje in modulo.aprendizajes_esperados:
                # Extraer palabras clave para objetivos
                objective = aprendizaje.lower().replace('reconocer', 'Reconocer').replace('analizar', 'Analizar').replace('describir', 'Describir')
                md_content += f"- [ ] {objective}\n"
        
        return md_content
    
    def process_raw_content(self, raw_text: str, output_file: str = None) -> ModuloInfo:
        """Procesa contenido crudo y opcionalmente guarda en archivo"""
        print("🔄 Procesando contenido del módulo...")
        
        # Parsear módulo
        modulo = self.parse_modulo(raw_text)
        
        # Mostrar información extraída
        print(f"✅ Módulo {modulo.numero}: {modulo.nombre}")
        print(f"   📊 Horas: {modulo.horas}")
        print(f"   📋 Código: {modulo.codigo}")
        print(f"   🎯 Aprendizajes: {len(modulo.aprendizajes_esperados)}")
        print(f"   ✅ Criterios: {len(modulo.criterios_evaluacion)}")
        print(f"   📚 Contenidos: {len(modulo.contenidos)}")
        
        # Generar markdown si se especifica archivo
        if output_file:
            markdown_content = self.generate_markdown(modulo)
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(markdown_content)
            print(f"📝 Archivo generado: {output_file}")
        
        return modulo

def main():
    """Función principal para uso interactivo"""
    print("=== PROCESADOR INTELIGENTE DE CONTENIDO PDF ===")
    print("📋 Pega el contenido desordenado del PDF y se reorganizará automáticamente")
    print()
    
    parser = PDFContentParser()
    
    # Solicitar contenido
    print("📝 Pega aquí el contenido completo del módulo (Ctrl+C para terminar):")
    lines = []
    try:
        while True:
            line = input()
            lines.append(line)
    except KeyboardInterrupt:
        pass
    
    raw_content = '\n'.join(lines)
    
    if not raw_content.strip():
        print("❌ No se proporcionó contenido.")
        return
    
    # Procesar contenido
    modulo = parser.process_raw_content(raw_content)
    
    # Preguntar si generar archivo
    response = input("\n¿Generar archivo markdown? (s/n): ").lower()
    if response == 's':
        filename = f"modulo_{modulo.numero:02d}_procesado.md"
        parser.process_raw_content(raw_content, filename)
    
    print("\n✅ Procesamiento completado!")

if __name__ == "__main__":
    main()
