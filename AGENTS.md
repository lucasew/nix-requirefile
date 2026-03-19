# Agents.md

This file defines the project-specific conventions and operational memory for agents working on this repository.

## Operational Memory Map

- `ingest_url` -> Main Python script responsible for fetching URLs and computing their sha1/sha256 hashes.
- `package.nix` -> Nix derivation providing alternative locations for `requireFile`s.
- `package-ingest.nix` -> Nix wrapper for the `ingest_url` script.
- `overlay.nix` -> Nix overlay to integrate the `requireFile` workaround into pkgs.
- `tests/` -> Directory containing the test suite (uses `unittest`).

## Global Conventions

- **Tooling:** All tasks must be run via `mise` (e.g., `mise run ci`, `mise run test`, `mise run lint`).
- **Dependency Management:** Nix is the primary system for package derivation. Python scripts can be run directly if dependencies are satisfied.
- **Testing:** The project uses Python's built-in `unittest` framework. Tests should be placed in the `tests/` directory.
- **Error Handling:** All code paths that handle unexpected errors MUST funnel through a single, centralized error-reporting function. Never leave an empty catch block or swallow exceptions without reporting.
- **Refactoring:** When extracting or restructuring, cite the reason using standard terminology. Moving files needs a clear structural reason.
