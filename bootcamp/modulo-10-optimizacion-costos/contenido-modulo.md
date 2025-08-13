# MÓDULO FORMATIVO N° 10
**Nombre:** OPTIMIZACIÓN DE COSTOS  
**N° de horas asociadas al módulo:** 15.00  
**Competencia del módulo:** IMPLEMENTAR ESTRATEGIAS DE OPTIMIZACIÓN DE COSTOS EN AWS APLICANDO TÉCNICAS DE RIGHTSIZING, GESTIÓN DE RECURSOS Y MODELOS DE PRICING, SIGUIENDO LAS MEJORES PRÁCTICAS DE LA INDUSTRIA PARA MAXIMIZAR EL VALOR DEL NEGOCIO.

## APRENDIZAJES ESPERADOS:

### 1. APLICAR TÉCNICAS DE OPTIMIZACIÓN DE COSTOS PARA MAXIMIZAR EFICIENCIA DE RECURSOS AWS.

**1.1** IMPLEMENTA ESTRATEGIAS DE RIGHTSIZING ACORDE A LAS MEJORES PRÁCTICAS DE AWS PARA OPTIMIZAR DIMENSIONAMIENTO DE RECURSOS.

**1.2** UTILIZA MODELOS DE PRICING DE AWS ACORDE A PATRONES DE USO PARA MINIMIZAR COSTOS OPERACIONALES.

**1.3** CONFIGURA HERRAMIENTAS DE MONITOREO DE COSTOS ACORDE A LAS MEJORES PRÁCTICAS DE AWS PARA VISIBILIDAD Y CONTROL DE GASTOS.

### 2. IMPLEMENTAR GOBERNANZA FINANCIERA PARA CONTROL Y PREDICCIÓN DE COSTOS AWS.

**2.1** CONFIGURA BILLING Y BUDGETS ACORDE A LAS MEJORES PRÁCTICAS DE AWS PARA CONTROL PRESUPUESTARIO.

**2.2** IMPLEMENTA COST ALLOCATION TAGS ACORDE A LAS MEJORES PRÁCTICAS DE AWS PARA TRAZABILIDAD DE COSTOS.

**2.3** DISEÑA ESTRATEGIAS DE COST GOVERNANCE ACORDE A LAS MEJORES PRÁCTICAS DE AWS PARA ORGANIZACIONES MULTI-CUENTA.

## CRITERIOS DE EVALUACIÓN:

*[A completar según metodología específica del bootcamp]*

## CONTENIDOS:

### 1. FUNDAMENTOS DE OPTIMIZACIÓN DE COSTOS

#### 1.1 PRINCIPIOS DE COST OPTIMIZATION

##### Well-Architected Cost Optimization Pillar
- **Design Principles:**
  - Implement cloud financial management
  - Adopt a consumption model
  - Measure overall efficiency
  - Stop spending on undifferentiated heavy lifting
  - Analyze y attribute expenditure

##### Cost Optimization Framework
- **Practice expenditure awareness**
- **Cost-effective resources**
- **Matching supply y demand**
- **Optimizing over time**
- **Trade-offs analysis**

#### 1.2 AWS PRICING MODELS

##### On-Demand Pricing
- **Pay-as-you-go model**
- **No upfront commitments**
- **Variable workloads**
- **Short-term projects**
- **Unpredictable usage patterns**

##### Reserved Instances (RIs)
- **Standard Reserved Instances:**
  - Up to 75% savings
  - 1 o 3 year terms
  - Regional o Availability Zone scope
  - Instance family flexibility

- **Convertible Reserved Instances:**
  - Up to 54% savings
  - Instance type flexibility
  - Operating system changes
  - Tenancy modifications

##### Savings Plans
- **Compute Savings Plans:**
  - Up to 66% savings
  - EC2, Lambda, Fargate coverage
  - Instance family flexibility
  - Region flexibility

- **EC2 Instance Savings Plans:**
  - Up to 72% savings
  - Instance family commitment
  - Operating system flexibility
  - Tenancy flexibility

##### Spot Instances
- **Up to 90% savings**
- **Fault-tolerant workloads**
- **Flexible start/end times**
- **Spot Fleet management**
- **Spot Instance interruption handling**

### 2. RIGHTSIZING STRATEGIES

#### 2.1 RESOURCE OPTIMIZATION

##### Compute Rightsizing
- **EC2 Instance Types Analysis:**
  - CPU utilization patterns
  - Memory utilization analysis
  - Network performance requirements
  - Storage performance needs

- **Performance vs Cost Trade-offs:**
  - Burstable instances (T3, T4g)
  - General purpose instances
  - Compute optimized instances
  - Memory optimized instances

##### Storage Optimization
- **S3 Storage Classes:**
  - Standard vs IA vs Glacier
  - Intelligent Tiering
  - Lifecycle policies
  - Cross-Region Replication costs

- **EBS Optimization:**
  - Volume type selection
  - IOPS provisioning
  - Snapshot management
  - Unused volume identification

##### Database Rightsizing
- **RDS Instance Sizing:**
  - Performance monitoring
  - Read replica optimization
  - Storage auto-scaling
  - Multi-AZ cost considerations

- **DynamoDB Optimization:**
  - On-demand vs Provisioned
  - Auto-scaling configuration
  - Global table costs
  - Query optimization

#### 2.2 AUTOMATED RIGHTSIZING

##### AWS Tools for Rightsizing
- **AWS Compute Optimizer:**
  - Machine learning recommendations
  - Historical utilization analysis
  - Performance risk assessment
  - Cost savings estimation

- **AWS Trusted Advisor:**
  - Cost optimization checks
  - Idle resource identification
  - Underutilized instances
  - Reserved Instance recommendations

##### Custom Rightsizing Solutions
- **CloudWatch metrics analysis**
- **Lambda-based automation**
- **Systems Manager automation**
- **Third-party tools integration**

### 3. COST MONITORING Y MANAGEMENT

#### 3.1 AWS COST MANAGEMENT TOOLS

##### AWS Cost Explorer
- **Cost y usage visualization:**
  - Service-level breakdown
  - Time-based analysis
  - Filtering y grouping
  - Forecasting capabilities

- **Reserved Instance Analysis:**
  - Utilization reports
  - Coverage reports
  - Recommendations engine
  - Savings opportunities

##### AWS Budgets
- **Budget Types:**
  - Cost budgets
  - Usage budgets
  - Reservation budgets
  - Savings Plans budgets

- **Alert Configuration:**
  - Threshold-based alerts
  - Forecasted alerts
  - Custom actions
  - SNS integration

##### AWS Cost Anomaly Detection
- **Machine learning-based detection**
- **Root cause analysis**
- **Alert configuration**
- **Integration with existing workflows**

#### 3.2 BILLING Y REPORTING

##### AWS Billing Dashboard
- **Monthly cost trends**
- **Service usage breakdown**
- **Account-level analysis**
- **Geographical cost distribution**

##### Cost y Usage Reports (CUR)
- **Detailed billing data:**
  - Hourly usage data
  - Resource-level details
  - Pricing information
  - Tax information

- **Data Analysis:**
  - Amazon Athena queries
  - QuickSight visualization
  - Third-party BI tools
  - Custom reporting solutions

### 4. COST ALLOCATION Y TAGGING

#### 4.1 TAGGING STRATEGIES

##### Tag Taxonomy Design
- **Business tags:**
  - Cost center
  - Project
  - Owner
  - Environment

- **Technical tags:**
  - Application
  - Version
  - Stack
  - Resource type

- **Automation tags:**
  - Backup policies
  - Shutdown schedules
  - Lifecycle management
  - Security policies

##### Tag Governance
- **Tag policies:**
  - Required tags
  - Tag value restrictions
  - Standardization rules
  - Compliance enforcement

- **Automated tagging:**
  - AWS Config rules
  - Lambda-based tagging
  - CloudFormation tagging
  - Service Catalog tagging

#### 4.2 COST ALLOCATION

##### Cost Center Allocation
- **Departmental cost allocation**
- **Project-based costing**
- **Environment-based allocation**
- **Application-based costing**

##### Chargeback y Showback
- **Internal billing models**
- **Cost transparency**
- **Usage accountability**
- **Budget responsibility**

### 5. ORGANIZATIONAL COST GOVERNANCE

#### 5.1 MULTI-ACCOUNT STRATEGY

##### AWS Organizations for Cost Management
- **Consolidated billing:**
  - Volume discounts
  - Reserved Instance sharing
  - Savings Plans sharing
  - Cost visibility

- **Service Control Policies (SCPs):**
  - Spending limits
  - Service restrictions
  - Region limitations
  - Instance type controls

##### Account Structure for Cost Control
- **Production vs Non-production separation**
- **Department-based accounts**
- **Project-based accounts**
- **Environment-based accounts**

#### 5.2 COST POLICIES Y CONTROLS

##### Preventive Controls
- **IAM policies for cost control**
- **Service quotas**
- **Resource limits**
- **Approval workflows**

##### Detective Controls
- **Cost monitoring**
- **Usage alerts**
- **Anomaly detection**
- **Regular cost reviews**

##### Corrective Controls
- **Automated shutdowns**
- **Resource rightsizing**
- **Policy enforcement**
- **Budget alerts**

### 6. ADVANCED COST OPTIMIZATION

#### 6.1 SERVERLESS COST OPTIMIZATION

##### Lambda Cost Optimization
- **Memory vs duration trade-offs**
- **Cold start optimization**
- **Provisioned concurrency costs**
- **Request-based pricing optimization**

##### Container Cost Optimization
- **Fargate vs EC2 analysis**
- **Resource allocation optimization**
- **Spot integration**
- **Multi-architecture support**

#### 6.2 DATA TRANSFER OPTIMIZATION

##### Network Cost Optimization
- **Data transfer charges understanding**
- **CloudFront usage optimization**
- **VPC Endpoint usage**
- **Regional architecture decisions**

##### Cross-Region Considerations
- **Replication costs**
- **Backup transfer costs**
- **Content delivery optimization**
- **Load balancing costs**

### 7. COST OPTIMIZATION AUTOMATION

#### 7.1 SCHEDULED OPERATIONS

##### Resource Scheduling
- **EC2 start/stop automation:**
  - Development environment scheduling
  - Non-production workload management
  - Tag-based automation
  - Exception handling

- **RDS scheduling:**
  - Database start/stop
  - Snapshot management
  - Backup optimization
  - Development environment automation

##### Auto Scaling Optimization
- **Predictive scaling tuning**
- **Scale-in policies optimization**
- **Custom metrics scaling**
- **Cost-aware scaling policies**

#### 7.2 COST OPTIMIZATION WORKFLOWS

##### Automated Recommendations
- **Regular rightsizing analysis**
- **Reserved Instance recommendations**
- **Unused resource identification**
- **Cost anomaly response**

##### Implementation Automation
- **CloudFormation cost controls**
- **Terraform cost modules**
- **AWS Config remediation**
- **Systems Manager automation**

## Objetivos de Aprendizaje
- [ ] Implementar estrategias de rightsizing para diferentes tipos de recursos
- [ ] Utilizar modelos de pricing AWS para optimización de costos
- [ ] Configurar herramientas de monitoreo y alertas de costos
- [ ] Implementar gobernanza financiera multi-cuenta
- [ ] Desarrollar estrategias de cost allocation y tagging
- [ ] Automatizar procesos de optimización de costos

## Recursos y Materiales
- AWS Well-Architected Cost Optimization Pillar
- AWS Cost Management tools documentation
- AWS Pricing Calculator
- Third-party cost management tools
- Cost optimization best practices guides
- Financial management frameworks

## Evaluación
- **Modalidad:** Análisis de costos y implementación de optimizaciones
- **Instrumentos:** Cost analysis reports, optimization strategies, ROI calculations
- **Peso:** Según rúbrica del programa

## Laboratorios Prácticos

### Lab 1: Cost Analysis y Rightsizing
- **Objetivo:** Analizar costos actuales e implementar rightsizing
- **Duración:** 4 horas
- **Entregables:** Cost analysis report, rightsizing plan, savings projections

### Lab 2: Reserved Instances y Savings Plans
- **Objetivo:** Optimizar costos con commitment-based pricing
- **Duración:** 2 horas
- **Entregables:** RI/SP recommendations, purchase strategy, cost comparison

### Lab 3: Cost Monitoring Implementation
- **Objetivo:** Configurar monitoreo y alertas de costos
- **Duración:** 3 horas
- **Entregables:** Budgets configurados, alerts funcionando, dashboards personalizados

### Lab 4: Tagging y Cost Allocation
- **Objetivo:** Implementar estrategia de tagging para cost allocation
- **Duración:** 2 horas
- **Entregables:** Tagging strategy, automated tagging, cost allocation reports

### Lab 5: Multi-Account Cost Governance
- **Objetivo:** Configurar gobernanza de costos organizacional
- **Duración:** 2 horas
- **Entregables:** SCPs configuradas, billing setup, cross-account visibility

### Lab 6: Cost Optimization Automation
- **Objetivo:** Automatizar procesos de optimización
- **Duración:** 2 horas
- **Entregables:** Automation scripts, scheduled operations, cost optimization workflows

## Casos de Estudio
1. **Startup Cost Optimization:** Optimización para empresa en crecimiento
2. **Enterprise Multi-Account:** Gobernanza de costos organizacional
3. **Development Environment Management:** Optimización de ambientes no productivos
4. **Data Analytics Workload:** Optimización de costos de big data
5. **Global Application:** Optimización multi-región con consideraciones de transfer costs

## Proyecto Final
**Cloud Economics Assessment:**
- **Objetivo:** Realizar assessment completo de optimización de costos
- **Duración:** Trabajo durante todo el módulo
- **Entregables:** 
  - Current state analysis
  - Optimization recommendations
  - Implementation roadmap
  - ROI projections
  - Governance framework
