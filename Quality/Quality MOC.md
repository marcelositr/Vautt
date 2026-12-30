---
title: Quality MOC
title_pt: Qualidade — Mapa de Conteúdo
layer: quality
type: index
version: 1.0.0
tags:
  - Quality
  - MOC
  - Index
description: Navigation hub for code quality metrics, tooling, and quality gates.
description_pt: Hub de navegação para métricas de qualidade de código, ferramentas e gates de qualidade.
---

# Quality MOC

## Quality Attributes

- [[CodeQuality]] — Characteristics that make code maintainable, readable, and robust
- [[TechnicalDebt]] — Future cost of choosing easy solutions now over better approaches

## Metrics & Analysis

- [[Metrics]] — Quantitative measures of code quality and team performance
- [[CyclomaticComplexity]] — Measuring code complexity through decision paths
- [[StaticAnalysis]] — Analyzing code without executing it to find defects
- [[Linting]] — Enforcing style and pattern rules automatically
- [[Formatting]] — Consistent code style across a codebase

## Quality Enforcement

- [[QualityGates]] — Automated checks that must pass before code is merged or deployed

## Quality Assurance

- [[QualityAssurance]] — Processes that prevent defects before they ship
- [[RegularExpression]] — Pattern matching, with its failure modes
- [[CodeQualityHandbook]] — Consolidated quality guidance
- [[CognitiveComplexity]] — How hard code is to understand
- [[Composability]] — Building systems from parts that combine
- [[Configuration]] — Configuration as a design surface
- [[DataProcessing]] — Pipelines, validation and data quality
- [[DeveloperExperience]] — Tooling and feedback loops for developers
- [[Portability]] — Running the same code in different environments
- [[TypeSafety]] — Using types to make invalid states unrepresentable

## Reasoning Path

1. Define quality: [[CodeQuality]] → [[Metrics]]
2. Measure: [[CyclomaticComplexity]] → [[StaticAnalysis]] → [[Linting]] → [[Formatting]]
3. Track debt: [[TechnicalDebt]]
4. Enforce: [[QualityGates]]

## Cross-Domain Links

- [[CodeQuality]] → [[Refactoring]] → [[TDD]]
- [[Metrics]] → [[TestCoverage]] → [[MutationTesting]]
- [[CyclomaticComplexity]] → [[Algorithms]] → [[Complexity]]
- [[StaticAnalysis]] → [[SecurityAudit]] → [[SecureCoding]]
- [[Linting]] + [[Formatting]] → [[CiCd]] → [[QualityGates]]
- [[QualityGates]] → [[CiCd]] → [[Monitoring]]
- [[TechnicalDebt]] → [[Refactoring]] → [[YAGNI]] → [[KISS]]
