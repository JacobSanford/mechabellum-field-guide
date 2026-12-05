# Mechabellum Field Guide tasks. Run `just` to list them.

default:
    @just --list

# Install dependencies into .venv
setup:
    uv sync

# Check schemas and cross-references
validate:
    uv run mfg validate

# Run lint and tests
test:
    uv run ruff check .
    uv run ruff format --check .
    uv run pytest -q

# Validate and render the site into site/
build:
    uv run mfg build

# Print the three sheets to PDF in dist/
pdf: build
    uv run mfg pdf

# Serve site/ on http://localhost:8000
serve: build
    uv run python -m http.server 8000 --directory site

# List records that a later patch may have invalidated
stale:
    uv run mfg stale

# Compare the Steam news feed with data/patches (one request)
patch-check:
    uv run mfg patch-check

# Run every check that CI runs
check: validate test

# Push site/ to the gh-pages branch of origin
publish: check build
    #!/usr/bin/env bash
    set -euo pipefail
    remote=$(git remote get-url origin)
    live=$(uv run python -c 'import yaml;print(yaml.safe_load(open("data/meta.yaml"))["live_patch"])')
    tmp=$(mktemp -d)
    trap 'rm -rf "$tmp"' EXIT
    cp -r site/. "$tmp"
    cd "$tmp"
    git init -q -b gh-pages
    git add -A
    git commit -q -m "ops: publish site for patch $live"
    git push -q -f "$remote" gh-pages
    echo "published site for patch $live to gh-pages"

# Build everything and create a GitHub release, e.g. `just release v2.1.0.3-r1`
release tag: check pdf
    #!/usr/bin/env bash
    set -euo pipefail
    if [ -n "$(git status --porcelain)" ]; then echo "working tree is dirty" >&2; exit 1; fi
    rm -f dist/mechabellum-cheatsheets-html.zip dist/source-data.json
    (cd site && zip -qr ../dist/mechabellum-cheatsheets-html.zip .)
    cp site/source-data.json dist/
    live=$(uv run python -c 'import yaml;print(yaml.safe_load(open("data/meta.yaml"))["live_patch"])')
    gh release create "{{tag}}" dist/*.pdf dist/mechabellum-cheatsheets-html.zip dist/source-data.json \
        --title "Field guide {{tag}}" \
        --notes "Cheat sheets checked against live patch $live. See CHANGELOG.md for what changed."
