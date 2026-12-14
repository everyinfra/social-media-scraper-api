# Mastodon API

[English](#english) · [中文](#中文)

## English

This repo reads public Mastodon data with Python or curl. You can read an account's profile and posts, the posts under a hashtag, and an instance's trending posts. You need one EveryInfra API key and no platform account or cookie. These 4 capabilities cost $1.39 per 1,000 calls, and failed calls are not charged. All 5 capabilities: <https://everyinfra.com/en/mastodon-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=mastodon_en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/mastodon
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py profile Gargron
python main.py posts Gargron --out posts.csv
python main.py hashtag photography --out hashtag.csv
python main.py trending --out trending.csv
```

- For `profile` and `posts`, pass a username or a full user@instance handle; a bare username is looked up on mastodon.social.
- `hashtag` and `trending` read one instance, mastodon.social by default; use `--instance` for another.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=mastodon_en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"mastodon","action":"profile","params":{"username":"Gargron"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `user_posts`, `hashtag`, and `trending` are in [examples/curl.sh](examples/curl.sh).

### Price

| `action` | Per 1,000 calls |
|---|---|
| `profile` | $1.39 |
| `user_posts` | $1.39 |
| `hashtag` | $1.39 |
| `trending` | $1.39 |

- Billing is per call, about $0.0014 each. Failed calls, parameter errors and authentication failures are not charged, and neither are empty results.
- `user_posts` is billed by the rows you ask for: every 20 rows count as one call, and blocks that come back with no rows are not charged.
- `hashtag` is billed by the rows you ask for: every 20 rows count as one call, and blocks that come back with no rows are not charged.
- `trending` is billed by the rows you ask for: every 20 rows count as one call, and blocks that come back with no rows are not charged.

### All endpoints and prices

5 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Posts by user | `user_posts` | $1.39 |
| Details | `profile` | $1.39 |
| Hashtag | `hashtag` | $1.39 |
| Trending | `trending` | $1.39 |
| Timeline | `timeline` | $1.39 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/mastodon-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=mastodon_en_all>

### Fields

These are the fields that the 4 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `profile` (profile or object details)

| Field | Meaning |
|---|---|
| `username` | Username (@handle). |
| `display_name` | Display name; can differ from username. |
| `handle` | Full account identifier in the form @user@instance. |
| `instance` | Domain of the instance it belongs to. |
| `url` | Link to the record on the platform. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/mastodon-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=mastodon_en_fields_profile>

#### `user_posts` (user content)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `author_name` | Author's display name. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `instance` | Domain of the instance it belongs to. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `reblog_count` | Number of reblogs. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `language` | Content language code (for example zh, en) as judged by the platform; it can be wrong. |

All parameters and fields: <https://everyinfra.com/en/mastodon-api/user_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=mastodon_en_fields_user_posts>

#### `hashtag` (topic content)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `author_name` | Author's display name. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_url` | Link to the author's profile on the platform. |
| `instance` | Domain of the instance it belongs to. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `reblog_count` | Number of reblogs. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `language` | Content language code (for example zh, en) as judged by the platform; it can be wrong. |
| `is_reblog` | Whether it is a reblog (Mastodon's repost). |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `media_urls` | Array of links to the media files (images, videos) attached to the post; absent when it has none. |
| `hashtags` | Hashtags in the text, in order of appearance; absent when there are none. |

All parameters and fields: <https://everyinfra.com/en/mastodon-api/hashtag?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=mastodon_en_fields_hashtag>

#### `trending` (trending list)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `author_name` | Author's display name. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `instance` | Domain of the instance it belongs to. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `reblog_count` | Number of reblogs. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `language` | Content language code (for example zh, en) as judged by the platform; it can be wrong. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `media_urls` | Array of links to the media files (images, videos) attached to the post; absent when it has none. |
| `hashtags` | Hashtags in the text, in order of appearance; absent when there are none. |

All parameters and fields: <https://everyinfra.com/en/mastodon-api/trending?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=mastodon_en_fields_trending>

### Tested

Before release, we ran the 4 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py profile Gargron` | 2026-12-06 09:42 | 1 | $0.001389 |
| `python main.py posts Gargron --out posts.csv` | 2026-12-06 09:42 | 20 | $0.001389 |
| `python main.py hashtag photography --out hashtag.csv` | 2026-12-06 09:43 | 20 | $0.001389 |
| `python main.py trending --out trending.csv` | 2026-12-06 09:43 | 20 | $0.001389 |

## 中文

本仓库用 Python 或 curl 读 Mastodon 公开数据：读账号资料、账号的嘟文、话题标签下的嘟文和实例热门。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 4 个接口每千次 $1.39，失败不收费。这个平台全部 5 个接口：<https://everyinfra.com/mastodon-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=mastodon_zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/mastodon
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py profile Gargron
python main.py posts Gargron --out posts.csv
python main.py hashtag photography --out hashtag.csv
python main.py trending --out trending.csv
```

- `profile` 和 `posts` 传账号名或 user@instance 形式的完整账号；只写短名时默认在 mastodon.social 上找。
- `hashtag` 和 `trending` 读的是一个实例上的内容，默认 mastodon.social，换实例用 `--instance`。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=mastodon_zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"mastodon","action":"profile","params":{"username":"Gargron"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`user_posts`、`hashtag`、`trending` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 主页或对象详情 | `profile` | $1.39 |
| 用户内容 | `user_posts` | $1.39 |
| 话题内容 | `hashtag` | $1.39 |
| 热榜 | `trending` | $1.39 |

- 按调用次数计费，每次约 $0.0014。失败、参数错误和鉴权失败不收费，空结果也不收费。
- `user_posts` 按要的条数计费，每 20 条算一次调用，没返回数据的部分不收费。
- `hashtag` 按要的条数计费，每 20 条算一次调用，没返回数据的部分不收费。
- `trending` 按要的条数计费，每 20 条算一次调用，没返回数据的部分不收费。

### 全部接口和价格

这个平台线上共 5 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 用户内容 | `user_posts` | $1.39 |
| 主页或对象详情 | `profile` | $1.39 |
| 话题内容 | `hashtag` | $1.39 |
| 热榜 | `trending` | $1.39 |
| 时间线 | `timeline` | $1.39 |

每个接口的参数和返回字段：<https://everyinfra.com/mastodon-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=mastodon_zh_all>

### 返回字段

下面是这 4 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `profile`（主页或对象详情）

| 字段 | 含义 |
|---|---|
| `username` | 用户名（@handle）。 |
| `display_name` | 显示名，可能与 username 不同。 |
| `handle` | 完整账号标识，形如 @user@instance。 |
| `instance` | 所属实例域名。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/mastodon-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=mastodon_zh_fields_profile>

#### `user_posts`（用户内容）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `instance` | 所属实例域名。 |
| `like_count` | 点赞数。 |
| `reblog_count` | 转嘟数。 |
| `comment_count` | 评论数。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `language` | 内容语言代码（如 zh、en），由平台判定，可能不准。 |

完整参数和字段：<https://everyinfra.com/mastodon-api/user_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=mastodon_zh_fields_user_posts>

#### `hashtag`（话题内容）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_url` | 作者在原平台的主页链接。 |
| `instance` | 所属实例域名。 |
| `like_count` | 点赞数。 |
| `reblog_count` | 转嘟数。 |
| `comment_count` | 评论数。 |
| `language` | 内容语言代码（如 zh、en），由平台判定，可能不准。 |
| `is_reblog` | 是否为转嘟（Mastodon 的转发）。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `media_urls` | 嘟文附带的图片、视频等媒体文件链接数组；没有媒体时不出现这个字段。 |
| `hashtags` | 正文里的话题标签数组，按出现顺序；没有时不出现这个字段。 |

完整参数和字段：<https://everyinfra.com/mastodon-api/hashtag?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=mastodon_zh_fields_hashtag>

#### `trending`（热榜）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `instance` | 所属实例域名。 |
| `like_count` | 点赞数。 |
| `reblog_count` | 转嘟数。 |
| `comment_count` | 评论数。 |
| `language` | 内容语言代码（如 zh、en），由平台判定，可能不准。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `media_urls` | 嘟文附带的图片、视频等媒体文件链接数组；没有媒体时不出现这个字段。 |
| `hashtags` | 正文里的话题标签数组，按出现顺序；没有时不出现这个字段。 |

完整参数和字段：<https://everyinfra.com/mastodon-api/trending?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=mastodon_zh_fields_trending>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 4 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py profile Gargron` | 2026-12-06 09:42 | 1 | $0.001389 |
| `python main.py posts Gargron --out posts.csv` | 2026-12-06 09:42 | 20 | $0.001389 |
| `python main.py hashtag photography --out hashtag.csv` | 2026-12-06 09:43 | 20 | $0.001389 |
| `python main.py trending --out trending.csv` | 2026-12-06 09:43 | 20 | $0.001389 |

`profile` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{}
```
