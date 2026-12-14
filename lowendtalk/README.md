# LowEndTalk API

[English](#english) · [中文](#中文)

## English

This repo reads public LowEndTalk data with Python or curl. You can read the latest discussions and a category's discussions, plus a discussion's opening post and its comments. You need one EveryInfra API key and no platform account or cookie. These 4 capabilities cost $0.79 per 1,000 calls, and failed calls are not charged. All 4 capabilities: <https://everyinfra.com/en/lowendtalk-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lowendtalk_en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/lowendtalk
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py latest --out latest.csv
python main.py category offers --out offers.csv
python main.py thread "<discussion url>" --out thread.json
python main.py comments "<discussion url>" --out comments.csv
```

- For `category`, pass a category slug such as offers or general.
- For `thread` and `comments`, pass a link like https://lowendtalk.com/discussion/<id>, or just the id; the `url` from a list row works.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- `--pages N` follows `next_page_token` for N pages. Each page counts as one call.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lowendtalk_en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"lowendtalk","action":"latest_posts","params":{}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `category_posts`, `post_detail`, and `comments` are in [examples/curl.sh](examples/curl.sh).

### Price

| `action` | Per 1,000 calls |
|---|---|
| `latest_posts` | $0.79 |
| `category_posts` | $0.79 |
| `post_detail` | $0.79 |
| `comments` | $0.79 |

- Billing is per call, about $0.00079 each. Failed calls, parameter errors and authentication failures are not charged, and neither are empty results.
- Each page fetched with `--pages` counts as one call.

### All endpoints and prices

4 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Latest posts | `latest_posts` | $0.79 |
| Category posts | `category_posts` | $0.79 |
| Post details | `post_detail` | $0.79 |
| Comments | `comments` | $0.79 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/lowendtalk-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lowendtalk_en_all>

### Fields

These are the fields that the 4 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `latest_posts` (latest posts)

| Field | Meaning |
|---|---|
| `id` | Discussion number on list and `post_detail` rows; on `comments`, the reply's number. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | The opening post in full as plain text; on `comments`, the reply as plain text. |
| `text_html` | The same content as HTML, with its images and links. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `category` | Category name, such as Offers; sometimes absent on `post_detail`. |
| `rank` | Position of the row in this response, from 1. |
| `collected_at` | When this data was collected (ISO 8601, UTC). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/lowendtalk-api/latest_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lowendtalk_en_fields_latest_posts>

#### `category_posts` (category posts)

| Field | Meaning |
|---|---|
| `id` | Discussion number on list and `post_detail` rows; on `comments`, the reply's number. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | The opening post in full as plain text; on `comments`, the reply as plain text. |
| `text_html` | The same content as HTML, with its images and links. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `category` | Category name, such as Offers; sometimes absent on `post_detail`. |
| `rank` | Position of the row in this response, from 1. |
| `collected_at` | When this data was collected (ISO 8601, UTC). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/lowendtalk-api/category_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lowendtalk_en_fields_category_posts>

#### `post_detail` (post details)

| Field | Meaning |
|---|---|
| `id` | Discussion number on list and `post_detail` rows; on `comments`, the reply's number. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | The opening post in full as plain text; on `comments`, the reply as plain text. |
| `text_html` | The same content as HTML, with its images and links. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `collected_at` | When this data was collected (ISO 8601, UTC). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/lowendtalk-api/post_detail?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lowendtalk_en_fields_post_detail>

#### `comments` (comments)

| Field | Meaning |
|---|---|
| `id` | Discussion number on list and `post_detail` rows; on `comments`, the reply's number. |
| `post_id` | Number of the discussion this reply belongs to. |
| `post_url` | Link to the discussion this reply belongs to. |
| `text` | The opening post in full as plain text; on `comments`, the reply as plain text. |
| `text_html` | The same content as HTML, with its images and links. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `rank` | Position of the row in this response, from 1. |
| `collected_at` | When this data was collected (ISO 8601, UTC). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/lowendtalk-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lowendtalk_en_fields_comments>

### Tested

Before release, we ran the 4 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py latest --out latest.csv` | 2026-12-06 01:27 | 20 | $0.000792 |
| `python main.py category offers --out offers.csv` | 2026-12-06 01:27 | 20 | $0.000792 |
| `python main.py thread "<discussion url>" --out thread.json` | 2026-12-06 01:27 | 1 | $0.000792 |
| `python main.py comments "<discussion url>" --out comments.csv` | 2026-12-06 01:27 | 29 | $0.000792 |

## 中文

本仓库用 Python 或 curl 读 LowEndTalk 公开数据：读最新讨论和分类下的讨论，讨论正文和评论。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 4 个接口每千次 $0.79，失败不收费。这个平台全部 4 个接口：<https://everyinfra.com/lowendtalk-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lowendtalk_zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/lowendtalk
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py latest --out latest.csv
python main.py category offers --out offers.csv
python main.py thread "<讨论链接>" --out thread.json
python main.py comments "<讨论链接>" --out comments.csv
```

- `category` 传分类 slug，如 offers、general。
- `thread` 和 `comments` 传 https://lowendtalk.com/discussion/<编号> 形式的链接，也可以只传编号；可用列表结果里的 `url`。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- `--pages N` 按 `next_page_token` 翻页，每翻一页算一次调用。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lowendtalk_zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"lowendtalk","action":"latest_posts","params":{}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`category_posts`、`post_detail`、`comments` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 最新讨论 | `latest_posts` | $0.79 |
| 分类下的讨论 | `category_posts` | $0.79 |
| 内容详情 | `post_detail` | $0.79 |
| 评论 | `comments` | $0.79 |

- 按调用次数计费，每次约 $0.00079。失败、参数错误和鉴权失败不收费，空结果也不收费。
- `--pages` 翻的每一页算一次调用。

### 全部接口和价格

这个平台线上共 4 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 最新讨论 | `latest_posts` | $0.79 |
| 分类下的讨论 | `category_posts` | $0.79 |
| 内容详情 | `post_detail` | $0.79 |
| 评论 | `comments` | $0.79 |

每个接口的参数和返回字段：<https://everyinfra.com/lowendtalk-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lowendtalk_zh_all>

### 返回字段

下面是这 4 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `latest_posts`（最新讨论）

| 字段 | 含义 |
|---|---|
| `id` | 编号：讨论编号（latest_posts、category_posts、post_detail），或回复编号（comments），一串数字。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 首帖全文（latest_posts、category_posts、post_detail）或回复全文（comments）的纯文本。 |
| `text_html` | 同一段内容带格式的 HTML 原文，图片、链接都在里面。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `category` | 分类名，如 Offers；post_detail 有时没有这个字段。 |
| `rank` | 这一行在这一次结果里的位置，从 1 开始（latest_posts、category_posts、comments）。 |
| `collected_at` | 这条数据的抓取时刻（ISO 8601，UTC）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/lowendtalk-api/latest_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lowendtalk_zh_fields_latest_posts>

#### `category_posts`（分类下的讨论）

| 字段 | 含义 |
|---|---|
| `id` | 编号：讨论编号（latest_posts、category_posts、post_detail），或回复编号（comments），一串数字。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 首帖全文（latest_posts、category_posts、post_detail）或回复全文（comments）的纯文本。 |
| `text_html` | 同一段内容带格式的 HTML 原文，图片、链接都在里面。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `category` | 分类名，如 Offers；post_detail 有时没有这个字段。 |
| `rank` | 这一行在这一次结果里的位置，从 1 开始（latest_posts、category_posts、comments）。 |
| `collected_at` | 这条数据的抓取时刻（ISO 8601，UTC）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/lowendtalk-api/category_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lowendtalk_zh_fields_category_posts>

#### `post_detail`（内容详情）

| 字段 | 含义 |
|---|---|
| `id` | 编号：讨论编号（latest_posts、category_posts、post_detail），或回复编号（comments），一串数字。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 首帖全文（latest_posts、category_posts、post_detail）或回复全文（comments）的纯文本。 |
| `text_html` | 同一段内容带格式的 HTML 原文，图片、链接都在里面。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `collected_at` | 这条数据的抓取时刻（ISO 8601，UTC）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/lowendtalk-api/post_detail?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lowendtalk_zh_fields_post_detail>

#### `comments`（评论）

| 字段 | 含义 |
|---|---|
| `id` | 编号：讨论编号（latest_posts、category_posts、post_detail），或回复编号（comments），一串数字。 |
| `post_id` | 回复所在讨论的编号（comments）。 |
| `post_url` | 回复所在讨论的链接（comments）。 |
| `text` | 首帖全文（latest_posts、category_posts、post_detail）或回复全文（comments）的纯文本。 |
| `text_html` | 同一段内容带格式的 HTML 原文，图片、链接都在里面。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `rank` | 这一行在这一次结果里的位置，从 1 开始（latest_posts、category_posts、comments）。 |
| `collected_at` | 这条数据的抓取时刻（ISO 8601，UTC）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/lowendtalk-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lowendtalk_zh_fields_comments>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 4 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py latest --out latest.csv` | 2026-12-06 01:27 | 20 | $0.000792 |
| `python main.py category offers --out offers.csv` | 2026-12-06 01:27 | 20 | $0.000792 |
| `python main.py thread "<讨论链接>" --out thread.json` | 2026-12-06 01:27 | 1 | $0.000792 |
| `python main.py comments "<讨论链接>" --out comments.csv` | 2026-12-06 01:27 | 29 | $0.000792 |

`post_detail` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "207271",
  "title": "[Summer Sale] | VPS 9.99€/yr | 24.99€/yr 3vCPU/6GB/100GB NVME | Xeon Gold",
  "text": "🔥To spice things up🔥, next 5 orders can be additionally disc…",
  "posted_at": "2025-07-05T20:18:18+00:00"
}
```
