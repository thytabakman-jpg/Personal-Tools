"""Pure host-side GitHub maintenance policy; no network or mutation."""
import re

SHA = re.compile(r'[0-9a-f]{40}')
NAME = re.compile(r'[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*')


def safe_name(value):
    return (isinstance(value, str) and NAME.fullmatch(value) is not None
            and all(not p.startswith(('.', '-')) and not p.endswith(('.', '.lock'))
                    and '..' not in p for p in value.split('/')))


def plan(repo, branches, *, public_runner_authorized=False):
    """Host supplies live REST metadata and complete branch/PR evidence.

    Each branch: name, sha, protected, ahead_by, open_pr, default_sha.
    Unknown evidence fails closed. Output is a plan, never mutation authority.
    """
    if not safe_name(repo.get('full_name')) or repo['full_name'].count('/') != 1:
        raise ValueError('repository identity required')
    default, head = repo.get('default_branch'), repo.get('default_sha')
    if not safe_name(default) or not isinstance(head, str) or not SHA.fullmatch(head):
        raise ValueError('frozen default branch required')
    eligible, retained = {}, {}
    for b in branches:
        name, sha = b.get('name'), b.get('sha')
        if not safe_name(name) or name in eligible or name in retained:
            raise ValueError('unsafe or duplicate branch name')
        if (name != default and b.get('protected') is False
                and b.get('open_pr') is False and type(b.get('ahead_by')) is int
                and b['ahead_by'] == 0 and b.get('default_sha') == head
                and isinstance(sha, str) and SHA.fullmatch(sha)):
            eligible[name] = sha
        else:
            retained[name] = 'default, protected, unique work or incomplete evidence'
    public = repo.get('visibility') == 'public' and repo.get('private') is False
    return {'repository': repo['full_name'], 'default_branch': default,
            'default_sha': head, 'eligible': eligible, 'retained': retained,
            'settings_action': {True: 'enabled', False: 'enable'}.get(
                repo.get('delete_branch_on_merge'), 'verify'),
            'runner_allowed': public and public_runner_authorized is True
                and bool(eligible),
            'runner': 'ubuntu-latest' if public and public_runner_authorized is True
                and eligible else None}


def workflow(repo, branches, temporary_branch, *, public_runner_authorized=False):
    """Return a branch-scoped workflow; install only on a new temporary ref."""
    p = plan(repo, branches, public_runner_authorized=public_runner_authorized)
    if (not p['runner_allowed'] or not safe_name(temporary_branch)
            or not temporary_branch.startswith('maintenance/cleanup-')
            or temporary_branch in p['eligible'] or temporary_branch in p['retained']
            or temporary_branch == p['default_branch']):
        raise ValueError('public runner or temporary branch not authorized')
    rows = '\n'.join(f'          {n} {s}' for n, s in sorted(p['eligible'].items()))
    template = '''name: Bounded branch cleanup
on:
  push:
    branches: ['@TEMP@']
permissions:
  contents: write
  pull-requests: read
concurrency:
  group: bounded-branch-cleanup
  cancel-in-progress: false
jobs:
  cleanup:
    if: github.repository == '@REPO@' && github.event.repository.private == false && github.ref == 'refs/heads/@TEMP@'
    runs-on: ubuntu-latest
    timeout-minutes: 5
    env:
      GH_TOKEN: ${{ github.token }}
    steps:
      - name: Verify and remove integrated refs
        shell: bash
        run: |
          set -euo pipefail
          repo="$GITHUB_REPOSITORY"
          [[ $(gh api "repos/$repo" --jq .visibility) == public ]]
          [[ $(gh api "repos/$repo" --jq .default_branch) == '@DEFAULT@' ]]
          git init -q "$RUNNER_TEMP/cleanup"
          cd "$RUNNER_TEMP/cleanup"
          git remote add origin "https://github.com/$repo.git"
          gh auth setup-git
          main='@HEAD@'
          default_ref='refs/heads/@DEFAULT@'
          current() { git ls-remote --heads origin "$1" | cut -f1; }
          [[ $(current "$default_ref") == "$main" ]]
          while read -r branch expected; do
            ref="refs/heads/$branch"
            actual=$(current "$ref")
            [[ -n "$actual" ]] || continue
            [[ "$ref" != "$default_ref" && "$actual" == "$expected" ]]
            encoded=$(jq -rn --arg b "$branch" '$b|@uri')
            [[ $(gh api "repos/$repo/branches/$encoded" --jq .protected) == false ]]
            [[ $(gh api --method GET "repos/$repo/pulls" -f state=open -f "head=${repo%/*}:$branch" --jq length) == 0 ]]
            [[ $(gh api --method GET "repos/$repo/pulls" -f state=open -f "base=$branch" --jq length) == 0 ]]
            [[ $(gh api "repos/$repo/compare/$main...$actual" --jq .ahead_by) == 0 ]]
            [[ $(current "$default_ref") == "$main" ]]
            git push --force-with-lease="$ref:$actual" origin ":$ref"
            [[ -z $(current "$ref") ]]
          done <<'BRANCHES'
@ROWS@
          BRANCHES
          ref='refs/heads/@TEMP@'
          [[ $(current "$ref") == "$GITHUB_SHA" ]]
          temp='@TEMP@'
          encoded=$(jq -rn --arg b "$temp" '$b|@uri')
          [[ $(gh api "repos/$repo/branches/$encoded" --jq .protected) == false ]]
          [[ $(gh api --method GET "repos/$repo/pulls" -f state=open -f "head=${repo%/*}:$temp" --jq length) == 0 ]]
          [[ $(gh api --method GET "repos/$repo/pulls" -f state=open -f "base=$temp" --jq length) == 0 ]]
          [[ $(current "$default_ref") == "$main" ]]
          [[ $(gh api "repos/$repo/compare/$main...$GITHUB_SHA" --jq .ahead_by) == 1 ]]
          [[ $(gh api "repos/$repo/compare/$main...$GITHUB_SHA" --jq '[.files[].filename] == [".github/workflows/maintenance-cleanup.yml"]') == true ]]
          git push --force-with-lease="$ref:$GITHUB_SHA" origin ":$ref"
          [[ -z $(current "$ref") ]]
'''
    return (template.replace('@TEMP@', temporary_branch).replace('@REPO@', p['repository'])
            .replace('@DEFAULT@', p['default_branch']).replace('@HEAD@', p['default_sha'])
            .replace('@ROWS@', rows))
