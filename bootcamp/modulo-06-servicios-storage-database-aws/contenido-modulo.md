# MÓDULO FORMATIVO N° 6
**Nombre:** SERVICIOS DE STORAGE Y DATABASE DE AWS  
**N° de horas asociadas al módulo:** 21.00  
**Competencia del módulo:** UTILIZAR LOS SERVICIOS DE STORAGE Y DATABASE DE AWS ACORDE A LAS CARACTERÍSTICAS DE CADA SOLUCIÓN, APLICANDO BUENAS PRÁCTICAS DE LA INDUSTRIA, PARA RESOLVER PROBLEMÁTICAS DE NEGOCIO RELACIONADAS CON ALMACENAMIENTO Y GESTIÓN DE DATOS.

## APRENDIZAJES ESPERADOS:

### 1. UTILIZAR SERVICIOS DE STORAGE DE AWS PARA RESOLVER PROBLEMÁTICAS DE NEGOCIO RELACIONADAS CON ALMACENAMIENTO DE DATOS.

**1.1** CONFIGURA BUCKETS S3 ACORDE A LAS BUENAS PRÁCTICAS DE AWS PARA ALMACENAR OBJETOS.

**1.2** UTILIZA AMAZON EBS ACORDE A LAS BUENAS PRÁCTICAS DE AWS PARA ALMACENAMIENTO EN BLOQUE.

**1.3** CONFIGURA AMAZON EFS ACORDE A LAS BUENAS PRÁCTICAS DE AWS PARA ALMACENAMIENTO DE ARCHIVOS COMPARTIDO.

### 2. UTILIZAR SERVICIOS DE DATABASE DE AWS PARA RESOLVER PROBLEMÁTICAS DE NEGOCIO RELACIONADAS CON GESTIÓN DE DATOS.

**2.1** CONFIGURA INSTANCIAS RDS ACORDE A LAS BUENAS PRÁCTICAS DE AWS PARA BASES DE DATOS RELACIONALES.

**2.2** UTILIZA DYNAMODB ACORDE A LAS BUENAS PRÁCTICAS DE AWS PARA BASES DE DATOS NO RELACIONALES.

## CRITERIOS DE EVALUACIÓN:

*[A completar según metodología específica del bootcamp]*

## CONTENIDOS:

### 1. SERVICIOS DE STORAGE

#### 1.1 AMAZON SIMPLE STORAGE SERVICE (S3)

##### Fundamentos de S3
- **¿Qué es Amazon S3?**
- **Conceptos básicos:**
  - Buckets y objects
  - Keys y metadata
  - Regiones y availability zones
  - Storage classes

##### Storage Classes
- **S3 Standard:**
  - Características y casos de uso
  - Pricing y performance

- **S3 Intelligent-Tiering:**
  - Automatic cost optimization
  - Access patterns analysis

- **S3 Standard-Infrequent Access (IA):**
  - Lower cost for infrequent access
  - Retrieval fees

- **S3 One Zone-Infrequent Access:**
  - Single AZ storage
  - Cost optimization

- **S3 Glacier:**
  - Archive storage
  - Retrieval options (Expedited, Standard, Bulk)

- **S3 Glacier Deep Archive:**
  - Lowest cost archive
  - Long-term retention

##### Configuración y Gestión
- **Creación y configuración de buckets:**
  - Naming conventions
  - Region selection
  - Versioning
  - Encryption

- **Gestión de objetos:**
  - Upload y download
  - Multipart upload
  - Copy operations
  - Metadata management

- **Políticas y permisos:**
  - Bucket policies
  - Access Control Lists (ACLs)
  - IAM integration
  - Pre-signed URLs

##### Características Avanzadas
- **Lifecycle management:**
  - Transition rules
  - Expiration policies
  - Incomplete multipart uploads

- **Cross-Region Replication (CRR)**
- **Same-Region Replication (SRR)**
- **Transfer Acceleration**
- **Event notifications**

##### Buenas Prácticas S3
- **Seguridad:**
  - Encryption at rest y in transit
  - Access logging
  - CloudTrail integration
  - Bucket public access settings

- **Performance:**
  - Request rate optimization
  - Multipart upload strategies
  - CloudFront integration
  - Transfer acceleration

- **Cost optimization:**
  - Storage class selection
  - Lifecycle policies
  - Intelligent tiering
  - Request optimization

#### 1.2 AMAZON ELASTIC BLOCK STORE (EBS)

##### Fundamentos de EBS
- **¿Qué es Amazon EBS?**
- **Características principales:**
  - Block-level storage
  - High availability
  - Persistent storage
  - Snapshot capabilities

##### Tipos de Volúmenes EBS
- **General Purpose SSD (gp3, gp2):**
  - Balanced price/performance
  - IOPS provisioning
  - Use cases

- **Provisioned IOPS SSD (io2, io1):**
  - High performance
  - Consistent IOPS
  - Database workloads

- **Throughput Optimized HDD (st1):**
  - High throughput
  - Sequential workloads
  - Big data applications

- **Cold HDD (sc1):**
  - Lowest cost
  - Infrequent access
  - Archive workloads

##### Configuración y Gestión
- **Creación de volúmenes:**
  - Size y type selection
  - Availability zone placement
  - Encryption configuration

- **Attachment y mounting:**
  - Instance attachment
  - File system creation
  - Mounting procedures

- **Snapshots:**
  - Creation y management
  - Cross-region copying
  - Restore procedures
  - Lifecycle management

##### Buenas Prácticas EBS
- **Performance optimization:**
  - IOPS provisioning
  - Multi-attach scenarios
  - RAID configurations
  - Monitoring with CloudWatch

- **Backup y recovery:**
  - Snapshot strategies
  - Automation with DLM
  - Cross-region backups
  - Point-in-time recovery

#### 1.3 AMAZON ELASTIC FILE SYSTEM (EFS)

##### Fundamentos de EFS
- **¿Qué es Amazon EFS?**
- **Características principales:**
  - Fully managed NFS
  - Elastic scaling
  - Multi-AZ access
  - POSIX compliance

##### Configuración y Gestión
- **Creación de file systems:**
  - Performance modes
  - Throughput modes
  - Storage classes
  - Encryption configuration

- **Mount targets:**
  - VPC configuration
  - Security groups
  - Availability zone placement

- **Access points:**
  - Path-based access
  - User/group mapping
  - Permission enforcement

##### Performance y Storage Classes
- **Performance modes:**
  - General Purpose
  - Max I/O

- **Throughput modes:**
  - Bursting
  - Provisioned

- **Storage classes:**
  - Standard
  - Infrequent Access (IA)

##### Buenas Prácticas EFS
- **Security:**
  - IAM integration
  - Access points
  - Encryption configuration
  - VPC security groups

- **Performance:**
  - Throughput optimization
  - Client-side caching
  - Multi-mount scenarios

### 2. SERVICIOS DE DATABASE

#### 2.1 AMAZON RELATIONAL DATABASE SERVICE (RDS)

##### Fundamentos de RDS
- **¿Qué es Amazon RDS?**
- **Database engines soportados:**
  - MySQL
  - PostgreSQL
  - MariaDB
  - Oracle
  - Microsoft SQL Server
  - Amazon Aurora

##### Configuración y Gestión
- **Creación de instancias:**
  - Engine selection
  - Instance class sizing
  - Storage configuration
  - Network y security

- **Database parameter groups**
- **Option groups**
- **Subnet groups**
- **Security groups**

##### Características Principales
- **Automated backups:**
  - Point-in-time recovery
  - Backup retention
  - Cross-region backups

- **Multi-AZ deployments:**
  - High availability
  - Automatic failover
  - Synchronous replication

- **Read replicas:**
  - Read scaling
  - Cross-region replicas
  - Promotion to master

##### Monitoreo y Mantenimiento
- **CloudWatch integration**
- **Performance Insights**
- **Enhanced monitoring**
- **Maintenance windows**
- **Automatic minor version upgrades**

##### Buenas Prácticas RDS
- **Security:**
  - Encryption at rest
  - SSL/TLS connections
  - IAM database authentication
  - VPC placement

- **Performance:**
  - Instance sizing
  - Storage optimization
  - Connection pooling
  - Query optimization

- **High availability:**
  - Multi-AZ configuration
  - Read replica strategies
  - Backup planning
  - Disaster recovery

#### 2.2 AMAZON DYNAMODB

##### Fundamentos de DynamoDB
- **¿Qué es Amazon DynamoDB?**
- **Características principales:**
  - Fully managed NoSQL
  - Single-digit millisecond latency
  - Automatic scaling
  - Global tables

##### Data Model
- **Tables, items y attributes**
- **Primary keys:**
  - Partition key
  - Composite key (partition + sort)
- **Secondary indexes:**
  - Global Secondary Index (GSI)
  - Local Secondary Index (LSI)

##### Configuración y Gestión
- **Creación de tablas:**
  - Key schema design
  - Provisioned vs On-demand
  - Encryption configuration

- **Capacity management:**
  - Read/write capacity units
  - Auto scaling
  - Burst capacity

##### Características Avanzadas
- **DynamoDB Streams:**
  - Change data capture
  - Lambda triggers
  - Cross-region replication

- **Global Tables:**
  - Multi-region replication
  - Active-active setup
  - Conflict resolution

- **DynamoDB Accelerator (DAX):**
  - Microsecond latency
  - In-memory caching
  - Cluster configuration

##### Buenas Prácticas DynamoDB
- **Schema design:**
  - Single table design
  - Access patterns
  - Hot partitions avoidance
  - Composite keys

- **Performance:**
  - Batch operations
  - Parallel scans
  - Query optimization
  - Caching strategies

- **Cost optimization:**
  - On-demand vs provisioned
  - Reserved capacity
  - Storage optimization
  - Query efficiency

### 3. ARQUITECTURAS DE STORAGE Y DATABASE

#### 3.1 PATRONES DE STORAGE
- **Data lake architecture con S3**
- **Content distribution con CloudFront**
- **Backup y archive strategies**
- **Hybrid storage solutions**

#### 3.2 PATRONES DE DATABASE
- **Read scaling con read replicas**
- **Polyglot persistence**
- **Event sourcing con DynamoDB Streams**
- **CQRS patterns**

## Objetivos de Aprendizaje
- [ ] Configurar y gestionar buckets S3 con diferentes storage classes
- [ ] Implementar almacenamiento en bloque con EBS
- [ ] Configurar sistemas de archivos compartidos con EFS
- [ ] Desplegar y gestionar bases de datos relacionales con RDS
- [ ] Diseñar y implementar soluciones NoSQL con DynamoDB
- [ ] Aplicar patrones arquitectónicos de storage y database

## Recursos y Materiales
- AWS Console y CLI
- AWS SDK para diferentes lenguajes
- Database clients y tools
- CloudFormation templates
- Terraform modules
- Monitoring tools (CloudWatch, Performance Insights)

## Evaluación
- **Modalidad:** Laboratorios prácticos y casos de estudio
- **Instrumentos:** Configuraciones en vivo, diseño de esquemas, optimización de queries
- **Peso:** Según rúbrica del programa

## Laboratorios Prácticos

### Lab 1: S3 Storage Solutions
- **Objetivo:** Implementar estrategia completa de storage con S3
- **Duración:** 4 horas
- **Entregables:** Buckets configurados, lifecycle policies, security policies

### Lab 2: EBS y EFS Configuration
- **Objetivo:** Configurar almacenamiento en bloque y archivos
- **Duración:** 3 horas
- **Entregables:** Volúmenes EBS, file systems EFS, backup strategies

### Lab 3: RDS High Availability
- **Objetivo:** Implementar base de datos relacional con alta disponibilidad
- **Duración:** 4 horas
- **Entregables:** RDS Multi-AZ, read replicas, backup configuration

### Lab 4: DynamoDB Design
- **Objetivo:** Diseñar esquema NoSQL optimizado
- **Duración:** 4 horas
- **Entregables:** Tabla DynamoDB, GSI/LSI, queries optimizadas

### Lab 5: Arquitectura Completa
- **Objetivo:** Integrar storage y database services
- **Duración:** 6 horas
- **Entregables:** Arquitectura funcionando, documentación, análisis de costos

## Casos de Estudio
1. **Media Streaming Platform:** Storage y delivery de contenido multimedia
2. **E-commerce Database:** Diseño de base de datos para tienda online
3. **Data Analytics Pipeline:** Storage y processing de big data
4. **Document Management:** Sistema de gestión documental empresarial
5. **IoT Data Platform:** Ingesta y almacenamiento de datos de sensores
