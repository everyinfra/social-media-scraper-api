# X (Twitter) API

[English](#english) · [中文](#中文)

## English

This repo reads public X (Twitter) data with Python or curl. You can search posts by keyword, read a single post and its replies, and look up an account's profile and posts. You need one EveryInfra API key and no platform account or cookie. These 5 capabilities cost $0.56 to $0.79 per 1,000 calls, and failed calls are not charged. All 30 capabilities: <https://everyinfra.com/en/twitter-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=twitter_en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/twitter
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search "camping gear" --out posts.csv
python main.py post <post_id> --out post.json
python main.py replies <post_id> --out replies.csv
python main.py user <username>
python main.py posts <username> --out user_posts.csv
```

- For `post` and `replies`, pass the `id` from a `search` result. It is the number after x.com/<username>/status/. Do not pass the full link.
- For `user` and `posts`, pass the `author_username` from a `search` result.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=twitter_en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"twitter","action":"search","params":{"keyword":"camping gear"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `post`, `comments`, `profile`, and `user_posts` are in [examples/curl.sh](examples/curl.sh).

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $0.79 |
| `post` | $0.56 |
| `comments` | $0.56 |
| `profile` | $0.56 |
| `user_posts` | $0.56 |

- Billing is per call, about $0.00056 to $0.00079 each. Failed calls, parameter errors and authentication failures are not charged, and neither are empty results.
- Prices for the other 15 available X (Twitter) capabilities are on the platform page: <https://everyinfra.com/en/twitter-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=twitter_en_pricing>

### All endpoints and prices

30 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Search | `search` | $0.79 |
| Details | `profile` | $0.56 |
| Posts by user | `user_posts` | $0.56 |
| Post details | `post` | $0.56 |
| Comments | `comments` | $0.56 |
| Trending | `trending` | $0.56 |
| Follower list | `followers_list` | $0.56 |
| Following list | `following_list` | $0.56 |
| Media posts | `user_media` | $0.81 |
| Replies tab | `user_replies` | $0.81 |
| Reposters | `retweeters` | $0.81 |
| Profiles by user ID | `profiles_by_ids` | $0.81 |
| About this account | `user_about` | $0.81 |
| Follow check | `check_follow` | $0.81 |
| Repost check | `check_retweet` | $0.81 |
| Community details | `community_info` | $0.81 |
| Community search | `search_communities` | $0.81 |
| User search | `search_users` | $0.56 |
| Video transcript | `video_transcript` | $0.96 |
| Thread | `thread` | $2.15 |
| Community posts | `community_posts` | $0.81 |
| User reposts | `user_reposts` | $0.56 |
| List posts | `list_posts` | $0.56 |
| Quote posts | `quotes` | $0.56 |
| List members | `list_members` | $0.56 |
| List followers | `list_followers` | $0.56 |
| Affiliated accounts | `user_affiliates` | $0.56 |
| Community members | `community_members` | $0.56 |
| User live status | `user_live` | $0.56 |
| Posts in bulk | `posts_batch` | $0.56 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/twitter-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=twitter_en_all>

### Fields

These are the fields that the 5 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `retweet_count` | Repost count. |
| `reply_count` | Replies, usually replies to a comment. null means not disclosed. |
| `view_count` | Views or plays. null means not disclosed, not 0. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_name` | Author's display name. |
| `author_url` | Link to the author's profile on the platform. |
| `author_follower_count` | Author's follower count. null means not disclosed. |
| `quote_count` | Quotes: how many times others have quoted this post in their own posts. null means not disclosed, not 0. |
| `bookmark_count` | Number of bookmarks (saves). |
| `language` | Content language code (for example zh, en) as judged by the platform; it can be wrong. |
| `conversation_id` | ID of the conversation thread (the root post ID); replies in the same thread are grouped by it. |
| `is_reply` | Whether the post is a reply (every comments row is one); not returned on some requests. |
| `is_quote` | Whether the post is a quote post. |
| `is_repost` | Whether the post is a repost (every user_reposts row is one); not returned on some requests. |
| `media` | Post images and videos: type (photo / video / animated_gif), url (image or video cover), width, height, duration_sec (video seconds), video_url (highest-bitrate mp4). |
| `author_id` | Author's unique ID on the platform. |
| `author_avatar_url` | Link to the author's avatar image (on most platforms the link is signed and expires). |
| `author_bio` | The author's profile bio; not returned on some requests. |
| `author_is_verified` | Whether the author has the blue verified checkmark; not returned on some requests. |
| `author_following_count` | How many accounts the author follows; not returned on some requests. |
| `author_post_count` | Total number of posts by the author. |
| `author_created_at` | When the author's account was created, ISO 8601 in UTC (for example 2007-12-19T20:20:32+00:00); not returned on some requests. |
| `author_banner_url` | Link to the author's profile banner image. |
| `reply_to_id` | ID of the post being replied to; absent when the post is not a reply and on some requests. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/twitter-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=twitter_en_fields_search>

#### `post` (post details)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `retweet_count` | Repost count. |
| `reply_count` | Replies, usually replies to a comment. null means not disclosed. |
| `view_count` | Views or plays. null means not disclosed, not 0. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_name` | Author's display name. |
| `author_url` | Link to the author's profile on the platform. |
| `author_follower_count` | Author's follower count. null means not disclosed. |
| `quote_count` | Quotes: how many times others have quoted this post in their own posts. null means not disclosed, not 0. |
| `bookmark_count` | Number of bookmarks (saves). |
| `language` | Content language code (for example zh, en) as judged by the platform; it can be wrong. |
| `conversation_id` | ID of the conversation thread (the root post ID); replies in the same thread are grouped by it. |
| `is_reply` | Whether the post is a reply (every comments row is one); not returned on some requests. |
| `is_pinned` | Whether the post is pinned to the top of the author's profile; not returned on some requests. |
| `media` | Post images and videos: type (photo / video / animated_gif), url (image or video cover), width, height, duration_sec (video seconds), video_url (highest-bitrate mp4). |
| `hashtags` | Hashtags in the text, in order of appearance; absent when there are none. |
| `author_id` | Author's unique ID on the platform. |
| `author_avatar_url` | Link to the author's avatar image (on most platforms the link is signed and expires). |
| `author_bio` | The author's profile bio; not returned on some requests. |
| `author_is_verified` | Whether the author has the blue verified checkmark; not returned on some requests. |
| `author_following_count` | How many accounts the author follows; not returned on some requests. |
| `author_post_count` | Total number of posts by the author. |
| `author_media_count` | Number of media items the author has posted. |
| `author_created_at` | When the author's account was created, ISO 8601 in UTC (for example 2007-12-19T20:20:32+00:00); not returned on some requests. |
| `author_banner_url` | Link to the author's profile banner image. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/twitter-api/post?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=twitter_en_fields_post>

#### `comments` (comments)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `retweet_count` | Repost count. |
| `reply_count` | Replies, usually replies to a comment. null means not disclosed. |
| `view_count` | Views or plays. null means not disclosed, not 0. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_name` | Author's display name. |
| `author_url` | Link to the author's profile on the platform. |
| `author_follower_count` | Author's follower count. null means not disclosed. |
| `quote_count` | Quotes: how many times others have quoted this post in their own posts. null means not disclosed, not 0. |
| `bookmark_count` | Number of bookmarks (saves). |
| `language` | Content language code (for example zh, en) as judged by the platform; it can be wrong. |
| `conversation_id` | ID of the conversation thread (the root post ID); replies in the same thread are grouped by it. |
| `is_reply` | Whether the post is a reply (every comments row is one); not returned on some requests. |
| `is_pinned` | Whether the post is pinned to the top of the author's profile; not returned on some requests. |
| `reply_to_id` | ID of the post being replied to; absent when the post is not a reply and on some requests. |
| `reply_to_user_id` | Numeric ID of the user being replied to. |
| `reply_to` | Username (without @) of the person being replied to; absent when the post is not a reply and on some requests. |
| `hashtags` | Hashtags in the text, in order of appearance; absent when there are none. |
| `author_id` | Author's unique ID on the platform. |
| `author_avatar_url` | Link to the author's avatar image (on most platforms the link is signed and expires). |
| `author_is_verified` | Whether the author has the blue verified checkmark; not returned on some requests. |
| `author_following_count` | How many accounts the author follows; not returned on some requests. |
| `author_post_count` | Total number of posts by the author. |
| `author_media_count` | Number of media items the author has posted. |
| `author_created_at` | When the author's account was created, ISO 8601 in UTC (for example 2007-12-19T20:20:32+00:00); not returned on some requests. |
| `author_bio` | The author's profile bio; not returned on some requests. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `mentions` | Usernames @-mentioned in the text. |
| `author_banner_url` | Link to the author's profile banner image. |
| `media` | Post images and videos: type (photo / video / animated_gif), url (image or video cover), width, height, duration_sec (video seconds), video_url (highest-bitrate mp4). |

All parameters and fields: <https://everyinfra.com/en/twitter-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=twitter_en_fields_comments>

#### `profile` (profile or object details)

| Field | Meaning |
|---|---|
| `user_id` | User's unique ID on the platform. |
| `username` | Username (@handle). |
| `display_name` | Display name; can differ from username. |
| `bio` | Profile bio written by the account; may contain line breaks and emoji. |
| `url` | Link to the record on the platform. |
| `follower_count` | Followers. null means not disclosed, not 0. |
| `following_count` | Accounts followed. null means not disclosed, not 0. |
| `post_count` | Total posts. null means not disclosed, not 0. |
| `is_verified` | Whether the platform verified the account. null means it cannot be determined. |
| `location` | Location description passed through as is; the format varies by platform. |
| `avatar_url` | Avatar image link. |
| `created_at` | Creation time, same format as posted_at. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/twitter-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=twitter_en_fields_profile>

#### `user_posts` (user content)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `retweet_count` | Repost count. |
| `reply_count` | Replies, usually replies to a comment. null means not disclosed. |
| `view_count` | Views or plays. null means not disclosed, not 0. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_name` | Author's display name. |
| `author_url` | Link to the author's profile on the platform. |
| `author_follower_count` | Author's follower count. null means not disclosed. |
| `quote_count` | Quotes: how many times others have quoted this post in their own posts. null means not disclosed, not 0. |
| `bookmark_count` | Number of bookmarks (saves). |
| `language` | Content language code (for example zh, en) as judged by the platform; it can be wrong. |
| `conversation_id` | ID of the conversation thread (the root post ID); replies in the same thread are grouped by it. |
| `is_reply` | Whether the post is a reply (every comments row is one); not returned on some requests. |
| `is_quote` | Whether the post is a quote post. |
| `is_pinned` | Whether the post is pinned to the top of the author's profile; not returned on some requests. |
| `links` | External links in the text (full expanded URLs). |
| `author_id` | Author's unique ID on the platform. |
| `author_avatar_url` | Link to the author's avatar image (on most platforms the link is signed and expires). |
| `author_bio` | The author's profile bio; not returned on some requests. |
| `author_is_verified` | Whether the author has the blue verified checkmark; not returned on some requests. |
| `author_following_count` | How many accounts the author follows; not returned on some requests. |
| `author_post_count` | Total number of posts by the author. |
| `author_media_count` | Number of media items the author has posted. |
| `author_created_at` | When the author's account was created, ISO 8601 in UTC (for example 2007-12-19T20:20:32+00:00); not returned on some requests. |
| `author_banner_url` | Link to the author's profile banner image. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `media` | Post images and videos: type (photo / video / animated_gif), url (image or video cover), width, height, duration_sec (video seconds), video_url (highest-bitrate mp4). |
| `reply_to_id` | ID of the post being replied to; absent when the post is not a reply and on some requests. |
| `reply_to_user_id` | Numeric ID of the user being replied to. |
| `reply_to` | Username (without @) of the person being replied to; absent when the post is not a reply and on some requests. |
| `hashtags` | Hashtags in the text, in order of appearance; absent when there are none. |
| `mentions` | Usernames @-mentioned in the text. |

All parameters and fields: <https://everyinfra.com/en/twitter-api/user_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=twitter_en_fields_user_posts>

### Tested

Before release, we ran the 5 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search "camping gear" --out posts.csv` | 2026-11-21 09:26 | 25 | $0.000792 |
| `python main.py post <post_id> --out post.json` | 2026-11-21 09:26 | 1 | $0.000556 |
| `python main.py replies <post_id> --out replies.csv` | 2026-11-21 09:26 | 14 | $0.000556 |
| `python main.py user <username>` | 2026-11-21 09:27 | 1 | $0.000556 |
| `python main.py posts <username> --out user_posts.csv` | 2026-11-21 09:27 | 20 | $0.000556 |

## 中文

本仓库用 Python 或 curl 读 X (Twitter) 公开数据：按关键词搜帖子，读单条帖子和回复，查账号资料和他发布的帖子。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 5 个接口每千次 $0.56 到 $0.79，失败不收费。这个平台全部 30 个接口：<https://everyinfra.com/twitter-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=twitter_zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/twitter
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search "camping gear" --out posts.csv
python main.py post <post_id> --out post.json
python main.py replies <post_id> --out replies.csv
python main.py user <username>
python main.py posts <username> --out user_posts.csv
```

- `post` 和 `replies` 传 `search` 结果里的 `id`，就是 x.com/用户名/status/ 后面那串数字，不要传完整链接。
- `user` 和 `posts` 传 `search` 结果里的 `author_username`。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=twitter_zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"twitter","action":"search","params":{"keyword":"camping gear"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`post`、`comments`、`profile`、`user_posts` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $0.79 |
| 单条内容 | `post` | $0.56 |
| 评论 | `comments` | $0.56 |
| 主页或对象详情 | `profile` | $0.56 |
| 用户内容 | `user_posts` | $0.56 |

- 按调用次数计费，每次约 $0.00056 到 $0.00079。失败、参数错误和鉴权失败不收费，空结果也不收费。
- X (Twitter) 其他 15 个可用能力的单价见平台页 <https://everyinfra.com/twitter-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=twitter_zh_pricing>

### 全部接口和价格

这个平台线上共 30 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $0.79 |
| 主页或对象详情 | `profile` | $0.56 |
| 用户内容 | `user_posts` | $0.56 |
| 单条内容 | `post` | $0.56 |
| 评论 | `comments` | $0.56 |
| 热榜 | `trending` | $0.56 |
| 粉丝列表 | `followers_list` | $0.56 |
| 关注列表 | `following_list` | $0.56 |
| 媒体帖子 | `user_media` | $0.81 |
| 回复帖子 | `user_replies` | $0.81 |
| 转推用户 | `retweeters` | $0.81 |
| 按 ID 批量查资料 | `profiles_by_ids` | $0.81 |
| 账号所在地与改名记录 | `user_about` | $0.81 |
| 是否关注 | `check_follow` | $0.81 |
| 是否转推 | `check_retweet` | $0.81 |
| 社群资料 | `community_info` | $0.81 |
| 社群搜索 | `search_communities` | $0.81 |
| 用户搜索 | `search_users` | $0.56 |
| 视频口播文稿 | `video_transcript` | $0.96 |
| 推文自串 | `thread` | $2.15 |
| 社群帖子 | `community_posts` | $0.81 |
| 账号转发的帖子 | `user_reposts` | $0.56 |
| 列表里的帖子 | `list_posts` | $0.56 |
| 引用帖子 | `quotes` | $0.56 |
| 列表成员 | `list_members` | $0.56 |
| 列表的关注者 | `list_followers` | $0.56 |
| 关联账号 | `user_affiliates` | $0.56 |
| 社群成员 | `community_members` | $0.56 |
| 直播状态 | `user_live` | $0.56 |
| 批量查帖子 | `posts_batch` | $0.56 |

每个接口的参数和返回字段：<https://everyinfra.com/twitter-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=twitter_zh_all>

### 返回字段

下面是这 5 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `like_count` | 点赞数。 |
| `retweet_count` | 转发数。 |
| `reply_count` | 回复数，通常用于评论的子回复。 |
| `view_count` | 浏览/播放数。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_url` | 作者在原平台的主页链接。 |
| `author_follower_count` | 作者粉丝数。 |
| `quote_count` | 引用数：别人引用这条推文发帖的次数。 |
| `bookmark_count` | 书签（收藏）数。 |
| `language` | 内容语言代码（如 zh、en），由平台判定，可能不准。 |
| `conversation_id` | 所属对话串 ID（根推文 ID），同一串的回复据此归在一起。 |
| `is_reply` | 是否为回复（comments 的行都是回复）；部分请求不返回。 |
| `is_quote` | 是否引用推文。 |
| `is_repost` | 是否为转推（user_reposts 的行都是转推）；部分请求不返回。 |
| `media` | 推文图片 / 视频：type（photo / video / animated_gif）、url（图片或视频封面）、width、height、duration_sec（视频秒数）、video_url（码率最高的 mp4）。 |
| `author_id` | 作者在原平台的唯一 ID。 |
| `author_avatar_url` | 作者头像图片链接（多数平台带签名、会过期）。 |
| `author_bio` | 作者主页简介；部分请求不返回。 |
| `author_is_verified` | 作者是否有蓝标认证；部分请求不返回。 |
| `author_following_count` | 作者关注的账号数；部分请求不返回。 |
| `author_post_count` | 作者推文总数。 |
| `author_created_at` | 作者账号的注册时间，ISO 8601 格式、UTC（如 2007-12-19T20:20:32+00:00）；部分请求不返回。 |
| `author_banner_url` | 作者主页横幅图链接。 |
| `reply_to_id` | 被回复的那条推文的 ID；不是回复时没有这个字段，部分请求不返回。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/twitter-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=twitter_zh_fields_search>

#### `post`（单条内容）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `like_count` | 点赞数。 |
| `retweet_count` | 转发数。 |
| `reply_count` | 回复数，通常用于评论的子回复。 |
| `view_count` | 浏览/播放数。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_url` | 作者在原平台的主页链接。 |
| `author_follower_count` | 作者粉丝数。 |
| `quote_count` | 引用数：别人引用这条推文发帖的次数。 |
| `bookmark_count` | 书签（收藏）数。 |
| `language` | 内容语言代码（如 zh、en），由平台判定，可能不准。 |
| `conversation_id` | 所属对话串 ID（根推文 ID），同一串的回复据此归在一起。 |
| `is_reply` | 是否为回复（comments 的行都是回复）；部分请求不返回。 |
| `is_pinned` | 是否为作者主页置顶的推文；部分请求不返回。 |
| `media` | 推文图片 / 视频：type（photo / video / animated_gif）、url（图片或视频封面）、width、height、duration_sec（视频秒数）、video_url（码率最高的 mp4）。 |
| `hashtags` | 正文里的话题标签数组，按出现顺序；没有时不出现这个字段。 |
| `author_id` | 作者在原平台的唯一 ID。 |
| `author_avatar_url` | 作者头像图片链接（多数平台带签名、会过期）。 |
| `author_bio` | 作者主页简介；部分请求不返回。 |
| `author_is_verified` | 作者是否有蓝标认证；部分请求不返回。 |
| `author_following_count` | 作者关注的账号数；部分请求不返回。 |
| `author_post_count` | 作者推文总数。 |
| `author_media_count` | 作者发过的媒体数。 |
| `author_created_at` | 作者账号的注册时间，ISO 8601 格式、UTC（如 2007-12-19T20:20:32+00:00）；部分请求不返回。 |
| `author_banner_url` | 作者主页横幅图链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/twitter-api/post?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=twitter_zh_fields_post>

#### `comments`（评论）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `like_count` | 点赞数。 |
| `retweet_count` | 转发数。 |
| `reply_count` | 回复数，通常用于评论的子回复。 |
| `view_count` | 浏览/播放数。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_url` | 作者在原平台的主页链接。 |
| `author_follower_count` | 作者粉丝数。 |
| `quote_count` | 引用数：别人引用这条推文发帖的次数。 |
| `bookmark_count` | 书签（收藏）数。 |
| `language` | 内容语言代码（如 zh、en），由平台判定，可能不准。 |
| `conversation_id` | 所属对话串 ID（根推文 ID），同一串的回复据此归在一起。 |
| `is_reply` | 是否为回复（comments 的行都是回复）；部分请求不返回。 |
| `is_pinned` | 是否为作者主页置顶的推文；部分请求不返回。 |
| `reply_to_id` | 被回复的那条推文的 ID；不是回复时没有这个字段，部分请求不返回。 |
| `reply_to_user_id` | 所回复用户的数字 ID。 |
| `reply_to` | 被回复的那个人的用户名（不带 @）；不是回复时没有这个字段，部分请求不返回。 |
| `hashtags` | 正文里的话题标签数组，按出现顺序；没有时不出现这个字段。 |
| `author_id` | 作者在原平台的唯一 ID。 |
| `author_avatar_url` | 作者头像图片链接（多数平台带签名、会过期）。 |
| `author_is_verified` | 作者是否有蓝标认证；部分请求不返回。 |
| `author_following_count` | 作者关注的账号数；部分请求不返回。 |
| `author_post_count` | 作者推文总数。 |
| `author_media_count` | 作者发过的媒体数。 |
| `author_created_at` | 作者账号的注册时间，ISO 8601 格式、UTC（如 2007-12-19T20:20:32+00:00）；部分请求不返回。 |
| `author_bio` | 作者主页简介；部分请求不返回。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `mentions` | 正文里 @ 到的用户名。 |
| `author_banner_url` | 作者主页横幅图链接。 |
| `media` | 推文图片 / 视频：type（photo / video / animated_gif）、url（图片或视频封面）、width、height、duration_sec（视频秒数）、video_url（码率最高的 mp4）。 |

完整参数和字段：<https://everyinfra.com/twitter-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=twitter_zh_fields_comments>

#### `profile`（主页或对象详情）

| 字段 | 含义 |
|---|---|
| `user_id` | 用户在原平台的唯一 ID。 |
| `username` | 用户名（@handle）。 |
| `display_name` | 显示名，可能与 username 不同。 |
| `bio` | 个人简介，账号自己填写的文本。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `follower_count` | 粉丝数。 |
| `following_count` | 关注数。 |
| `post_count` | 发布内容总数。 |
| `is_verified` | 是否为平台认证账号（蓝V等）。 |
| `location` | 地理位置描述，原文透传，格式随平台而异。 |
| `avatar_url` | 头像图片链接。 |
| `created_at` | 创建时间，格式同 posted_at。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/twitter-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=twitter_zh_fields_profile>

#### `user_posts`（用户内容）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `like_count` | 点赞数。 |
| `retweet_count` | 转发数。 |
| `reply_count` | 回复数，通常用于评论的子回复。 |
| `view_count` | 浏览/播放数。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_url` | 作者在原平台的主页链接。 |
| `author_follower_count` | 作者粉丝数。 |
| `quote_count` | 引用数：别人引用这条推文发帖的次数。 |
| `bookmark_count` | 书签（收藏）数。 |
| `language` | 内容语言代码（如 zh、en），由平台判定，可能不准。 |
| `conversation_id` | 所属对话串 ID（根推文 ID），同一串的回复据此归在一起。 |
| `is_reply` | 是否为回复（comments 的行都是回复）；部分请求不返回。 |
| `is_quote` | 是否引用推文。 |
| `is_pinned` | 是否为作者主页置顶的推文；部分请求不返回。 |
| `links` | 正文里的外链（展开后的完整网址）。 |
| `author_id` | 作者在原平台的唯一 ID。 |
| `author_avatar_url` | 作者头像图片链接（多数平台带签名、会过期）。 |
| `author_bio` | 作者主页简介；部分请求不返回。 |
| `author_is_verified` | 作者是否有蓝标认证；部分请求不返回。 |
| `author_following_count` | 作者关注的账号数；部分请求不返回。 |
| `author_post_count` | 作者推文总数。 |
| `author_media_count` | 作者发过的媒体数。 |
| `author_created_at` | 作者账号的注册时间，ISO 8601 格式、UTC（如 2007-12-19T20:20:32+00:00）；部分请求不返回。 |
| `author_banner_url` | 作者主页横幅图链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `media` | 推文图片 / 视频：type（photo / video / animated_gif）、url（图片或视频封面）、width、height、duration_sec（视频秒数）、video_url（码率最高的 mp4）。 |
| `reply_to_id` | 被回复的那条推文的 ID；不是回复时没有这个字段，部分请求不返回。 |
| `reply_to_user_id` | 所回复用户的数字 ID。 |
| `reply_to` | 被回复的那个人的用户名（不带 @）；不是回复时没有这个字段，部分请求不返回。 |
| `hashtags` | 正文里的话题标签数组，按出现顺序；没有时不出现这个字段。 |
| `mentions` | 正文里 @ 到的用户名。 |

完整参数和字段：<https://everyinfra.com/twitter-api/user_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=twitter_zh_fields_user_posts>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 5 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search "camping gear" --out posts.csv` | 2026-11-21 09:26 | 25 | $0.000792 |
| `python main.py post <post_id> --out post.json` | 2026-11-21 09:26 | 1 | $0.000556 |
| `python main.py replies <post_id> --out replies.csv` | 2026-11-21 09:26 | 14 | $0.000556 |
| `python main.py user <username>` | 2026-11-21 09:27 | 1 | $0.000556 |
| `python main.py posts <username> --out user_posts.csv` | 2026-11-21 09:27 | 20 | $0.000556 |

`post` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "887453194909044736",
  "text": "Watch #AmazingRaceCanada &amp; reply with 3 camping items se…",
  "like_count": 28,
  "retweet_count": 10,
  "reply_count": 52,
  "view_count": 0,
  "posted_at": "2017-07-18T23:25:04+00:00",
  "quote_count": 5,
  "bookmark_count": 0,
  "language": "en"
}
```
