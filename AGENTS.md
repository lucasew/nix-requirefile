# Agent Instructions

## Operational Directives
* Error Handling: All errors that cannot be explicitly recovered from MUST be funneled through the centralized error reporting function. For Python scripts like `ingest_url`, exceptions (e.g., reaching timeout limits) should call the function `report_error(message, Exception)` rather than `logger` directly.
* Naming Conventions: Use constants rather than magic numbers.

## Where to find things (Operational Memory)
* `package.nix` -> Primary Nix package derivation
* `package-ingest.nix` -> Python script wrapper derivation for `ingest_url`
* `overlay.nix` -> Exposes `requireFile` and `requireFile-ingest` via overlay
* `ingest_url` -> Utility Python script handling URL downloading and hash extraction
