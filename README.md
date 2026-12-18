# ABIPTOM Knowledge AI

Independent proof of concept for identifying knowledge-base articles potentially affected by code changes. **No production integration.**

## Quick start

Python 3.10+; no third-party dependencies.

```bash
python -m knowledge_ai.cli --changes examples/changes.txt --knowledge examples/knowledge
python -m unittest discover -s tests -v
```

The scanner reads changed file paths and Markdown/MDX articles, detects explicit references, and outputs JSON with `review_required` findings. It never modifies articles.

## Architecture

Changed paths → deterministic Python scanner → JSON findings → human review (planned).

## Roadmap

1. GitHub pull-request integration with signed webhooks and repository allowlists.
2. PostgreSQL, per-tenant isolation, authentication, RBAC and audit logs.
3. Human review workflow and article versioning.
4. Optional AI-generated revision suggestions with explicit approval and data minimisation.
5. Next.js + shadcn/ui dashboard and staging deployment.

## Safety

No network requests, credentials, production writes or AI calls in this milestone. Findings are suggestions, not proof that documentation is incorrect. Do not commit customer secrets or confidential content to public repositories.

## Status

Source code, example and unit tests committed. GitHub Actions runs the unit suite on pushes and pull requests. Remote CI outcome must be verified separately.
