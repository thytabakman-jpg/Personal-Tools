#!/usr/bin/env bash
set -euo pipefail

# Run from the source checkout. The tag is a mutable internal state pointer,
# not a release. Keep the existing commit history when migrating from a branch.
operation=${1:?operation required}
state_dir=${2:?state worktree required}
state_ref=refs/tags/persistent-native-state
old_ref=refs/heads/execution-state

case "$operation" in
  recover)
    current=$(git ls-remote --refs origin "$state_ref" | cut -f1)
    if [[ -n "$current" ]]; then
      source_ref=$state_ref
    else
      source_ref=$old_ref
      test -n "$(git ls-remote --refs origin "$old_ref")" || {
        echo 'Persistent execution state is missing; refusing to reset it.' >&2
        exit 1
      }
    fi
    git fetch --no-tags origin "$source_ref"
    fetched=$(git rev-parse FETCH_HEAD)
    if [[ -n "$current" && "$current" != "$fetched" ]]; then
      echo 'State changed during recovery; retry the job.' >&2
      exit 1
    fi
    git worktree add --detach "$state_dir" "$fetched" >&2
    test -f "$state_dir/state.json"
    printf '%s\n' "$current"
    ;;
  persist)
    expected=${3-}
    [[ -z "$expected" || "$expected" =~ ^[0-9a-f]{40}$ ]] || exit 1
    test -f "$state_dir/state.json"
    original=$(git -C "$state_dir" rev-parse HEAD)
    if [[ -z "$expected" ]]; then
      [[ "$(git ls-remote --refs origin "$old_ref" | cut -f1)" == "$original" ]] || {
        echo 'Original state changed during migration; retry the job.' >&2
        exit 1
      }
    else
      [[ "$original" == "$expected" && "$(git ls-remote --refs origin "$state_ref" | cut -f1)" == "$expected" ]] || {
        echo 'State changed during execution; retry the job.' >&2
        exit 1
      }
    fi
    git -C "$state_dir" add -- state.json
    for f in "$state_dir"/source-architecture.json "$state_dir"/native-integration.json "$state_dir"/project-*.json; do
      if [[ -f "$f" ]]; then git -C "$state_dir" add -- "$(basename "$f")"; fi
    done
    if ! git -C "$state_dir" diff --cached --quiet; then
      git -C "$state_dir" -c user.name='github-actions[bot]' -c user.email='41898282+github-actions[bot]@users.noreply.github.com' commit -m 'Persist bounded native execution receipts'
    fi
    # Even an unchanged first run must initialise the new reference.
    if [[ -z "$expected" || "$(git -C "$state_dir" rev-parse HEAD)" != "$expected" ]]; then
      git -C "$state_dir" push --force-with-lease="$state_ref:$expected" origin "HEAD:$state_ref"
    fi
    ;;
  *) echo 'Unknown state operation' >&2; exit 2 ;;
esac
