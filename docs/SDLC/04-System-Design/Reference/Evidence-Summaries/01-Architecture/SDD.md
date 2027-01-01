# Software Design Description (SDD)

**Evidence status:** Implemented architecture summary; the linked design documents remain authoritative for exact contracts.

## Component responsibilities
- React/TypeScript/Vite/Tailwind handles navigation, board interaction, accessible feedback and client query state.
- Laravel 13 exposes HTTP JSON APIs and Sanctum session/CSRF authentication; controllers, policies and models enforce actual access, validation and domain rules.
- Eloquent and MySQL persist relationships, ordered work and collaboration data; SQLite is the backend CI database, not production contention proof.
- Browser ↔ HTTP/API ↔ database is a separated full-stack application, not independently deployed microservices.

## Design decisions
- Keep validation/authorization authoritative at server; client controls improve interaction without granting permission.
- DEC-002 documents browser-local appearance; DEC-003/PB-001 documents owner-only membership changes rather than manager remove/re-add authority.
- Chosen technologies and current interpretations are separated from recorded historical choices in the technology inventory.

Source: [System architecture diagram](../../system-architecture-diagram.md) · [Component diagram](../../component-diagram.md) · [Technology choices](../../technology-choices.md) · [Decision register](../../../../01-Project-Planning/Reference/Project-Management/decision-register.md).

[Phase guide](../../../README.md) · [Deliverables index](../../../../DELIVERABLES.md)
