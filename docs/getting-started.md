# Get started

Use stdio when your MCP client can start a local process. Use the default
proxy when your client connects over HTTP.

## Start on stdio

Run this command with Docker. Docker needs access to the registry to pull
the [image](images.md) if it is missing locally. The server itself can list
tools offline without a token.

```bash
docker run --rm -i --network none \
  --entrypoint node_modules/.bin/codacy-mcp-server \
  ghcr.io/tekmora/codacy-mcp:0.7.7
```

The server prints its startup message and waits for input.

```text
Codacy MCP Server running on stdio
```

To list the tools, give your MCP client the same command and arguments.
The client starts Docker, sends `initialize` on standard input and requests
`tools/list` after initialisation. The server replies on standard output.

To call Codacy, remove `--network none` and pass your Codacy account token
to the server in the `CODACY_ACCOUNT_TOKEN` environment variable.

## Use the HTTP proxy

With no entry point override, the image runs TBXark/mcp-proxy. It reads
`/config/config.json` and starts the stdio server on behalf of HTTP clients.

This repository has no sample configuration. Follow the
[proxy configuration guide for v1.1.0](https://github.com/TBXark/mcp-proxy/blob/v1.1.0/docs/CONFIGURATION.md)
to prepare your file.

- Set `mcpProxy.type` to `streamable-http` and `mcpProxy.addr` to `:8080`.
- Under `mcpServers`, set the Codacy server’s `command` to
  `/opt/codacy-mcp/node_modules/.bin/codacy-mcp-server`.
- Mount the file at `/config/config.json` so user `1000` can read it.
  Make port `8080` available to your MCP client.

For calls to Codacy, the server needs the same network access and account
token as in stdio mode. See the [Dockerfile](../images/codacy-mcp/Dockerfile)
for the working directory and default command.
