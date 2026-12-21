# Security

Use the Security tab for private reporting when enabled, or request a private channel from the maintainer. Include the affected commit, runtime and a minimal synthetic example. Remove credentials, customer data and logs with identifiers.

## Deployment boundaries

Only the inbox is implemented. Require upstream verification and a dedicated connection. Scope the database per trusted sender. A durable worker must process queued records and track completion separately.
