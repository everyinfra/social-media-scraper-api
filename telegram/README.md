# Telegram API

[English](#english) · [中文](#中文)

## English

This repo reads public Telegram data with Python or curl. You can look up a public channel's profile and posts, and search public channel messages by keyword. You need one EveryInfra API key and no platform account or cookie. These 3 capabilities cost $0.56 per 1,000 calls, and failed calls are not charged. All 10 capabilities: <https://everyinfra.com/en/telegram-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=telegram_en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/telegram
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py channel durov
python main.py posts durov --out posts.csv
python main.py search bitcoin --out messages.csv
```

- For `channel` and `posts`, pass a public channel's username: name, @name or t.me/name all work.
- `search` only covers public channel messages, not private chats or contacts.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=telegram_en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"telegram","action":"profile","params":{"username":"durov"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `channel_posts` and `search` are in [examples/curl.sh](examples/curl.sh).

### Price

| `action` | Per 1,000 calls |
|---|---|
| `profile` | $0.56 |
| `channel_posts` | $0.56 |
| `search` | $0.56 |

- Billing is per call, about $0.00056 each. Failed calls, parameter errors and authentication failures are not charged, and neither are empty results.
- Prices for the other 3 Telegram capabilities are on the platform page: <https://everyinfra.com/en/telegram-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=telegram_en_pricing>

### All endpoints and prices

10 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Channel posts | `channel_posts` | $0.56 |
| Details | `profile` | $0.56 |
| Search | `search` | $0.56 |
| Group | `group` | $0.56 |
| Members | `members` | $0.56 |
| Post details | `post_detail` | $0.81 |
| Post comments | `post_comments` | $0.56 |
| Search in channel | `search_in_channel` | $0.56 |
| Channels in bulk | `channels_batch` | $0.56 |
| User profile | `user_profile` | $0.56 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/telegram-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=telegram_en_all>

### Fields

These are the fields that the 3 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `profile` (profile or object details)

| Field | Meaning |
|---|---|
| `username` | Username (@handle). |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `bio` | Profile bio written by the account; may contain line breaks and emoji. |
| `subscriber_count` | Number of subscribers. |
| `photo_count` | Number of photos. |
| `video_count` | Number of videos. |
| `link_count` | Number of links in the message. |
| `is_verified` | Whether the platform verified the account. null means it cannot be determined. |
| `avatar_url` | Avatar image link. |
| `url` | Link to the record on the platform. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/telegram-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=telegram_en_fields_profile>

#### `channel_posts` (channel posts)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `channel_username` | Channel username (the public identifier starting with @). |
| `channel_title` | Channel name. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `view_count` | Views or plays. null means not disclosed, not 0. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `media_type` | Media type (photo / video / file / voice). |
| `author` | Message sender. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `reactions` | Emoji reactions with their counts. |
| `media_url` | Media file link. |
| `reply_to_url` | Link to the message being replied to. |
| `is_forwarded` | Whether the message is forwarded. |

All parameters and fields: <https://everyinfra.com/en/telegram-api/channel_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=telegram_en_fields_channel_posts>

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `view_count` | Views or plays. null means not disclosed, not 0. |
| `media_url` | Media file link. |
| `channel_username` | Channel username (the public identifier starting with @). |
| `channel_title` | Channel name. |
| `channel_type` | Type (channel / group / supergroup). |
| `channel_subscriber_count` | Number of channel subscribers. |
| `channel_description` | Channel description. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/telegram-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=telegram_en_fields_search>

### Tested

Before release, we ran the 3 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py channel durov` | 2026-11-25 15:32 | 1 | $0.000556 |
| `python main.py posts durov --out posts.csv` | 2026-11-25 13:21 | 20 | $0.000556 |
| `python main.py search bitcoin --out messages.csv` | 2026-11-25 13:21 | 20 | $0.000556 |

## 中文

本仓库用 Python 或 curl 读 Telegram 公开数据：查公开频道资料和频道帖子，按关键词搜公开频道消息。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 3 个接口每千次 $0.56，失败不收费。这个平台全部 10 个接口：<https://everyinfra.com/telegram-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=telegram_zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/telegram
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py channel durov
python main.py posts durov --out posts.csv
python main.py search bitcoin --out messages.csv
```

- `channel` 和 `posts` 传公开频道的用户名，name、@name、t.me/name 都行。
- `search` 只搜公开频道的消息，不搜私聊和联系人。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=telegram_zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"telegram","action":"profile","params":{"username":"durov"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`channel_posts`、`search` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 主页或对象详情 | `profile` | $0.56 |
| 频道帖子 | `channel_posts` | $0.56 |
| 关键词搜索 | `search` | $0.56 |

- 按调用次数计费，每次约 $0.00056。失败、参数错误和鉴权失败不收费，空结果也不收费。

### 全部接口和价格

这个平台线上共 10 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 频道帖子 | `channel_posts` | $0.56 |
| 主页或对象详情 | `profile` | $0.56 |
| 关键词搜索 | `search` | $0.56 |
| 群组资料 | `group` | $0.56 |
| 成员列表 | `members` | $0.56 |
| 内容详情 | `post_detail` | $0.81 |
| 消息的评论 | `post_comments` | $0.56 |
| 频道内搜消息 | `search_in_channel` | $0.56 |
| 批量查频道 | `channels_batch` | $0.56 |
| 个人号、机器人资料 | `user_profile` | $0.56 |

每个接口的参数和返回字段：<https://everyinfra.com/telegram-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=telegram_zh_all>

### 返回字段

下面是这 3 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `profile`（主页或对象详情）

| 字段 | 含义 |
|---|---|
| `username` | 用户名（@handle）。 |
| `name` | 名称。 |
| `bio` | 个人简介，账号自己填写的文本。 |
| `subscriber_count` | 订阅数。 |
| `photo_count` | 图片数量。 |
| `video_count` | 视频数量。 |
| `link_count` | 消息中的链接数量。 |
| `is_verified` | 账号是否已认证。 |
| `avatar_url` | 头像图片链接。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/telegram-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=telegram_zh_fields_profile>

#### `channel_posts`（频道帖子）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `channel_username` | 频道用户名（@开头的公开标识）。 |
| `channel_title` | 频道名称。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `view_count` | 浏览/播放数。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `media_type` | 媒体类型（照片/视频/文件/语音）。 |
| `author` | 消息发送者。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `reactions` | 表情回应及各自数量。 |
| `media_url` | 媒体文件链接。 |
| `reply_to_url` | 被回复消息的链接。 |
| `is_forwarded` | 该消息是否为转发。 |

完整参数和字段：<https://everyinfra.com/telegram-api/channel_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=telegram_zh_fields_channel_posts>

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `view_count` | 浏览/播放数。 |
| `media_url` | 媒体文件链接。 |
| `channel_username` | 频道用户名（@开头的公开标识）。 |
| `channel_title` | 频道名称。 |
| `channel_type` | 类型（频道/群组/超级群）。 |
| `channel_subscriber_count` | 频道订阅数。 |
| `channel_description` | 频道简介。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/telegram-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=telegram_zh_fields_search>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 3 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py channel durov` | 2026-11-25 15:32 | 1 | $0.000556 |
| `python main.py posts durov --out posts.csv` | 2026-11-25 13:21 | 20 | $0.000556 |
| `python main.py search bitcoin --out messages.csv` | 2026-11-25 13:21 | 20 | $0.000556 |

`profile` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "subscriber_count": 9873301,
  "photo_count": 106,
  "video_count": 47,
  "link_count": 203
}
```
