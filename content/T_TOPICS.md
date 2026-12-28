
‌# JAVA
## J01. Java Fundamentals & OOP
- OOP Principles: Encapsulation, Inheritance, Polymorphism and Abstraction
- Method Overloading, Overriding and Runtime Polymorphism
- Interface vs. Abstract Class
- Composition vs. Inheritance
- SOLID Principles and Object-Oriented Design
- Dependency Inversion vs. Dependency Injection

## J02. Object, String & Immutability
- Object Identity vs. Object Equality
- equals() and hashCode() Contracts
- String Immutability and String Pool
- Immutable Object Design
- Shallow Copy, Deep Copy and Defensive Copying

## J03. Collections Framework
- Collection Interfaces: List, Set, Map and Queue
- ArrayList vs. LinkedList
- HashMap Internals: Hashing and Collision Handling
- HashSet, TreeMap and TreeSet
- Comparable vs. Comparator
- Time Complexity and Collection Selection
- Iteration Behavior: Fail-fast vs. Weakly Consistent

## J04. Generics & Type System
- Generic Classes, Methods and Interfaces
- Bounded Type Parameters and Wildcards
- PECS and Generic API Design
- Generic Invariance and Type Relationships
- Type Erasure and Its Limitations
- Raw Types and Unchecked Operations

## J05. Exception Handling
- Throwable Hierarchy: Error and Exception
- Checked vs. Unchecked Exceptions
- Exception Propagation, Rethrowing and Wrapping
- Custom Exception Design
- try-with-resources and Suppressed Exceptions
- Exception Handling and Logging Best Practices

## J06. Functional Programming & Stream API
- Lambda Expressions and Functional Interfaces
- Method References
- Functional Programming: Immutability and Side Effects
- Stream API: Pipeline and Lazy Evaluation
- Stream Transformations: map(), flatMap() and reduce()
- Collectors and Data Aggregation
- Optional and Null Handling
- Sequential vs. Parallel Streams

## J07. JVM Architecture, Runtime Memory & Garbage Collection
- JVM Architecture and Runtime Data Areas
- Heap, Stack, Metaspace and Native Memory
- Class Loading and Class Loaders
- Bytecode Execution and JIT Compilation
- Object Allocation and Garbage Collection
- Object Reachability, Memory Leaks and Object Retention
- GC Performance and Stop-the-World Pauses
- JVM Diagnostics: GC Logs, Heap Dumps and JFR

## J08. Multithreading, Concurrency & Java Memory Model
- Thread Lifecycle and Thread Safety
- Java Memory Model: Visibility, Atomicity and Ordering
- Happens-Before Relationship and Safe Publication
- synchronized, volatile and Lock
- Atomic Classes, CAS and Concurrent Collections
- ExecutorService and Thread Pool Management
- Future and CompletableFuture
- Interruption, Cancellation and Asynchronous Workflows
- Race Conditions, Deadlocks and Starvation
- Virtual Threads and Their Use Cases
- Concurrency Diagnostics and Performance


‌## ORACLE DATABASE
- [O01. SQL Fundamentals](#o01-sql-fundamentals)
- [O02. Joins, Subqueries & Analytic Functions](#o02-joins-subqueries--analytic-functions)
- [O03. Data Modeling & Constraints](#o03-data-modeling--constraints)
- [O04. Oracle Architecture](#o04-oracle-architecture)
- [O05. Indexes & Access Paths](#o05-indexes--access-paths)
- [O06. Execution Plan & Optimizer](#o06-execution-plan--optimizer)
- [O07. SQL Performance Tuning](#o07-sql-performance-tuning)
- [O08. Transactions, Concurrency & Locking](#o08-transactions-concurrency--locking)
- [O09. PL/SQL & Database Programming](#o09-plsql--database-programming)

### O01. SQL Fundamentals
- SELECT, DISTINCT and ORDER BY
- WHERE, GROUP BY and HAVING
- Aggregate Functions and NULL Handling
- SQL Three-Valued Logic and Operator Precedence
- INSERT, UPDATE and DELETE
- Set Operators
- SQL Execution Order
- SQL Injection Prevention

### O02. Joins, Subqueries & Analytic Functions
- INNER, LEFT, RIGHT and FULL OUTER JOIN
- Join Cardinality and Result Set Duplication
- JOIN Conditions: ON vs. WHERE
- Scalar, Correlated and Non-correlated Subqueries
- IN, EXISTS, NOT IN and NOT EXISTS
- Window Functions and PARTITION BY
- ROW_NUMBER, RANK and DENSE_RANK
- Window Frames: ROWS vs. RANGE
- Analytic Function Categories and Use Cases

### O03. Data Modeling & Constraints
- Primary Keys, Foreign Keys and Unique Constraints
- NOT NULL and CHECK Constraints
- Natural Keys vs. Surrogate Keys
- Relationship Modeling and Referential Integrity
- Database Normalization and Functional Dependencies
- Denormalization and Data Consistency
- Data Integrity and Schema Design Trade-offs

### O04. Oracle Architecture
- Oracle Database vs. Oracle Instance
- Instance Startup and Database States
- SGA, PGA and Memory Management
- Background Processes and Their Responsibilities
- Redo, Undo and Checkpoint Processing
- Data Files, Control Files and Online Redo Logs
- Instance Recovery and Media Recovery
- Logical and Physical Storage Structures
- Connection, Session and Server Process Architecture

### O05. Indexes & Access Paths
- B-tree Index Structure and Operations
- Unique and Non-unique Indexes
- Composite Indexes and Leading Columns
- Index Selectivity and Clustering Factor
- Index Statistics and Index Access Characteristics
- Index Access Paths and Full Table Scans
- Predicate and Index Usability
- Function-based Indexes
- Index Maintenance and DML Overhead
- Index Selection and Workload Trade-offs

### O06. Execution Plan & Optimizer
- Execution Plan Structure and Interpretation
- EXPLAIN PLAN vs. Actual Cursor Execution Plan
- Cost-Based Optimizer (CBO)
- Table, Column and Index Statistics
- Cardinality and Selectivity Estimation
- Histograms and Data Distribution
- Join Order and Join Methods
- Access Predicates vs. Filter Predicates
- Estimated vs. Actual Execution Statistics
- Bind Variables, Parsing and Cursor Sharing
- Bind Peeking and Adaptive Cursor Sharing
- Execution Plan Stability and SQL Plan Baselines

### O07. SQL Performance Tuning
- SQL Performance Investigation and Bottleneck Identification
- SQL Rewriting and Query Optimization
- Reducing Data Access and Intermediate Result Sets
- Sorting, Grouping and TEMP Space Optimization
- Database Wait Events and Resource Analysis
- SQL Performance Metrics and Benchmarking
- Performance Validation and Regression Analysis

### O08. Transactions, Concurrency & Locking
- ACID Properties and Transaction Management
- COMMIT, ROLLBACK and SAVEPOINT
- Oracle Read Consistency and MVCC
- READ COMMITTED and SERIALIZABLE Isolation
- Undo and Redo in Transaction Processing
- Row-level Locks and Locking Mechanisms
- SELECT FOR UPDATE and Lock Acquisition
- Lock Contention and Blocking Sessions
- Deadlocks and Deadlock Detection
- Transaction Boundaries and Concurrent Updates
- Deadlock Handling, Retry and Idempotency

### O09. PL/SQL & Database Programming
- Procedures, Functions and Packages
- Variables, Parameters and Data Types
- %TYPE and %ROWTYPE
- Implicit and Explicit Cursors
- Exception Handling and Transaction Behavior
- Triggers and Stored Program Units
- Dynamic SQL Safety and SQL Injection Prevention
- Bulk Processing: BULK COLLECT and FORALL
- PL/SQL Performance and Context Switching


‌## SPRING FRAMEWORK

### S01. IoC, Dependency Injection & Bean Lifecycle
- IoC Container and Dependency Injection
- Bean Creation and Lifecycle
- Bean Scopes
- @Component, @Service, @Repository and @Bean
- Constructor vs. Field Injection
- Circular Dependencies

### S02. Spring Boot & Configuration
- Auto-configuration
- Starter Dependencies
- Application Properties and YAML
- Profiles and Externalized Configuration
- Conditional Configuration
- Application Startup and Configuration Troubleshooting

### S03. AOP & Proxy Mechanism
- Aspect-Oriented Programming
- JDK Dynamic Proxies vs. CGLIB
- Advice, Pointcuts and Aspects
- Proxy-based Method Interception
- Self-invocation Limitations
- Relationship between AOP and Transactions

### S04. Transaction Management
- @Transactional
- Transaction Propagation
- Isolation Levels
- Rollback Rules
- Transaction Boundaries
- Proxy-related Pitfalls
- Transactions across Multiple Resources

### S05. Spring MVC & REST API
- Request Lifecycle and DispatcherServlet
- Controllers and Request Mapping
- DTOs, Validation and Serialization
- Exception Handling
- REST Principles and HTTP Semantics
- Pagination, Filtering and API Versioning
- API Security and Error Responses

### S06. Spring Security & Authentication
- Authentication vs. Authorization
- Security Filter Chain
- JWT and Session-based Authentication
- Password Hashing
- Role-based Access Control
- CSRF and CORS
- Common API Security Vulnerabilities

### S07. Spring Data JPA & Hibernate
- JPA, Hibernate and Persistence Context
- Entity Lifecycle and Dirty Checking
- Entity Relationships and Cascading
- Lazy vs. Eager Loading
- N+1 Query Problem and Fetch Strategies
- JPQL, Native SQL and Criteria API
- Spring Data JPA Repository Abstraction
- Optimistic vs. Pessimistic Locking
- JDBC Batching and Bulk Operations
- Pagination and Query Performance
- Persistence Context Overhead
- ORM-generated SQL Analysis

### S08. MyBatis & SQL Mapping
- MyBatis Architecture and Mapper Interfaces
- XML-based vs. Annotation-based SQL Mapping
- Dynamic SQL: if, choose, where, set and foreach
- Result Mapping: resultMap and Nested Mappings
- Parameter Binding and SQL Injection Prevention
- Batch Operations and Transaction Integration
- MyBatis Integration with Spring Boot

### S09. Testing & Spring Boot Troubleshooting

- Unit Testing with JUnit 5 and Mockito
- Mocking, Stubbing & Verification
- Spring Boot Integration Testing
- Spring Boot Test Slices
- Test Configuration, Data Management & Isolation
- Testcontainers & Database Integration Testing
- Testing Transactional Behavior
- Spring Boot Actuator & Health Checks
- Application Logging & Production Diagnostics

‌# SYSTEM DESIGN
## D01. Requirements & API Design
- Business Requirements & Functional Requirements
- Non-functional Requirements (NFRs)
- Actors, Use Cases & System Boundaries
- REST API Design & Resource Modeling
- API Contracts: Request & Response
- HTTP Methods, Status Codes & Idempotency
- Pagination, Filtering & Sorting
- API Versioning & Backward Compatibility
- Authentication & Authorization Fundamentals
- Error Handling & API Contract Consistency

## D02. Capacity Estimation
- DAU, MAU, Concurrent Users & Sessions
- Requests per Second (RPS/QPS)
- Average Traffic vs. Peak Traffic
- Read/Write Workload Estimation
- Storage & Data Growth Estimation
- Network Bandwidth Estimation
- Resource Utilization & Capacity Planning
- Bottleneck & Saturation Point Analysis
- Capacity Headroom & Growth Forecasting

## D03. Data Modeling & Database Design
- Relational Data Modeling
- Entities, Relationships & Constraints
- Primary Keys, Foreign Keys & Unique Constraints
- Normalization vs. Denormalization
- SQL vs. NoSQL Database Selection
- Database Indexing Fundamentals
- Read-heavy vs. Write-heavy Workloads
- Database Partitioning & Sharding
- Database Replication Fundamentals

## D04. Scaling & Load Balancing
- Vertical Scaling vs. Horizontal Scaling
- Stateless Application Design
- Load Balancing Algorithms
- Layer 4 vs. Layer 7 Load Balancing
- Session Management & Sticky Sessions
- Horizontal Scaling & Auto Scaling
- Database Read Replicas
- Database Sharding Strategies
- CDN & Static Content Delivery
- Scaling Trade-offs & Bottleneck Analysis

## D05. Caching
- Caching Fundamentals & Use Cases
- Cache-aside, Read-through & Write-through
- Write-behind Caching
- Local Cache vs. Distributed Cache
- Cache Invalidation & Data Consistency
- TTL & Eviction Policies
- Cache Penetration, Stampede & Avalanche
- Hot Keys & Cache Distribution
- Redis Fundamentals & High Availability

## D06. Messaging & Event-Driven Architecture
- Synchronous vs. Asynchronous Communication
- Message Queues, Pub/Sub & Event Streams
- Message, Command & Event
- Producers, Consumers & Message Brokers
- Delivery Semantics: At-most-once & At-least-once
- Message Ordering & Partitioning
- Retry & Dead-Letter Queues
- Idempotent Consumers & Duplicate Messages
- Event-Driven Architecture Trade-offs
- Queue Backlog & Consumer Scaling

## D07. Distributed Transactions, Consistency & Idempotency
- ACID vs. BASE
- Strong Consistency vs. Eventual Consistency
- Database Replication & Replication Lag
- Read-after-write Consistency
- Distributed Transactions & 2PC Limitations
- Saga Pattern: Choreography vs. Orchestration
- Compensating Transactions
- Transactional Outbox Pattern
- Idempotency Keys & Duplicate Request Handling
- Safe Retry & Unknown Outcomes
- Data Reconciliation & Failure Recovery

## D08. Reliability, Fault Tolerance & Traffic Protection
- Single Point of Failure (SPOF)
- Redundancy & High Availability
- Active-Active vs. Active-Passive
- Health Checks & Failover
- Timeout, Deadline & Retry Strategies
- Exponential Backoff & Jitter
- Circuit Breaker Pattern
- Bulkhead Pattern
- Graceful Degradation & Fallback
- Rate Limiting & Quota Management
- Backpressure & Load Shedding
- Queue Management & Resource Exhaustion
- Disaster Recovery: RTO & RPO

## D09. Security, Observability & Production Monitoring
- Authentication & Authorization
- OAuth 2.0, OIDC & JWT Fundamentals
- RBAC, ABAC & Resource-level Authorization
- Encryption in Transit & Encryption at Rest
- Secrets Management & Key Rotation
- Threat Modeling & Security Fundamentals
- Centralized Logging
- Metrics & Distributed Tracing
- Correlation ID & Trace Context Propagation
- Latency, Throughput, Error Rate & Saturation
- Health Checks & Alerting
- SLI, SLO, SLA & Error Budget

## D10. System Design Case Studies
- URL Shortener
- Notification Service
- E-commerce Order Processing
- Payment Processing System
- Distributed Job Processing System
- SaaS Platform Architecture Evolution
- Design Justification & Trade-off Analysis


‌# MICROSERVICES — OPTIMIZED TOPICS

## M01. Microservices Fundamentals & Service Decomposition
- Monolith vs. Modular Monolith vs. Microservices
- Microservices Benefits, Challenges & Trade-offs
- Service Decomposition & Business Capabilities
- Service Boundaries & Data Ownership
- Domain-Driven Design (DDD) Fundamentals
- Bounded Contexts & Domain Models
- High Cohesion & Loose Coupling
- Distributed Monolith & Microservices Anti-patterns
- Microservices Adoption & Migration Strategies

## M02. Inter-Service Communication & API Design
- Synchronous vs. Asynchronous Communication
- REST APIs & HTTP/HTTPS
- Service-to-Service Communication
- API Contracts & Backward Compatibility
- API Versioning & Evolution
- API Gateway & Request Routing
- Service Discovery & Service Registry
- Communication Timeouts & Error Handling
- REST vs. gRPC Fundamentals
- Integration & Contract Testing

## M03. Data Ownership & Distributed Transactions
- Database per Service & Data Ownership
- Data Sharing Across Services
- Cross-Service Data Consistency
- Local Transactions vs. Distributed Transactions
- Two-Phase Commit (2PC) Limitations
- Saga Pattern: Choreography vs. Orchestration
- Compensating Transactions
- Strong Consistency vs. Eventual Consistency
- Transactional Outbox Pattern & Dual-Write Problem
- Idempotency & Duplicate Request Handling

## M04. Messaging & Event-Driven Architecture
- Event-Driven Architecture (EDA)
- Events, Commands & Message Contracts
- Message Brokers & Asynchronous Processing
- Message Queue vs. Publish-Subscribe
- Delivery Semantics: At-most-once, At-least-once & Exactly-once
- Duplicate Messages & Idempotent Consumers
- Message Ordering & Partitioning
- Retry Policies & Dead-Letter Queues
- Apache Kafka Fundamentals
- Consumer Groups & Message Processing
- Schema Evolution & Compatibility

## M05. Resilience & Distributed Security
- Distributed System Failures & Cascading Failures
- Timeouts, Deadlines & Retry Policies
- Exponential Backoff & Jitter
- Circuit Breaker Pattern
- Bulkhead Pattern
- Rate Limiting & Graceful Degradation
- Authentication & Authorization Across Services
- OAuth 2.0, OpenID Connect & JWT Fundamentals
- Service-to-Service Authentication
- Mutual TLS (mTLS)
- Secrets & Credential Management

## M06. Observability & Production Operations
- Observability: Logging, Metrics & Distributed Tracing
- Centralized Logging & Structured Logging
- Correlation ID & Trace Context Propagation
- Latency, Throughput, Error Rate & Saturation
- Distributed Tracing: Trace & Span
- Root-Cause Analysis Across Services
- Health Checks: Liveness & Readiness
- Monitoring, Alerting & SLI/SLO Fundamentals
- Docker & Containerization Fundamentals
- Kubernetes: Pod, Deployment & Service
- Configuration & Secrets Management
- Resource Requests, Limits & Horizontal Scaling
- Deployment, Availability & Production Troubleshooting



‌# GIT

## G01. Git Fundamentals & Daily Workflow
- Git vs. Centralized Version Control Systems
- Working Directory, Staging Area & Repository
- Tracked, Untracked & Modified Files
- Commits, HEAD & Branch Fundamentals
- Snapshot-based Version Control
- git status, git add & git commit
- git diff: Working Directory vs. Staging Area vs. Repository
- .gitignore & Tracked vs. Untracked Files
- Atomic Commits & Commit Message Best Practices

## G02. Branching, Merge & Rebase
- Branch Creation, Switching & Deletion
- Fast-Forward vs. Three-Way Merge
- Merge vs. Rebase
- Interactive Rebase & Commit Squashing
- Cherry-Pick
- Merge/Rebase Conflicts & Resolution
- Safe Branch Integration & Commit History Management

## G03. Undo, Reset & Recovery
- git reset: --soft, --mixed & --hard
- git revert vs. git reset
- git restore & Unstaging Changes
- git commit --amend
- git reflog & Lost Commit Recovery
- Detached HEAD & Commit Recovery
- Safe Recovery from Accidental Operations
- Removing Sensitive Data from Git History

## G04. Remote Repositories & Collaboration
- Remote Repositories & Remote Configuration
- Local Branches vs. Remote-Tracking Branches
- git fetch vs. git pull
- git push & Upstream Tracking
- Non-Fast-Forward Push Rejections
- Force Push vs. --force-with-lease
- Synchronizing Feature Branches with Main
- Feature Branch Workflow & Pull Requests
- Merge vs. Rebase in Team Collaboration

## G05. Git History & Troubleshooting
- git log & Commit History Inspection
- git show & Commit Changes
- Commit Graphs & History Analysis
- Comparing Branches, Commits & Tags
- git blame & Change Investigation
- git bisect & Regression Debugging
- Diagnosing Unexpected Changes & Commit History
