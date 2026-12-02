# Testing

Run all Python tests with:

```bash
python -m pip install -e ".[dev]"
pytest
```

Required test layers for future milestones:

1. Unit tests for state machines and models.
2. Integration tests for PostgreSQL, Redis and process backends.
3. End-to-end tests in private, authorized CS2 servers.
4. Regression tests before model promotion.
5. Recovery and resource stress tests.
6. Independent QA approval for critical changes.

A passing local unit test does not validate genuine CS2 behavior.
