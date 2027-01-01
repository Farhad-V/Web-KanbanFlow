# Production Preparation (PP)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

## Engineering output

Target remains unverified. Prepare PHP runtime and required extensions, Composer, Node/npm build, MySQL and TLS/web routing. The actual documented local setup is a new installation: copy .env.example to a new .env, set local database and trusted origins, generate a key once, migrate; build client with npm ci/npm run build. A production target instead requires protected existing keys/data, scoped credentials, no debug output, effective URL/session/CORS settings, target recovery and tested runtime identity. Never copy real secrets into Git.

## Source and verification references

- [local setup](Reference/local-setup.md)
- [environment and configuration](Reference/environment-and-configuration.md)
- [deployment architecture](Reference/deployment-architecture.md)
- [backup and recovery runbook](Reference/backup-and-recovery-runbook.md)

**Status:** source-grounded consolidated deliverable. Referenced historical evidence applies to its exact candidate and environment; the document itself is neither new execution evidence nor release authorization.
