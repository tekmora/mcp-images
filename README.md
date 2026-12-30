<div align="center">

# mcp-images

mcp-images builds container images of third-party MCP servers from lockfiles
you can inspect.

[![Release: none yet](https://img.shields.io/badge/release-none_yet-94a3b8?style=for-the-badge&labelColor=111a35)](https://tekmora.github.io/mcp-images/roadmap/)
[![CI](https://img.shields.io/github/actions/workflow/status/tekmora/mcp-images/ci.yml?branch=main&label=CI&style=for-the-badge&labelColor=111a35)](https://github.com/tekmora/mcp-images/actions/workflows/ci.yml)
[![Licence: EUPL-1.2](https://img.shields.io/badge/licence-EUPL--1.2-3b82f6?style=for-the-badge&labelColor=111a35)](LICENSE)

[Documentation](https://tekmora.github.io/mcp-images/) ·
[Images](https://tekmora.github.io/mcp-images/images/) ·
[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

<picture>
  <source media="(max-width: 600px)" srcset="docs/assets/readme-phone.png">
  <img src="docs/assets/readme.png" width="100%" alt="mcp-images — built from locked recipes. A case of sealed containers beside a checklist.">
</picture>

</div>

It’s for people who run MCP servers and want to check the build.

> **Status** — One image is available, `ghcr.io/tekmora/codacy-mcp:0.7.7`.
> Run it over stdio or use the HTTP proxy. There is no GitHub release.
> Codacy does not make or endorse this image.

## Why

The committed lockfile pins each dependency, including indirect ones.
You can review dependency changes in Renovate pull requests.
The build checks package sources and hashes, then skips install scripts.
You can pin the resulting image by digest in your deployment.

## Start

Once you have the image, you can list tools offline without a token.
Start the server directly with Docker.

```bash
docker run --rm -i --network none \
  --entrypoint node_modules/.bin/codacy-mcp-server \
  ghcr.io/tekmora/codacy-mcp:0.7.7
```

```text
Codacy MCP Server running on stdio
```

The server waits for an MCP client to send `initialize` and `tools/list` on
standard input. Calls to Codacy need network access and a Codacy account
token in `CODACY_ACCOUNT_TOKEN`.

## How it works

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'fontFamily': 'ui-sans-serif, Segoe UI, Helvetica, Arial, sans-serif', 'fontSize': '15px', 'primaryColor': '#111a35', 'primaryTextColor': '#e2e8f0', 'primaryBorderColor': '#3b82f6', 'lineColor': '#3b82f6', 'edgeLabelBackground': '#111a35', 'tertiaryColor': '#0b1020'}}}%%
flowchart TD
    lock["Committed lockfile"]:::input
    check{"Registry and hash<br/>checks pass?"}:::decide
    lock --> check
    check -->|Yes| install["Run npm ci<br/>without install scripts"]:::step
    check -->|No| stop["Stop the build"]:::step
    install --> build["Build the image"]:::step
    classDef input fill:#0b1020,stroke:#06b6d4,stroke-width:2px,color:#e2e8f0
    classDef step fill:#111a35,stroke:#3b82f6,stroke-width:2px,color:#e2e8f0
    classDef decide fill:#111a35,stroke:#8b5cf6,stroke-width:2px,color:#e2e8f0
```

## Documentation

| Page | What it answers |
| :--- | :--- |
| [Start](https://tekmora.github.io/mcp-images/getting-started/) | How do I use stdio or the HTTP proxy? |
| [Images](https://tekmora.github.io/mcp-images/images/) | Which package, version and licence does the image use? |
| [Verify a build](https://tekmora.github.io/mcp-images/verify/) | How do I check that a bad lockfile stops the build? |
| [Add an image](https://tekmora.github.io/mcp-images/add-an-image/) | Which files and workflows need to change? |
| [Development](https://tekmora.github.io/mcp-images/development/) | How do updates and publication work? |
| [Decisions](https://tekmora.github.io/mcp-images/adr/) | Where are design decisions recorded? |
| [Status](https://tekmora.github.io/mcp-images/roadmap/) | What ships today? |

## The name

Say “em see pee images”. MCP stands for
[Model Context Protocol](https://modelcontextprotocol.io).
The project takes its name from the container images it builds for MCP servers.

## Contribute

Read [CONTRIBUTING.md](CONTRIBUTING.md) and the
[development guide](docs/development.md). Run `make verify-all` before
submitting a change, as described in [AGENTS.md](AGENTS.md).

## Licence

The project’s code and documentation use [EUPL-1.2](LICENSE).
The [fonts](docs/assets/fonts/) use OFL-1.1. Upstream packages keep their
own licences. For `@codacy/codacy-mcp`, [REUSE.toml](REUSE.toml) follows
the upstream `LICENSE` (Apache-2.0) despite the MIT label in npm metadata.

## Governance

[![Standards: HISS adopted](https://img.shields.io/badge/standards-HISS_adopted-06b6d4?style=for-the-badge&labelColor=111a35)](AGENTS.md)

<!-- praetor:readme-governance:start -->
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
<!-- praetor:readme-governance:end -->
