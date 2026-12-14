# Snapchat API

[English](#english) · [中文](#中文)

## English

This repo reads public Snapchat data with Python or curl. You can read a public creator's profile, current public stories, Spotlight videos, and one video's details. You need one EveryInfra API key and no platform account or cookie. These 4 capabilities cost $1.39 per 1,000 calls, and failed calls are not charged. All 4 capabilities: <https://everyinfra.com/en/snapchat-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=snapchat_en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/snapchat
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py profile fcbarcelona
python main.py stories fcbarcelona --out stories.csv
python main.py posts fcbarcelona --out posts.csv
python main.py video "<video url>" --out video.json
```

- For `profile`, `stories` and `posts`, pass a public creator's username or a snapchat.com/add/<username> link.
- For `video`, pass a Spotlight video link. The `url` from a `posts` result works.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=snapchat_en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"snapchat","action":"profile","params":{"username":"fcbarcelona"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `stories`, `user_posts`, and `video` are in [examples/curl.sh](examples/curl.sh).

### Price

| `action` | Per 1,000 calls |
|---|---|
| `profile` | $1.39 |
| `stories` | $1.39 |
| `user_posts` | $1.39 |
| `video` | $1.39 |

- Billing is per call, about $0.0014 each. Failed calls, parameter errors and authentication failures are not charged, and neither are empty results.

### All endpoints and prices

4 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Details | `profile` | $1.39 |
| Stories | `stories` | $1.39 |
| Posts by user | `user_posts` | $1.39 |
| Video details | `video` | $1.39 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/snapchat-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=snapchat_en_all>

### Fields

These are the fields that the 4 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `profile` (profile or object details)

| Field | Meaning |
|---|---|
| `business_profile_id` | Business account ID. |
| `username` | Username (@handle). |
| `display_name` | Display name; can differ from username. |
| `bio` | Profile bio written by the account; may contain line breaks and emoji. |
| `profile_type` | Account type (personal / public figure / business). |
| `category` | Category name in the platform's own taxonomy, not normalized across platforms. |
| `subcategory` | Subcategory. |
| `subscriber_count` | Number of subscribers. |
| `is_verified` | Whether the platform verified the account. null means it cannot be determined. |
| `website` | External website entered by the account or business. |
| `address` | Full address, passed through as is. |
| `has_story` | Whether a Story is currently available to view. |
| `lens_count` | Number of Lenses. |
| `highlight_count` | Number of highlights. |
| `spotlight_count` | Number of Spotlight (short video feed) posts. |
| `url` | Link to the record on the platform. |
| `avatar_url` | Avatar image link. |
| `snapcode_url` | Snapcode image (the yellow code scanned to follow the account). |
| `created_at` | Creation time, same format as posted_at. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `related_accounts` | Related accounts the profile page lists, as an array of strings (profile); absent when there are none. |

All parameters and fields: <https://everyinfra.com/en/snapchat-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=snapchat_en_fields_profile>

#### `stories` (stories)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `story_id` | Story ID. |
| `story_title` | Story title. |
| `media_url` | Media link. |
| `thumbnail_url` | Thumbnail link, lower resolution than image_url. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `username` | Username (@handle). |
| `author_name` | Author's display name. |
| `author_url` | Link to the author's profile on the platform. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/snapchat-api/stories?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=snapchat_en_fields_stories>

#### `user_posts` (user content)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `summary` | Summary. |
| `media_url` | Media link. |
| `thumbnail_url` | Thumbnail link, lower resolution than image_url. |
| `duration_ms` | Duration in **milliseconds** (divide by 1000 for seconds). |
| `width` | Media width in pixels. |
| `height` | Media height in pixels. |
| `view_count` | Views or plays. null means not disclosed, not 0. |
| `share_count` | Shares. null means not disclosed, not 0. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `boost_count` | Boost count. |
| `recommend_count` | Number of times recommended. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `username` | Username (@handle). |
| `author_name` | Author's display name. |
| `author_url` | Link to the author's profile on the platform. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |

All parameters and fields: <https://everyinfra.com/en/snapchat-api/user_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=snapchat_en_fields_user_posts>

#### `video` (video details)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `view_count` | Views or plays. null means not disclosed, not 0. |
| `share_count` | Shares. null means not disclosed, not 0. |
| `duration_ms` | Duration in **milliseconds** (divide by 1000 for seconds). |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `thumbnail_url` | Thumbnail link, lower resolution than image_url. |
| `media_url` | Media link. |
| `username` | Username (@handle). |
| `author_name` | Author's display name. |
| `author_url` | Link to the author's profile on the platform. |
| `author_avatar_url` | Author's avatar. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

In this test `text` was empty. Not every record has a value for it.

All parameters and fields: <https://everyinfra.com/en/snapchat-api/video?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=snapchat_en_fields_video>

### Tested

Before release, we ran the 4 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py profile fcbarcelona` | 2026-11-29 19:20 | 1 | $0.001389 |
| `python main.py stories fcbarcelona --out stories.csv` | 2026-11-29 19:20 | 203 | $0.001389 |
| `python main.py posts fcbarcelona --out posts.csv` | 2026-11-29 19:20 | 16 | $0.001389 |
| `python main.py video "<video url>" --out video.json` | 2026-11-29 19:21 | 1 | $0.001389 |

## 中文

本仓库用 Python 或 curl 读 Snapchat 公开数据：读公开创作者的资料、当前公开故事、Spotlight 视频列表和单条视频详情。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 4 个接口每千次 $1.39，失败不收费。这个平台全部 4 个接口：<https://everyinfra.com/snapchat-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=snapchat_zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/snapchat
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py profile fcbarcelona
python main.py stories fcbarcelona --out stories.csv
python main.py posts fcbarcelona --out posts.csv
python main.py video "<视频链接>" --out video.json
```

- `profile`、`stories`、`posts` 传公开创作者短名，也可以传 snapchat.com/add/<用户名> 链接。
- `video` 传具体 Spotlight 视频链接，可用 `posts` 结果里的 `url`。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=snapchat_zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"snapchat","action":"profile","params":{"username":"fcbarcelona"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`stories`、`user_posts`、`video` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 主页或对象详情 | `profile` | $1.39 |
| Stories 内容 | `stories` | $1.39 |
| 用户内容 | `user_posts` | $1.39 |
| 视频详情 | `video` | $1.39 |

- 按调用次数计费，每次约 $0.0014。失败、参数错误和鉴权失败不收费，空结果也不收费。

### 全部接口和价格

这个平台线上共 4 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 主页或对象详情 | `profile` | $1.39 |
| Stories 内容 | `stories` | $1.39 |
| 用户内容 | `user_posts` | $1.39 |
| 视频详情 | `video` | $1.39 |

每个接口的参数和返回字段：<https://everyinfra.com/snapchat-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=snapchat_zh_all>

### 返回字段

下面是这 4 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `profile`（主页或对象详情）

| 字段 | 含义 |
|---|---|
| `business_profile_id` | 企业账号 ID。 |
| `username` | 用户名（@handle）。 |
| `display_name` | 显示名，可能与 username 不同。 |
| `bio` | 个人简介，账号自己填写的文本。 |
| `profile_type` | 账号类型（个人/公众人物/企业）。 |
| `category` | 分类名称，取值为原平台的分类体系，未做跨平台归一。 |
| `subcategory` | 子分类。 |
| `subscriber_count` | 订阅者数。 |
| `is_verified` | 是否为平台认证账号（蓝V等）。 |
| `website` | 账号或商家填写的外链网址。 |
| `address` | 详细地址，原文透传。 |
| `has_story` | 当前是否有可看的 Story。 |
| `lens_count` | 滤镜(Lens)数量。 |
| `highlight_count` | 精选集数量。 |
| `spotlight_count` | Spotlight（短视频流）作品数。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `avatar_url` | 头像图片链接。 |
| `snapcode_url` | Snapcode 图片（扫码关注用的黄色码）。 |
| `created_at` | 创建时间，格式同 posted_at。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `related_accounts` | 资料页列出的相关账号（字符串数组）（profile）；没有时不出现这个字段。 |

完整参数和字段：<https://everyinfra.com/snapchat-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=snapchat_zh_fields_profile>

#### `stories`（Stories 内容）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `story_id` | Story ID。 |
| `story_title` | Story 标题。 |
| `media_url` | 媒体链接。 |
| `thumbnail_url` | 缩略图链接，分辨率低于 image_url。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `username` | 用户名（@handle）。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_url` | 作者在原平台的主页链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/snapchat-api/stories?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=snapchat_zh_fields_stories>

#### `user_posts`（用户内容）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `summary` | 摘要。 |
| `media_url` | 媒体链接。 |
| `thumbnail_url` | 缩略图链接，分辨率低于 image_url。 |
| `duration_ms` | 时长，**单位毫秒**（除以 1000 才是秒）。 |
| `width` | 媒体宽度，像素。 |
| `height` | 媒体高度，像素。 |
| `view_count` | 浏览/播放数。 |
| `share_count` | 分享/转发数。 |
| `comment_count` | 评论数。 |
| `boost_count` | 推广加成数。 |
| `recommend_count` | 被推荐次数。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `username` | 用户名（@handle）。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_url` | 作者在原平台的主页链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |

完整参数和字段：<https://everyinfra.com/snapchat-api/user_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=snapchat_zh_fields_user_posts>

#### `video`（视频详情）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `view_count` | 浏览/播放数。 |
| `share_count` | 分享/转发数。 |
| `duration_ms` | 时长，**单位毫秒**（除以 1000 才是秒）。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `thumbnail_url` | 缩略图链接，分辨率低于 image_url。 |
| `media_url` | 媒体链接。 |
| `username` | 用户名（@handle）。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_url` | 作者在原平台的主页链接。 |
| `author_avatar_url` | 作者头像。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

这次实测里 `text` 是空的，不是每条记录都有。

完整参数和字段：<https://everyinfra.com/snapchat-api/video?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=snapchat_zh_fields_video>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 4 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py profile fcbarcelona` | 2026-11-29 19:20 | 1 | $0.001389 |
| `python main.py stories fcbarcelona --out stories.csv` | 2026-11-29 19:20 | 203 | $0.001389 |
| `python main.py posts fcbarcelona --out posts.csv` | 2026-11-29 19:20 | 16 | $0.001389 |
| `python main.py video "<视频链接>" --out video.json` | 2026-11-29 19:21 | 1 | $0.001389 |

`profile` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "category": "public-profile-category-v3-business-group",
  "subscriber_count": 4095000,
  "lens_count": 2,
  "highlight_count": 16,
  "spotlight_count": 16
}
```
