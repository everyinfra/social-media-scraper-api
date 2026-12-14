# Substack API

[English](#english) · [中文](#中文)

## English

This repo reads public Substack data with Python or curl. You can search newsletters by keyword and read a newsletter's profile, its posts, one post, and its comments. You need one EveryInfra API key and no platform account or cookie. These 5 capabilities cost $1.39 per 1,000 calls, and failed calls are not charged. All 7 capabilities: <https://everyinfra.com/en/substack-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=substack_en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/substack
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search technology --out newsletters.csv
python main.py newsletter https://astralcodexten.substack.com
python main.py posts https://astralcodexten.substack.com --out posts.csv
python main.py post "<post url>" --out post.json
python main.py comments "<post url>" --out comments.csv
```

- For `newsletter` and `posts`, pass the newsletter's home link (*.substack.com). For `post` and `comments`, pass a /p/ post link. The `url` from a `posts` result works.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=substack_en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"substack","action":"search","params":{"keyword":"technology"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `publication`, `publication_posts`, `post`, and `comments` are in [examples/curl.sh](examples/curl.sh).

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $1.39 |
| `publication` | $1.39 |
| `publication_posts` | $1.39 |
| `post` | $1.39 |
| `comments` | $1.39 |

- Billing is per call, about $0.0014 each. Failed calls, parameter errors and authentication failures are not charged, and neither are empty results.
- Prices for the other 2 Substack capabilities are on the platform page: <https://everyinfra.com/en/substack-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=substack_en_pricing>

### All endpoints and prices

7 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Search | `search` | $1.39 |
| Publication | `publication` | $1.39 |
| Publication posts | `publication_posts` | $1.39 |
| Post details | `post` | $1.39 |
| Comments | `comments` | $1.39 |
| Details | `profile` | $1.39 |
| Notes | `notes` | $1.39 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/substack-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=substack_en_all>

### Fields

These are the fields that the 5 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `handle` | User handle. |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `url` | Link to the record on the platform. |
| `bio` | Profile bio written by the account; may contain line breaks and emoji. |
| `language` | Content language code (for example zh, en) as judged by the platform; it can be wrong. |
| `payments_enabled` | Whether the publication has paid subscriptions enabled. |
| `avatar_url` | Avatar image link. |
| `cover_url` | Cover image. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `author_name` | Author's display name. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `custom_domain` | Custom domain. |

All parameters and fields: <https://everyinfra.com/en/substack-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=substack_en_fields_search>

#### `publication` (publication)

| Field | Meaning |
|---|---|
| `handle` | User handle. |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `url` | Link to the record on the platform. |
| `custom_domain` | Custom domain. |
| `bio` | Profile bio written by the account; may contain line breaks and emoji. |
| `language` | Content language code (for example zh, en) as judged by the platform; it can be wrong. |
| `payments_enabled` | Whether the publication has paid subscriptions enabled. |
| `avatar_url` | Avatar image link. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/substack-api/publication?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=substack_en_fields_publication>

#### `publication_posts` (publication posts)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `subtitle` | Subtitle. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `author_name` | Author's display name. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `publication_name` | Publication (newsletter) name. |
| `publication_url` | Publication link. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `repost_count` | Reposts (as distinct from quote posts). null means not disclosed. |
| `word_count` | Word count of the body text. |
| `post_type` | Content type (newsletter/podcast/thread, etc.). |
| `audience` | Audience scope (everyone/paid, etc.). |
| `is_paid` | Whether the content is paid. |
| `image_url` | Image link. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `updated_at` | Update time. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/substack-api/publication_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=substack_en_fields_publication_posts>

#### `post` (post details)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `subtitle` | Subtitle. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `author_name` | Author's display name. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `publication_name` | Publication (newsletter) name. |
| `publication_url` | Publication link. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `repost_count` | Reposts (as distinct from quote posts). null means not disclosed. |
| `word_count` | Word count of the body text. |
| `post_type` | Content type (newsletter/podcast/thread, etc.). |
| `audience` | Audience scope (everyone/paid, etc.). |
| `is_paid` | Whether the content is paid. |
| `image_url` | Image link. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `updated_at` | Update time. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/substack-api/post?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=substack_en_fields_post>

#### `comments` (comments)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `author_name` | Author's display name. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `is_reply` | Whether it is a reply (for Notes). |
| `is_pinned` | Whether it is pinned. |
| `is_author` | Whether the commenter is the author of the post. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `reply_to_id` | ID of the content being replied to. |

All parameters and fields: <https://everyinfra.com/en/substack-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=substack_en_fields_comments>

### Tested

Before release, we ran the 5 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search technology --out newsletters.csv` | 2026-11-29 19:15 | 10 | $0.001389 |
| `python main.py newsletter https://astralcodexten.substack.com` | 2026-11-29 19:15 | 1 | $0.001389 |
| `python main.py posts https://astralcodexten.substack.com --out posts.csv` | 2026-11-29 19:15 | 10 | $0.001389 |
| `python main.py post "<post url>" --out post.json` | 2026-11-29 19:15 | 1 | $0.001389 |
| `python main.py comments "<post url>" --out comments.csv` | 2026-11-29 19:16 | 20 | $0.001389 |

## 中文

本仓库用 Python 或 curl 读 Substack 公开数据：按关键词搜专栏，读专栏资料、文章列表、单篇文章和评论。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 5 个接口每千次 $1.39，失败不收费。这个平台全部 7 个接口：<https://everyinfra.com/substack-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=substack_zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/substack
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search technology --out newsletters.csv
python main.py newsletter https://astralcodexten.substack.com
python main.py posts https://astralcodexten.substack.com --out posts.csv
python main.py post "<文章链接>" --out post.json
python main.py comments "<文章链接>" --out comments.csv
```

- `newsletter` 和 `posts` 传专栏主页链接（*.substack.com）；`post` 和 `comments` 传 /p/ 开头的文章链接，可用 `posts` 结果里的 `url`。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=substack_zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"substack","action":"search","params":{"keyword":"technology"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`publication`、`publication_posts`、`post`、`comments` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $1.39 |
| 出版物或专栏 | `publication` | $1.39 |
| 出版物文章 | `publication_posts` | $1.39 |
| 单条内容 | `post` | $1.39 |
| 评论 | `comments` | $1.39 |

- 按调用次数计费，每次约 $0.0014。失败、参数错误和鉴权失败不收费，空结果也不收费。

### 全部接口和价格

这个平台线上共 7 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $1.39 |
| 出版物或专栏 | `publication` | $1.39 |
| 出版物文章 | `publication_posts` | $1.39 |
| 单条内容 | `post` | $1.39 |
| 评论 | `comments` | $1.39 |
| 主页或对象详情 | `profile` | $1.39 |
| 文章与笔记列表 | `notes` | $1.39 |

每个接口的参数和返回字段：<https://everyinfra.com/substack-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=substack_zh_all>

### 返回字段

下面是这 5 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `handle` | 用户短名。 |
| `name` | 名称。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `bio` | 个人简介，账号自己填写的文本。 |
| `language` | 内容语言代码（如 zh、en），由平台判定，可能不准。 |
| `payments_enabled` | 该出版物是否开通了付费订阅。 |
| `avatar_url` | 头像图片链接。 |
| `cover_url` | 封面图。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `custom_domain` | 自定义域名，配了说明作者有意长期经营。 |

完整参数和字段：<https://everyinfra.com/substack-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=substack_zh_fields_search>

#### `publication`（出版物或专栏）

| 字段 | 含义 |
|---|---|
| `handle` | 用户短名。 |
| `name` | 名称。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `custom_domain` | 自定义域名，配了说明作者有意长期经营。 |
| `bio` | 个人简介，账号自己填写的文本。 |
| `language` | 内容语言代码（如 zh、en），由平台判定，可能不准。 |
| `payments_enabled` | 该出版物是否开通了付费订阅。 |
| `avatar_url` | 头像图片链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/substack-api/publication?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=substack_zh_fields_publication>

#### `publication_posts`（出版物文章）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `subtitle` | 副标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `publication_name` | 出版物（Newsletter）名称。 |
| `publication_url` | 出版物链接。 |
| `like_count` | 点赞数。 |
| `comment_count` | 评论数。 |
| `repost_count` | 转发数（区别于引用转发）。 |
| `word_count` | 正文字数。 |
| `post_type` | 内容类型（newsletter/podcast/thread 等）。 |
| `audience` | 受众范围（everyone/paid 等）。 |
| `is_paid` | 是否为付费内容。 |
| `image_url` | 图片链接。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `updated_at` | 更新时间。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/substack-api/publication_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=substack_zh_fields_publication_posts>

#### `post`（单条内容）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `subtitle` | 副标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `publication_name` | 出版物（Newsletter）名称。 |
| `publication_url` | 出版物链接。 |
| `like_count` | 点赞数。 |
| `comment_count` | 评论数。 |
| `repost_count` | 转发数（区别于引用转发）。 |
| `word_count` | 正文字数。 |
| `post_type` | 内容类型（newsletter/podcast/thread 等）。 |
| `audience` | 受众范围（everyone/paid 等）。 |
| `is_paid` | 是否为付费内容。 |
| `image_url` | 图片链接。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `updated_at` | 更新时间。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/substack-api/post?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=substack_zh_fields_post>

#### `comments`（评论）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `like_count` | 点赞数。 |
| `is_reply` | 是否为回复（Notes 场景）。 |
| `is_pinned` | 是否置顶。 |
| `is_author` | 评论者是否为文章作者本人。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `reply_to_id` | 被回复内容的 ID。 |

完整参数和字段：<https://everyinfra.com/substack-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=substack_zh_fields_comments>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 5 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search technology --out newsletters.csv` | 2026-11-29 19:15 | 10 | $0.001389 |
| `python main.py newsletter https://astralcodexten.substack.com` | 2026-11-29 19:15 | 1 | $0.001389 |
| `python main.py posts https://astralcodexten.substack.com --out posts.csv` | 2026-11-29 19:15 | 10 | $0.001389 |
| `python main.py post "<文章链接>" --out post.json` | 2026-11-29 19:15 | 1 | $0.001389 |
| `python main.py comments "<文章链接>" --out comments.csv` | 2026-11-29 19:16 | 20 | $0.001389 |

`post` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": 225306079,
  "title": "Open Thread 460",
  "like_count": 65,
  "comment_count": 510,
  "repost_count": 5,
  "word_count": 108,
  "posted_at": "2026-11-17T06:30:03.490000+00:00",
  "updated_at": "2026-11-17T06:30:08.378000+00:00"
}
```
