# nix-requirefile

An overlay to supply alternative locations for `requireFile`s in Nix.

Nixpkgs can't supply direct links for some files (due to licensing, paywalls, or other distribution constraints), so they use placeholder derivations by using the function `requireFile`. This repository provides a workaround to bypass this limitation by maintaining a local or distributed registry of alternative URLs.

## Architecture

The system operates on two main components:
1. **`ingest_url`**: A Python CLI tool that fetches files, computes their `sha1` and `sha256` hashes in a streaming fashion, and organizes the URLs into a specific directory structure. It avoids loading entire files into memory, making it safe for large binaries.
2. **`package.nix`**: A Nix wrapper that overrides the default `requireFile` behavior. It scans the provided data sources for the requested hash. If a match is found, it transparently converts the `requireFile` call into a standard `fetchurl` derivation.

## How to use

- Add this repo to your flake inputs, or fetch it using `fetchurl` to import it into your Nix configuration.
- In your personal overlay, override the package `requireFileSources` to a list of paths. There is a sample of the structure in the branch [`data`](https://github.com/lucasew/nix-requirefile/tree/data).
- You can use the script `ingest_url` to build another source or as many sources as you want.

### Using `ingest_url`

```bash
# Basic usage: Fetches the URL and stores the hashes in ./data
./ingest_url "https://example.com/some-large-file.bin"

# Advanced usage: Specify a custom User-Agent and output directory
./ingest_url \
  -u "MyCustomAgent/1.0" \
  -o /path/to/my/requirefile-sources \
  "https://example.com/file1.bin" "https://example.com/file2.bin"
```

## How it works

- [If any source provides the sha256 or the sha1 passed to requireFile, it will convert that requireFile to a fetchurl, otherwise the requireFile call works the same as this repo was never being involved](https://github.com/lucasew/nix-requirefile/blob/a5013d189b38a53e1001ef149b587cec42e1d961/package.nix#L58).
- The code will report if no sources were found (misconfiguration in your side) or if it found the hash in any of the sources.
- **Performance:** All the queries are $O(n)$ where $n$ is the amount of data sources configured. The cost to check each data source is simply the cost of checking if a file exists on the filesystem.
