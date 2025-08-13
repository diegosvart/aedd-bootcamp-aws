#!/usr/bin/env python3
"""
Script para gestionar el seguimiento de sesiones del bootcamp AWS
"""
import json
import datetime
import os
from pathlib import Path

class BootcampTracker:
    def __init__(self, tracking_file="data/tracking.json"):
        self.tracking_file = Path(tracking_file)
        self.aws_docs_file = Path(__file__).parent.parent / "data" / "aws-services-documentation.json"
        self.data = self.load_data()
        self.load_aws_documentation()
    
    def load_data(self):
        """Cargar datos del archivo de seguimiento"""
        if self.tracking_file.exists():
            with open(self.tracking_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}
    
    def save_data(self):
        """Guardar datos al archivo de seguimiento"""
        with open(self.tracking_file, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, indent=2, ensure_ascii=False)
    
    def create_class_session(self, class_id):
        """Crear una nueva sesión de clase"""
        if not self.data.get('sessions'):
            self.data['sessions'] = {}
        
        class_info = self._get_class_info(class_id)
        
        self.data['sessions'][class_id] = {
            'class_id': class_id,
            'title': class_info.get('title', f'Clase {class_id}'),
            'module': class_info.get('module', 'General'),
            'status': 'pending',
            'creation_date': datetime.datetime.now().date().isoformat(),
            'start_time': None,
            'end_time': None,
            'duration_minutes': 0,
            'completion_percentage': 0,
            'topics_completed': [],
            'topics_pending': [],
            'notes': '',
            'lab_completed': False
        }
        
        self.save_data()
        print(f"Sesion creada para {class_id}: {class_info.get('title', class_id)}")
        return self.data['sessions'][class_id]
    
    def _get_class_info(self, class_id):
        """Obtener información de clase predefinida"""
        class_mapping = {
            'clase-01': {'title': 'Introducción a Cloud Computing y AWS', 'module': 'Fundamentos'},
            'clase-02': {'title': 'Consola AWS y CLI', 'module': 'Fundamentos'},
            'clase-03': {'title': 'Amazon EC2 - Computación', 'module': 'Servicios de Computación'},
            'clase-04': {'title': 'Contenedores y Serverless', 'module': 'Servicios de Computación'},
            'clase-05': {'title': 'Amazon S3 - Almacenamiento', 'module': 'Almacenamiento y Bases de Datos'},
            'clase-06': {'title': 'Bases de Datos AWS', 'module': 'Almacenamiento y Bases de Datos'},
            'clase-07': {'title': 'Amazon VPC - Redes', 'module': 'Redes y Seguridad'},
            'clase-08': {'title': 'IAM y Seguridad', 'module': 'Redes y Seguridad'},
            'clase-09': {'title': 'Monitoreo con CloudWatch', 'module': 'Monitoreo y Optimización'},
            'clase-10': {'title': 'Gestión de Costos', 'module': 'Monitoreo y Optimización'},
            'clase-11': {'title': 'Servicios de Aplicaciones', 'module': 'Servicios de Aplicaciones'},
            'clase-12': {'title': 'Arquitecturas Avanzadas', 'module': 'Servicios de Aplicaciones'}
        }
        
        return class_mapping.get(class_id, {'title': f'Clase Personalizada {class_id}', 'module': 'Personalizado'})
    
    def start_session(self, class_id):
        """Iniciar una sesión de clase"""
        if class_id not in self.data['sessions']:
            print(f"Clase {class_id} no encontrada")
            return
        
        session = self.data['sessions'][class_id]
        now = datetime.datetime.now()
        
        session['status'] = 'in_progress'
        session['start_time'] = now.isoformat()
        if not session['created_date']:
            session['created_date'] = now.date().isoformat()
        
        self.save_data()
        print(f"Sesión {class_id} iniciada a las {now.strftime('%H:%M:%S')}")
    
    def end_session(self, class_id):
        """Finalizar una sesión de clase"""
        if class_id not in self.data['sessions']:
            print(f"Clase {class_id} no encontrada")
            return
        
        session = self.data['sessions'][class_id]
        now = datetime.datetime.now()
        
        if session['start_time']:
            start = datetime.datetime.fromisoformat(session['start_time'])
            duration = (now - start).total_seconds() / 60
            session['duration_minutes'] += duration
        
        session['end_time'] = now.isoformat()
        session['status'] = 'completed'
        session['completion_percentage'] = 100
        
        # Actualizar estadísticas del módulo
        module = session['module']
        if module in self.data['modules']:
            self.data['modules'][module]['completed_classes'] += 1
            self.data['modules'][module]['total_hours'] += session['duration_minutes'] / 60
            total = self.data['modules'][module]['total_classes']
            completed = self.data['modules'][module]['completed_classes']
            self.data['modules'][module]['completion_percentage'] = (completed / total) * 100
        
        self.save_data()
        print(f"Sesión {class_id} completada. Duración: {duration:.1f} minutos")
    
    def update_progress(self, class_id, topic, completed=True):
        """Actualizar progreso de un tema específico"""
        if class_id not in self.data['sessions']:
            print(f"Clase {class_id} no encontrada")
            return
        
        session = self.data['sessions'][class_id]
        
        if completed:
            if topic in session['topics_pending']:
                session['topics_pending'].remove(topic)
            if topic not in session['topics_completed']:
                session['topics_completed'].append(topic)
        else:
            if topic in session['topics_completed']:
                session['topics_completed'].remove(topic)
            if topic not in session['topics_pending']:
                session['topics_pending'].append(topic)
        
        # Calcular porcentaje de completación
        total_topics = len(session['topics_completed']) + len(session['topics_pending'])
        if total_topics > 0:
            session['completion_percentage'] = (len(session['topics_completed']) / total_topics) * 100
        
        self.save_data()
        print(f"Progreso actualizado para {class_id}: {topic} -> {'Completado' if completed else 'Pendiente'}")
    
    def get_status_report(self):
        """Generar reporte de estado actual"""
        report = []
        report.append("# Reporte de Estado del Bootcamp AWS")
        report.append(f"Fecha: {datetime.date.today()}")
        report.append("")
        
        # Resumen general
        total_completed = sum(1 for s in self.data['sessions'].values() if s['status'] == 'completed')
        total_sessions = len(self.data['sessions'])
        total_hours = sum(s['duration_minutes'] for s in self.data['sessions'].values()) / 60
        
        report.append("## Resumen General")
        report.append(f"- Clases completadas: {total_completed}/{total_sessions}")
        report.append(f"- Horas de estudio: {total_hours:.1f}")
        report.append(f"- Progreso general: {(total_completed/total_sessions)*100:.1f}%")
        report.append("")
        
        # Estado por módulos
        report.append("## Estado por Módulos")
        for module, data in self.data['modules'].items():
            report.append(f"### {module}")
            report.append(f"- Completado: {data['completion_percentage']:.1f}%")
            report.append(f"- Clases: {data['completed_classes']}/{data['total_classes']}")
            report.append(f"- Horas: {data['total_hours']:.1f}")
            report.append("")
        
        # Sesiones pendientes
        pending = [k for k, v in self.data['sessions'].items() if v['status'] == 'pending']
        if pending:
            report.append("## Próximas Clases")
            for class_id in pending[:3]:  # Mostrar próximas 3
                session = self.data['sessions'][class_id]
                report.append(f"- {class_id}: {session['title']}")
            report.append("")
        
        return "\n".join(report)
    
    def analyze_content(self, class_id, content_file=None, content_text=None):
        """Analizar contenido de clase y sugerir estructura"""
        if class_id not in self.data['sessions']:
            print(f"Clase {class_id} no encontrada")
            return
        
        session = self.data['sessions'][class_id]
        analysis = {
            "class_id": class_id,
            "analysis_date": datetime.datetime.now().isoformat(),
            "content_source": content_file or "text_input",
            "extracted_concepts": [],
            "suggested_topics": [],
            "practical_steps": [],
            "lab_suggestions": []
        }
        
        # Procesar contenido
        content = ""
        if content_file and Path(content_file).exists():
            try:
                content = self._read_file_content(content_file)
                analysis["content_source"] = content_file
                
                if not content:
                    print(f"No se pudo extraer contenido del archivo: {content_file}")
                    return None
                    
                print(f"Contenido extraido: {len(content)} caracteres")
                
            except Exception as e:
                print(f"Error leyendo archivo {content_file}: {e}")
                return None
        elif content_text:
            content = content_text
        else:
            print("Debe proporcionar archivo de contenido o texto")
            return None
        
        # Análisis básico de contenido (expandible con IA/NLP)
        analysis["extracted_concepts"] = self._extract_concepts(content)
        analysis["suggested_topics"] = self._suggest_topics(content, session)
        analysis["practical_steps"] = self._generate_practical_steps(content)
        analysis["lab_suggestions"] = self._suggest_labs(content)
        
        # Guardar análisis
        if "content_analysis" not in session:
            session["content_analysis"] = []
        session["content_analysis"].append(analysis)
        
        # Actualizar topics_pending con sugerencias
        for topic in analysis["suggested_topics"]:
            if topic not in session["topics_pending"] and topic not in session["topics_completed"]:
                session["topics_pending"].append(topic)
        
        self.save_data()
        return analysis
    
    def _read_file_content(self, file_path):
        """Leer contenido de archivo soportando múltiples formatos"""
        file_path = Path(file_path)
        file_extension = file_path.suffix.lower()
        
        print(f"Procesando archivo: {file_path.name} (Extension: {file_extension})")
        
        try:
            if file_extension == '.pdf':
                return self._read_pdf_content(file_path)
            elif file_extension == '.docx':
                return self._read_docx_content(file_path)
            elif file_extension in ['.txt', '.md']:
                return self._read_text_content(file_path)
            else:
                print(f"Tipo de archivo no soportado: {file_extension}")
                return None
                
        except Exception as e:
            print(f"Error procesando archivo {file_path.name}: {e}")
            return None
    
    def _read_pdf_content(self, file_path):
        """Extraer texto de archivo PDF"""
        try:
            import PyPDF2
            content = ""
            
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                
                print(f"PDF detectado con {len(pdf_reader.pages)} paginas")
                
                for page_num, page in enumerate(pdf_reader.pages):
                    try:
                        page_text = page.extract_text()
                        if page_text:
                            content += page_text + "\n"
                            print(f"Pagina {page_num + 1}: {len(page_text)} caracteres extraidos")
                        else:
                            print(f"Pagina {page_num + 1}: No se pudo extraer texto")
                    except Exception as e:
                        print(f"Error en pagina {page_num + 1}: {e}")
                        continue
                
            if not content.strip():
                print("ADVERTENCIA: No se extrajo texto del PDF. Podria ser un PDF de imagenes.")
                print("Considera convertir el PDF a texto o usar OCR.")
                return None
                
            return content
            
        except ImportError:
            print("PyPDF2 no esta instalado. Instalando...")
            try:
                import subprocess
                subprocess.check_call(['pip', 'install', 'PyPDF2'])
                import PyPDF2
                return self._read_pdf_content(file_path)  # Reintentar
            except Exception as e:
                print(f"Error instalando PyPDF2: {e}")
                return None
        except Exception as e:
            print(f"Error leyendo PDF: {e}")
            return None
    
    def _read_docx_content(self, file_path):
        """Extraer texto de archivo DOCX"""
        try:
            from docx import Document
            
            doc = Document(file_path)
            content = ""
            
            print(f"DOCX detectado con {len(doc.paragraphs)} parrafos")
            
            for paragraph in doc.paragraphs:
                if paragraph.text.strip():
                    content += paragraph.text + "\n"
            
            # También extraer texto de tablas
            for table in doc.tables:
                for row in table.rows:
                    for cell in row.cells:
                        if cell.text.strip():
                            content += cell.text + "\n"
            
            print(f"Contenido DOCX extraido: {len(content)} caracteres")
            return content
            
        except ImportError:
            print("python-docx no esta instalado. Instalando...")
            try:
                import subprocess
                subprocess.check_call(['pip', 'install', 'python-docx'])
                from docx import Document
                return self._read_docx_content(file_path)  # Reintentar
            except Exception as e:
                print(f"Error instalando python-docx: {e}")
                return None
        except Exception as e:
            print(f"Error leyendo DOCX: {e}")
            return None
    
    def _read_text_content(self, file_path):
        """Leer archivo de texto plano"""
        try:
            # Intentar diferentes codificaciones
            encodings = ['utf-8', 'utf-8-sig', 'latin-1', 'cp1252']
            
            for encoding in encodings:
                try:
                    with open(file_path, 'r', encoding=encoding) as f:
                        content = f.read()
                        print(f"Archivo de texto leido con codificacion {encoding}: {len(content)} caracteres")
                        return content
                except UnicodeDecodeError:
                    continue
            
            print(f"No se pudo leer el archivo con ninguna codificacion comun")
            return None
            
        except Exception as e:
            print(f"Error leyendo archivo de texto: {e}")
            return None
    
    def _extract_concepts(self, content):
        """Extraer conceptos clave del contenido"""
        # Palabras clave AWS comunes
        aws_keywords = [
            "EC2", "S3", "RDS", "VPC", "IAM", "Lambda", "CloudWatch", "CloudFormation",
            "ECS", "EKS", "DynamoDB", "SNS", "SQS", "API Gateway", "Route 53",
            "Auto Scaling", "Load Balancer", "NAT Gateway", "Internet Gateway",
            "Security Group", "NACL", "Subnet", "Availability Zone", "Region"
        ]
        
        concepts = []
        content_lower = content.lower()
        
        for keyword in aws_keywords:
            if keyword.lower() in content_lower:
                # Buscar contexto alrededor de la palabra clave
                concepts.append({
                    "concept": keyword,
                    "context": self._get_context(content, keyword),
                    "frequency": content_lower.count(keyword.lower())
                })
        
        return sorted(concepts, key=lambda x: x["frequency"], reverse=True)
    
    def _suggest_topics(self, content, session):
        """Sugerir temas basados en el contenido"""
        suggested = []
        content_lower = content.lower()
        
        # Patrones comunes de aprendizaje
        patterns = {
            "configuración": ["configurar", "setup", "instalar", "crear"],
            "gestión": ["administrar", "gestionar", "manejar", "controlar"],
            "seguridad": ["seguridad", "permisos", "roles", "políticas", "iam"],
            "monitoreo": ["monitorear", "logs", "métricas", "alarmas", "cloudwatch"],
            "redes": ["red", "vpc", "subnet", "routing", "gateway"],
            "almacenamiento": ["storage", "s3", "ebs", "efs", "almacenar"]
        }
        
        for topic_type, keywords in patterns.items():
            if any(keyword in content_lower for keyword in keywords):
                suggested.append(f"Conceptos de {topic_type}")
                suggested.append("Laboratorio practico de " + topic_type)
        
        return list(set(suggested))
    
    def _generate_practical_steps(self, content):
        """Generar pasos prácticos basados en el contenido"""
        steps = []
        
        # Buscar indicadores de pasos/procedimientos
        step_indicators = [
            "paso", "step", "primero", "segundo", "luego", "después",
            "crear", "configurar", "ejecutar", "verificar"
        ]
        
        lines = content.split('\n')
        for i, line in enumerate(lines):
            line_lower = line.lower().strip()
            if any(indicator in line_lower for indicator in step_indicators):
                if len(line_lower) > 10:  # Evitar líneas muy cortas
                    steps.append({
                        "step_number": len(steps) + 1,
                        "description": line.strip(),
                        "context_line": i + 1
                    })
        
        return steps[:10]  # Limitar a 10 pasos
    
    def _suggest_labs(self, content):
        """Sugerir laboratorios basados en el contenido"""
        labs = []
        content_lower = content.lower()
        
        # Patrones que indican oportunidades de laboratorio
        lab_patterns = {
            "Laboratorio EC2": ["instancia", "ec2", "servidor", "compute"],
            "Laboratorio S3": ["bucket", "s3", "almacenamiento", "storage"],
            "Laboratorio VPC": ["vpc", "red", "subnet", "network"],
            "Laboratorio IAM": ["usuario", "rol", "permisos", "iam"],
            "Laboratorio RDS": ["base de datos", "rds", "mysql", "postgresql"]
        }
        
        for lab_name, keywords in lab_patterns.items():
            if any(keyword in content_lower for keyword in keywords):
                labs.append({
                    "name": lab_name,
                    "description": "Practica hands-on basada en el contenido analizado",
                    "estimated_time": "30-60 minutos"
                })
        
        return labs
    
    def _get_context(self, content, keyword):
        """Obtener contexto alrededor de una palabra clave"""
        lines = content.split('\n')
        for line in lines:
            if keyword.lower() in line.lower():
                return line.strip()[:200]  # Primeros 200 caracteres
        return ""
    
    def generate_class_documentation(self, class_id, analysis_index=0):
        """Generar documentación estructurada basada en el análisis"""
        if class_id not in self.data['sessions']:
            print(f"Clase {class_id} no encontrada")
            return
        
        session = self.data['sessions'][class_id]
        if "content_analysis" not in session or len(session["content_analysis"]) <= analysis_index:
            print("No hay análisis disponible para esta clase")
            return
        
        analysis = session["content_analysis"][analysis_index]
        
        # Generar documentación estructurada
        doc = []
        doc.append(f"# {session['title']}")
        doc.append("")
        doc.append("---")
        doc.append("**Metadatos de Sesión:**")
        doc.append(f"- **ID:** {class_id}")
        doc.append(f"- **Estado:** {session['status']}")
        doc.append("- **Analisis generado:** " + analysis['analysis_date'][:10])
        doc.append(f"- **Fuente:** {analysis['content_source']}")
        doc.append("---")
        doc.append("")
        
        # Conceptos extraídos
        doc.append("## Conceptos Clave Identificados")
        doc.append("")
        for concept in analysis["extracted_concepts"][:5]:  # Top 5
            doc.append(f"### {concept['concept']}")
            doc.append(f"- **Contexto:** {concept['context']}")
            doc.append(f"- **Menciones:** {concept['frequency']}")
            doc.append("")
        
        # Temas sugeridos
        doc.append("## Temas de Aprendizaje Sugeridos")
        doc.append("")
        for topic in analysis["suggested_topics"]:
            doc.append(f"- [ ] {topic}")
        doc.append("")
        
        # Pasos prácticos
        if analysis["practical_steps"]:
            doc.append("## Caso Práctico Paso a Paso")
            doc.append("")
            for step in analysis["practical_steps"]:
                doc.append(f"{step['step_number']}. {step['description']}")
            doc.append("")
        
        # Laboratorios sugeridos
        if analysis["lab_suggestions"]:
            doc.append("## Laboratorios Sugeridos")
            doc.append("")
            for lab in analysis["lab_suggestions"]:
                doc.append(f"### {lab['name']}")
                doc.append(f"- **Descripción:** {lab['description']}")
                doc.append(f"- **Tiempo estimado:** {lab['estimated_time']}")
                doc.append("")
        
        # Guardar documentación
        class_dir = Path(f"clases/{class_id}")
        class_dir.mkdir(parents=True, exist_ok=True)
        
        doc_file = class_dir / "notas_generadas.md"
        with open(doc_file, 'w', encoding='utf-8') as f:
            f.write('\n'.join(doc))
        
        print(f"Documentación generada: {doc_file}")
        return '\n'.join(doc)

    def load_previous_class(self, class_id, source_path, topic=None):
        """Cargar y procesar clase anterior"""
        print(f"=== CARGA DE ARCHIVO ===")
        print(f"Clase: {class_id}")
        print(f"Archivo: {source_path}")
        print(f"Tema: {topic or 'No especificado'}")
        print("========================")
        
        # Verificar que el archivo existe
        if not Path(source_path).exists():
            print(f"❌ ERROR: Archivo no encontrado: {source_path}")
            return None
        
        file_size = Path(source_path).stat().st_size
        file_name = Path(source_path).name
        print(f"📁 Archivo: {file_name}")
        print(f"📏 Tamaño del archivo: {file_size / 1024:.1f} KB")
        
        # NUEVA FUNCIONALIDAD: Verificar si el archivo ya fue procesado
        session = self.data['sessions'][class_id]
        previous_analyses = self._check_previous_analyses(class_id, file_name)
        
        if previous_analyses:
            print(f"\n🔍 ARCHIVO YA PROCESADO ANTERIORMENTE")
            print(f"Se encontraron {len(previous_analyses)} análisis previos de este archivo:")
            
            for i, analysis in enumerate(previous_analyses, 1):
                analysis_date = datetime.datetime.fromisoformat(analysis['analysis_date']).strftime("%d/%m/%Y %H:%M")
                concept_count = len(analysis.get('extracted_concepts', []))
                print(f"  {i}. Procesado: {analysis_date} - {concept_count} conceptos extraídos")
            
            print(f"\n🤔 OPCIONES DISPONIBLES:")
            print(f"1. Crear nuevo análisis (mantiene histórico)")
            print(f"2. Mostrar análisis más reciente")
            print(f"3. Cancelar procesamiento")
            
            choice = input(f"\nSelecciona una opción [1-3]: ").strip()
            
            if choice == "2":
                self._show_analysis_details(previous_analyses[-1])
                return previous_analyses[-1]
            elif choice == "3":
                print("Procesamiento cancelado.")
                return None
            elif choice != "1":
                print("Opción inválida. Creando nuevo análisis...")
        
        # Analizar contenido
        print("🔍 Iniciando analisis de contenido...")
        analysis = self.analyze_content(class_id, content_file=source_path)
        
        if analysis:
            print("✅ Analisis completado exitosamente")
            
            # Generar documentación (siempre actualiza con el análisis más reciente)
            print("📝 Generando documentacion...")
            documentation = self.generate_class_documentation(class_id)
            
            # Actualizar estado
            session['status'] = 'imported'
            session['created_date'] = datetime.datetime.now().date().isoformat()
            
            # Agregar tema si se proporciona
            if topic and topic not in session['topics_completed']:
                session['topics_completed'].append(topic)
            
            self.save_data()
            
            print(f"\n🎉 PROCESAMIENTO COMPLETADO")
            print(f"📊 Conceptos identificados: {len(analysis['extracted_concepts'])}")
            print(f"📚 Temas sugeridos: {len(analysis['suggested_topics'])}")
            print(f"🔬 Laboratorios sugeridos: {len(analysis['lab_suggestions'])}")
            print(f"📄 Documentacion generada en: clases/{class_id}/notas_generadas.md")
            
            # Mostrar resumen de análisis
            if len(previous_analyses) > 0:
                print(f"\n📈 HISTORIAL DE ANÁLISIS:")
                print(f"   Total de análisis de este archivo: {len(previous_analyses) + 1}")
                print(f"   Primer análisis: {datetime.datetime.fromisoformat(previous_analyses[0]['analysis_date']).strftime('%d/%m/%Y')}")
                print(f"   Análisis más reciente: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}")
            
            # Mostrar conceptos más relevantes
            if analysis['extracted_concepts']:
                print(f"\n📋 CONCEPTOS PRINCIPALES:")
                for i, concept in enumerate(analysis['extracted_concepts'][:5], 1):
                    concept_info = concept if isinstance(concept, dict) else {'concept': str(concept), 'frequency': 1}
                    print(f"  {i}. {concept_info.get('concept', concept)} ({concept_info.get('frequency', 'N/A')} menciones)")
            
            # Mostrar temas sugeridos
            if analysis['suggested_topics']:
                print(f"\n📖 TEMAS SUGERIDOS:")
                for i, topic in enumerate(analysis['suggested_topics'][:3], 1):
                    print(f"  {i}. {topic}")
            
            return analysis
        else:
            print("❌ ERROR: No se pudo analizar el contenido del archivo")
            print("\nPOSIBLES CAUSAS:")
            print("• El archivo PDF podria contener solo imagenes (requiere OCR)")
            print("• El archivo esta corrupto o protegido")
            print("• Formato de archivo no soportado completamente")
            print("• Error de codificacion en archivos de texto")
            print("\nSOLUCIONES SUGERIDAS:")
            print("• Para PDFs de imagenes: Convierte a texto usando OCR")
            print("• Para archivos protegidos: Elimina la proteccion")
            print("• Para otros formatos: Convierte a .txt, .md, .pdf o .docx")
            return None

    def get_session_details(self, class_id):
        """Obtener detalles de una sesión específica"""
        if class_id not in self.data['sessions']:
            return f"Clase {class_id} no encontrada"
        
        session = self.data['sessions'][class_id]
        details = []
        details.append(f"# Detalles de {class_id}")
        details.append(f"**Título:** {session['title']}")
        details.append(f"**Módulo:** {session['module']}")
        details.append(f"**Estado:** {session['status']}")
        details.append(f"**Progreso:** {session['completion_percentage']:.1f}%")
        details.append(f"**Duración:** {session['duration_minutes']:.1f} minutos")
        
        if session['created_date']:
            details.append(f"**Fecha creación:** {session['created_date']}")
        
        # Mostrar análisis si existe
        if "content_analysis" in session and session["content_analysis"]:
            latest_analysis = session["content_analysis"][-1]
            details.append("**Ultimo analisis:** " + latest_analysis['analysis_date'][:10])
            details.append(f"**Conceptos identificados:** {len(latest_analysis['extracted_concepts'])}")
        
        details.append("")
        details.append("## Temas Completados")
        for topic in session['topics_completed']:
            details.append(f"- [x] {topic}")
        
        details.append("")
        details.append("## Temas Pendientes")
        for topic in session['topics_pending']:
            details.append(f"- [ ] {topic}")
        
        return "\n".join(details)
    
    # =====================================
    # NUEVAS FUNCIONES PARA GESTIÓN DE HISTORIAL
    # =====================================
    
    def _check_previous_analyses(self, class_id, file_name):
        """Verificar si un archivo ya fue procesado anteriormente"""
        if class_id not in self.data['sessions']:
            return []
        
        session = self.data['sessions'][class_id]
        if 'content_analysis' not in session:
            return []
        
        previous_analyses = []
        for analysis in session['content_analysis']:
            analysis_file_name = Path(analysis['content_source']).name
            if analysis_file_name == file_name:
                previous_analyses.append(analysis)
        
        # Ordenar por fecha de análisis
        previous_analyses.sort(key=lambda x: x['analysis_date'])
        return previous_analyses
    
    def _show_analysis_details(self, analysis):
        """Mostrar detalles de un análisis específico"""
        print(f"\n📋 DETALLES DEL ANÁLISIS")
        print(f"========================")
        
        analysis_date = datetime.datetime.fromisoformat(analysis['analysis_date']).strftime("%d/%m/%Y %H:%M")
        print(f"📅 Fecha: {analysis_date}")
        print(f"📄 Archivo: {Path(analysis['content_source']).name}")
        print(f"🏷️  Clase: {analysis['class_id']}")
        
        if analysis.get('extracted_concepts'):
            print(f"\n📊 CONCEPTOS EXTRAÍDOS ({len(analysis['extracted_concepts'])}):")
            for i, concept in enumerate(analysis['extracted_concepts'][:10], 1):
                if isinstance(concept, dict):
                    print(f"  {i}. {concept.get('concept', 'N/A')} ({concept.get('frequency', 'N/A')} menciones)")
                else:
                    print(f"  {i}. {concept}")
        
        if analysis.get('suggested_topics'):
            print(f"\n📚 TEMAS SUGERIDOS ({len(analysis['suggested_topics'])}):")
            for i, topic in enumerate(analysis['suggested_topics'][:5], 1):
                print(f"  {i}. {topic}")
        
        if analysis.get('lab_suggestions'):
            print(f"\n🔬 LABORATORIOS SUGERIDOS ({len(analysis['lab_suggestions'])}):")
            for i, lab in enumerate(analysis['lab_suggestions'][:3], 1):
                if isinstance(lab, dict):
                    print(f"  {i}. {lab.get('name', 'N/A')} - {lab.get('estimated_time', 'N/A')}")
                else:
                    print(f"  {i}. {lab}")
        
        print("========================")
    
    def get_file_analysis_history(self, class_id, file_name):
        """Obtener historial completo de análisis de un archivo específico"""
        previous_analyses = self._check_previous_analyses(class_id, file_name)
        
        if not previous_analyses:
            return {
                'file_name': file_name,
                'class_id': class_id,
                'analyses_count': 0,
                'first_analysis': None,
                'latest_analysis': None,
                'analyses': []
            }
        
        return {
            'file_name': file_name,
            'class_id': class_id,
            'analyses_count': len(previous_analyses),
            'first_analysis': previous_analyses[0]['analysis_date'],
            'latest_analysis': previous_analyses[-1]['analysis_date'],
            'analyses': previous_analyses
        }
    
    def get_class_processing_summary(self, class_id):
        """Obtener resumen completo de procesamiento de una clase"""
        if class_id not in self.data['sessions']:
            return None
        
        session = self.data['sessions'][class_id]
        
        # Agrupar análisis por archivo
        files_processed = {}
        total_analyses = 0
        
        if 'content_analysis' in session:
            for analysis in session['content_analysis']:
                file_name = Path(analysis['content_source']).name
                
                if file_name not in files_processed:
                    files_processed[file_name] = {
                        'file_name': file_name,
                        'analyses_count': 0,
                        'first_analysis': None,
                        'latest_analysis': None,
                        'total_concepts': 0,
                        'unique_concepts': set()
                    }
                
                file_info = files_processed[file_name]
                file_info['analyses_count'] += 1
                total_analyses += 1
                
                # Actualizar fechas
                if not file_info['first_analysis'] or analysis['analysis_date'] < file_info['first_analysis']:
                    file_info['first_analysis'] = analysis['analysis_date']
                if not file_info['latest_analysis'] or analysis['analysis_date'] > file_info['latest_analysis']:
                    file_info['latest_analysis'] = analysis['analysis_date']
                
                # Contar conceptos
                if analysis.get('extracted_concepts'):
                    file_info['total_concepts'] += len(analysis['extracted_concepts'])
                    for concept in analysis['extracted_concepts']:
                        if isinstance(concept, dict):
                            file_info['unique_concepts'].add(concept.get('concept', ''))
                        else:
                            file_info['unique_concepts'].add(str(concept))
        
        # Convertir sets a conteo
        for file_info in files_processed.values():
            file_info['unique_concepts_count'] = len(file_info['unique_concepts'])
            del file_info['unique_concepts']  # No necesario en el resumen
        
        return {
            'class_id': class_id,
            'class_title': session.get('title', f'Clase {class_id}'),
            'class_status': session.get('status', 'unknown'),
            'total_files_processed': len(files_processed),
            'total_analyses_performed': total_analyses,
            'files_details': list(files_processed.values()),
            'creation_date': session.get('creation_date'),
            'last_modified': session.get('created_date')  # Actualizar con la fecha más reciente
        }
    
    def clean_class_history(self, class_id, confirm_action=False):
        """Limpiar historial de análisis de una clase (mantiene estructura básica)"""
        if not confirm_action:
            print("⚠️  ADVERTENCIA: Esta acción eliminará todo el historial de análisis de la clase.")
            print("Esta acción NO SE PUEDE DESHACER.")
            confirm = input("¿Estás seguro? Escribe 'CONFIRMAR' para continuar: ")
            if confirm != "CONFIRMAR":
                print("Operación cancelada.")
                return False
        
        if class_id not in self.data['sessions']:
            print(f"Clase {class_id} no encontrada.")
            return False
        
        session = self.data['sessions'][class_id]
        
        # Backup básico de información
        backup_info = {
            'class_id': class_id,
            'title': session.get('title', ''),
            'module': session.get('module', ''),
            'original_creation_date': session.get('creation_date', '')
        }
        
        # Limpiar análisis pero mantener estructura
        session['content_analysis'] = []
        session['topics_pending'] = []
        session['status'] = 'pending'
        session['completion_percentage'] = 0
        session['created_date'] = datetime.datetime.now().date().isoformat()
        
        # Mantener información básica
        session['title'] = backup_info['title']
        session['module'] = backup_info['module']
        
        self.save_data()
        
        print(f"✅ Historial de análisis limpiado para la clase {class_id}")
        print(f"Se mantuvo la información básica de la clase.")
        return True

    def analyze_topic_intelligent(self, topic):
        """Analizar un tema usando documentación completa de servicios AWS"""
        topic_lower = topic.lower()
        
        # Cargar documentación si no está disponible
        if not hasattr(self, 'aws_documentation') or not self.aws_documentation:
            self.load_aws_documentation()
        
        if not self.aws_documentation:
            return self._fallback_analysis(topic)
        
        analysis_result = {
            'topic': topic,
            'matched_services': [],
            'service_details': {},
            'suggested_module': None,
            'architecture_patterns': [],
            'confidence_score': 0.0,
            'class_name_suggestion': None,
            'explanation': ''
        }
        
        # Análisis de servicios AWS
        services_data = self.aws_documentation.get('aws_services_comprehensive', {})
        confidence_factors = self.aws_documentation.get('confidence_factors', {
            'service_match': 0.4,
            'architecture_pattern': 0.3,
            'use_case_alignment': 0.2,
            'keyword_density': 0.1
        })
        
        service_matches = []
        total_confidence = 0.0
        
        # Analizar cada categoría de servicios
        for category, services in services_data.items():
            for service_key, service_info in services.items():
                service_confidence = self._calculate_service_confidence(
                    topic_lower, service_info, confidence_factors
                )
                
                if service_confidence > 0.1:  # Umbral mínimo
                    service_matches.append({
                        'service': service_key,
                        'name': service_info['name'],
                        'category': service_info['category'],
                        'confidence': service_confidence,
                        'details': service_info
                    })
        
        # Ordenar por confianza
        service_matches.sort(key=lambda x: x['confidence'], reverse=True)
        
        # Tomar los mejores matches
        top_matches = service_matches[:3]
        analysis_result['matched_services'] = [m['service'] for m in top_matches]
        analysis_result['service_details'] = {
            m['service']: {
                'name': m['name'],
                'category': m['category'],
                'confidence': m['confidence']
            } for m in top_matches
        }
        
        # Calcular confianza total
        if top_matches:
            total_confidence = sum(m['confidence'] for m in top_matches) / len(top_matches)
        
        # Detectar patrones arquitectónicos
        arch_patterns = self.aws_documentation.get('architectural_patterns', {})
        detected_patterns = []
        
        for pattern_name, pattern_info in arch_patterns.items():
            pattern_confidence = self._calculate_pattern_confidence(
                topic_lower, pattern_info, analysis_result['matched_services']
            )
            if pattern_confidence > 0.2:
                detected_patterns.append({
                    'pattern': pattern_name,
                    'confidence': pattern_confidence,
                    'description': pattern_info['description']
                })
        
        detected_patterns.sort(key=lambda x: x['confidence'], reverse=True)
        analysis_result['architecture_patterns'] = detected_patterns
        
        # Mejorar confianza si hay patrones arquitectónicos
        if detected_patterns:
            pattern_boost = detected_patterns[0]['confidence'] * confidence_factors['architecture_pattern']
            total_confidence += pattern_boost
        
        # Determinar módulo sugerido basado en servicios principales
        module_mapping = {
            'computación': 'Servicios de Computación',
            'compute': 'Servicios de Computación',
            'almacenamiento': 'Almacenamiento y Bases de Datos',
            'storage': 'Almacenamiento y Bases de Datos',
            'base de datos': 'Almacenamiento y Bases de Datos',
            'database': 'Almacenamiento y Bases de Datos',
            'redes': 'Redes y Seguridad',
            'networking': 'Redes y Seguridad',
            'dns': 'Redes y Seguridad',
            'mensajería': 'Servicios de Aplicaciones',
            'messaging': 'Servicios de Aplicaciones',
            'colas de mensajes': 'Servicios de Aplicaciones',
            'event bus': 'Servicios de Aplicaciones',
            'apis': 'Servicios de Aplicaciones',
            'api': 'Servicios de Aplicaciones',
            'monitoreo': 'Monitoreo y Optimización',
            'monitoring': 'Monitoreo y Optimización',
            'seguridad': 'Redes y Seguridad',
            'security': 'Redes y Seguridad'
        }
        
        if top_matches:
            primary_service = top_matches[0]['details']
            primary_category = primary_service.get('category', '').lower()
            for category_key, module_name in module_mapping.items():
                if category_key in primary_category:
                    analysis_result['suggested_module'] = module_name
                    break
        
        # Generar nombre de clase contextual
        class_name = self._generate_contextual_class_name(
            topic, top_matches, detected_patterns
        )
        analysis_result['class_name_suggestion'] = class_name
        
        # Normalizar confianza (máximo 1.0)
        analysis_result['confidence_score'] = min(total_confidence, 1.0)
        
        # Generar explicación
        explanation_parts = []
        if top_matches:
            services_list = ', '.join([m['name'] for m in top_matches[:2]])
            explanation_parts.append(f"Servicios AWS identificados: {services_list}")
        
        if detected_patterns:
            pattern_name = detected_patterns[0]['pattern'].replace('_', ' ').title()
            explanation_parts.append(f"Patron arquitectonico: {pattern_name}")
        
        if analysis_result['suggested_module']:
            explanation_parts.append(f"Modulo sugerido: {analysis_result['suggested_module']}")
        
        explanation_parts.append(f"Confianza del analisis: {analysis_result['confidence_score']*100:.1f}%")
        
        analysis_result['explanation'] = '. '.join(explanation_parts)
        
        return analysis_result
    
    def _calculate_service_confidence(self, topic_lower, service_info, confidence_factors):
        """Calcular confianza de coincidencia con un servicio específico"""
        confidence = 0.0
        service_name = service_info.get('name', '').lower()
        
        # Verificar coincidencia directa con nombre del servicio
        service_words = service_name.split()
        name_matches = sum(1 for word in service_words if word in topic_lower)
        if name_matches > 0:
            name_confidence = confidence_factors.get('service_match', 0.4) * (name_matches / len(service_words))
            confidence += name_confidence
        
        # Verificar abreviaciones comunes de servicios AWS
        service_abbreviations = {
            'amazon elastic compute cloud': ['ec2', 'elastic compute'],
            'amazon simple storage service': ['s3', 'simple storage'],
            'amazon relational database service': ['rds', 'relational database'],
            'amazon simple notification service': ['sns', 'notification'],
            'amazon simple queue service': ['sqs', 'queue'],
            'amazon virtual private cloud': ['vpc', 'virtual private'],
            'aws identity and access management': ['iam', 'identity'],
            'aws lambda': ['lambda', 'serverless'],
            'amazon dynamodb': ['dynamodb', 'nosql'],
            'amazon eventbridge': ['eventbridge', 'event bus'],
            'amazon api gateway': ['api gateway', 'api'],
            'amazon cloudwatch': ['cloudwatch', 'monitoring']
        }
        
        # Verificar abreviaciones
        if service_name in service_abbreviations:
            abbreviations = service_abbreviations[service_name]
            for abbrev in abbreviations:
                if abbrev in topic_lower:
                    confidence += confidence_factors.get('service_match', 0.4)
                    break
        
        # Verificar conceptos clave
        key_concepts = service_info.get('key_concepts', [])
        matching_concepts = sum(1 for concept in key_concepts if concept.lower() in topic_lower)
        if matching_concepts > 0:
            concept_score = (matching_concepts / len(key_concepts)) * confidence_factors.get('keyword_density', 0.1)
            confidence += concept_score
        
        # Verificar casos de uso
        use_cases = service_info.get('use_cases', [])
        matching_use_cases = 0
        for use_case in use_cases:
            use_case_words = use_case.lower().split()
            if any(word in topic_lower for word in use_case_words):
                matching_use_cases += 1
        
        if matching_use_cases > 0:
            use_case_score = (matching_use_cases / len(use_cases)) * confidence_factors.get('use_case_alignment', 0.2)
            confidence += use_case_score
        
        # Verificar palabras clave específicas por categoría
        category = service_info.get('category', '').lower()
        
        # Boost para mensajería
        messaging_keywords = ['mensaje', 'messaging', 'notificacion', 'queue', 'pub-sub', 'event', 'evento']
        if any(keyword in topic_lower for keyword in messaging_keywords):
            if 'mensaje' in category or 'messaging' in category or 'event bus' in category:
                confidence += 0.3
        
        # Boost para computación
        compute_keywords = ['computacion', 'compute', 'instancia', 'servidor', 'server', 'virtual']
        if any(keyword in topic_lower for keyword in compute_keywords):
            if 'computación' in category or 'compute' in category or 'serverless' in category:
                confidence += 0.3
        
        # Boost para almacenamiento
        storage_keywords = ['almacenamiento', 'storage', 'datos', 'data', 'archivo', 'file']
        if any(keyword in topic_lower for keyword in storage_keywords):
            if 'almacenamiento' in category or 'storage' in category or 'database' in category:
                confidence += 0.3
        
        # Boost para redes
        network_keywords = ['red', 'network', 'vpc', 'conectividad', 'routing']
        if any(keyword in topic_lower for keyword in network_keywords):
            if 'redes' in category or 'dns' in category:
                confidence += 0.3
        
        # Boost para seguridad
        security_keywords = ['seguridad', 'security', 'acceso', 'permisos', 'autenticacion']
        if any(keyword in topic_lower for keyword in security_keywords):
            if 'seguridad' in category or 'security' in category:
                confidence += 0.3
        
        return confidence
    
    def _calculate_pattern_confidence(self, topic_lower, pattern_info, matched_services):
        """Calcular confianza de coincidencia con patrón arquitectónico"""
        pattern_services = pattern_info.get('key_services', [])
        
        # Contar servicios del patrón que están en los servicios coincidentes
        matching_services = sum(1 for service in pattern_services if service.lower() in matched_services)
        
        if len(pattern_services) == 0:
            return 0.0
        
        service_confidence = matching_services / len(pattern_services)
        
        # Verificar palabras clave del patrón en el tema
        pattern_keywords = pattern_info.get('description', '').lower().split()
        keyword_matches = sum(1 for keyword in pattern_keywords if keyword in topic_lower)
        keyword_confidence = min(keyword_matches / len(pattern_keywords), 0.5) if pattern_keywords else 0
        
        return (service_confidence * 0.7) + (keyword_confidence * 0.3)
    
    def _generate_contextual_class_name(self, topic, top_matches, detected_patterns):
        """Generar nombre de clase contextual basado en el análisis"""
        if not top_matches:
            return self._generate_generic_class_name(topic)
        
        primary_service = top_matches[0]
        service_info = primary_service['details']
        
        # Usar contextos predefinidos del servicio si están disponibles
        class_contexts = service_info.get('class_contexts', {})
        
        # Determinar nivel basado en el tema
        if any(word in topic.lower() for word in ['basico', 'introduccion', 'fundamentos']):
            level = 'fundamental'
        elif any(word in topic.lower() for word in ['avanzado', 'optimizacion', 'enterprise']):
            level = 'advanced'
        else:
            level = 'intermediate'
        
        # Usar contexto específico del nivel si existe
        if level in class_contexts:
            return class_contexts[level]
        
        # Si hay patrón arquitectónico, usarlo
        if detected_patterns:
            pattern = detected_patterns[0]
            pattern_context = pattern.get('class_context', '')
            if pattern_context:
                return pattern_context
        
        # Generar nombre basado en el servicio principal
        service_name = service_info.get('name', '')
        category = service_info.get('category', '')
        
        if 'arquitectura' in topic.lower():
            return f"Arquitecturas con {service_name}"
        elif 'seguridad' in topic.lower():
            return f"Seguridad en {service_name}"
        else:
            return f"{category} con {service_name}"
    
    def _generate_generic_class_name(self, topic):
        """Generar nombre genérico cuando no hay coincidencias específicas"""
        if 'arquitectura' in topic.lower():
            return f"Arquitecturas de {topic.title()}"
        elif 'seguridad' in topic.lower():
            return f"Seguridad en {topic.title()}"
        else:
            return f"Introduccion a {topic.title()}"
    
    def _fallback_analysis(self, topic):
        """Análisis de respaldo cuando no hay documentación disponible"""
        return {
            'topic': topic,
            'matched_services': [],
            'service_details': {},
            'suggested_module': 'Fundamentos de AWS',
            'architecture_patterns': [],
            'confidence_score': 0.1,
            'class_name_suggestion': self._generate_generic_class_name(topic),
            'explanation': f"Analisis basico para: {topic}. Confianza: 10%"
        }
    
    def load_aws_documentation(self):
        """Carga la documentación completa de servicios AWS"""
        try:
            if self.aws_docs_file.exists():
                with open(self.aws_docs_file, 'r', encoding='utf-8') as f:
                    self.aws_documentation = json.load(f)
            else:
                self.aws_documentation = {}
                print(f"Archivo de documentacion AWS no encontrado en: {self.aws_docs_file}")
        except Exception as e:
            print(f"Error cargando documentacion AWS: {e}")
            self.aws_documentation = {}

    def _get_existing_modules(self):
        """Obtener módulos existentes del bootcamp"""
        return [
            'Fundamentos de AWS',
            'Servicios de Computación', 
            'Almacenamiento y Bases de Datos',
            'Redes y Seguridad',
            'Monitoreo y Optimización'
        ]

    def _generate_class_name(self, topic, architecture_type, services):
        """Generar nombre descriptivo para la clase"""
        topic_clean = topic.lower().strip()
        
        # Patrones específicos para nombres
        if 'arquitectura' in topic_clean and 'mensaje' in topic_clean:
            return "Arquitecturas de Mensajería en AWS"
        elif architecture_type == 'messaging':
            return "Servicios de Mensajería y Notificaciones"
        elif architecture_type == 'microservices':
            return "Arquitecturas de Microservicios"
        elif architecture_type == 'serverless':
            return "Arquitecturas Serverless"
        elif 'ec2' in services:
            return "Computación con Amazon EC2"
        elif 's3' in services:
            return "Almacenamiento con Amazon S3"
        elif 'vpc' in services:
            return "Redes Virtuales con VPC"
        else:
            # Capitalizar primera letra de cada palabra
            words = topic_clean.split()
            capitalized = [word.capitalize() for word in words if len(word) > 2]
            return ' '.join(capitalized[:4])  # Max 4 palabras

    def suggest_class_for_topic(self, topic):
        """Sugerir la clase más adecuada para un tema específico basado en análisis inteligente"""
        
        # Hacer análisis inteligente completo
        analysis = self.analyze_topic_intelligent(topic)
        
        # Mapeo de módulos a rangos de clases
        module_to_class_range = {
            'Fundamentos de AWS': ['clase-01', 'clase-02'],
            'Servicios de Computación': ['clase-03', 'clase-04', 'clase-05'], 
            'Almacenamiento y Bases de Datos': ['clase-06', 'clase-07', 'clase-08'],
            'Redes y Seguridad': ['clase-09', 'clase-10'],
            'Monitoreo y Optimización': ['clase-12'],
            'Servicios de Aplicaciones': ['clase-11']  # Nuevo módulo
        }
        
        suggested_module = analysis['suggested_module']
        
        # Determinar clase específica basada en servicios principales
        suggested_class = self._determine_specific_class(analysis, module_to_class_range)
        
        # Información de retorno estructurada
        result = {
            'class_id': suggested_class,
            'module': suggested_module,
            'class_name': analysis['class_name_suggestion'],
            'matched_services': analysis['matched_services'],
            'confidence': analysis['confidence_score'] * 100,
            'architecture_patterns': [p['pattern'] for p in analysis['architecture_patterns']],
            'explanation': analysis['explanation']
        }
        
        # Mostrar información
        print("=== SUGERENCIA DE CLASE ===")
        print(f"Modulo: {suggested_module}")
        print(f"Clase sugerida: {suggested_class}")
        print(f"Nombre: {analysis['class_name_suggestion']}")
        if analysis['matched_services']:
            services_str = ', '.join(analysis['matched_services'][:3])
            print(f"Servicios: {services_str}")
        if analysis['architecture_patterns']:
            pattern = analysis['architecture_patterns'][0]['pattern'].replace('_', ' ').title()
            print(f"Patron: {pattern}")
        print(f"Confianza: {result['confidence']:.1f}%")
        print("===========================")
        
        return result
    
    def _determine_specific_class(self, analysis, module_to_class_range):
        """Determinar clase específica basada en servicios y patrones"""
        matched_services = analysis['matched_services']
        suggested_module = analysis['suggested_module']
        
        # Mapeo específico de servicios a clases
        service_to_class = {
            'ec2': 'clase-03',
            'lambda': 'clase-04', 
            'ecs': 'clase-05',
            's3': 'clase-06',
            'rds': 'clase-07',
            'dynamodb': 'clase-08',
            'vpc': 'clase-09',
            'iam': 'clase-10',
            'sns': 'clase-11',
            'sqs': 'clase-11',
            'eventbridge': 'clase-11',
            'apigateway': 'clase-11',
            'cloudwatch': 'clase-12'
        }
        
        # Buscar coincidencia directa por servicio principal
        if matched_services:
            primary_service = matched_services[0]
            if primary_service in service_to_class:
                return service_to_class[primary_service]
        
        # Si no hay coincidencia directa, usar primera clase del módulo
        if suggested_module in module_to_class_range:
            return module_to_class_range[suggested_module][0]
        
        # Fallback
        return 'clase-01'

    def _get_modules_for_services(self, services):
        """Obtener módulos sugeridos basados en servicios"""
        service_to_module = {
            'ec2': 'Computación',
            's3': 'Almacenamiento', 
            'rds': 'Almacenamiento',
            'dynamodb': 'Almacenamiento',
            'vpc': 'Redes',
            'iam': 'Redes',
            'cloudwatch': 'Monitoreo',
            'lambda': 'Computación',
            'containers': 'Computación'
        }
        
        modules = set()
        for service in services:
            if service in service_to_module:
                modules.add(service_to_module[service])
        
        return list(modules) if modules else ['Fundamentos']

    def _get_related_concepts(self, topic):
        """Obtener conceptos relacionados para un tema"""
        concept_groups = {
            'computacion': ['instancias', 'servidores', 'escalabilidad', 'load balancing'],
            'almacenamiento': ['durabilidad', 'disponibilidad', 'backup', 'versionado'],
            'redes': ['seguridad', 'firewall', 'routing', 'dns'],
            'monitoreo': ['metricas', 'alertas', 'logs', 'dashboards'],
            'seguridad': ['encriptacion', 'certificados', 'compliance', 'auditoria']
        }
        
        related = []
        for group, concepts in concept_groups.items():
            if group in topic:
                related.extend(concepts)
        
        return related[:5]  # Limitar a 5 conceptos

if __name__ == "__main__":
    import sys
    
    tracker = BootcampTracker()
    
    if len(sys.argv) < 2:
        print("Uso: python tracker.py [comando] [argumentos]")
        print("Comandos disponibles:")
        print("  start <clase-id>              - Iniciar sesión")
        print("  end <clase-id>                - Finalizar sesión")
        print("  status                        - Ver estado general")
        print("  details <clase-id>            - Ver detalles de clase")
        print("  analyze <clase-id> <archivo>  - Analizar contenido de clase")
        print("  load <clase-id> <archivo>     - Cargar clase anterior")
        print("  generate <clase-id>           - Generar documentación")
        print("  analyze-topic <tema>          - Analizar tema y relacionar con AWS")
        print("  suggest-class <tema>          - Sugerir clase más adecuada para tema")
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "start" and len(sys.argv) == 3:
        tracker.start_session(sys.argv[2])
    elif command == "end" and len(sys.argv) == 3:
        tracker.end_session(sys.argv[2])
    elif command == "status":
        print(tracker.get_status_report())
    elif command == "details" and len(sys.argv) == 3:
        print(tracker.get_session_details(sys.argv[2]))
    elif command == "analyze" and len(sys.argv) == 4:
        analysis = tracker.analyze_content(sys.argv[2], content_file=sys.argv[3])
        if analysis:
            print("Analisis completado para " + sys.argv[2])
            print(f"📊 Conceptos identificados: {len(analysis['extracted_concepts'])}")
            print(f"📚 Temas sugeridos: {len(analysis['suggested_topics'])}")
    elif command == "load" and len(sys.argv) >= 4:
        # Formato: python tracker.py load <clase-id> <archivo> [tema]
        class_id = sys.argv[2]
        file_path = sys.argv[3]
        topic = sys.argv[4] if len(sys.argv) > 4 else None
        
        if not tracker.data.get('sessions'):
            tracker.data['sessions'] = {}
        
        # Crear sesión si no existe
        if class_id not in tracker.data['sessions']:
            tracker.create_class_session(class_id)
        
        result = tracker.load_previous_class(class_id, file_path, topic)
        if not result:
            print("❌ Error en procesamiento del archivo")
            sys.exit(1)
    elif command == "generate" and len(sys.argv) == 3:
        doc = tracker.generate_class_documentation(sys.argv[2])
        if doc:
            print("Documentacion generada exitosamente")
    elif command == "analyze-topic" and len(sys.argv) == 3:
        result = tracker.analyze_topic_intelligent(sys.argv[2])
        if result:
            print("=== ANALISIS INTELIGENTE DE TEMA ===")
            print(f"Tema: {result['topic']}")
            if result['matched_services']:
                services_str = ', '.join(result['matched_services'][:3])
                print(f"Servicios AWS identificados: {services_str}")
            if result['architecture_patterns']:
                patterns_str = ', '.join([p['pattern'] for p in result['architecture_patterns'][:2]])
                print(f"Patrones arquitectonicos: {patterns_str}")
            print(f"Modulo sugerido: {result['suggested_module']}")
            print(f"Confianza del analisis: {result['confidence_score']*100:.1f}%")
            print(f"Nombre de clase sugerido: {result['class_name_suggestion']}")
            print("=====================================")
    elif command == "suggest-class" and len(sys.argv) == 3:
        result = tracker.suggest_class_for_topic(sys.argv[2])
        # El método ya imprime su propia información
    else:
        print("Comando no reconocido o argumentos incorrectos")
        print("Use 'python tracker.py' sin argumentos para ver la ayuda")
