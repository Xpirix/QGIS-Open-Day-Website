#!/usr/bin/env bash
# Run the Playwright tests against the local site. Extra arguments go to Playwright.

set -euo pipefail

URL="http://127.0.0.1:1313/"
ROOT="$(git rev-parse --show-toplevel)"
LOG="$(mktemp)"
SERVER_PID=""

cd "$ROOT/playwright/ci-test"
NPM_COPY="node_modules/@playwright"
ASIDE="node_modules/.playwright-npm"

cleanup() {
    if [ -n "$SERVER_PID" ]; then
        kill "$SERVER_PID" 2>/dev/null || true
        wait "$SERVER_PID" 2>/dev/null || true
    fi
    if [ -d "$ASIDE" ] && [ ! -e "$NPM_COPY" ]; then
        mv "$ASIDE" "$NPM_COPY"
    fi
    rm -f "$LOG"
}
trap cleanup EXIT

is_our_site() {
    local page
    page="$(curl -fsS --max-time 10 "$URL" 2>/dev/null)" || return 1
    [[ "$page" == *"QGIS Open Day"* ]]
}

if is_our_site; then
    echo "Using the site already running at $URL"
elif (exec 3<>/dev/tcp/127.0.0.1/1313) 2>/dev/null; then
    echo "Port 1313 is in use by something else. Stop it, then try again." >&2
    exit 1
else
    echo "Starting the site at $URL"
    hugo server --source "$ROOT" --config config.toml --bind 127.0.0.1 --port 1313 \
        --baseURL "$URL" --disableLiveReload >"$LOG" 2>&1 &
    SERVER_PID=$!
    for _ in $(seq 1 120); do
        is_our_site && break
        if ! kill -0 "$SERVER_PID" 2>/dev/null; then
            break
        fi
        sleep 0.5
    done
    if ! is_our_site; then
        echo "The site did not start. Hugo said:" >&2
        cat "$LOG" >&2
        exit 1
    fi
fi

# An npm copy of Playwright clashes with the Nix one, so it moves aside during the run.
if [ -d "$NPM_COPY" ] && [ ! -e "$ASIDE" ]; then
    mv "$NPM_COPY" "$ASIDE"
fi

export PLAYWRIGHT_SKIP_VALIDATE_HOST_REQUIREMENTS=true
playwright test --project chromium --reporter=list "$@"
