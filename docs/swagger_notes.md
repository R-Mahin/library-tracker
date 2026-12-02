# Flasgger / Swagger Notes

- `flasgger` automatically generates an OpenAPI 2.0 (Swagger) specification from Flask route docstrings written in YAML.
- Initializing `Swagger(app)` in `app/__init__.py` serves an interactive Swagger UI page at `/apidocs/`.
- The raw OpenAPI JSON specification is exposed at `/apispec_1.json` without needing separate config files.
- Each route docstring documents the endpoint purpose, `parameters` (query or formData), and HTTP `responses` (`200`, `302`).
- Keeping YAML docstrings inside route functions keeps API documentation next to the route code so it stays in sync.
