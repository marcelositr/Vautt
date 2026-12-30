---
title: Rust
title_pt: Rust
layer: security
type: concept
priority: high
version: 1.0.0
tags:
  - Security
  - MemorySafety
  - Programming
description: A systems programming language that guarantees memory safety at compile time without garbage collection.
description_pt: Linguagem de programação de sistemas que garante segurança de memória em tempo de compilação sem coletor de lixo.
---

# Rust

## Description

A systems programming language that guarantees memory safety at compile time without garbage collection.

## Purpose

**When to use:**
- When building systems that require this pattern or concept
- When you need to understand tradeoffs and best practices

**When to avoid:**
- When simpler solutions adequately solve the problem

## Rules

1. Understand the concept thoroughly before applying it
2. Consider tradeoffs and alternatives
3. Document your implementation decisions
4. Test thoroughly

## Examples

### Good Example
```
# Implementation following best practices
```

### Bad Example
```
# Common mistake or anti-pattern
```

**Why it's bad:** Explain the specific risks or problems.

## Failure Modes

- **Unsafe blocks** → memory safety violations when unsafe code misused → minimize unsafe code, audit thoroughly, use safe abstractions
- **Borrow checker fighting** → developer frustration when fighting borrow checker → refactor to idiomatic Rust, use interior mutability patterns
- **Dependency供应链攻击** → compromised builds when dependencies compromised → audit dependencies, use cargo-audit, lock versions
- **Clippy bypass** → missed optimizations when linter disabled without reasoning → understand warnings before suppressing

## Best Practices

- Start simple and add complexity only when needed
- Document your decisions and tradeoffs
- Test thoroughly with realistic scenarios
- Monitor in production

## Related Topics

- [[Architecture]]
- [[Design]]
- [[Quality]]
