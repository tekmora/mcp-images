# Development

Start with the [contribution guide](../CONTRIBUTING.md). For an image
change, [check the build](verify.md) from the repository root. Run
`make verify-all` before submitting changes, as described in
[AGENTS.md](../AGENTS.md).

## Dependency updates

[Renovate](../renovate.json) opens pull requests for base image digests,
GitHub Actions pins and exact npm versions. Lockfile maintenance updates
transitive dependencies through reviewed pull requests. The same pull
request updates the image tag in the README and on these pages.

Review the manifest and lockfile together. A server version can stay the
same while an indirect dependency or the base image changes.

## Pull requests

On a pull request ready for review, [CI](../.github/workflows/ci.yml)
builds each image from its committed lockfile and checks that a missing
hash stops the build. CI does not push images.

## Publication

The [publish workflow](../.github/workflows/publish.yml) runs on `main`
when a push changes `images/`. It also supports a manual run on `main`.

A GitHub-hosted runner uses the workflow token with `contents: read` and
`packages: write`. The project stores no separate registry credential.

The workflow pushes the upstream version and `sha-<commit>` tags to
`ghcr.io`. It prints the digest so you can
[pin the image](images.md#choose-an-image) in your deployment.

## Documentation

Edit pages under `docs/` and update the navigation in
[mkdocs.yml](../mkdocs.yml). Use relative links to repository files.
The [link hook](../tools/docs/repo_links.py) points links to files
outside the published site at GitHub. It leaves pictures alone: a
picture must be part of the site, or the strict build fails. The build
also stops when a page or a style sheet loads any file from another host.

Install the [pinned dependencies](requirements.txt) into a virtual
environment and build from the repository root.

```bash
python3 -m venv .cache/site-venv
. .cache/site-venv/bin/activate
pip install --require-hashes -r docs/requirements.txt
mkdocs build --strict
```

The [documentation workflow](../.github/workflows/docs.yml) builds the
site for review. A push to `main` publishes it to GitHub Pages.
