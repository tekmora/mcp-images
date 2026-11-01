#!/usr/bin/env bash
# Builds every image from its committed lock and proves the lock check refuses a planted entry without integrity.
# Usage: scripts/build-images.sh [image ...]   (default: every directory under images/)
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
images=("$@")
if [ ${#images[@]} -eq 0 ]; then
  mapfile -t images < <(find "$root/images" -mindepth 1 -maxdepth 1 -type d -printf '%f\n' | sort)
fi
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for image in "${images[@]}"; do
  echo "== build ${image}"
  docker build --progress=plain -t "mcp-images/${image}:local" "$root/images/${image}"
  echo "== planted lock without integrity (${image})"
  planted="$tmp/${image}"
  cp -r "$root/images/${image}" "$planted"
  python3 -I - "$planted/package-lock.json" <<'EOF'
import json, sys
path = sys.argv[1]
with open(path) as f:
    lock = json.load(f)
name = next(k for k in lock["packages"] if k)
del lock["packages"][name]["integrity"]
with open(path, "w") as f:
    json.dump(lock, f, indent=2)
print("removed integrity of", name)
EOF
  if docker build --progress=plain "$planted" >"$tmp/${image}.log" 2>&1; then
    echo "planted lock was accepted for ${image}" >&2
    exit 1
  fi
  # A build that fails for another reason proves nothing; the refusal must come from the lock check.
  if ! grep -q 'lock check failed' "$tmp/${image}.log"; then
    cat "$tmp/${image}.log" >&2
    echo "build failed for ${image}, but not at the lock check" >&2
    exit 1
  fi
  echo "planted lock refused by the lock check"
done
