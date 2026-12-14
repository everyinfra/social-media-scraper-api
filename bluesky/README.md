# Bluesky API

[English](#english) · [中文](#中文)

## English

This repo reads public Bluesky data with Python or curl. You can read a user's profile, posts, and followers, and search people by keyword. You need one EveryInfra API key and no platform account or cookie. These 4 capabilities cost $1.39 per 1,000 calls, and failed calls are not charged. All 5 capabilities: <https://everyinfra.com/en/bluesky-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=bluesky_en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/bluesky
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py profile bsky.app
python main.py posts bsky.app --out posts.csv
python main.py followers bsky.app --out followers.csv
python main.py people journalist --out people.csv
```

- For `profile`, `posts` and `followers`, pass the full handle (for example alice.bsky.social or the account's own domain), not a display name or a bsky.app/profile/ link.
- `people` searches accounts, not post text.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=bluesky_en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"bluesky","action":"profile","params":{"username":"bsky.app"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `user_posts`, `followers`, and `search_people` are in [examples/curl.sh](examples/curl.sh).

### Price

| `action` | Per 1,000 calls |
|---|---|
| `profile` | $1.39 |
| `user_posts` | $1.39 |
| `followers` | $1.39 |
| `search_people` | $1.39 |

- Billing is per call, about $0.0014 each. Failed calls, parameter errors and authentication failures are not charged, and neither are empty results.

### All endpoints and prices

5 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Details | `profile` | $1.39 |
| Posts by user | `user_posts` | $1.39 |
| Followers | `followers` | $1.39 |
| Following | `following` | $1.39 |
| People search | `search_people` | $1.39 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/bluesky-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=bluesky_en_all>

### Fields

These are the fields that the 4 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `profile` (profile or object details)

| Field | Meaning |
|---|---|
| `user_id` | User's unique ID on the platform. |
| `username` | Username (@handle). |
| `display_name` | Display name; can differ from username. |
| `bio` | Profile bio written by the account; may contain line breaks and emoji. |
| `url` | Link to the record on the platform. |
| `avatar_url` | Avatar image link. |
| `is_verified` | Whether the platform verified the account. null means it cannot be determined. |
| `joined_at` | Time the account was registered. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `banner_url` | Profile banner image. |
| `follower_count` | Followers. null means not disclosed, not 0. |
| `following_count` | Accounts followed. null means not disclosed, not 0. |
| `post_count` | Total posts. null means not disclosed, not 0. |

All parameters and fields: <https://everyinfra.com/en/bluesky-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=bluesky_en_fields_profile>

#### `user_posts` (user content)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_name` | Author's display name. |
| `author_id` | Author's unique ID on the platform. |
| `author_avatar_url` | Author's avatar. |
| `lang` | Content language, set by the author when posting. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `repost_count` | Reposts (as distinct from quote posts). null means not disclosed. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `quote_count` | Number of quote reposts. |
| `bookmark_count` | Number of bookmarks. |
| `is_reply` | Whether the post is a reply. |
| `is_repost` | Whether the post is a repost. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `links` | External links in the post text; the field is absent when there are none. |
| `mentions` | Accounts (handles) @-mentioned in the post, in order of appearance; the field is absent when there are none. |
| `media_urls` | Array of media links (images, videos) in the post (user_posts); absent when the post has no media. |

All parameters and fields: <https://everyinfra.com/en/bluesky-api/user_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=bluesky_en_fields_user_posts>

#### `followers` (follower list)

| Field | Meaning |
|---|---|
| `user_id` | User's unique ID on the platform. |
| `username` | Username (@handle). |
| `display_name` | Display name; can differ from username. |
| `url` | Link to the record on the platform. |
| `avatar_url` | Avatar image link. |
| `is_verified` | Whether the platform verified the account. null means it cannot be determined. |
| `joined_at` | Time the account was registered. |
| `source_username` | The account that owns the list this row belongs to; appears only in followers and following, and equals the username in the request. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `bio` | Profile bio written by the account; may contain line breaks and emoji. |

All parameters and fields: <https://everyinfra.com/en/bluesky-api/followers?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=bluesky_en_fields_followers>

#### `search_people` (people search)

| Field | Meaning |
|---|---|
| `user_id` | User's unique ID on the platform. |
| `username` | Username (@handle). |
| `display_name` | Display name; can differ from username. |
| `bio` | Profile bio written by the account; may contain line breaks and emoji. |
| `url` | Link to the record on the platform. |
| `avatar_url` | Avatar image link. |
| `is_verified` | Whether the platform verified the account. null means it cannot be determined. |
| `joined_at` | Time the account was registered. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/bluesky-api/search_people?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=bluesky_en_fields_search_people>

### Tested

Before release, we ran the 4 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py profile bsky.app` | 2026-11-29 19:14 | 1 | $0.001389 |
| `python main.py posts bsky.app --out posts.csv` | 2026-11-29 19:14 | 20 | $0.001389 |
| `python main.py followers bsky.app --out followers.csv` | 2026-11-29 19:14 | 30 | $0.001389 |
| `python main.py people journalist --out people.csv` | 2026-11-29 19:14 | 20 | $0.001389 |

## 中文

本仓库用 Python 或 curl 读 Bluesky 公开数据：读用户资料、发帖、粉丝列表，按关键词搜人。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 4 个接口每千次 $1.39，失败不收费。这个平台全部 5 个接口：<https://everyinfra.com/bluesky-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=bluesky_zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/bluesky
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py profile bsky.app
python main.py posts bsky.app --out posts.csv
python main.py followers bsky.app --out followers.csv
python main.py people journalist --out people.csv
```

- `profile`、`posts`、`followers` 传完整 handle（如 alice.bsky.social 或账号绑定的域名），不是昵称，也不是 bsky.app/profile/ 链接。
- `people` 搜的是账号，不搜帖子正文。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=bluesky_zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"bluesky","action":"profile","params":{"username":"bsky.app"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`user_posts`、`followers`、`search_people` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 主页或对象详情 | `profile` | $1.39 |
| 用户内容 | `user_posts` | $1.39 |
| 粉丝列表 | `followers` | $1.39 |
| 人员搜索 | `search_people` | $1.39 |

- 按调用次数计费，每次约 $0.0014。失败、参数错误和鉴权失败不收费，空结果也不收费。

### 全部接口和价格

这个平台线上共 5 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 主页或对象详情 | `profile` | $1.39 |
| 用户内容 | `user_posts` | $1.39 |
| 粉丝列表 | `followers` | $1.39 |
| 关注列表 | `following` | $1.39 |
| 人员搜索 | `search_people` | $1.39 |

每个接口的参数和返回字段：<https://everyinfra.com/bluesky-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=bluesky_zh_all>

### 返回字段

下面是这 4 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `profile`（主页或对象详情）

| 字段 | 含义 |
|---|---|
| `user_id` | 用户在原平台的唯一 ID。 |
| `username` | 用户名（@handle）。 |
| `display_name` | 显示名，可能与 username 不同。 |
| `bio` | 个人简介，账号自己填写的文本。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `avatar_url` | 头像图片链接。 |
| `is_verified` | 是否为平台认证账号（蓝V等）。 |
| `joined_at` | 账号注册时间。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `banner_url` | 主页横幅图。 |
| `follower_count` | 粉丝数。 |
| `following_count` | 关注数。 |
| `post_count` | 发布内容总数。 |

完整参数和字段：<https://everyinfra.com/bluesky-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=bluesky_zh_fields_profile>

#### `user_posts`（用户内容）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_id` | 作者在原平台的唯一 ID。 |
| `author_avatar_url` | 作者头像。 |
| `lang` | 内容语言，作者发布时自行标注。 |
| `like_count` | 点赞数。 |
| `repost_count` | 转发数（区别于引用转发）。 |
| `comment_count` | 评论数。 |
| `quote_count` | 引用转发数。 |
| `bookmark_count` | 收藏数。 |
| `is_reply` | 是否为回复。 |
| `is_repost` | 是否为转发。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `links` | 帖子正文里的外部链接；没有时不出现这个字段。 |
| `mentions` | 帖子里 @ 提及的账号（handle），按出现顺序；没有时不出现这个字段。 |
| `media_urls` | 帖子里的图片、视频等媒体链接数组（user_posts）；没有媒体时不出现这个字段。 |

完整参数和字段：<https://everyinfra.com/bluesky-api/user_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=bluesky_zh_fields_user_posts>

#### `followers`（粉丝列表）

| 字段 | 含义 |
|---|---|
| `user_id` | 用户在原平台的唯一 ID。 |
| `username` | 用户名（@handle）。 |
| `display_name` | 显示名，可能与 username 不同。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `avatar_url` | 头像图片链接。 |
| `is_verified` | 是否为平台认证账号（蓝V等）。 |
| `joined_at` | 账号注册时间。 |
| `source_username` | 这一行所在名单的所属账号，只在 followers、following 里出现，就是请求里的 username。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `bio` | 个人简介，账号自己填写的文本。 |

完整参数和字段：<https://everyinfra.com/bluesky-api/followers?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=bluesky_zh_fields_followers>

#### `search_people`（人员搜索）

| 字段 | 含义 |
|---|---|
| `user_id` | 用户在原平台的唯一 ID。 |
| `username` | 用户名（@handle）。 |
| `display_name` | 显示名，可能与 username 不同。 |
| `bio` | 个人简介，账号自己填写的文本。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `avatar_url` | 头像图片链接。 |
| `is_verified` | 是否为平台认证账号（蓝V等）。 |
| `joined_at` | 账号注册时间。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/bluesky-api/search_people?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=bluesky_zh_fields_search_people>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 4 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py profile bsky.app` | 2026-11-29 19:14 | 1 | $0.001389 |
| `python main.py posts bsky.app --out posts.csv` | 2026-11-29 19:14 | 20 | $0.001389 |
| `python main.py followers bsky.app --out followers.csv` | 2026-11-29 19:14 | 30 | $0.001389 |
| `python main.py people journalist --out people.csv` | 2026-11-29 19:14 | 20 | $0.001389 |

`profile` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "follower_count": 35912305,
  "following_count": 44,
  "post_count": 929
}
```
