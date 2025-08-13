# MÓDULO FORMATIVO N° 5
**Nombre:** SERVICIOS DE COMPUTE DE AWS  
**N° de horas asociadas al módulo:** 24.00  
**Competencia del módulo:** UTILIZAR LOS SERVICIOS DE COMPUTE DE AWS ACORDE A LAS CARACTERÍSTICAS DE CADA SOLUCIÓN, APLICANDO BUENAS PRÁCTICAS DE LA INDUSTRIA, PARA RESOLVER PROBLEMÁTICAS DE NEGOCIO.

## APRENDIZAJES ESPERADOS:

### 1. UTILIZAR SERVICIOS DE COMPUTE TRADICIONALES DE AWS PARA RESOLVER PROBLEMÁTICAS DE NEGOCIO.

**1.1** CONFIGURA INSTANCIAS EC2 ACORDE A LAS BUENAS PRÁCTICAS DE AWS PARA RESOLVER PROBLEMÁTICAS DE NEGOCIO.

**1.2** UTILIZA ELASTIC LOAD BALANCER ACORDE A LAS BUENAS PRÁCTICAS DE AWS PARA BALANCEAR LA CARGA DE TRABAJO.

**1.3** CONFIGURA AUTO SCALING GROUPS ACORDE A LAS BUENAS PRÁCTICAS DE AWS PARA MANTENER LA DISPONIBILIDAD DE LAS APLICACIONES.

### 2. UTILIZAR SERVICIOS DE COMPUTE SERVERLESS DE AWS PARA RESOLVER PROBLEMÁTICAS DE NEGOCIO.

**2.1** CONFIGURA FUNCIONES LAMBDA ACORDE A LAS BUENAS PRÁCTICAS DE AWS PARA RESOLVER PROBLEMÁTICAS DE NEGOCIO.

**2.2** UTILIZA API GATEWAY ACORDE A LAS BUENAS PRÁCTICAS DE AWS PARA EXPONER FUNCIONES LAMBDA.

## CRITERIOS DE EVALUACIÓN:

*[A completar según metodología específica del bootcamp]*

## CONTENIDOS:

### 1. SERVICIOS DE COMPUTE TRADICIONALES

#### 1.1 AMAZON ELASTIC COMPUTE CLOUD (EC2)

##### Fundamentos de EC2
- **¿Qué es Amazon EC2?**
- **Conceptos básicos:**
  - Instancias
  - Amazon Machine Images (AMI)
  - Instance types
  - Key pairs
  - Security groups

##### Tipos de Instancias
- **Clasificación por familia:**
  - General Purpose (t3, t4g, m5, m6i)
  - Compute Optimized (c5, c6i, c7i)
  - Memory Optimized (r5, r6i, x1e)
  - Storage Optimized (i3, d3, h1)
  - Accelerated Computing (p3, p4, g4)

##### Configuración y Gestión
- **Lanzamiento de instancias:**
  - Proceso paso a paso
  - Configuración de red
  - Almacenamiento (EBS, Instance Store)
  - Configuración de seguridad

- **Gestión de instancias:**
  - Estados de instancia
  - Monitoreo con CloudWatch
  - Conexión remota (SSH, RDP)
  - Troubleshooting común

##### Buenas Prácticas EC2
- **Seguridad:**
  - Gestión de claves
  - Security Groups vs NACLs
  - IAM roles para EC2
  - Actualizaciones y parches

- **Optimización:**
  - Selección de instance type
  - Placement groups
  - Enhanced networking
  - Monitoring y alertas

#### 1.2 ELASTIC LOAD BALANCING (ELB)

##### Tipos de Load Balancers
- **Application Load Balancer (ALB):**
  - Layer 7 load balancing
  - Content-based routing
  - WebSocket y HTTP/2
  - Integración con containers

- **Network Load Balancer (NLB):**
  - Layer 4 load balancing
  - Ultra-high performance
  - Static IP addresses
  - TCP/UDP load balancing

- **Classic Load Balancer (CLB):**
  - Legacy load balancer
  - Basic load balancing
  - Casos de uso limitados

##### Configuración y Gestión
- **Configuración de Target Groups**
- **Health checks y monitoring**
- **SSL/TLS termination**
- **Cross-zone load balancing**
- **Connection draining**

##### Buenas Prácticas ELB
- **Diseño de arquitectura**
- **Configuración de health checks**
- **Manejo de sesiones**
- **Optimización de performance**

#### 1.3 AUTO SCALING GROUPS (ASG)

##### Conceptos Fundamentales
- **¿Qué es Auto Scaling?**
- **Componentes principales:**
  - Launch templates/configurations
  - Auto Scaling Groups
  - Scaling policies
  - CloudWatch alarms

##### Tipos de Scaling
- **Manual Scaling**
- **Scheduled Scaling**
- **Dynamic Scaling:**
  - Target Tracking
  - Step Scaling
  - Simple Scaling
- **Predictive Scaling**

##### Configuración y Gestión
- **Creación de Launch Templates**
- **Configuración de ASG**
- **Integración con ELB**
- **Multi-AZ deployment**
- **Instance refresh**

##### Buenas Prácticas ASG
- **Configuración de métricas**
- **Diseño de policies**
- **Testing y validación**
- **Cost optimization**

### 2. SERVICIOS DE COMPUTE SERVERLESS

#### 2.1 AWS LAMBDA

##### Fundamentos de Lambda
- **¿Qué es AWS Lambda?**
- **Características principales:**
  - Event-driven computing
  - Pay-per-use
  - Automatic scaling
  - No server management

##### Desarrollo de Funciones Lambda
- **Runtimes soportados:**
  - Python, Node.js, Java
  - .NET Core, Go, Ruby
  - Custom runtimes

- **Estructura de funciones:**
  - Handler function
  - Context object
  - Event object
  - Response format

##### Configuración y Gestión
- **Configuración básica:**
  - Memory y timeout
  - Environment variables
  - VPC configuration
  - Dead letter queues

- **Triggers y integraciones:**
  - API Gateway
  - S3 events
  - DynamoDB streams
  - CloudWatch Events
  - SQS, SNS

##### Buenas Prácticas Lambda
- **Performance optimization:**
  - Cold start minimization
  - Memory optimization
  - Connection reuse
  - Efficient packaging

- **Seguridad:**
  - IAM roles y policies
  - VPC considerations
  - Secrets management
  - Environment variables

- **Monitoring y debugging:**
  - CloudWatch Logs
  - X-Ray tracing
  - Custom metrics
  - Error handling

#### 2.2 AMAZON API GATEWAY

##### Fundamentos de API Gateway
- **¿Qué es API Gateway?**
- **Tipos de APIs:**
  - REST APIs
  - HTTP APIs
  - WebSocket APIs

##### Configuración de APIs
- **Creación de REST API:**
  - Resources y methods
  - Integration types
  - Request/response mapping
  - CORS configuration

- **Autenticación y autorización:**
  - API Keys
  - AWS IAM
  - Cognito User Pools
  - Lambda authorizers

##### Gestión y Deployment
- **Stages y deployment**
- **Throttling y rate limiting**
- **Caching configuration**
- **Monitoring con CloudWatch**

##### Buenas Prácticas API Gateway
- **Diseño de APIs:**
  - RESTful principles
  - Resource naming
  - HTTP status codes
  - Error handling

- **Seguridad:**
  - Authentication strategies
  - Authorization patterns
  - Input validation
  - HTTPS enforcement

- **Performance:**
  - Caching strategies
  - Compression
  - Keep-alive connections
  - Regional vs edge-optimized

### 3. ARQUITECTURAS DE REFERENCIA

#### 3.1 ARQUITECTURAS TRADICIONALES
- **Three-tier architecture con EC2**
- **High availability patterns**
- **Disaster recovery patterns**
- **Scaling patterns**

#### 3.2 ARQUITECTURAS SERVERLESS
- **Event-driven architectures**
- **Microservices con Lambda**
- **API-first design**
- **Hybrid architectures**

## Objetivos de Aprendizaje
- [ ] Configurar y gestionar instancias EC2
- [ ] Implementar load balancing con ELB
- [ ] Configurar Auto Scaling Groups
- [ ] Desarrollar funciones Lambda
- [ ] Configurar API Gateway
- [ ] Integrar servicios compute en arquitecturas completas

## Recursos y Materiales
- AWS Console y CLI
- AWS Documentation
- AWS Well-Architected Framework
- Serverless Framework
- SAM (Serverless Application Model)
- CloudFormation templates

## Evaluación
- **Modalidad:** Hands-on labs y proyectos prácticos
- **Instrumentos:** Configuraciones en vivo, deployment de aplicaciones, troubleshooting
- **Peso:** Según rúbrica del programa

## Laboratorios Prácticos

### Lab 1: EC2 y Load Balancing
- **Objetivo:** Desplegar aplicación web en múltiples instancias EC2 con ELB
- **Duración:** 4 horas
- **Entregables:** Arquitectura funcionando, documentación de configuración

### Lab 2: Auto Scaling
- **Objetivo:** Configurar auto scaling basado en métricas de CPU y custom metrics
- **Duración:** 3 horas
- **Entregables:** ASG configurado, políticas de scaling, testing de escalamiento

### Lab 3: Serverless Application
- **Objetivo:** Desarrollar API serverless con Lambda y API Gateway
- **Duración:** 5 horas
- **Entregables:** API funcionando, código fuente, documentación

### Lab 4: Arquitectura Híbrida
- **Objetivo:** Integrar servicios tradicionales y serverless
- **Duración:** 4 horas
- **Entregables:** Arquitectura completa, análisis comparativo

## Casos de Estudio
1. **E-commerce Platform:** Arquitectura escalable para picos de tráfico
2. **IoT Data Processing:** Processing serverless de datos de sensores
3. **Content Management:** CMS con auto scaling y CDN
4. **API Ecosystem:** Arquitectura de microservicios híbrida
