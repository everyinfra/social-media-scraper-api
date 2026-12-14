# DeviantArt API

[English](#english) · [中文](#中文)

## English

This repo reads public DeviantArt data with Python or curl. You can search artworks by keyword and read popular artworks, an artist's gallery, and an artist's profile. You need one EveryInfra API key and no platform account or cookie. These 4 capabilities cost $1.39 per 1,000 calls, and failed calls are not charged. All 4 capabilities: <https://everyinfra.com/en/deviantart-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=deviantart_en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/deviantart
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search "fantasy art" --out art.csv
python main.py popular --out popular.csv
python main.py gallery pixelbypixel --out gallery.csv
python main.py artist pixelbypixel --out artist.json
```

- For `gallery` and `artist`, pass the username, the part after deviantart.com/ in the profile URL, without @; the `author_username` of a `search` row works too.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=deviantart_en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"deviantart","action":"search","params":{"keyword":"fantasy art"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `popular`, `gallery`, and `profile` are in [examples/curl.sh](examples/curl.sh).

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $1.39 |
| `popular` | $1.39 |
| `gallery` | $1.39 |
| `profile` | $1.39 |

- Billing is per call, about $0.0014 each. Failed calls, parameter errors and authentication failures are not charged, and neither are empty results.
- `search` is billed by the rows you ask for: every 30 rows count as one call, and blocks that come back with no rows are not charged.

### All endpoints and prices

4 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Search | `search` | $1.39 |
| Gallery | `gallery` | $1.39 |
| Popular | `popular` | $1.39 |
| Details | `profile` | $1.39 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/deviantart-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=deviantart_en_all>

### Fields

These are the fields that the 4 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `image_url` | Image link. |
| `thumbnail_url` | Thumbnail link, lower resolution than image_url. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_name` | Author's display name. |
| `author_url` | Link to the author's profile on the platform. |
| `author_avatar_url` | Author's avatar. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `author_emails` | List of contact emails the author published, returned as written. |
| `author_email_domains` | List of the domains of the emails in author_emails. |

All parameters and fields: <https://everyinfra.com/en/deviantart-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=deviantart_en_fields_search>

#### `popular` (popular)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `image_url` | Image link. |
| `thumbnail_url` | Thumbnail link, lower resolution than image_url. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_name` | Author's display name. |
| `author_url` | Link to the author's profile on the platform. |
| `author_avatar_url` | Author's avatar. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `author_emails` | List of contact emails the author published, returned as written. |
| `author_email_domains` | List of the domains of the emails in author_emails. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/deviantart-api/popular?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=deviantart_en_fields_popular>

#### `gallery` (gallery)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `image_url` | Image link. |
| `thumbnail_url` | Thumbnail link, lower resolution than image_url. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_name` | Author's display name. |
| `author_url` | Link to the author's profile on the platform. |
| `author_avatar_url` | Author's avatar. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/deviantart-api/gallery?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=deviantart_en_fields_gallery>

#### `profile` (profile or object details)

| Field | Meaning |
|---|---|
| `username` | Username (@handle). |
| `display_name` | Display name; can differ from username. |
| `avatar_url` | Avatar image link. |
| `url` | Link to the record on the platform. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/deviantart-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=deviantart_en_fields_profile>

### Tested

Before release, we ran the 4 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search "fantasy art" --out art.csv` | 2026-12-06 01:23 | 30 | $0.001389 |
| `python main.py popular --out popular.csv` | 2026-12-06 01:24 | 24 | $0.001389 |
| `python main.py gallery pixelbypixel --out gallery.csv` | 2026-12-06 01:24 | 7 | $0.001389 |
| `python main.py artist pixelbypixel --out artist.json` | 2026-12-06 01:25 | 1 | $0.001389 |

## 中文

本仓库用 Python 或 curl 读 DeviantArt 公开数据：按关键词搜作品，读热门作品、创作者画廊和创作者资料。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 4 个接口每千次 $1.39，失败不收费。这个平台全部 4 个接口：<https://everyinfra.com/deviantart-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=deviantart_zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/deviantart
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search "fantasy art" --out art.csv
python main.py popular --out popular.csv
python main.py gallery pixelbypixel --out gallery.csv
python main.py artist pixelbypixel --out artist.json
```

- `gallery` 和 `artist` 传用户名，就是主页网址 deviantart.com/ 后面那一段，不带 @；`search` 结果每行的 `author_username` 也可以。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=deviantart_zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"deviantart","action":"search","params":{"keyword":"fantasy art"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`popular`、`gallery`、`profile` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $1.39 |
| 热门作品 | `popular` | $1.39 |
| 作品画廊 | `gallery` | $1.39 |
| 主页或对象详情 | `profile` | $1.39 |

- 按调用次数计费，每次约 $0.0014。失败、参数错误和鉴权失败不收费，空结果也不收费。
- `search` 按要的条数计费，每 30 条算一次调用，没返回数据的部分不收费。

### 全部接口和价格

这个平台线上共 4 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $1.39 |
| 作品画廊 | `gallery` | $1.39 |
| 热门作品 | `popular` | $1.39 |
| 主页或对象详情 | `profile` | $1.39 |

每个接口的参数和返回字段：<https://everyinfra.com/deviantart-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=deviantart_zh_all>

### 返回字段

下面是这 4 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `image_url` | 图片链接。 |
| `thumbnail_url` | 缩略图链接，分辨率低于 image_url。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_url` | 作者在原平台的主页链接。 |
| `author_avatar_url` | 作者头像。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `author_emails` | 作者公开的联系邮箱列表，原文返回；没有时没有这个字段。 |
| `author_email_domains` | 上面那些邮箱的域名列表。 |

完整参数和字段：<https://everyinfra.com/deviantart-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=deviantart_zh_fields_search>

#### `popular`（热门作品）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `image_url` | 图片链接。 |
| `thumbnail_url` | 缩略图链接，分辨率低于 image_url。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_url` | 作者在原平台的主页链接。 |
| `author_avatar_url` | 作者头像。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `author_emails` | 作者公开的联系邮箱列表，原文返回；没有时没有这个字段。 |
| `author_email_domains` | 上面那些邮箱的域名列表。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/deviantart-api/popular?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=deviantart_zh_fields_popular>

#### `gallery`（作品画廊）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `image_url` | 图片链接。 |
| `thumbnail_url` | 缩略图链接，分辨率低于 image_url。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_url` | 作者在原平台的主页链接。 |
| `author_avatar_url` | 作者头像。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/deviantart-api/gallery?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=deviantart_zh_fields_gallery>

#### `profile`（主页或对象详情）

| 字段 | 含义 |
|---|---|
| `username` | 用户名（@handle）。 |
| `display_name` | 显示名，可能与 username 不同。 |
| `avatar_url` | 头像图片链接。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/deviantart-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=deviantart_zh_fields_profile>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 4 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search "fantasy art" --out art.csv` | 2026-12-06 01:23 | 30 | $0.001389 |
| `python main.py popular --out popular.csv` | 2026-12-06 01:24 | 24 | $0.001389 |
| `python main.py gallery pixelbypixel --out gallery.csv` | 2026-12-06 01:24 | 7 | $0.001389 |
| `python main.py artist pixelbypixel --out artist.json` | 2026-12-06 01:25 | 1 | $0.001389 |

`search` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "1414326287",
  "title": "ANIME FANTASY ART",
  "posted_at": "2026-11-25T22:12:26.000Z"
}
```
