Í# Release Checklist

## Security

- [x] No hardcoded API keys, secrets, tokens, or credentials found in source files.
- [x] `.env` files are ignored by `.gitignore` and `.dockerignore`.
- [x] `.env.example` is provided with placeholder configuration only.
- [x] Dataset is synthetic and does not contain real customer records.

## Repository Cleanup

- [x] Local virtual environment removed from the repository folder.
- [x] Generated ChromaDB files removed from the repository folder.
- [x] Python cache and pytest cache files removed.
- [x] Generated files are covered by ignore rules.

## Dependencies

- [x] Dependencies are listed in `requirements.txt`.
- [x] Python 3.11 is documented and pinned in `.python-version`.
- [x] Dockerfile uses Python 3.11.
- [x] Dependency installation verified in a temporary Python 3.11 environment.
- [x] Known non-blocking Chroma telemetry warning observed during local verification.

## Tests

- [x] `pytest -q` passed with 5 tests.
- [x] `/health` responded successfully during API smoke test.
- [x] `POST /analyze-ticket` returned the expected response structure during API smoke test.

## Documentation

- [x] README includes overview, features, architecture, setup, test, deployment, privacy, and fallback-mode sections.
- [x] `docs/architecture.md` includes Mermaid diagrams.
- [x] `docs/screenshots/README.md` explains screenshot expectations.
- [x] `DEMO_GUIDE.md` includes demo scenarios and manager Q&A.
- [x] `PROJECT_EXPLANATION.md` remains available for technical walkthroughs.

## Deployment Readiness

- [x] Dockerfile is present for the API service.
- [x] Generated vector database is excluded and can be recreated with `python -m rag.ingest`.
- [x] Environment configuration is documented.
- [ ] Add authentication, observability, and persistent storage before real production deployment.

## Demo Readiness

- [x] Three demo scenarios are documented.
- [x] Offline fallback mode is documented.
- [x] Screenshot placeholders are documented.
- [ ] Add actual screenshots before publishing the GitHub repository.
