# Agent Guidelines

## Directory Structure & Colocation

The repository structure follows domain-driven colocation principles:
- Things that change together should live together.
- Sparse directories without isolated purposes are merged.
- Nested directories must have a clear semantic reason for their depth.

## Operational Memory Map

- `src/ingester/` -> Contains the URL ingesting application script (`ingest_url.py`) and its associated Nix package.
- `src/requirefile/` -> Contains the main logic and Nix derivation overlay logic for `requireFile` sources.
- `overlay.nix` -> Re-exports the definitions from their domain-specific packages.
