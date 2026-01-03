# Strategy 1 – Version Centric Async Backend

This repository demonstrates a **version-first API architecture**.
Each API version fully owns its business logic, repositories, and schemas.

## Stack
- FastAPI (async)
- MySQL (Async SQLAlchemy)
- Redis (async cache)

Used commonly for:
- Public APIs
- Partner APIs
- Stable contract systems