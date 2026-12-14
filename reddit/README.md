# Reddit API

[English](#english) · [中文](#中文)

## English

This repo reads public Reddit data with Python or curl. You can search posts by keyword, read a single post and its comments, list a subreddit's posts, and look up a user's profile. You need one EveryInfra API key and no platform account or cookie. These 5 capabilities cost $0.56 to $0.79 per 1,000 calls, and failed calls are not charged. All 25 capabilities: <https://everyinfra.com/en/reddit-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=reddit_en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/reddit
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search "camping gear" --out posts.csv
python main.py post "<post url>" --out post.json
python main.py comments "<post url>" --out comments.csv
python main.py subreddit CampingGear --out subreddit_posts.csv
python main.py user <username>
```

- Take the post link from the `url` field of a `search` result, for example https://www.reddit.com/r/<subreddit>/comments/<post id>/....
- For `subreddit`, pass the subreddit name (CampingGear or r/CampingGear) or the full subreddit link.
- For `user`, pass the `author_username` from a `search` result. The u/ prefix is optional.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=reddit_en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"reddit","action":"search","params":{"keyword":"camping gear"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `post_detail`, `comments`, `subreddit_posts`, and `profile` are in [examples/curl.sh](examples/curl.sh).

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $0.79 |
| `post_detail` | $0.56 |
| `comments` | $0.79 |
| `subreddit_posts` | $0.56 |
| `profile` | $0.79 |

- Billing is per call, about $0.00056 to $0.00079 each. Failed calls, parameter errors and authentication failures are not charged, and neither are empty results.
- Prices for the other 19 Reddit capabilities are on the platform page: <https://everyinfra.com/en/reddit-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=reddit_en_pricing>

### All endpoints and prices

25 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Search | `search` | $0.79 |
| Subreddit posts | `subreddit_posts` | $0.56 |
| Post details | `post_detail` | $0.56 |
| Comments | `comments` | $0.79 |
| Posts by user | `user_posts` | $0.56 |
| Comments by user | `user_comments` | $32.40 |
| Pain point research | `painpoint` | $72.00 |
| Trending posts | `trending_posts` | $0.56 |
| Popular posts | `popular_posts` | $0.79 |
| News posts | `news_posts` | $0.79 |
| Games posts | `games_posts` | $0.79 |
| Subreddit highlights | `subreddit_highlights` | $0.79 |
| Search suggestions | `search_suggest` | $0.79 |
| Trending searches | `trending_searches` | $0.79 |
| Active communities | `user_subreddits` | $0.79 |
| User achievements | `user_trophies` | $0.79 |
| Explore | `explore` | $0.79 |
| Topic communities | `topic_subreddits` | $0.79 |
| Subreddit info | `subreddit_info` | $0.79 |
| Subreddit rules | `subreddit_rules` | $0.79 |
| Details | `profile` | $0.79 |
| Posts in bulk | `posts_batch` | $0.56 |
| Comments by link | `comments_lookup` | $0.79 |
| Comment replies | `comment_replies` | $0.79 |
| Video post transcripts | `post_transcript` | $0.79 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/reddit-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=reddit_en_all>

### Fields

These are the fields that the 5 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `community` | Name of the subreddit it belongs to, without the r/ prefix. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/reddit-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=reddit_en_fields_search>

#### `post_detail` (post details)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `community` | Name of the subreddit it belongs to, without the r/ prefix. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `flair` | The post's flair (category label), as written. |
| `domain` | Domain of the post's link (for text posts, self.<subreddit> or reddit.com). |
| `image_urls` | Array of image links in the platform's display order; absent when there are no images. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/reddit-api/post_detail?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=reddit_en_fields_post_detail>

#### `comments` (comments)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `url` | Link to the record on the platform. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/reddit-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=reddit_en_fields_comments>

#### `subreddit_posts` (subreddit posts)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `community` | Name of the subreddit it belongs to, without the r/ prefix. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `flair` | The post's flair (category label), as written. |
| `domain` | Domain of the post's link (for text posts, self.<subreddit> or reddit.com). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `image_urls` | Array of image links in the platform's display order; absent when there are no images. |
| `thumbnail_url` | Thumbnail link, lower resolution than image_url. |

All parameters and fields: <https://everyinfra.com/en/reddit-api/subreddit_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=reddit_en_fields_subreddit_posts>

#### `profile` (profile or object details)

| Field | Meaning |
|---|---|
| `user_id` | User's unique ID on the platform. |
| `username` | Username (@handle). |
| `display_name` | Display name; can differ from username. |
| `url` | Link to the record on the platform. |
| `avatar_url` | Avatar image link. |
| `karma` | The user's total karma (`profile`); `post_karma` and `comment_karma` give the parts earned from posts and from comments. |
| `post_karma` | Karma the user earned from posts (`profile`). |
| `comment_karma` | Karma the user earned from comments (`profile`). |
| `post_count` | Total posts. null means not disclosed, not 0. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `created_at` | Creation time, same format as posted_at. |
| `is_nsfw` | Whether the community (`search_suggest`) or the user (`profile`) is marked NSFW. |
| `content_hidden` | Whether the user has hidden their posts and comments (`profile`). |
| `trophy_count` | How many older trophies the user has in the Trophy Case on their profile (`profile`). |
| `achievement_count` | How many achievements the user has unlocked (`profile`). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/reddit-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=reddit_en_fields_profile>

### Tested

Before release, we ran the 5 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search "camping gear" --out posts.csv` | 2026-11-25 12:12 | 7 | $0.000792 |
| `python main.py post "<post url>" --out post.json` | 2026-11-25 12:13 | 1 | $0.000556 |
| `python main.py comments "<post url>" --out comments.csv` | 2026-11-25 12:13 | 10 | $0.000792 |
| `python main.py subreddit CampingGear --out subreddit_posts.csv` | 2026-11-25 12:14 | 10 | $0.000556 |
| `python main.py user <username>` | 2026-11-25 12:14 | 1 | $0.000792 |

## 中文

本仓库用 Python 或 curl 读 Reddit 公开数据：按关键词搜帖子，读单帖和评论，看社区（subreddit）帖子，查用户资料。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 5 个接口每千次 $0.56 到 $0.79，失败不收费。这个平台全部 25 个接口：<https://everyinfra.com/reddit-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=reddit_zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/reddit
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search "camping gear" --out posts.csv
python main.py post "<帖子链接>" --out post.json
python main.py comments "<帖子链接>" --out comments.csv
python main.py subreddit CampingGear --out subreddit_posts.csv
python main.py user <username>
```

- 帖子链接用 `search` 结果里的 `url`，形如 https://www.reddit.com/r/<社区>/comments/<帖子 ID>/...。
- `subreddit` 传社区名（如 CampingGear 或 r/CampingGear），也可以传完整社区链接。
- `user` 传 `search` 结果里的 `author_username`，不带 u/ 也可以。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=reddit_zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"reddit","action":"search","params":{"keyword":"camping gear"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`post_detail`、`comments`、`subreddit_posts`、`profile` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $0.79 |
| 内容详情 | `post_detail` | $0.56 |
| 评论 | `comments` | $0.79 |
| 社区帖子 | `subreddit_posts` | $0.56 |
| 主页或对象详情 | `profile` | $0.79 |

- 按调用次数计费，每次约 $0.00056 到 $0.00079。失败、参数错误和鉴权失败不收费，空结果也不收费。

### 全部接口和价格

这个平台线上共 25 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $0.79 |
| 社区帖子 | `subreddit_posts` | $0.56 |
| 内容详情 | `post_detail` | $0.56 |
| 评论 | `comments` | $0.79 |
| 用户内容 | `user_posts` | $0.56 |
| 用户评论 | `user_comments` | $32.40 |
| 痛点调研 | `painpoint` | $72.00 |
| 全站热帖 | `trending_posts` | $0.56 |
| 热门帖子（按国家和排序） | `popular_posts` | $0.79 |
| 新闻帖子 | `news_posts` | $0.79 |
| 游戏版帖子 | `games_posts` | $0.79 |
| 社区置顶帖 | `subreddit_highlights` | $0.79 |
| 搜索联想词 | `search_suggest` | $0.79 |
| 热搜词 | `trending_searches` | $0.79 |
| 用户活跃的社区 | `user_subreddits` | $0.79 |
| 用户成就 | `user_trophies` | $0.79 |
| 探索页 | `explore` | $0.79 |
| 分类下的社区 | `topic_subreddits` | $0.79 |
| 社区资料 | `subreddit_info` | $0.79 |
| 社区规则 | `subreddit_rules` | $0.79 |
| 主页或对象详情 | `profile` | $0.79 |
| 批量查帖子 | `posts_batch` | $0.56 |
| 按链接查评论 | `comments_lookup` | $0.79 |
| 评论回复 | `comment_replies` | $0.79 |
| 视频帖文稿 | `post_transcript` | $0.79 |

每个接口的参数和返回字段：<https://everyinfra.com/reddit-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=reddit_zh_all>

### 返回字段

下面是这 5 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `community` | 所属 subreddit 名称（不含 r/ 前缀）。 |
| `like_count` | 点赞数。 |
| `comment_count` | 评论数。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/reddit-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=reddit_zh_fields_search>

#### `post_detail`（内容详情）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `community` | 所属 subreddit 名称（不含 r/ 前缀）。 |
| `like_count` | 点赞数。 |
| `comment_count` | 评论数。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `flair` | 帖子的分类标签（flair）原文。 |
| `domain` | 帖子链接的域名（文字帖为 self.版块名 或 reddit.com）。 |
| `image_urls` | 帖子里的图片地址。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/reddit-api/post_detail?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=reddit_zh_fields_post_detail>

#### `comments`（评论）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `like_count` | 点赞数。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/reddit-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=reddit_zh_fields_comments>

#### `subreddit_posts`（社区帖子）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `community` | 所属 subreddit 名称（不含 r/ 前缀）。 |
| `like_count` | 点赞数。 |
| `comment_count` | 评论数。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `flair` | 帖子的分类标签（flair）原文。 |
| `domain` | 帖子链接的域名（文字帖为 self.版块名 或 reddit.com）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `image_urls` | 帖子里的图片地址。 |
| `thumbnail_url` | 缩略图链接，分辨率低于 image_url。 |

完整参数和字段：<https://everyinfra.com/reddit-api/subreddit_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=reddit_zh_fields_subreddit_posts>

#### `profile`（主页或对象详情）

| 字段 | 含义 |
|---|---|
| `user_id` | 用户在原平台的唯一 ID。 |
| `username` | 用户名（@handle）。 |
| `display_name` | 显示名，可能与 username 不同。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `avatar_url` | 头像图片链接。 |
| `karma` | 用户的 karma 总数。 |
| `post_karma` | 用户发帖得到的 karma。 |
| `comment_karma` | 用户评论得到的 karma。 |
| `post_count` | 发布内容总数。 |
| `comment_count` | 评论数。 |
| `created_at` | 创建时间，格式同 posted_at。 |
| `is_nsfw` | 是否标记为成人内容（NSFW）。 |
| `content_hidden` | 用户是否把自己的帖子和评论设成了隐藏；为 true 时 user_posts、user_comments、user_subreddits 返回空。 |
| `trophy_count` | 个人页上旧版奖杯的个数。 |
| `achievement_count` | 个人页 Achievements 里已解锁的成就个数。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/reddit-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=reddit_zh_fields_profile>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 5 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search "camping gear" --out posts.csv` | 2026-11-25 12:12 | 7 | $0.000792 |
| `python main.py post "<帖子链接>" --out post.json` | 2026-11-25 12:13 | 1 | $0.000556 |
| `python main.py comments "<帖子链接>" --out comments.csv` | 2026-11-25 12:13 | 10 | $0.000792 |
| `python main.py subreddit CampingGear --out subreddit_posts.csv` | 2026-11-25 12:14 | 10 | $0.000556 |
| `python main.py user <username>` | 2026-11-25 12:14 | 1 | $0.000792 |

`post_detail` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "1xut8a7",
  "title": "My ultra heavy & ultra cheap backpacking setup",
  "text": "Only just started getting back into backpacking and camping …",
  "like_count": 250,
  "comment_count": 96,
  "posted_at": "2026-11-13T00:15:48.090000+00:00"
}
```
