---
title: Architecture MOC
title_pt: Arquitetura — Mapa de Conteúdo
layer: architecture
type: index
version: 1.0.0
tags:
  - Architecture
  - MOC
  - Index
description: Navigation hub for software architecture patterns, styles, and decision frameworks.
description_pt: Hub de navegação para padrões de arquitetura de software, estilos e frameworks de decisão.
---

# Architecture MOC

## Architectural Styles

- [[Monoliths]] — Single unified codebase, simple to start, hard to scale
- [[Microservices]] — Loosely coupled, independently deployable services
- [[Serverless]] — Event-driven, managed infrastructure, pay-per-use
- [[EdgeComputing]] — Processing closer to data sources
- [[IoTArchitecture]] — Sensor networks, constrained devices, edge-to-cloud
- [[CloudComputing]] — On-demand computing resources over the internet

## Architectural Patterns

- [[Layering]] — Organizing code into horizontal layers of responsibility
- [[Hexagonal]] — Ports and adapters, isolating core from infrastructure
- [[CQRS]] — Command Query Responsibility Segregation — separate read and write models
- [[EventSourcing]] — Persist state as a sequence of events
- [[EventArchitecture]] — Event-driven communication between components
- [[DistributedSystems]] — Multiple independent nodes coordinating over a network
- [[Modularity]] — Organizing code into cohesive, loosely coupled modules
- [[GraphQLArchitecture]] — Query language API with flexible data fetching
- [[RealTimeArchitecture]] — Low-latency, bidirectional communication patterns
- [[MessageQueues]] — Async communication via brokers (Kafka, RabbitMQ)
- [[CircuitBreaker]] — Preventing cascading failures with fast-fail patterns
- [[SagaPattern]] — Distributed transactions with compensating actions
- [[ApiGateway]] — Single entry point for routing, auth, rate limiting
- [[Backpressure]] — Flow control for producer-consumer pipelines

## Distributed Systems Concepts

- [[Consensus]] — Algorithms for reaching agreement (Raft, Paxos)
- [[Consistency]] — Consistency models (CAP, eventual, strong)
- [[DistributedTransactions]] — Saga pattern, distributed transactions
- [[DistributedSystems]] — Multiple independent nodes coordinating over a network

## Structural Concepts

- [[Cohesion]] — How closely related responsibilities are within a module
- [[Coupling]] — Degree of interdependence between modules
- [[RateLimiting]] — Controlling request throughput to protect systems
- [[DDD]] — Domain-Driven Design — aligning software with business domain

## Also in this domain

- [[AutoScaling]] — Automatically adjusting compute resources based on demand to maintain SLOs and optimize infrastructure costs.
- [[BulkheadPattern]] — Isolating elements of a system into separate resource pools so that failures in one pool do not cascade to others.
- [[CAPTheorem]] — The CAP theorem constrains what distributed systems can guarantee during network partitions — you cannot simultaneously have Consistency, Availability, and Partition Tolerance.
- [[ClockSkew]] — The phenomenon where clocks on different machines in a distributed system diverge, making it impossible to determine the true ordering of events. Logical clocks (Lamport, Vector) provide ordering without physical time.
- [[ErrorHandling]] — Systematic strategies for detecting, classifying, reporting, and recovering from errors across all layers of a software system.
- [[LeaderElection]] — Algorithm by which a group of nodes in a distributed system selects one node as coordinator/leader to manage shared resources, coordinate writes, or act as primary.
- [[MVVM]] — Model-View-ViewModel architectural pattern that separates UI rendering from business logic through a testable, state-driven presentation layer.
- [[MemoryModels]] — Formal specification of how threads/processes observe memory operations — defines what reorderings are allowed, when writes become visible, and how synchronization establishes ordering.
- [[Resilience]] — The ability of a system to absorb shocks, adapt to changing conditions, and continue operating correctly when components fail. Encompasses resilience patterns, fault tolerance, and graceful degradation.
- [[RetryPattern]] — Automatically retrying failed operations to handle transient faults, with exponential backoff, jitter, and proper idempotency guarantees.
- [[StateMachines]] — Formal model of computation using states and transitions — essential for reasoning about systems with stateful behavior, protocols, workflows, and UI.

## Reasoning Path

1. Start simple with [[Monoliths]] → understand when to evolve
2. Apply [[Cohesion]] + [[Coupling]] → evaluate module quality
3. Choose style: [[Microservices]] vs [[Serverless]] vs [[Monoliths]]
4. Apply patterns: [[Layering]] → [[Hexagonal]] → [[DDD]]
5. Handle data flow: [[EventArchitecture]] → [[CQRS]] → [[EventSourcing]]
6. Scale: [[DistributedSystems]] → [[RateLimiting]] → [[CloudComputing]]
7. Specialize: [[RealTimeArchitecture]], [[EdgeComputing]], [[IoTArchitecture]], [[GraphQLArchitecture]]

## Cross-Domain Links

- [[Microservices]] → [[Docker]] → [[Kubernetes]] → [[CiCd]]
- [[DistributedSystems]] → [[Concurrency]] → [[Idempotency]]
- [[CQRS]] → [[EventSourcing]] → [[SQL]] → [[NoSQL]]
- [[DDD]] → [[DomainModeling]] → [[GRASP]]
- [[Hexagonal]] → [[DesignPatterns]] → [[UnitTesting]]
- [[RateLimiting]] → [[APIDesign]] → [[SecurityHeaders]]
- [[Serverless]] → [[CloudComputing]] → [[Monitoring]]
- [[EventArchitecture]] → [[MessageQueues]] → [[Observability]]
- [[Modularity]] → [[SeparationOfConcerns]] → [[CodeQuality]]
