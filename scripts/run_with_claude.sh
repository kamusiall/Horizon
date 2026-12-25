#!/usr/bin/env bash
# Runs Horizon with Claude in GitHub Actions, signing in without a stored key (Workload Identity
# Federation). Needs RULE, ORG, ACCOUNT and WORKSPACE, and `id-token: write` on the job. Anthropic
# accepts the sign-in only from the main branch.
# Fails when a model call failed, because Horizon itself skips the item and carries on.
set -euo pipefail

jwt=$(curl -sSf -H "Authorization: Bearer $ACTIONS_ID_TOKEN_REQUEST_TOKEN" \
  "$ACTIONS_ID_TOKEN_REQUEST_URL&audience=https://api.anthropic.com" | jq -er .value)
echo "::add-mask::$jwt"
token=$(jq -n --arg jwt "$jwt" '{grant_type: "urn:ietf:params:oauth:grant-type:jwt-bearer",
    assertion: $jwt, federation_rule_id: env.RULE, organization_id: env.ORG,
    service_account_id: env.ACCOUNT, workspace_id: env.WORKSPACE}' \
  | curl -sS https://api.anthropic.com/v1/oauth/token -H "content-type: application/json" --data @- \
  | jq -er '.access_token // error("sign-in refused: " + (.error.message? // "no reason given"))')
echo "::add-mask::$token"
unset ACTIONS_ID_TOKEN_REQUEST_TOKEN ACTIONS_ID_TOKEN_REQUEST_URL

log=$(mktemp)
ANTHROPIC_AUTH_TOKEN="$token" uv run horizon 2>&1 | tee "$log"

# A ValueError is one refused or cut-off answer; anything else is the API (credit, limit, outage).
if tr '\n' ' ' < "$log" | grep -oE 'Error (analyzing|enriching) item [^>]{0,400}(raised +[A-Za-z]+|Error code: [0-9]+)' \
    | grep -cvE 'raised +ValueError$' > /dev/null; then
  echo "::error::Claude calls failed; see the log above"
  exit 1
fi
