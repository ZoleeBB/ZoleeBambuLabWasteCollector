#!/usr/bin/env bash
# Called only by the verified main merge publishing job.
set -euo pipefail
[[ "$RELEASE_TAG" =~ ^v[0-9]+\.[0-9]+\.[0-9]+$ ]]
[[ "$GITHUB_REF" == refs/heads/main && "$GITHUB_EVENT_NAME" == push ]]
[[ "$PR_NUMBER" =~ ^[0-9]+$ ]]
gh api "repos/$GITHUB_REPOSITORY/pulls/$PR_NUMBER" | jq -e \
  --arg sha "$GITHUB_SHA" --arg repo "$GITHUB_REPOSITORY" \
  '.merged and .base.ref == "main" and .merge_commit_sha == $sha and .base.repo.full_name == $repo' >/dev/null
(cd dist && sha256sum --strict -c SHA256SUMS.txt)
python - <<'PY'
import os,json
from pathlib import Path
info=json.loads(Path("dist/build-info.json").read_text())
assert info["tag"]==os.environ["RELEASE_TAG"] and info["commit"]==os.environ["GITHUB_SHA"]
PY
git fetch --tags
if git show-ref --verify --quiet "refs/tags/$RELEASE_TAG"; then
  test "$(git rev-list -n 1 "$RELEASE_TAG")" = "$GITHUB_SHA"
else
  git tag "$RELEASE_TAG" "$GITHUB_SHA"
  git push origin "refs/tags/$RELEASE_TAG"
fi
# If a partial prior publication exists, retain it and never replace assets.
if ! gh release view "$RELEASE_TAG" --json isDraft,assets > /tmp/wc-release.json 2>/tmp/wc-release-error; then
  grep -qi 'release not found' /tmp/wc-release-error || { cat /tmp/wc-release-error >&2; exit 1; }
  gh release create "$RELEASE_TAG" --verify-tag --draft --title "$RELEASE_TAG" \
    --notes "Automatikus, tesztelt firmware-kiadás (PR #$PR_NUMBER, commit $GITHUB_SHA). ESP32-S3 E0.2 prototípus; a fizikai próba még szükséges."
  gh release view "$RELEASE_TAG" --json isDraft,assets > /tmp/wc-release.json
fi
draft="$(jq -r .isDraft /tmp/wc-release.json)"
for file in dist/*; do
  name="$(basename "$file")"
  if jq -e --arg name "$name" '.assets[] | select(.name==$name)' /tmp/wc-release.json > /dev/null; then
    tmp="$(mktemp -d)"
    gh release download "$RELEASE_TAG" --pattern "$name" --dir "$tmp"
    cmp "$file" "$tmp/$name"
    rm -r "$tmp"
  elif [[ "$draft" == true ]]; then
    gh release upload "$RELEASE_TAG" "$file"
  else
    echo "Published release is missing $name; refusing to alter it." >&2; exit 1
  fi
done
if [[ "$draft" == true ]]; then
  gh release edit "$RELEASE_TAG" --draft=false
fi
