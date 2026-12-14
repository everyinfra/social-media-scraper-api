#!/usr/bin/env bash
# Reddit API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the Reddit API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh search "camping gear"
#   bash examples/curl.sh post_detail "<post url>"    # search 结果里的 url / the url from a search result
#   bash examples/curl.sh comments "<post url>"       # search 结果里的 url / the url from a search result
#   bash examples/curl.sh subreddit_posts CampingGear
#   bash examples/curl.sh profile <username>          # search 结果里的 author_username / the author_username from a search result
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <search|post_detail|comments|subreddit_posts|profile> <value>"}
value=${2:?"value: a keyword, a post url, a subreddit or a username"}

case "$action" in
  search)                 params="{\"keyword\":\"$value\"}" ;;
  post_detail | comments) params="{\"url\":\"$value\"}" ;;
  subreddit_posts)        params="{\"subreddit\":\"$value\"}" ;;
  profile)                params="{\"username\":\"$value\"}" ;;
  *) echo "unknown action: $action (use search, post_detail, comments, subreddit_posts or profile)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"reddit\",\"action\":\"$action\",\"params\":$params}"
echo
