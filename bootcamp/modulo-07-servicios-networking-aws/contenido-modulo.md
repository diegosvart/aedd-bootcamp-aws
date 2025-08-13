# MÓDULO FORMATIVO N° 7
**Nombre:** SERVICIOS DE NETWORKING DE AWS  
**N° de horas asociadas al módulo:** 18.00  
**Competencia del módulo:** UTILIZAR LOS SERVICIOS DE NETWORKING DE AWS ACORDE A LAS CARACTERÍSTICAS DE CADA SOLUCIÓN, APLICANDO BUENAS PRÁCTICAS DE LA INDUSTRIA, PARA RESOLVER PROBLEMÁTICAS DE NEGOCIO RELACIONADAS CON CONECTIVIDAD Y REDES.

## APRENDIZAJES ESPERADOS:

### 1. UTILIZAR SERVICIOS DE NETWORKING BÁSICOS DE AWS PARA RESOLVER PROBLEMÁTICAS DE CONECTIVIDAD.

**1.1** CONFIGURA VIRTUAL PRIVATE CLOUDS (VPC) ACORDE A LAS BUENAS PRÁCTICAS DE AWS PARA CREAR REDES PRIVADAS VIRTUALES.

**1.2** UTILIZA SUBNETS Y ROUTING TABLES ACORDE A LAS BUENAS PRÁCTICAS DE AWS PARA SEGMENTAR Y ENRUTAR TRÁFICO DE RED.

**1.3** CONFIGURA SECURITY GROUPS Y NETWORK ACCESS CONTROL LISTS (NACLs) ACORDE A LAS BUENAS PRÁCTICAS DE AWS PARA CONTROLAR ACCESO A RECURSOS.

### 2. UTILIZAR SERVICIOS DE NETWORKING AVANZADOS DE AWS PARA RESOLVER PROBLEMÁTICAS DE CONECTIVIDAD HÍBRIDA.

**2.1** CONFIGURA VPC PEERING ACORDE A LAS BUENAS PRÁCTICAS DE AWS PARA CONECTAR MÚLTIPLES VPCs.

**2.2** UTILIZA VPN CONNECTIONS Y DIRECT CONNECT ACORDE A LAS BUENAS PRÁCTICAS DE AWS PARA CONECTIVIDAD HÍBRIDA.

## CRITERIOS DE EVALUACIÓN:

*[A completar según metodología específica del bootcamp]*

## CONTENIDOS:

### 1. SERVICIOS DE NETWORKING BÁSICOS

#### 1.1 AMAZON VIRTUAL PRIVATE CLOUD (VPC)

##### Fundamentos de VPC
- **¿Qué es Amazon VPC?**
- **Conceptos básicos:**
  - Aislamiento de red
  - Control total sobre el entorno de red
  - Integración con servicios AWS
  - Conectividad híbrida

##### Componentes de VPC
- **CIDR Blocks:**
  - IPv4 y IPv6 addressing
  - Subnetting strategies
  - CIDR block association

- **Internet Gateway (IGW):**
  - Conectividad a Internet
  - Stateless gateway
  - Route table configuration

- **NAT Gateway y NAT Instance:**
  - Outbound Internet access
  - High availability
  - Performance considerations

##### Configuración de VPC
- **Creación de VPC:**
  - Default vs Custom VPC
  - CIDR block selection
  - Tenancy options
  - DNS settings

- **Buenas prácticas de diseño:**
  - Multi-AZ deployment
  - Subnetting strategies
  - Security considerations
  - Scalability planning

#### 1.2 SUBNETS Y ROUTING

##### Subnets
- **Public Subnets:**
  - Internet-facing resources
  - Internet Gateway routing
  - Elastic IP addresses

- **Private Subnets:**
  - Internal resources
  - NAT Gateway routing
  - Database tier placement

- **Configuración de subnets:**
  - Availability Zone placement
  - CIDR block assignment
  - Auto-assign public IP
  - Route table association

##### Route Tables
- **Conceptos fundamentales:**
  - Local routes
  - Destination-based routing
  - Route priority
  - Propagated routes

- **Configuración de routing:**
  - Main route table
  - Custom route tables
  - Subnet associations
  - Route propagation

##### Network Address Translation
- **NAT Gateway:**
  - Managed NAT service
  - High availability
  - Bandwidth scaling
  - Cost considerations

- **NAT Instance:**
  - Self-managed solution
  - Customization options
  - Performance tuning
  - Security hardening

#### 1.3 SECURITY GROUPS Y NACLs

##### Security Groups
- **Características:**
  - Stateful filtering
  - Allow rules only
  - Instance-level firewall
  - Rule evaluation

- **Configuración:**
  - Inbound rules
  - Outbound rules
  - Protocol y port specification
  - Source/destination targets

- **Buenas prácticas:**
  - Least privilege principle
  - Rule organization
  - Reference by security group
  - Regular auditing

##### Network Access Control Lists (NACLs)
- **Características:**
  - Stateless filtering
  - Allow y deny rules
  - Subnet-level firewall
  - Rule numbering

- **Configuración:**
  - Default NACL behavior
  - Custom NACL creation
  - Rule ordering
  - Subnet association

- **Comparación Security Groups vs NACLs:**
  - Stateful vs stateless
  - Instance vs subnet level
  - Rule evaluation logic
  - Use case scenarios

### 2. SERVICIOS DE NETWORKING AVANZADOS

#### 2.1 VPC PEERING

##### Fundamentos de VPC Peering
- **¿Qué es VPC Peering?**
- **Características:**
  - Private connectivity
  - Cross-region support
  - Cross-account support
  - No single point of failure

##### Configuración de VPC Peering
- **Peering connection creation:**
  - Requester y accepter VPCs
  - Route table updates
  - Security group updates
  - DNS resolution

- **Limitaciones y consideraciones:**
  - Transitive peering
  - Overlapping CIDR blocks
  - Bandwidth considerations
  - Cost implications

##### Arquitecturas con VPC Peering
- **Hub and spoke model**
- **Mesh networking**
- **Multi-account strategies**
- **Cross-region connectivity**

#### 2.2 VPN CONNECTIONS

##### AWS Site-to-Site VPN
- **Componentes:**
  - Virtual Private Gateway (VGW)
  - Customer Gateway (CGW)
  - VPN connection
  - BGP routing

- **Configuración:**
  - IPSec tunnel setup
  - Redundancy y high availability
  - Route propagation
  - Monitoring y troubleshooting

##### AWS Client VPN
- **Remote access VPN**
- **Certificate-based authentication**
- **Active Directory integration**
- **Split tunnel configuration**

#### 2.3 AWS DIRECT CONNECT

##### Fundamentos de Direct Connect
- **¿Qué es AWS Direct Connect?**
- **Beneficios:**
  - Dedicated network connection
  - Consistent network performance
  - Reduced bandwidth costs
  - Private connectivity

##### Configuración de Direct Connect
- **Virtual Interfaces (VIFs):**
  - Private VIF
  - Public VIF
  - Transit VIF

- **Direct Connect Gateway:**
  - Multiple VPC connectivity
  - Cross-region access
  - Route management

##### High Availability
- **Redundant connections**
- **Multiple locations**
- **Backup connectivity**
- **Failover strategies**

### 3. SERVICIOS ADICIONALES DE NETWORKING

#### 3.1 AWS TRANSIT GATEWAY

##### Fundamentos
- **Centralized connectivity hub**
- **Simplified network topology**
- **Cross-account sharing**
- **Route table management**

##### Configuración y gestión
- **Attachment types**
- **Route propagation**
- **Security domain isolation**
- **Multicast support**

#### 3.2 AMAZON CLOUDFRONT

##### Content Delivery Network
- **Global edge locations**
- **Origin configuration**
- **Caching strategies**
- **SSL/TLS termination**

##### Configuración avanzada
- **Custom behaviors**
- **Lambda@Edge**
- **WAF integration**
- **Real-time monitoring**

#### 3.3 AMAZON ROUTE 53

##### DNS Service
- **Hosted zones**
- **Record types**
- **Health checks**
- **Traffic routing policies**

##### Advanced features
- **Geolocation routing**
- **Latency-based routing**
- **Weighted routing**
- **Failover routing**

### 4. ARQUITECTURAS DE NETWORKING

#### 4.1 PATRONES ARQUITECTÓNICOS
- **Three-tier architecture**
- **Hub and spoke topology**
- **Multi-account networking**
- **Hybrid cloud connectivity**

#### 4.2 SEGURIDAD DE RED
- **Defense in depth**
- **Network segmentation**
- **Traffic inspection**
- **Compliance considerations**

## Objetivos de Aprendizaje
- [ ] Diseñar y configurar VPCs según mejores prácticas
- [ ] Implementar subnetting y routing estratégico
- [ ] Configurar security groups y NACLs apropiadamente
- [ ] Establecer conectividad entre VPCs mediante peering
- [ ] Implementar conectividad híbrida con VPN y Direct Connect
- [ ] Aplicar patrones arquitectónicos de networking

## Recursos y Materiales
- AWS Console y CLI
- AWS VPC documentation
- Network diagramming tools
- VPN client software
- Network monitoring tools
- CloudFormation templates

## Evaluación
- **Modalidad:** Laboratorios de configuración y troubleshooting
- **Instrumentos:** Configuraciones de red, diagramas arquitectónicos, resolución de problemas
- **Peso:** Según rúbrica del programa

## Laboratorios Prácticos

### Lab 1: VPC Básico
- **Objetivo:** Crear VPC con subnets públicas y privadas
- **Duración:** 3 horas
- **Entregables:** VPC configurada, subnets, routing tables, NAT Gateway

### Lab 2: Seguridad de Red
- **Objetivo:** Configurar security groups y NACLs
- **Duración:** 2 horas
- **Entregables:** Reglas de seguridad configuradas, testing de conectividad

### Lab 3: VPC Peering
- **Objetivo:** Conectar múltiples VPCs
- **Duración:** 3 horas
- **Entregables:** Peering connections configuradas, routing actualizado

### Lab 4: Conectividad Híbrida
- **Objetivo:** Configurar VPN Site-to-Site
- **Duración:** 4 horas
- **Entregables:** VPN funcionando, routing BGP, documentación

### Lab 5: Arquitectura Completa
- **Objetivo:** Diseñar red empresarial completa
- **Duración:** 6 horas
- **Entregables:** Arquitectura multi-tier, documentación, análisis de seguridad

## Casos de Estudio
1. **Enterprise Network:** Diseño de red para empresa multi-sede
2. **Multi-Account Strategy:** Networking en organización AWS
3. **Disaster Recovery:** Arquitectura de red para DR
4. **Hybrid Cloud:** Integración on-premises con AWS
5. **Global Application:** Red para aplicación multi-región
