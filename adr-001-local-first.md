# ADR-001: Local-first reference implementation

## Status
Accepted

## Context
A portfolio project should be reproducible without access to an employer environment or paid cloud account.

## Decision
Keep the core transformation runnable with the Python standard library and provide cloud-specific extension points separately.

## Consequences
The demo is easy to test and review. Cloud integration behavior must be implemented and validated separately before production use.
