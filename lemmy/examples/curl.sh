#!/usr/bin/env bash
# Lemmy API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the Lemmy API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh search linux         # 关键词 / a keyword
#   bash examples/curl.sh community technology # 社区名或 name@instance / a community
#   bash examples/curl.sh comments technology
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <search|community|comments> <value>"}
value=${2:?"value: a keyword or a community"}

case "$action" in
  search)               params="{\"keyword\":\"$value\"}" ;;
  community | comments) params="{\"community\":\"$value\"}" ;;
  *) echo "unknown action: $action (use search, community or comments)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"lemmy\",\"action\":\"$action\",\"params\":$params}"
echo
