# Add an image

Use [codacy-mcp](../images/codacy-mcp/) as the example for an npm server
that speaks stdio. Choose a directory name that can also serve as the
published image name.

## Prepare the build

1. Create a directory under [images](../images/). Pin the upstream npm
   package to an exact version in `package.json`. The
   [publish workflow](../.github/workflows/publish.yml) reads this value
   from `dependencies` and requires a version like `0.7.7`.
2. Commit `package-lock.json` alongside the manifest. Check that the lock
   records the npm registry URL and SHA-512 hash for each package.
3. Pin the base image by digest in the Dockerfile. Follow the
   [Codacy Dockerfile](../images/codacy-mcp/Dockerfile) to run
   [check-lock.js](../images/codacy-mcp/check-lock.js) inside the build
   before `npm ci --omit=dev --ignore-scripts`. Include the checker in
   the image’s build context.
4. Set the working directory, runtime user and entry point. For a proxy,
   document the server command, listening port and configuration path.

## Register and check the image

- Add the directory name to the [CI matrix](../.github/workflows/ci.yml).
  Pair it with the npm package name in the publish matrix. The package
  name must match the key in `dependencies`.
- Add the check `build (<name>)` to the required checks in the
  [ruleset](../.github/rulesets/main.json). A maintainer adds the same
  check to the live ruleset; the file alone does not change it.
- Add a `customManagers` entry for `ghcr.io/tekmora/<name>` to
  [renovate.json](../renovate.json), so the image tag on these pages
  follows the npm version. Copy the `codacy-mcp` entry and change the
  image name and the package name.
- Check the upstream licence file. Record the SPDX attribution in
  [REUSE.toml](../REUSE.toml) and list the image in [Images](images.md).
- Update the pages that say there is one image: the
  [README](../README.md), the [front page](index.md) and
  [Status](roadmap.md).
- Run `scripts/build-images.sh` and check that each image builds and
  [rejects the altered lockfile](verify.md#how-to-read-the-result).
- Document how to start the server and what output to expect. Follow the
  [development guide](development.md) before opening a pull request.
