#!/usr/bin/env bash
# Checks the project is fully set up: no placeholders left, project.yml choices valid.
# Usage: bash scripts/check-setup.sh   (exits 1 and lists what's wrong). Run locally; CI runs it too if the project has CI.
cd "$(dirname "$0")/.." || exit 1
fail=0
err() { echo "✗ $*"; fail=1; }
val() { grep -E "^\s*$1:" project.yml | head -1 | sed -E "s/^\s*$1:\s*//; s/\s+#.*$//"; }

# The template's own placeholders. Only these count, so a project's own <...> text (<name>) is fine.
# Keep in sync when the template adds or changes a placeholder.
placeholders='<Project name>
<New project: follow [SETUP.md](SETUP.md), then delete this line.>
<what the name means, one line>
<who it'"'"'s for, what it replaces, what it does. 2 to 3 lines.>
<project>
<design file>
<source folder>
<test folder>
<Jest, pytest...>
<tool>
<Playwright, Maestro...>
<typecheck>
<lint>
<unit + integration>
<e2e>
<e2e with recording>
<Playwright `video: '"'"'on'"'"'`, `maestro record`...>
<single / 2 / 3>
<single / manifest>
<simple / node / python...>
<lunacy / figma / none>
<artifact paths>
Replace with your stack'"'"'s'
files=$(ls README.md TESTING.md project.yml .github/workflows/*.yml 2>/dev/null)
left=$(grep -nF -- "$placeholders" $files 2>/dev/null)
[ -n "$left" ] && err "placeholders left:" && echo "$left" | sed 's/^/    /'

[[ "$(val template)" =~ ^v[0-9]+\.[0-9]+\.[0-9]+$ ]] || err "template: not a vX.Y.Z tag"
branches=$(val branches); tags=$(val tags); type=$(val type)
[[ "$branches" =~ ^(single|2|3)$ ]] || err "release.branches: '$branches' is not single, 2 or 3"
[[ "$tags" =~ ^(single|manifest)$ ]] || err "release.tags: '$tags' is not single or manifest"
design=$(val design_tool)
[[ "$design" =~ ^(lunacy|figma|none)$ ]] || err "design_tool: '$design' is not lunacy, figma or none"

if [ "$tags" = single ] && [ -f .github/workflows/release.yml ]; then
  grep -qE "release-type:\s*$type\s*$" .github/workflows/release.yml || err "release.yml release-type doesn't match release.type '$type'"
elif [ "$tags" = manifest ]; then
  [ "$type" = manifest ] || err "release.type must be 'manifest' when tags is manifest"
  for f in release-please-config.json .release-please-manifest.json; do [ -f "$f" ] || err "$f missing (see COMMIT.md)"; done
fi

[ "$fail" = 0 ] && echo "✓ setup complete"
exit "$fail"
