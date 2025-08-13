#!/usr/bin/env python3
"""
Procesador de archivos PDF para extracción de contenido académico
Extrae APRENDIZAJES ESPERADOS y CRITERIOS DE EVALUACIÓN de módulos formativos
"""

import os
import re
from typing import Dict, List, Tuple

def setup_pdf_libraries():
    """
    Configura las librerías necesarias para procesamiento de PDF
    """
    libraries = [
        "PyPDF2",
        "pdfplumber", 
        "pdfminer.six",
        "python-docx"
    ]
    
    print("Instalando librerías para procesamiento de PDF...")
    for lib in libraries:
        os.system(f"pip install {lib}")
    
    print("Librerías instaladas correctamente.")

def extract_modulo_info(text: str) -> Dict[str, any]:
    """
    Extrae información específica de un módulo desde texto
    
    Args:
        text: Contenido del módulo en texto plano
        
    Returns:
        Diccionario con información estructurada del módulo
    """
    modulo_info = {
        "nombre": "",
        "horas": "",
        "competencia": "",
        "aprendizajes_esperados": [],
        "criterios_evaluacion": [],
        "contenidos": []
    }
    
    # Patrones regex para extraer información
    patterns = {
        "nombre": r"Nombre:\s*(.+)",
        "horas": r"N° de horas asociadas al módulo:\s*(\d+\.?\d*)",
        "competencia": r"Competencia del módulo:\s*(.+?)(?=APRENDIZAJES|$)",
        "aprendizajes": r"APRENDIZAJES ESPERADOS:(.*?)(?=CRITERIOS|CONTENIDOS|$)",
        "criterios": r"CRITERIOS DE EVALUACIÓN:(.*?)(?=CONTENIDOS|$)",
        "contenidos": r"CONTENIDOS:(.*?)(?=---|\Z)"
    }
    
    for key, pattern in patterns.items():
        match = re.search(pattern, text, re.DOTALL | re.IGNORECASE)
        if match:
            content = match.group(1).strip()
            
            if key == "aprendizajes":
                modulo_info["aprendizajes_esperados"] = parse_aprendizajes(content)
            elif key == "criterios":
                modulo_info["criterios_evaluacion"] = parse_criterios(content)
            elif key == "contenidos":
                modulo_info["contenidos"] = parse_contenidos(content)
            else:
                modulo_info[key] = content
    
    return modulo_info

def parse_aprendizajes(text: str) -> List[str]:
    """
    Parsea los aprendizajes esperados desde el texto
    """
    aprendizajes = []
    
    # Buscar patrones numerados (1., 2., etc.)
    pattern = r"(\d+\.?\d*)\s*([A-Z][^\.]+(?:\.[^\.]*)*)"
    matches = re.findall(pattern, text, re.MULTILINE)
    
    for num, content in matches:
        aprendizajes.append({
            "numero": num,
            "descripcion": content.strip()
        })
    
    return aprendizajes

def parse_criterios(text: str) -> List[str]:
    """
    Parsea los criterios de evaluación desde el texto
    """
    criterios = []
    
    # Buscar patrones con numeración (1.1, 2.1, etc.)
    pattern = r"(\d+\.\d+)\s*([A-Z][^\.]+(?:\.[^\.]*)*)"
    matches = re.findall(pattern, text, re.MULTILINE)
    
    for num, content in matches:
        criterios.append({
            "codigo": num,
            "descripcion": content.strip()
        })
    
    return criterios

def parse_contenidos(text: str) -> List[str]:
    """
    Parsea los contenidos desde el texto
    """
    contenidos = []
    lines = text.split('\n')
    
    for line in lines:
        line = line.strip()
        if line and not line.isspace():
            contenidos.append(line)
    
    return contenidos

def generate_module_markdown(modulo_info: Dict) -> str:
    """
    Genera archivo markdown estructurado para un módulo
    """
    md_content = f"""# {modulo_info['nombre']}

**Duración:** {modulo_info['horas']} horas  
**Competencia:** {modulo_info['competencia']}

## APRENDIZAJES ESPERADOS

"""
    
    for i, aprendizaje in enumerate(modulo_info['aprendizajes_esperados'], 1):
        md_content += f"### {i}. {aprendizaje['descripcion']}\n\n"
    
    md_content += "## CRITERIOS DE EVALUACIÓN\n\n"
    
    for criterio in modulo_info['criterios_evaluacion']:
        md_content += f"**{criterio['codigo']}** {criterio['descripcion']}\n\n"
    
    md_content += "## CONTENIDOS\n\n"
    
    for contenido in modulo_info['contenidos']:
        md_content += f"- {contenido}\n"
    
    return md_content

def process_pdf_content(pdf_path: str) -> List[Dict]:
    """
    Procesa el contenido completo del PDF y extrae información de módulos
    
    Args:
        pdf_path: Ruta al archivo PDF
        
    Returns:
        Lista de diccionarios con información de cada módulo
    """
    try:
        import pdfplumber
        
        modulos = []
        
        with pdfplumber.open(pdf_path) as pdf:
            full_text = ""
            
            # Extraer todo el texto
            for page in pdf.pages:
                full_text += page.extract_text() + "\n"
        
        # Dividir por módulos
        module_sections = re.split(r'MÓDULO FORMATIVO N°\s*\d+', full_text)
        
        for i, section in enumerate(module_sections[1:], 1):  # Omitir primera sección vacía
            modulo_info = extract_modulo_info(f"MÓDULO FORMATIVO N° {i}" + section)
            modulos.append(modulo_info)
        
        return modulos
        
    except ImportError:
        print("Error: Librerías de PDF no instaladas. Ejecute setup_pdf_libraries() primero.")
        return []
    except Exception as e:
        print(f"Error procesando PDF: {e}")
        return []

def main():
    """
    Función principal para procesamiento interactivo
    """
    print("=== PROCESADOR DE PDF PARA BOOTCAMP ===")
    print()
    
    # Verificar si las librerías están instaladas
    try:
        import pdfplumber
        print("✅ Librerías de PDF disponibles")
    except ImportError:
        print("❌ Librerías de PDF no encontradas")
        respuesta = input("¿Desea instalar las librerías necesarias? (s/n): ")
        if respuesta.lower() == 's':
            setup_pdf_libraries()
        else:
            print("Proceso cancelado. Instale las librerías manualmente.")
            return
    
    # Solicitar ruta del PDF
    pdf_path = input("Ingrese la ruta completa del archivo PDF: ").strip('"')
    
    if not os.path.exists(pdf_path):
        print(f"❌ Archivo no encontrado: {pdf_path}")
        return
    
    print(f"📄 Procesando: {pdf_path}")
    
    # Procesar PDF
    modulos = process_pdf_content(pdf_path)
    
    if modulos:
        print(f"✅ Procesados {len(modulos)} módulos")
        
        # Generar archivos markdown
        output_dir = "modulos_extraidos"
        os.makedirs(output_dir, exist_ok=True)
        
        for i, modulo in enumerate(modulos, 1):
            filename = f"{output_dir}/modulo_{i:02d}.md"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(generate_module_markdown(modulo))
            print(f"📝 Generado: {filename}")
        
        print(f"\n✅ Proceso completado. Archivos en: {output_dir}/")
    else:
        print("❌ No se pudieron extraer módulos del PDF")

if __name__ == "__main__":
    main()
