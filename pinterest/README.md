# Pinterest API

[English](#english) · [中文](#中文)

## English

This repo reads public Pinterest data with Python or curl. You can search Pins by keyword, read a single Pin, and look up an account's profile, Pins and boards. You need one EveryInfra API key and no platform account or cookie. These 5 capabilities cost $1.39 per 1,000 calls, and failed calls are not charged. All 35 capabilities: <https://everyinfra.com/en/pinterest-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=pinterest_en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/pinterest
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search "camping gear" --out pins.csv
python main.py user rei
python main.py pins rei --out user_pins.csv
python main.py pin "<pin url>" --out pin.json
python main.py boards rei --out boards.csv
```

- For `pin`, pass the `url` from a `pins` result, for example https://www.pinterest.com/pin/<numeric id>/. Most `search` links look like /pin/e1_… without a numeric id, and `pin` rejects them. A board link is not a Pin either.
- For `user`, `pins` and `boards`, pass the username (the part after pinterest.com/, with or without @). Do not pass the full profile link.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=pinterest_en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"pinterest","action":"search","params":{"keyword":"camping gear"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `profile`, `user_posts`, `pin`, and `boards` are in [examples/curl.sh](examples/curl.sh).

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $1.39 |
| `profile` | $1.39 |
| `user_posts` | $1.39 |
| `pin` | $1.39 |
| `boards` | $1.39 |

- Billing is per call, about $0.0014 each. Failed calls, parameter errors and authentication failures are not charged, and neither are empty results.
- Prices for the other 2 Pinterest capabilities are on the platform page: <https://everyinfra.com/en/pinterest-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=pinterest_en_pricing>

### All endpoints and prices

35 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Search | `search` | $1.39 |
| Details | `profile` | $1.39 |
| Posts by user | `user_posts` | $1.39 |
| Pin details | `pin` | $1.39 |
| Boards | `boards` | $1.39 |
| Pins on a board | `board_pins` | $1.39 |
| Board details | `board_detail` | $1.39 |
| Board search | `board_search` | $24.00 |
| Account search | `user_search` | $24.00 |
| Search suggestions | `search_suggest` | $2.39 |
| Search refinements | `search_refinements` | $1.60 |
| Product search | `product_search` | $21.60 |
| Pin stats | `pin_stats` | $0.56 |
| Resolve pin | `resolve_pin` | $0.56 |
| Similar pins | `similar_pins` | $32.00 |
| Comments | `comments` | $16.00 |
| Comment replies | `comment_replies` | $32.00 |
| Follower list | `followers_list` | $47.83 |
| User saved pins | `user_saved_pins` | $0.56 |
| Board sections | `board_sections` | $40.00 |
| Section pins | `section_pins` | $16.00 |
| Board recent pins | `board_recent_pins` | $1.39 |
| Topic categories | `topic_categories` | $0.56 |
| Topic info | `topic_info` | $0.79 |
| Topic pins | `topic_pins` | $24.00 |
| Trending topics | `trending_topics` | $0.56 |
| Trend reports | `trend_reports` | $0.56 |
| Seasonal moments | `seasonal_moments` | $0.56 |
| Product categories | `product_categories` | $0.56 |
| Trending product categories | `trending_product_categories` | $0.56 |
| Related keyword trends | `related_keyword_trends` | $0.56 |
| Keyword audience | `keyword_audience` | $16.00 |
| Advertiser search | `advertiser_search` | $1.60 |
| Ads | `ads` | $1.60 |
| Ad details | `ad_detail` | $0.56 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/pinterest-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=pinterest_en_all>

### Fields

These are the fields that the 5 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `image_url` | Image link. |
| `reaction_count` | Number of emoji reactions. |
| `source_domain` | Domain the content comes from. |
| `dominant_color` | Dominant color as a hex value; ready to use in visual analysis. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_name` | Author's display name. |
| `author_follower_count` | Author's follower count. null means not disclosed. |
| `board_name` | Board name. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/pinterest-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=pinterest_en_fields_search>

#### `profile` (profile or object details)

| Field | Meaning |
|---|---|
| `user_id` | User's unique ID on the platform. |
| `username` | Username (@handle). |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `bio` | Profile bio written by the account; may contain line breaks and emoji. |
| `avatar_url` | Avatar image link. |
| `follower_count` | Followers. null means not disclosed, not 0. |
| `following_count` | Accounts followed. null means not disclosed, not 0. |
| `pin_count` | Number of Pins. |
| `board_count` | Number of boards. |
| `video_count` | Number of videos. |
| `website` | External website entered by the account or business. |
| `is_private` | Whether the item is private. |
| `created_at` | Creation time, same format as posted_at. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/pinterest-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=pinterest_en_fields_profile>

#### `user_posts` (user content)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `image_url` | Image link. |
| `media_type` | Media type. |
| `external_link` | External link the Pin points to. |
| `source_domain` | Domain the content comes from. |
| `repin_count` | Number of times the Pin was repinned. |
| `dominant_color` | Dominant color as a hex value; ready to use in visual analysis. |
| `alt_text` | Image alt text. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_name` | Author's display name. |
| `board_name` | Board name. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/pinterest-api/user_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=pinterest_en_fields_user_posts>

#### `pin` (pin details)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `image_url` | Image link. |
| `media_type` | Media type. |
| `external_link` | External link the Pin points to. |
| `source_domain` | Domain the content comes from. |
| `repin_count` | Number of times the Pin was repinned. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `share_count` | Shares. null means not disclosed, not 0. |
| `dominant_color` | Dominant color as a hex value; ready to use in visual analysis. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_name` | Author's display name. |
| `board_name` | Board name. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/pinterest-api/pin?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=pinterest_en_fields_pin>

#### `boards` (boards)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `url` | Link to the record on the platform. |
| `description` | Summary or description, usually shorter than text. |
| `pin_count` | Number of Pins. |
| `section_count` | Number of sections in the board. |
| `follower_count` | Followers. null means not disclosed, not 0. |
| `cover_image_url` | Cover image. |
| `is_collaborative` | Whether the board is collaborative (several people can contribute). |
| `privacy` | Visibility setting. |
| `owner_username` | Username of the owner. |
| `owner_name` | Display name of the owner. |
| `created_at` | Creation time, same format as posted_at. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/pinterest-api/boards?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=pinterest_en_fields_boards>

### Tested

Before release, we ran the 5 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search "camping gear" --out pins.csv` | 2026-11-25 12:36 | 20 | $0.001389 |
| `python main.py user rei` | 2026-11-25 12:37 | 1 | $0.001389 |
| `python main.py pins rei --out user_pins.csv` | 2026-11-25 12:37 | 20 | $0.001389 |
| `python main.py pin "<pin url>" --out pin.json` | 2026-11-25 12:39 | 1 | $0.001389 |
| `python main.py boards rei --out boards.csv` | 2026-11-25 12:38 | 19 | $0.001389 |

## 中文

本仓库用 Python 或 curl 读 Pinterest 公开数据：按关键词搜 Pin，读单个 Pin，查账号资料、他发布的 Pin 和画板。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 5 个接口每千次 $1.39，失败不收费。这个平台全部 35 个接口：<https://everyinfra.com/pinterest-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=pinterest_zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/pinterest
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search "camping gear" --out pins.csv
python main.py user rei
python main.py pins rei --out user_pins.csv
python main.py pin "<Pin 链接>" --out pin.json
python main.py boards rei --out boards.csv
```

- `pin` 传 `pins` 结果里的 `url`，形如 https://www.pinterest.com/pin/<数字 ID>/。`search` 结果里的链接多是 /pin/e1_… 这种不带数字 ID 的，`pin` 不认；画板链接也不能当 Pin 传。
- `user`、`pins`、`boards` 传账号短名（pinterest.com/ 后面那段，可带 @），不要传完整主页链接。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=pinterest_zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"pinterest","action":"search","params":{"keyword":"camping gear"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`profile`、`user_posts`、`pin`、`boards` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $1.39 |
| 主页或对象详情 | `profile` | $1.39 |
| 用户内容 | `user_posts` | $1.39 |
| 单条 Pin | `pin` | $1.39 |
| 画板列表 | `boards` | $1.39 |

- 按调用次数计费，每次约 $0.0014。失败、参数错误和鉴权失败不收费，空结果也不收费。

### 全部接口和价格

这个平台线上共 35 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $1.39 |
| 主页或对象详情 | `profile` | $1.39 |
| 用户内容 | `user_posts` | $1.39 |
| 单条 Pin | `pin` | $1.39 |
| 画板列表 | `boards` | $1.39 |
| 画板内容 | `board_pins` | $1.39 |
| 画板详情 | `board_detail` | $1.39 |
| 画板搜索 | `board_search` | $24.00 |
| 账号搜索 | `user_search` | $24.00 |
| 搜索联想词 | `search_suggest` | $2.39 |
| 搜索细分词 | `search_refinements` | $1.60 |
| 商品搜索 | `product_search` | $21.60 |
| 图钉互动数 | `pin_stats` | $0.56 |
| 加密编号换图钉编号 | `resolve_pin` | $0.56 |
| 相似图钉 | `similar_pins` | $32.00 |
| 评论 | `comments` | $16.00 |
| 评论回复 | `comment_replies` | $32.00 |
| 粉丝列表 | `followers_list` | $47.83 |
| 账号收藏的图钉 | `user_saved_pins` | $0.56 |
| 画板分区 | `board_sections` | $40.00 |
| 分区内容 | `section_pins` | $16.00 |
| 画板最新图钉 | `board_recent_pins` | $1.39 |
| 话题分类 | `topic_categories` | $0.56 |
| 话题详情 | `topic_info` | $0.79 |
| 话题下的图钉 | `topic_pins` | $24.00 |
| 趋势话题 | `trending_topics` | $0.56 |
| 趋势报告 | `trend_reports` | $0.56 |
| 节日热点 | `seasonal_moments` | $0.56 |
| 商品类目 | `product_categories` | $0.56 |
| 热门商品类目 | `trending_product_categories` | $0.56 |
| 相关搜索词走势 | `related_keyword_trends` | $0.56 |
| 关键词人群 | `keyword_audience` | $16.00 |
| 广告主搜索 | `advertiser_search` | $1.60 |
| 广告素材 | `ads` | $1.60 |
| 广告详情 | `ad_detail` | $0.56 |

每个接口的参数和返回字段：<https://everyinfra.com/pinterest-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=pinterest_zh_all>

### 返回字段

下面是这 5 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `image_url` | 图片链接。 |
| `reaction_count` | 表情回应数。 |
| `source_domain` | 内容来源域名。 |
| `dominant_color` | 主色调（十六进制），做视觉分析可直接用。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_follower_count` | 作者粉丝数。 |
| `board_name` | 画板名称。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/pinterest-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=pinterest_zh_fields_search>

#### `profile`（主页或对象详情）

| 字段 | 含义 |
|---|---|
| `user_id` | 用户在原平台的唯一 ID。 |
| `username` | 用户名（@handle）。 |
| `name` | 名称。 |
| `bio` | 个人简介，账号自己填写的文本。 |
| `avatar_url` | 头像图片链接。 |
| `follower_count` | 粉丝数。 |
| `following_count` | 关注数。 |
| `pin_count` | Pin 数。 |
| `board_count` | 画板数。 |
| `video_count` | 视频数。 |
| `website` | 账号或商家填写的外链网址。 |
| `is_private` | 是否私密。 |
| `created_at` | 创建时间，格式同 posted_at。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/pinterest-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=pinterest_zh_fields_profile>

#### `user_posts`（用户内容）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `image_url` | 图片链接。 |
| `media_type` | 媒体类型。 |
| `external_link` | Pin 指向的外部链接。 |
| `source_domain` | 内容来源域名。 |
| `repin_count` | 被转存(repin)次数。 |
| `dominant_color` | 主色调（十六进制），做视觉分析可直接用。 |
| `alt_text` | 图片替代文本。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_name` | 作者昵称（显示名）。 |
| `board_name` | 画板名称。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/pinterest-api/user_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=pinterest_zh_fields_user_posts>

#### `pin`（单条 Pin）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `image_url` | 图片链接。 |
| `media_type` | 媒体类型。 |
| `external_link` | Pin 指向的外部链接。 |
| `source_domain` | 内容来源域名。 |
| `repin_count` | 被转存(repin)次数。 |
| `comment_count` | 评论数。 |
| `share_count` | 分享/转发数。 |
| `dominant_color` | 主色调（十六进制），做视觉分析可直接用。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_name` | 作者昵称（显示名）。 |
| `board_name` | 画板名称。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/pinterest-api/pin?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=pinterest_zh_fields_pin>

#### `boards`（画板列表）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `name` | 名称。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `description` | 简介或描述，通常比 text 短。 |
| `pin_count` | Pin 数。 |
| `section_count` | 画板分区数。 |
| `follower_count` | 粉丝数。 |
| `cover_image_url` | 封面图。 |
| `is_collaborative` | 是否为多人协作画板。 |
| `privacy` | 可见性设置。 |
| `owner_username` | 所有者用户名。 |
| `owner_name` | 所有者昵称。 |
| `created_at` | 创建时间，格式同 posted_at。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/pinterest-api/boards?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=pinterest_zh_fields_boards>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 5 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search "camping gear" --out pins.csv` | 2026-11-25 12:36 | 20 | $0.001389 |
| `python main.py user rei` | 2026-11-25 12:37 | 1 | $0.001389 |
| `python main.py pins rei --out user_pins.csv` | 2026-11-25 12:37 | 20 | $0.001389 |
| `python main.py pin "<Pin 链接>" --out pin.json` | 2026-11-25 12:39 | 1 | $0.001389 |
| `python main.py boards rei --out boards.csv` | 2026-11-25 12:38 | 19 | $0.001389 |

`pin` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "29766047512667857",
  "text": "Collard green salad from Food52",
  "media_type": "image",
  "repin_count": 0,
  "comment_count": 0,
  "share_count": 0,
  "posted_at": "2014-09-09T21:56:40+00:00"
}
```
