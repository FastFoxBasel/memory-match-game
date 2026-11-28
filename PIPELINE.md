# Agent pipeline

1. **Builder agent** reads `SPEC.md` and one task card, implements only the assigned scope, and reports files changed.
2. **Tester agent** reviews game rules and API behavior, checks the change against the task card, and reports bugs or approval. It does not edit builder-owned files unless asked to fix a finding.
3. **Integrator (you)** resolves findings, updates `memory/PROGRESS.md`, commits the task, and pushes to `main`; Vercel builds and deploys from the connected GitHub repository.

## Suggested task order

- `agents/builder.md`: implement the playable game and responsive page.
- `agents/api.md`: implement and configure the Python health route and environment variable.
- `agents/tester.md`: review matching, mismatch, restart, and API behavior.

Keep each change small, assign one owner per folder, and run the tester gate before merging.
