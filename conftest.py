"""Root pytest configuration. Shared across council and integration test suites."""

import os

# The runner tests log to ./mlruns, which MLflow 3.13+ refuses without this opt-in.
# .env.example carries the same setting for real runs.
os.environ.setdefault("MLFLOW_ALLOW_FILE_STORE", "true")
