# Truth Social API

[English](#english) · [中文](#中文)

## English

This repo reads public Truth Social data with Python or curl. You can read an account's profile and posts, a single post, and trending posts. You need one EveryInfra API key and no platform account or cookie. These 4 capabilities cost $1.39 per 1,000 calls, and failed calls are not charged. All 5 capabilities: <https://everyinfra.com/en/truth-social-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=truth_social_en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/truth-social
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py profile realDonaldTrump
python main.py posts realDonaldTrump --out posts.csv
python main.py post "<post url>" --out post.json
python main.py trending --out trending.csv
```

- For `profile` and `posts`, pass the account's username (an @ is fine).
- For `post`, pass the full post link that includes the @author path, the `url` from a `posts` result.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=truth_social_en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"truth_social","action":"profile","params":{"username":"realDonaldTrump"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `user_posts`, `post`, and `trending` are in [examples/curl.sh](examples/curl.sh).

### Price

| `action` | Per 1,000 calls |
|---|---|
| `profile` | $1.39 |
| `user_posts` | $1.39 |
| `post` | $1.39 |
| `trending` | $1.39 |

- Billing is per call, about $0.0014 each. Failed calls, parameter errors and authentication failures are not charged, and neither are empty results.
- `user_posts` is billed by the rows you ask for: every 20 rows count as one call, and blocks that come back with no rows are not charged.
- `trending` is billed by the rows you ask for: every 20 rows count as one call, and blocks that come back with no rows are not charged.

### All endpoints and prices

5 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Details | `profile` | $1.39 |
| Posts by user | `user_posts` | $1.39 |
| Replies | `replies` | $1.39 |
| Post details | `post` | $1.39 |
| Trending | `trending` | $1.39 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/truth-social-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=truth_social_en_all>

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
| `external_url` | Personal website link filled in on the account profile. |
| `location` | Location description passed through as is; the format varies by platform. |
| `follower_count` | Followers. null means not disclosed, not 0. |
| `following_count` | Accounts followed. null means not disclosed, not 0. |
| `post_count` | Total posts. null means not disclosed, not 0. |
| `is_verified` | Whether the platform verified the account. null means it cannot be determined. |
| `is_private` | Whether the account is set to private. |
| `avatar_url` | Avatar image link. |
| `header_url` | Profile header image. |
| `created_at` | Creation time, same format as posted_at. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

In this test `location` was empty. Not every record has a value for it.

All parameters and fields: <https://everyinfra.com/en/truth-social-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=truth_social_en_fields_profile>

#### `user_posts` (user content)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `reply_count` | Replies, usually replies to a comment. null means not disclosed. |
| `repost_count` | Reposts (as distinct from quote posts). null means not disclosed. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_name` | Author's display name. |
| `author_id` | Author's unique ID on the platform. |
| `author_follower_count` | Author's follower count. null means not disclosed. |
| `author_verified` | Whether the author is verified. |
| `is_reply` | Whether this post is a reply. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `media` | Attached media. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `language` | Content language code (for example zh, en) as judged by the platform; it can be wrong. |

All parameters and fields: <https://everyinfra.com/en/truth-social-api/user_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=truth_social_en_fields_user_posts>

#### `post` (post details)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `language` | Content language code (for example zh, en) as judged by the platform; it can be wrong. |
| `reply_count` | Replies, usually replies to a comment. null means not disclosed. |
| `repost_count` | Reposts (as distinct from quote posts). null means not disclosed. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_name` | Author's display name. |
| `author_id` | Author's unique ID on the platform. |
| `author_follower_count` | Author's follower count. null means not disclosed. |
| `author_verified` | Whether the author is verified. |
| `is_reply` | Whether this post is a reply. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/truth-social-api/post?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=truth_social_en_fields_post>

#### `trending` (trending list)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `language` | Content language code (for example zh, en) as judged by the platform; it can be wrong. |
| `reply_count` | Replies, usually replies to a comment. null means not disclosed. |
| `repost_count` | Reposts (as distinct from quote posts). null means not disclosed. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_name` | Author's display name. |
| `author_id` | Author's unique ID on the platform. |
| `author_follower_count` | Author's follower count. null means not disclosed. |
| `author_verified` | Whether the author is verified. |
| `is_reply` | Whether this post is a reply. |
| `is_repost` | Whether this post is a repost (ReTruth). |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `media` | Attached media. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/truth-social-api/trending?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=truth_social_en_fields_trending>

### Tested

Before release, we ran the 4 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py profile realDonaldTrump` | 2026-12-06 09:43 | 1 | $0.001389 |
| `python main.py posts realDonaldTrump --out posts.csv` | 2026-12-06 09:43 | 20 | $0.001389 |
| `python main.py post "<post url>" --out post.json` | 2026-12-06 09:44 | 1 | $0.001389 |
| `python main.py trending --out trending.csv` | 2026-12-06 09:44 | 20 | $0.001389 |

## 中文

本仓库用 Python 或 curl 读 Truth Social 公开数据：读账号资料、账号的帖子、单条帖子和热门帖子。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 4 个接口每千次 $1.39，失败不收费。这个平台全部 5 个接口：<https://everyinfra.com/truth-social-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=truth_social_zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/truth-social
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py profile realDonaldTrump
python main.py posts realDonaldTrump --out posts.csv
python main.py post "<帖子链接>" --out post.json
python main.py trending --out trending.csv
```

- `profile` 和 `posts` 传账号短名（可带 @）。
- `post` 传带 @作者 路径的完整帖子链接，用 `posts` 结果里的 `url`。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=truth_social_zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"truth_social","action":"profile","params":{"username":"realDonaldTrump"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`user_posts`、`post`、`trending` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 主页或对象详情 | `profile` | $1.39 |
| 用户内容 | `user_posts` | $1.39 |
| 单条内容 | `post` | $1.39 |
| 热榜 | `trending` | $1.39 |

- 按调用次数计费，每次约 $0.0014。失败、参数错误和鉴权失败不收费，空结果也不收费。
- `user_posts` 按要的条数计费，每 20 条算一次调用，没返回数据的部分不收费。
- `trending` 按要的条数计费，每 20 条算一次调用，没返回数据的部分不收费。

### 全部接口和价格

这个平台线上共 5 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 主页或对象详情 | `profile` | $1.39 |
| 用户内容 | `user_posts` | $1.39 |
| 回复列表 | `replies` | $1.39 |
| 单条内容 | `post` | $1.39 |
| 热榜 | `trending` | $1.39 |

每个接口的参数和返回字段：<https://everyinfra.com/truth-social-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=truth_social_zh_all>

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
| `external_url` | 账号资料里填写的个人网站链接。 |
| `location` | 地理位置描述，原文透传，格式随平台而异。 |
| `follower_count` | 粉丝数。 |
| `following_count` | 关注数。 |
| `post_count` | 发布内容总数。 |
| `is_verified` | 是否为平台认证账号（蓝V等）。 |
| `is_private` | 账号是否设为私密。 |
| `avatar_url` | 头像图片链接。 |
| `header_url` | 主页头图。 |
| `created_at` | 创建时间，格式同 posted_at。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

这次实测里 `location` 是空的，不是每条记录都有。

完整参数和字段：<https://everyinfra.com/truth-social-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=truth_social_zh_fields_profile>

#### `user_posts`（用户内容）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `reply_count` | 回复数，通常用于评论的子回复。 |
| `repost_count` | 转发数（区别于引用转发）。 |
| `like_count` | 点赞数。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_id` | 作者在原平台的唯一 ID。 |
| `author_follower_count` | 作者粉丝数。 |
| `author_verified` | 作者是否已认证。 |
| `is_reply` | 该条是否为回复。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `media` | 附带的媒体内容。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `language` | 内容语言代码（如 zh、en），由平台判定，可能不准。 |

完整参数和字段：<https://everyinfra.com/truth-social-api/user_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=truth_social_zh_fields_user_posts>

#### `post`（单条内容）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `language` | 内容语言代码（如 zh、en），由平台判定，可能不准。 |
| `reply_count` | 回复数，通常用于评论的子回复。 |
| `repost_count` | 转发数（区别于引用转发）。 |
| `like_count` | 点赞数。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_id` | 作者在原平台的唯一 ID。 |
| `author_follower_count` | 作者粉丝数。 |
| `author_verified` | 作者是否已认证。 |
| `is_reply` | 该条是否为回复。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/truth-social-api/post?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=truth_social_zh_fields_post>

#### `trending`（热榜）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `language` | 内容语言代码（如 zh、en），由平台判定，可能不准。 |
| `reply_count` | 回复数，通常用于评论的子回复。 |
| `repost_count` | 转发数（区别于引用转发）。 |
| `like_count` | 点赞数。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_id` | 作者在原平台的唯一 ID。 |
| `author_follower_count` | 作者粉丝数。 |
| `author_verified` | 作者是否已认证。 |
| `is_reply` | 该条是否为回复。 |
| `is_repost` | 该条是否为转发（ReTruth）。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `media` | 附带的媒体内容。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/truth-social-api/trending?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=truth_social_zh_fields_trending>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 4 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py profile realDonaldTrump` | 2026-12-06 09:43 | 1 | $0.001389 |
| `python main.py posts realDonaldTrump --out posts.csv` | 2026-12-06 09:43 | 20 | $0.001389 |
| `python main.py post "<帖子链接>" --out post.json` | 2026-12-06 09:44 | 1 | $0.001389 |
| `python main.py trending --out trending.csv` | 2026-12-06 09:44 | 20 | $0.001389 |

`profile` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "follower_count": 13218300,
  "following_count": 67,
  "post_count": 38665
}
```
