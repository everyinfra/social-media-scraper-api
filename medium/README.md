# Medium API

[English](#english) · [中文](#中文)

## English

This repo reads public Medium data with Python or curl. You can read the articles under a tag, an author's articles, and a publication's articles. You need one EveryInfra API key and no platform account or cookie. These 3 capabilities cost $1.39 per 1,000 calls, and failed calls are not charged. All 3 capabilities: <https://everyinfra.com/en/medium-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=medium_en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/medium
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py tag programming --out tag.csv
python main.py author medium --out author.csv
python main.py publication better-programming --out publication.csv
```

- For `tag`, pass a tag slug (for example machine-learning); it is not a full-text search. For `author`, pass the author's handle or profile link. For `publication`, pass the publication's slug or link.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=medium_en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"medium","action":"tag","params":{"tag":"programming"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `user_posts` and `publication` are in [examples/curl.sh](examples/curl.sh).

### Price

| `action` | Per 1,000 calls |
|---|---|
| `tag` | $1.39 |
| `user_posts` | $1.39 |
| `publication` | $1.39 |

- Billing is per call, about $0.0014 each. Failed calls, parameter errors and authentication failures are not charged, and neither are empty results.

### All endpoints and prices

3 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Tag | `tag` | $1.39 |
| Posts by user | `user_posts` | $1.39 |
| Publication | `publication` | $1.39 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/medium-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=medium_en_all>

### Fields

These are the fields that the 3 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `tag` (tag)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `author_name` | Author's display name. |
| `author_url` | Link to the author's profile on the platform. |
| `is_members_only` | Whether the article is for members only. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `image_url` | Image link. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `tags` | Array of tags. |

In this test `author_url` was empty. Not every record has a value for it.

All parameters and fields: <https://everyinfra.com/en/medium-api/tag?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=medium_en_fields_tag>

#### `user_posts` (user content)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `author_name` | Author's display name. |
| `author_url` | Link to the author's profile on the platform. |
| `is_members_only` | Whether the article is for members only. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `image_url` | Image link. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `tags` | Array of tags. |

In this test `author_url` was empty. Not every record has a value for it.

All parameters and fields: <https://everyinfra.com/en/medium-api/user_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=medium_en_fields_user_posts>

#### `publication` (publication)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `author_name` | Author's display name. |
| `author_url` | Link to the author's profile on the platform. |
| `is_members_only` | Whether the article is for members only. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `image_url` | Image link. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `tags` | Array of tags. |

In this test `author_url` was empty. Not every record has a value for it.

All parameters and fields: <https://everyinfra.com/en/medium-api/publication?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=medium_en_fields_publication>

### Tested

Before release, we ran the 3 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py tag programming --out tag.csv` | 2026-11-29 19:10 | 9 | $0.001389 |
| `python main.py author medium --out author.csv` | 2026-11-29 19:11 | 10 | $0.001389 |
| `python main.py publication better-programming --out publication.csv` | 2026-11-29 19:11 | 10 | $0.001389 |

## 中文

本仓库用 Python 或 curl 读 Medium 公开数据：读某个标签下的文章、作者的文章列表和刊物的文章列表。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 3 个接口每千次 $1.39，失败不收费。这个平台全部 3 个接口：<https://everyinfra.com/medium-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=medium_zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/medium
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py tag programming --out tag.csv
python main.py author medium --out author.csv
python main.py publication better-programming --out publication.csv
```

- `tag` 传标签短名（如 machine-learning），不是全文搜索；`author` 传作者 handle 或主页链接；`publication` 传刊物短名或刊物链接。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=medium_zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"medium","action":"tag","params":{"tag":"programming"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`user_posts`、`publication` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 标签内容 | `tag` | $1.39 |
| 用户内容 | `user_posts` | $1.39 |
| 出版物或专栏 | `publication` | $1.39 |

- 按调用次数计费，每次约 $0.0014。失败、参数错误和鉴权失败不收费，空结果也不收费。

### 全部接口和价格

这个平台线上共 3 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 标签内容 | `tag` | $1.39 |
| 用户内容 | `user_posts` | $1.39 |
| 出版物或专栏 | `publication` | $1.39 |

每个接口的参数和返回字段：<https://everyinfra.com/medium-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=medium_zh_all>

### 返回字段

下面是这 3 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `tag`（标签内容）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_url` | 作者在原平台的主页链接。 |
| `is_members_only` | 是否为会员专享文章。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `image_url` | 图片链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `tags` | 标签数组。 |

这次实测里 `author_url` 是空的，不是每条记录都有。

完整参数和字段：<https://everyinfra.com/medium-api/tag?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=medium_zh_fields_tag>

#### `user_posts`（用户内容）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_url` | 作者在原平台的主页链接。 |
| `is_members_only` | 是否为会员专享文章。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `image_url` | 图片链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `tags` | 标签数组。 |

这次实测里 `author_url` 是空的，不是每条记录都有。

完整参数和字段：<https://everyinfra.com/medium-api/user_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=medium_zh_fields_user_posts>

#### `publication`（出版物或专栏）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_url` | 作者在原平台的主页链接。 |
| `is_members_only` | 是否为会员专享文章。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `image_url` | 图片链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `tags` | 标签数组。 |

这次实测里 `author_url` 是空的，不是每条记录都有。

完整参数和字段：<https://everyinfra.com/medium-api/publication?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=medium_zh_fields_publication>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 3 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py tag programming --out tag.csv` | 2026-11-29 19:10 | 9 | $0.001389 |
| `python main.py author medium --out author.csv` | 2026-11-29 19:11 | 10 | $0.001389 |
| `python main.py publication better-programming --out publication.csv` | 2026-11-29 19:11 | 10 | $0.001389 |

`tag` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "8a4aeb29a293",
  "title": "LLM-Guided Program Search: FunSearch, AlphaEvolve, and the “AI Scientist”",
  "text": "Day 87 of an ongoing daily series on advanced machine learni…",
  "posted_at": "2026-11-29T00:00:00+00:00",
  "tags": "technology;programming;machine-learning;self-improvement;artificial-intelligence"
}
```
