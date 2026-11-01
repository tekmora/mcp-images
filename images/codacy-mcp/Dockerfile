# codacy-mcp: TBXark/mcp-proxy bridging the stdio @codacy/codacy-mcp npm server
# to streamable HTTP, installed with npm ci from the committed lock.
FROM ghcr.io/tbxark/mcp-proxy:v1.1.0@sha256:934ac7f6edf4eb139da1aa358c3bdaed07a6641a52787afaa13a63f4c4fa4354

WORKDIR /opt/codacy-mcp

COPY package.json package-lock.json check-lock.js ./

# Every locked package must carry a sha512 integrity and come from the npm registry; npm ci then verifies each hash.
RUN node check-lock.js /opt/codacy-mcp/package-lock.json \
  && npm ci --omit=dev --ignore-scripts \
  && npm cache clean --force \
  && rm check-lock.js

# Base runs as root by default; the pod securityContext mirrors 1000/1000.
USER 1000:1000

EXPOSE 8080

ENTRYPOINT ["/main"]
CMD ["--config", "/config/config.json"]
