# Tumblr API

[English](#english) · [中文](#中文)

## English

This repo reads public Tumblr data with Python or curl. You can read the posts under a tag, a blog's profile, and the blog's posts. You need one EveryInfra API key and no platform account or cookie. These 3 capabilities cost $1.39 to $12.79 per 1,000 calls, and failed calls are not charged. All 4 capabilities: <https://everyinfra.com/en/tumblr-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=tumblr_en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/tumblr
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py tag photography --out tag.csv
python main.py blog "<blog name>"
python main.py posts "<blog name>" --out posts.csv
```

- For `blog` and `posts`, pass a blog name or name.tumblr.com, the `author_username` from a `tag` result; not a full https:// link.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=tumblr_en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"tumblr","action":"tag","params":{"tag":"photography"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `profile` and `user_posts` are in [examples/curl.sh](examples/curl.sh).

### Price

| `action` | Per 1,000 calls |
|---|---|
| `tag` | $12.79 |
| `profile` | $1.39 |
| `user_posts` | $12.79 |

- Billing is per call, about $0.0014 to $0.0128 each. Failed calls, parameter errors and authentication failures are not charged, and neither are empty results.
- `tag` is billed by the rows you ask for: every 20 rows count as one call, and blocks that come back with no rows are not charged.
- `user_posts` is billed by the rows you ask for: every 20 rows count as one call, and blocks that come back with no rows are not charged.

### All endpoints and prices

4 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Search | `search` | $36.00 |
| Tag | `tag` | $12.79 |
| Posts by user | `user_posts` | $12.79 |
| Details | `profile` | $1.39 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/tumblr-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=tumblr_en_all>

### Fields

These are the fields that the 3 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `tag` (tag)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `post_type` | Content type: text, photo, quote, link, audio, video and so on. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_name` | Author's display name. |
| `author_url` | Link to the author's profile on the platform. |
| `note_count` | Total interactions (notes): likes, reblogs and replies counted together; **they cannot be separated**. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `tags` | Array of tags. |

All parameters and fields: <https://everyinfra.com/en/tumblr-api/tag?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=tumblr_en_fields_tag>

#### `profile` (profile or object details)

| Field | Meaning |
|---|---|
| `username` | Username (@handle). |
| `display_name` | Display name; can differ from username. |
| `bio` | Profile bio written by the account; may contain line breaks and emoji. |
| `url` | Link to the record on the platform. |
| `latest_post_at` | Time of the latest post. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

In this test `display_name` was empty. Not every record has a value for it.

All parameters and fields: <https://everyinfra.com/en/tumblr-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=tumblr_en_fields_profile>

#### `user_posts` (user content)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `post_type` | Content type: text, photo, quote, link, audio, video and so on. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_name` | Author's display name. |
| `author_url` | Link to the author's profile on the platform. |
| `note_count` | Total interactions (notes): likes, reblogs and replies counted together; **they cannot be separated**. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `tags` | Array of tags. |

In this test `author_name` was empty. Not every record has a value for it.

All parameters and fields: <https://everyinfra.com/en/tumblr-api/user_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=tumblr_en_fields_user_posts>

### Tested

Before release, we ran the 3 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py tag photography --out tag.csv` | 2026-12-06 09:36 | 20 | $0.012792 |
| `python main.py blog "<blog name>"` | 2026-12-06 09:36 | 1 | $0.001389 |
| `python main.py posts "<blog name>" --out posts.csv` | 2026-12-06 09:36 | 20 | $0.012792 |

## 中文

本仓库用 Python 或 curl 读 Tumblr 公开数据：读标签下的帖子、博客资料和博客的帖子。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 3 个接口每千次 $1.39 到 $12.79，失败不收费。这个平台全部 4 个接口：<https://everyinfra.com/tumblr-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=tumblr_zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/tumblr
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py tag photography --out tag.csv
python main.py blog "<博客短名>"
python main.py posts "<博客短名>" --out posts.csv
```

- `blog` 和 `posts` 传博客短名或 name.tumblr.com，用 `tag` 结果里的 `author_username`；不传带 https:// 的完整链接。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=tumblr_zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"tumblr","action":"tag","params":{"tag":"photography"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`profile`、`user_posts` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 标签内容 | `tag` | $12.79 |
| 主页或对象详情 | `profile` | $1.39 |
| 用户内容 | `user_posts` | $12.79 |

- 按调用次数计费，每次约 $0.0014 到 $0.0128。失败、参数错误和鉴权失败不收费，空结果也不收费。
- `tag` 按要的条数计费，每 20 条算一次调用，没返回数据的部分不收费。
- `user_posts` 按要的条数计费，每 20 条算一次调用，没返回数据的部分不收费。

### 全部接口和价格

这个平台线上共 4 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $36.00 |
| 标签内容 | `tag` | $12.79 |
| 用户内容 | `user_posts` | $12.79 |
| 主页或对象详情 | `profile` | $1.39 |

每个接口的参数和返回字段：<https://everyinfra.com/tumblr-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=tumblr_zh_all>

### 返回字段

下面是这 3 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `tag`（标签内容）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `post_type` | 内容类型：text 文字、photo 图片、quote 引语、link 链接、audio 音频、video 视频等；部分请求里文字帖写作 regular（Tumblr 旧接口对文字帖的叫法）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_url` | 作者在原平台的主页链接。 |
| `note_count` | 互动总数（notes）：点赞、转博和回复合在一起计，**拆不开**。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `tags` | 标签数组。 |

完整参数和字段：<https://everyinfra.com/tumblr-api/tag?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=tumblr_zh_fields_tag>

#### `profile`（主页或对象详情）

| 字段 | 含义 |
|---|---|
| `username` | 用户名（@handle）。 |
| `display_name` | 显示名，可能与 username 不同。 |
| `bio` | 个人简介，账号自己填写的文本。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `latest_post_at` | 最近一次发布时间。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

这次实测里 `display_name` 是空的，不是每条记录都有。

完整参数和字段：<https://everyinfra.com/tumblr-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=tumblr_zh_fields_profile>

#### `user_posts`（用户内容）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `post_type` | 内容类型：text 文字、photo 图片、quote 引语、link 链接、audio 音频、video 视频等；部分请求里文字帖写作 regular（Tumblr 旧接口对文字帖的叫法）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_url` | 作者在原平台的主页链接。 |
| `note_count` | 互动总数（notes）：点赞、转博和回复合在一起计，**拆不开**。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `tags` | 标签数组。 |

这次实测里 `author_name` 是空的，不是每条记录都有。

完整参数和字段：<https://everyinfra.com/tumblr-api/user_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=tumblr_zh_fields_user_posts>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 3 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py tag photography --out tag.csv` | 2026-12-06 09:36 | 20 | $0.012792 |
| `python main.py blog "<博客短名>"` | 2026-12-06 09:36 | 1 | $0.001389 |
| `python main.py posts "<博客短名>" --out posts.csv` | 2026-12-06 09:36 | 20 | $0.012792 |

`profile` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{}
```
