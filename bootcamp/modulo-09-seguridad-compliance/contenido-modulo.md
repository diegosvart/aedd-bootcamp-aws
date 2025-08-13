# MÓDULO FORMATIVO N° 9
**Nombre:** SEGURIDAD Y COMPLIANCE  
**N° de horas asociadas al módulo:** 18.00  
**Competencia del módulo:** IMPLEMENTAR ESTRATEGIAS DE SEGURIDAD Y COMPLIANCE EN AWS APLICANDO PRINCIPIOS DE DEFENSA EN PROFUNDIDAD, GESTIÓN DE IDENTIDADES Y ACCESOS, Y MARCOS REGULATORIOS, SIGUIENDO LAS MEJORES PRÁCTICAS DE LA INDUSTRIA.

## APRENDIZAJES ESPERADOS:

### 1. IMPLEMENTAR ESTRATEGIAS DE SEGURIDAD EN AWS APLICANDO PRINCIPIOS DE DEFENSA EN PROFUNDIDAD.

**1.1** CONFIGURA AMAZON IAM ACORDE A LAS MEJORES PRÁCTICAS DE AWS PARA GESTIÓN DE IDENTIDADES Y ACCESOS.

**1.2** IMPLEMENTA CONTROLES DE SEGURIDAD DE RED ACORDE A LAS MEJORES PRÁCTICAS DE AWS PARA PROTEGER RECURSOS.

**1.3** CONFIGURA CIFRADO DE DATOS ACORDE A LAS MEJORES PRÁCTICAS DE AWS PARA PROTECCIÓN DE INFORMACIÓN SENSIBLE.

### 2. APLICAR MARCOS DE COMPLIANCE Y GOBERNANZA PARA CUMPLIR REQUISITOS REGULATORIOS.

**2.1** IDENTIFICA REQUISITOS DE COMPLIANCE ACORDE A MARCOS REGULATORIOS PARA DIFERENTES INDUSTRIAS.

**2.2** IMPLEMENTA CONTROLES DE GOBERNANZA ACORDE A LAS MEJORES PRÁCTICAS DE AWS PARA ASEGURAR CUMPLIMIENTO CONTINUO.

**2.3** CONFIGURA AUDITORÍA Y LOGGING ACORDE A LAS MEJORES PRÁCTICAS DE AWS PARA TRAZABILIDAD Y COMPLIANCE.

## CRITERIOS DE EVALUACIÓN:

*[A completar según metodología específica del bootcamp]*

## CONTENIDOS:

### 1. FUNDAMENTOS DE SEGURIDAD EN AWS

#### 1.1 MODELO DE RESPONSABILIDAD COMPARTIDA

##### AWS Responsibility
- **Seguridad "DE" la nube:**
  - Infraestructura física
  - Virtualización del hardware
  - Servicios gestionados
  - Controles de acceso físico

##### Customer Responsibility
- **Seguridad "EN" la nube:**
  - Datos del cliente
  - Identity and Access Management
  - Configuración de SO
  - Configuración de red
  - Cifrado de datos

##### Variaciones por Tipo de Servicio
- **IaaS (EC2, VPC):** Mayor responsabilidad del cliente
- **PaaS (RDS, EMR):** Responsabilidad compartida balanceada
- **SaaS (S3, DynamoDB):** Mayor responsabilidad de AWS

#### 1.2 PRINCIPIOS DE SEGURIDAD

##### Defense in Depth
- **Múltiples capas de protección**
- **Principio de menor privilegio**
- **Segregación de funciones**
- **Monitoreo continuo**

##### Security by Design
- **Secure by default configurations**
- **Automated security controls**
- **Continuous compliance**
- **Threat modeling**

### 2. IDENTITY AND ACCESS MANAGEMENT (IAM)

#### 2.1 COMPONENTES DE IAM

##### Users, Groups y Roles
- **IAM Users:**
  - Entidades permanentes
  - Credenciales a largo plazo
  - Casos de uso apropiados
  - MFA implementation

- **IAM Groups:**
  - Agrupación lógica de usuarios
  - Gestión simplificada de permisos
  - Inheritance de políticas
  - Mejores prácticas organizacionales

- **IAM Roles:**
  - Identidades temporales
  - AssumeRole operations
  - Cross-account access
  - Service-to-service authentication

##### Policies y Permissions
- **Managed Policies:**
  - AWS managed policies
  - Customer managed policies
  - Versioning y rollback
  - Reusabilidad

- **Inline Policies:**
  - Políticas específicas de entidad
  - Casos de uso apropiados
  - Limitaciones y consideraciones

##### Policy Structure
- **JSON policy syntax:**
  - Effect, Action, Resource
  - Condition blocks
  - Principal specification
  - Policy variables

#### 2.2 BEST PRACTICES DE IAM

##### Principio de Menor Privilegio
- **Just-in-time access**
- **Time-bounded permissions**
- **Resource-specific permissions**
- **Regular access reviews**

##### Configuraciones de Seguridad
- **Root account security:**
  - MFA mandatory
  - Limited usage
  - Access key management
  - Account contact information

- **Password policies:**
  - Complexity requirements
  - Rotation policies
  - Account lockout
  - Password history

##### Multi-Factor Authentication
- **MFA device types:**
  - Virtual MFA devices
  - Hardware MFA devices
  - SMS-based MFA (deprecated)
  - FIDO security keys

- **MFA enforcement strategies:**
  - Conditional MFA
  - API access with MFA
  - Administrative operations
  - Sensitive resource access

### 3. SEGURIDAD DE RED

#### 3.1 CONTROLES DE RED

##### Security Groups
- **Stateful firewall:**
  - Inbound y outbound rules
  - Protocol specification
  - Port range configuration
  - Source/destination targets

- **Advanced configurations:**
  - Security group chaining
  - Self-referencing rules
  - Cross-account references
  - Application-specific rules

##### Network ACLs
- **Stateless firewall:**
  - Subnet-level control
  - Rule evaluation order
  - Allow y deny rules
  - Default NACL behavior

##### VPC Flow Logs
- **Traffic monitoring:**
  - Accepted y rejected traffic
  - Network troubleshooting
  - Security analysis
  - Compliance logging

#### 3.2 NETWORK SECURITY SERVICES

##### AWS WAF (Web Application Firewall)
- **Layer 7 protection:**
  - SQL injection prevention
  - Cross-site scripting (XSS)
  - Rate limiting
  - Geographic restrictions

- **Rule configurations:**
  - Managed rule groups
  - Custom rules
  - IP reputation lists
  - Bot control

##### AWS Shield
- **DDoS Protection:**
  - Shield Standard (free)
  - Shield Advanced (premium)
  - Attack mitigation
  - Cost protection

##### AWS Network Firewall
- **Stateful inspection:**
  - Rule groups
  - Intrusion prevention
  - Domain filtering
  - TLS inspection

### 4. CIFRADO DE DATOS

#### 4.1 ENCRYPTION AT REST

##### Service-Specific Encryption
- **S3 Encryption:**
  - SSE-S3 (AES-256)
  - SSE-KMS (Key Management Service)
  - SSE-C (Customer-provided keys)
  - Client-side encryption

- **EBS Encryption:**
  - Volume encryption
  - Snapshot encryption
  - Boot volume encryption
  - Performance considerations

- **RDS Encryption:**
  - Database encryption
  - Backup encryption
  - Read replica encryption
  - Transparent Data Encryption (TDE)

#### 4.2 ENCRYPTION IN TRANSIT

##### SSL/TLS Implementation
- **Certificate management:**
  - AWS Certificate Manager (ACM)
  - Certificate provisioning
  - Automatic renewal
  - Certificate validation

- **Service integration:**
  - Load balancer termination
  - End-to-end encryption
  - Application-level encryption
  - API encryption

### 5. KEY MANAGEMENT SERVICE (KMS)

#### 5.1 KMS FUNDAMENTALS

##### Customer Master Keys (CMKs)
- **Key types:**
  - AWS managed keys
  - Customer managed keys
  - AWS owned keys
  - Custom key stores

##### Key Policies
- **Resource-based policies**
- **Cross-account access**
- **Key administration**
- **Key usage permissions**

#### 5.2 ADVANCED KMS FEATURES

##### Key Rotation
- **Automatic rotation**
- **Manual rotation**
- **Rotation scheduling**
- **Backward compatibility**

##### Envelope Encryption
- **Data encryption keys (DEKs)**
- **Key hierarchy**
- **Performance benefits**
- **Implementation patterns**

### 6. LOGGING Y AUDITORÍA

#### 6.1 AWS CLOUDTRAIL

##### Event Logging
- **Management events:**
  - API calls
  - Console actions
  - Service events
  - Cross-service events

- **Data events:**
  - S3 object access
  - Lambda function invocations
  - DynamoDB operations
  - Custom data events

##### CloudTrail Configuration
- **Multi-region trails**
- **Log file validation**
- **Encryption configuration**
- **S3 bucket policies**

#### 6.2 AWS CONFIG

##### Configuration Management
- **Resource configuration tracking**
- **Configuration history**
- **Compliance monitoring**
- **Remediation actions**

##### Config Rules
- **Managed rules**
- **Custom rules**
- **Remediation configurations**
- **Organizational rules**

#### 6.3 AWS SECURITY HUB

##### Centralized Security Dashboard
- **Finding aggregation**
- **Compliance scoring**
- **Security standards**
- **Custom insights**

##### Integration Services
- **GuardDuty findings**
- **Inspector findings**
- **Macie findings**
- **Third-party integrations**

### 7. COMPLIANCE FRAMEWORKS

#### 7.1 REGULATORY COMPLIANCE

##### Common Frameworks
- **SOC 1/2/3:**
  - Service Organization Controls
  - Audit requirements
  - Control objectives
  - Reporting standards

- **PCI DSS:**
  - Payment card industry standards
  - Cardholder data protection
  - Network security requirements
  - Regular testing

- **HIPAA:**
  - Healthcare data protection
  - Administrative safeguards
  - Physical safeguards
  - Technical safeguards

- **GDPR:**
  - Data protection regulation
  - Privacy by design
  - Data subject rights
  - Breach notification

#### 7.2 AWS COMPLIANCE PROGRAMS

##### Compliance Certifications
- **ISO 27001, 27017, 27018**
- **FedRAMP**
- **SOX**
- **FISMA**

##### Compliance Tools
- **AWS Artifact:**
  - Compliance reports
  - Agreements
  - Certification documents
  - Audit artifacts

### 8. INCIDENT RESPONSE

#### 8.1 SECURITY INCIDENT HANDLING

##### Incident Response Process
- **Preparation phase**
- **Identification phase**
- **Containment phase**
- **Eradication phase**
- **Recovery phase**
- **Lessons learned**

##### AWS Tools for Incident Response
- **GuardDuty threat detection**
- **Detective investigation**
- **Systems Manager incident response**
- **Lambda automated response**

#### 8.2 FORENSICS Y INVESTIGATION

##### Digital Forensics
- **Evidence preservation**
- **Memory dumps**
- **Network packet capture**
- **Log analysis**

##### Investigation Tools
- **CloudTrail analysis**
- **VPC Flow Logs analysis**
- **Third-party forensics tools**
- **Timeline reconstruction**

## Objetivos de Aprendizaje
- [ ] Implementar IAM siguiendo principio de menor privilegio
- [ ] Configurar controles de seguridad de red
- [ ] Implementar cifrado de datos en reposo y en tránsito
- [ ] Aplicar marcos de compliance apropiados
- [ ] Configurar logging y auditoría comprehensiva
- [ ] Desarrollar procedimientos de respuesta a incidentes

## Recursos y Materiales
- AWS Security Best Practices
- AWS Well-Architected Security Pillar
- Compliance frameworks documentation
- AWS Security services documentation
- Third-party security tools
- Incident response playbooks

## Evaluación
- **Modalidad:** Configuración de seguridad y análisis de compliance
- **Instrumentos:** Configuraciones IAM, análisis de vulnerabilidades, planes de respuesta
- **Peso:** Según rúbrica del programa

## Laboratorios Prácticos

### Lab 1: IAM Advanced Configuration
- **Objetivo:** Implementar IAM con principio de menor privilegio
- **Duración:** 3 horas
- **Entregables:** Políticas IAM, roles configurados, MFA implementado

### Lab 2: Network Security Implementation
- **Objetivo:** Configurar controles de seguridad de red
- **Duración:** 3 horas
- **Entregables:** Security groups, NACLs, WAF rules configuradas

### Lab 3: Encryption Implementation
- **Objetivo:** Implementar cifrado comprehensivo
- **Duración:** 3 horas
- **Entregables:** KMS configurado, datos cifrados, certificados SSL

### Lab 4: Logging y Monitoring
- **Objetivo:** Configurar auditoría completa
- **Duración:** 3 horas
- **Entregables:** CloudTrail, Config, Security Hub configurados

### Lab 5: Compliance Assessment
- **Objetivo:** Evaluar compliance con framework específico
- **Duración:** 3 horas
- **Entregables:** Assessment report, remediation plan, documentación

### Lab 6: Incident Response Simulation
- **Objetivo:** Simular respuesta a incidente de seguridad
- **Duración:** 3 horas
- **Entregables:** Procedimientos ejecutados, análisis forense, lecciones aprendidas

## Casos de Estudio
1. **Financial Institution:** Implementación PCI DSS en arquitectura de pagos
2. **Healthcare Platform:** Compliance HIPAA para datos médicos
3. **Government System:** FedRAMP compliance para agencia federal
4. **European E-commerce:** GDPR compliance para datos de clientes
5. **Multi-National Corporation:** Compliance multi-jurisdiccional global
