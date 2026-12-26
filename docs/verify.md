# Verify a build

From the repository root, run the same build check as
[CI](../.github/workflows/ci.yml). You need Bash 4 or newer, GNU find, Docker and
Python 3.

```bash
scripts/build-images.sh codacy-mcp
```

Omit the image name to check every directory under [images](../images/).
The [script](../scripts/build-images.sh) builds a local image tagged
`mcp-images/codacy-mcp:local` for Codacy. It does not push anything.

## What the build checks

1. The [Dockerfile](../images/codacy-mcp/Dockerfile) starts from a proxy
   image pinned by digest and copies in the manifest and lockfile.
2. [check-lock.js](../images/codacy-mcp/check-lock.js) requires lockfile
   version `3`. Each downloaded package must have a `sha512-` integrity
   hash and a URL starting with `https://registry.npmjs.org/`.
3. `npm ci --omit=dev --ignore-scripts` installs the locked production
   dependencies. npm checks the downloaded packages against their hashes
   and skips install scripts.

## How to read the result

After the first build succeeds, the script copies the image directory,
removes a package’s integrity hash from the copy and builds it again.
The committed lockfile stays intact.

Look for this final line for each image.

```text
planted lock refused by the lock check
```

The script fails if the altered build succeeds or if the failure log lacks
`lock check failed`. A failed download, for example, would tell you nothing
about whether the check caught the missing hash.

If the original build fails at the lock check, inspect the package paths
listed under `bad entries` in the build log. Compare their `resolved` and
`integrity` fields with the
[committed lockfile](../images/codacy-mcp/package-lock.json).
