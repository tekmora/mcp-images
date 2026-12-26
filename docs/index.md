---
hide:
  - navigation
  - toc
---
<!-- markdownlint-disable MD013 MD033 MD041 -->

<div class="vx-hero" markdown>

<div class="vx-hero__intro" markdown>

# mcp-images

Run third-party Model Context Protocol (MCP) servers in containers.
Check the exact packages in each image against its committed lockfile.

[Get started](getting-started.md){ .md-button .md-button--primary }
[Verify a build](verify.md){ .md-button }

</div>

<div class="vx-hero__command" markdown>

Start the Codacy server on stdio

```bash
docker run --rm -i --network none \
  --entrypoint node_modules/.bin/codacy-mcp-server \
  ghcr.io/tekmora/codacy-mcp:0.7.7
```

</div>

</div>

**[Status](roadmap.md)** — One image, [codacy-mcp](images.md).
Codacy does not make or endorse this image.

## Start here

<div class="vx-steps" markdown>

1. [List tools offline](getting-started.md#start-on-stdio) without a token.
2. [Choose a tag](images.md#choose-an-image) for your deployment.
3. [Set up the proxy](getting-started.md#use-the-http-proxy) for HTTP clients.

</div>

## What it does

<div class="grid cards" markdown>

-   **[Pins dependencies](images.md)**

    The lockfile records the version and hash of each npm package.

-   **[Checks the build](verify.md)**

    CI removes a hash from a copy of the lockfile to check that the build stops.

-   **[Publishes images](development.md#publication)**

    Each published image has tags for the upstream version and source commit.

-   **[Runs without root](images.md#inside-codacy-mcp)**

    The container runs as user and group 1000.

</div>

## How it works

![Failed registry or hash checks stop the build. Otherwise npm ci runs without install scripts and the image builds.](assets/flow.light.svg#only-light)
![Failed registry or hash checks stop the build. Otherwise npm ci runs without install scripts and the image builds.](assets/flow.dark.svg#only-dark)
