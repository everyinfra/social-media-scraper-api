# Product Hunt API

[English](#english) · [中文](#中文)

## English

This repo reads public Product Hunt data with Python or curl. You can read the leaderboard and a product's details, launch comments, and user reviews. You need one EveryInfra API key and no platform account or cookie. These 4 capabilities cost $1.39 to $2.78 per 1,000 calls, and failed calls are not charged. All 4 capabilities: <https://everyinfra.com/en/producthunt-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=producthunt_en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/producthunt
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py trending --out trending.csv
python main.py product "<product url>" --out product.json
python main.py comments "<product url>" --out comments.csv
python main.py reviews https://www.producthunt.com/products/claude --out reviews.csv
```

- For `product`, `comments` and `reviews`, pass a full /posts/<launch> or /products/<product> link. `comments` are launch discussions; `reviews` are rated product reviews. They are different content.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=producthunt_en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"producthunt","action":"trending","params":{}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `profile`, `comments`, and `reviews` are in [examples/curl.sh](examples/curl.sh).

### Price

| `action` | Per 1,000 calls |
|---|---|
| `trending` | $1.39 |
| `profile` | $2.78 |
| `comments` | $1.39 |
| `reviews` | $1.39 |

- Billing is per call, about $0.0014 to $0.0028 each. Failed calls, parameter errors and authentication failures are not charged, and neither are empty results.

### All endpoints and prices

4 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Trending | `trending` | $1.39 |
| Details | `profile` | $2.78 |
| Comments | `comments` | $1.39 |
| Reviews | `reviews` | $1.39 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/producthunt-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=producthunt_en_all>

### Fields

These are the fields that the 4 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `trending` (trending list)

| Field | Meaning |
|---|---|
| `name` | Name of the object itself, for account, product and business capabilities. |
| `tagline` | Product tagline. |
| `url` | Link to the record on the platform. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/producthunt-api/trending?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=producthunt_en_fields_trending>

#### `profile` (profile or object details)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `slug` | Short name used in the URL. |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `tagline` | Product tagline. |
| `description` | Summary or description, usually shorter than text. |
| `url` | Link to the record on the platform. |
| `website` | External website entered by the account or business. |
| `review_count` | Number of reviews, for product and business capabilities. null means not disclosed, not 0. |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `follower_count` | Followers. null means not disclosed, not 0. |
| `is_top_product` | Whether the product is a featured top product. |
| `topics` | Topic tags the product belongs to. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `latest_launch_name` | Name of the product's most recent launch (profile). |
| `latest_launch_at` | When the product's most recent launch was posted, ISO 8601 (for example 2026-07-27T00:01:00-07:00) (profile). |
| `contact_website` | The website where contact_email was found (profile). |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |

All parameters and fields: <https://everyinfra.com/en/producthunt-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=producthunt_en_fields_profile>

#### `comments` (comments)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `vote_count` | Number of votes received (upvotes); the core popularity metric on Product Hunt. |
| `is_pinned` | Whether the comment is pinned. |
| `author_name` | Author's display name. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_is_verified` | Whether the reviewer is verified. |
| `product_name` | Product name. |
| `product_url` | Link to the product page. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/producthunt-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=producthunt_en_fields_comments>

#### `reviews` (reviews)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `vote_count` | Number of votes received (upvotes); the core popularity metric on Product Hunt. |
| `review_type` | Review type. |
| `author_name` | Author's display name. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_headline` | The reviewer's one-line headline. |
| `product_name` | Product name. |
| `product_url` | Link to the product page. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |

All parameters and fields: <https://everyinfra.com/en/producthunt-api/reviews?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=producthunt_en_fields_reviews>

### Tested

Before release, we ran the 4 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py trending --out trending.csv` | 2026-11-29 19:17 | 20 | $0.001389 |
| `python main.py product "<product url>" --out product.json` | 2026-11-29 19:18 | 1 | $0.002778 |
| `python main.py comments "<product url>" --out comments.csv` | 2026-11-29 19:18 | 6 | $0.001389 |
| `python main.py reviews https://www.producthunt.com/products/claude --out reviews.csv` | 2026-11-29 19:19 | 10 | $0.001389 |

## 中文

本仓库用 Python 或 curl 读 Product Hunt 公开数据：读热榜，读产品资料、发布讨论和用户评价。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 4 个接口每千次 $1.39 到 $2.78，失败不收费。这个平台全部 4 个接口：<https://everyinfra.com/producthunt-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=producthunt_zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/producthunt
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py trending --out trending.csv
python main.py product "<产品链接>" --out product.json
python main.py comments "<产品链接>" --out comments.csv
python main.py reviews https://www.producthunt.com/products/claude --out reviews.csv
```

- `product`、`comments`、`reviews` 传 /posts/<发布短名> 或 /products/<产品短名> 完整链接；`comments` 是发布讨论，`reviews` 是带星级的产品评价，两者不是同一类内容。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=producthunt_zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"producthunt","action":"trending","params":{}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`profile`、`comments`、`reviews` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 热榜 | `trending` | $1.39 |
| 主页或对象详情 | `profile` | $2.78 |
| 评论 | `comments` | $1.39 |
| 评价 | `reviews` | $1.39 |

- 按调用次数计费，每次约 $0.0014 到 $0.0028。失败、参数错误和鉴权失败不收费，空结果也不收费。

### 全部接口和价格

这个平台线上共 4 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 热榜 | `trending` | $1.39 |
| 主页或对象详情 | `profile` | $2.78 |
| 评论 | `comments` | $1.39 |
| 评价 | `reviews` | $1.39 |

每个接口的参数和返回字段：<https://everyinfra.com/producthunt-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=producthunt_zh_all>

### 返回字段

下面是这 4 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `trending`（热榜）

| 字段 | 含义 |
|---|---|
| `name` | 名称。 |
| `tagline` | 产品标语。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/producthunt-api/trending?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=producthunt_zh_fields_trending>

#### `profile`（主页或对象详情）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `slug` | URL 短名。 |
| `name` | 名称。 |
| `tagline` | 产品标语。 |
| `description` | 简介或描述，通常比 text 短。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `website` | 账号或商家填写的外链网址。 |
| `review_count` | 评价条数，用于商品/商家类能力。 |
| `rating` | 评分。 |
| `follower_count` | 粉丝数。 |
| `is_top_product` | 是否为置顶推荐产品。 |
| `topics` | 所属话题标签。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `latest_launch_name` | 这个产品最近一次发布（launch）的名称（profile）。 |
| `latest_launch_at` | 这个产品最近一次发布（launch）的时间，ISO 8601 格式（如 2026-07-27T00:01:00-07:00）（profile）。 |
| `contact_website` | 找到 contact_email 的网站（profile）。 |
| `rating_scale` | 上一列 `rating` 的满分。 |

完整参数和字段：<https://everyinfra.com/producthunt-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=producthunt_zh_fields_profile>

#### `comments`（评论）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `vote_count` | 获得的投票数（upvotes），PH 上的核心热度指标。 |
| `is_pinned` | 是否置顶。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_is_verified` | 评价人是否认证。 |
| `product_name` | 产品名称。 |
| `product_url` | 产品页链接。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/producthunt-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=producthunt_zh_fields_comments>

#### `reviews`（评价）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `rating` | 评分。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `vote_count` | 获得的投票数（upvotes），PH 上的核心热度指标。 |
| `review_type` | 评价类型。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_headline` | 评价人的一句话头衔。 |
| `product_name` | 产品名称。 |
| `product_url` | 产品页链接。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `rating_scale` | 上一列 `rating` 的满分。 |

完整参数和字段：<https://everyinfra.com/producthunt-api/reviews?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=producthunt_zh_fields_reviews>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 4 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py trending --out trending.csv` | 2026-11-29 19:17 | 20 | $0.001389 |
| `python main.py product "<产品链接>" --out product.json` | 2026-11-29 19:18 | 1 | $0.002778 |
| `python main.py comments "<产品链接>" --out comments.csv` | 2026-11-29 19:18 | 6 | $0.001389 |
| `python main.py reviews https://www.producthunt.com/products/claude --out reviews.csv` | 2026-11-29 19:19 | 10 | $0.001389 |

`profile` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "1389272",
  "description": "Aide is a menu bar Activity Monitor for macOS. The dot insid…",
  "review_count": 0,
  "rating": 0,
  "follower_count": 23,
  "rating_scale": 5
}
```
