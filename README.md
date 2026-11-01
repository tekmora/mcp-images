# mcp-images

Container images for third-party [Model Context Protocol](https://modelcontextprotocol.io) (MCP) servers that the cauda cluster runs behind its LiteLLM MCP gateway. The name says what the repository holds: images of MCP servers it does not author.

Each image is built from a committed lockfile with `npm ci`, so every transitive dependency is pinned by its integrity hash and changes only through a reviewed Renovate pull request. The cluster repository keeps only the Helm chart and pins each image by digest.

## Images

| Image | Upstream | Upstream licence | Published as |
| :--- | :--- | :--- | :--- |
| [`images/codacy-mcp`](images/codacy-mcp) | [`@codacy/codacy-mcp`](https://github.com/codacy/codacy-mcp-server) 0.7.0 | Apache-2.0 | `ghcr.io/tekmora/codacy-mcp` |

## How an image is built

- The `ci` workflow builds every image on each pull request with `npm ci` from the committed lock. Nothing is pushed.
- The `publish` workflow runs on `main` on a GitHub-hosted runner and pushes to ghcr.io with the workflow token (`contents: read`, `packages: write`), so no registry credential is stored. It pushes `<version>` and `sha-<commit>` tags and prints the digest to pin in the chart.
- Each Dockerfile refuses a lock in which any package lacks a sha512 integrity hash or resolves from anywhere but the npm registry. `npm ci --omit=dev --ignore-scripts` then verifies every hash and runs no install scripts.

## Updates

Renovate updates the base image digests, the action digests, the pinned npm versions and, through lock file maintenance, the transitive dependencies in each lock.

## Licence

The repository's own files are under EUPL-1.2. Each upstream package keeps its own licence, listed in the table above and carried as SPDX annotations in [`REUSE.toml`](REUSE.toml). For `@codacy/codacy-mcp` the upstream `LICENSE` file says Apache-2.0 while its npm metadata says MIT; this repository carries the `LICENSE` file's Apache-2.0.

<!-- praetor:readme-governance:start -->
[![HISS Adopted][praetor-hiss-badge]][praetor-hiss-agents]

Praetor manages this repository's declared governance policy. This managed
block records adoption state; it is not a verification certificate.

**Verification**: `make verify-all` runs the repository's configured
verification cascade.

**HISS Audit**: `praetorctl audit` enforces policy, generated-surface
integrity, and the debt ratchet.

**Context Sync**: `praetorctl compile-context --verify` verifies every
generated agent context against `AGENTS.md`.

**Debt Baseline**: `.standards-baseline.json` anchors the debt ratchet at
0 recorded infractions; audit forbids growth.

[praetor-hiss-badge]: https://img.shields.io/badge/Standards-HISS%20Adopted-blue
[praetor-hiss-agents]: https://github.com/tekmora/mcp-images/blob/HEAD/AGENTS.md
<!-- praetor:readme-governance:end -->
