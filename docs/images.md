# Images

| Image source | Upstream package | Version | Upstream licence | Published as |
| :--- | :--- | :--- | :--- | :--- |
| [codacy-mcp](../images/codacy-mcp/) | [`@codacy/codacy-mcp`](https://github.com/codacy/codacy-mcp-server) | [see manifest](../images/codacy-mcp/package.json) | Apache-2.0 | `ghcr.io/tekmora/codacy-mcp` |

Codacy does not make or endorse this image.

## Choose an image

- Use `ghcr.io/tekmora/codacy-mcp:0.7.7` to select the upstream version.
- Use `sha-<commit>` to select a build by the first seven characters of
  its Git commit ID.
- To keep the exact image across deployments, pin the digest printed by
  the [publish workflow](development.md#publication). For example, keep
  the Helm chart in your deployment repository and set the image digest
  in its values file.

## Inside codacy-mcp

The [Dockerfile](../images/codacy-mcp/Dockerfile) pins the
[TBXark/mcp-proxy](https://github.com/TBXark/mcp-proxy) base image by digest.
The [lockfile](../images/codacy-mcp/package-lock.json) pins the server and
its dependencies. The container runs as user and group `1000`.

The proxy connects the stdio server to streamable HTTP. You can also run
the server directly or use the proxy behind an MCP gateway such as LiteLLM.
See [Get started](getting-started.md) for both modes.

## Upstream licence

Each package keeps its own licence. The npm metadata for
`@codacy/codacy-mcp` lists MIT. The SPDX annotations in
[REUSE.toml](../REUSE.toml) follow the upstream
[licence file](https://github.com/codacy/codacy-mcp-server/blob/8fd3c441de3c/LICENSE),
which specifies Apache-2.0.
