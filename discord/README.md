# Discord API

[English](#english) · [中文](#中文)

## English

This repo reads public Discord data with Python or curl. You can search public servers by keyword, browse the server directory, and read a server's details from an invite link. You need one EveryInfra API key and no platform account or cookie. These 3 capabilities cost $1.39 per 1,000 calls, and failed calls are not charged. All 4 capabilities: <https://everyinfra.com/en/discord-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=discord_en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/discord
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search gaming --out servers.csv
python main.py directory --out directory.csv
python main.py server discord.gg/limewire
```

- `search` covers the public server directory, not messages inside servers.
- For `server`, pass an invite code, discord.gg/<code> or discord.com/invite/<code>. It reads public details and does not join the server.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=discord_en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"discord","action":"search","params":{"keyword":"gaming"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `directory` and `server` are in [examples/curl.sh](examples/curl.sh).

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $1.39 |
| `directory` | $1.39 |
| `server` | $1.39 |

- Billing is per call, about $0.0014 each. Failed calls, parameter errors and authentication failures are not charged, and neither are empty results.

### All endpoints and prices

4 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Search | `search` | $1.39 |
| Directory | `directory` | $1.39 |
| Server | `server` | $1.39 |
| User search | `search_users` | $1.39 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/discord-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=discord_en_all>

### Fields

These are the fields that the 3 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `url` | Link to the record on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `member_count` | Total number of members in the server. |
| `online_count` | Number of members currently online. |
| `boost_count` | Server Boost count (paid boosts from members). |
| `vanity_url_code` | Custom short invite link. |
| `language` | Content language code (for example zh, en) as judged by the platform; it can be wrong. |
| `icon_url` | Server icon. |
| `banner_url` | Banner image. |
| `verification_level` | Verification level (the requirement to join). |
| `directory_url` | Link to the server's directory page. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

In this test `vanity_url_code` was empty. Not every record has a value for it.

All parameters and fields: <https://everyinfra.com/en/discord-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=discord_en_fields_search>

#### `directory` (directory)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `url` | Link to the record on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `member_count` | Total number of members in the server. |
| `online_count` | Number of members currently online. |
| `boost_count` | Server Boost count (paid boosts from members). |
| `vanity_url_code` | Custom short invite link. |
| `language` | Content language code (for example zh, en) as judged by the platform; it can be wrong. |
| `categories` | Server categories. |
| `keywords` | Keyword tags. |
| `icon_url` | Server icon. |
| `banner_url` | Banner image. |
| `verification_level` | Verification level (the requirement to join). |
| `directory_url` | Link to the server's directory page. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/discord-api/directory?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=discord_en_fields_directory>

#### `server` (server)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `url` | Link to the record on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `member_count` | Total number of members in the server. |
| `online_count` | Number of members currently online. |
| `boost_count` | Server Boost count (paid boosts from members). |
| `invite_code` | Invite code (the part after discord.gg/). |
| `vanity_url_code` | Custom short invite link. |
| `icon_url` | Server icon. |
| `banner_url` | Banner image. |
| `verification_level` | Verification level (the requirement to join). |
| `nsfw_level` | NSFW level. |
| `channel_name` | Channel name. |
| `channel_type` | Channel type (text, voice or forum). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/discord-api/server?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=discord_en_fields_server>

### Tested

Before release, we ran the 3 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search gaming --out servers.csv` | 2026-11-29 19:27 | 20 | $0.001389 |
| `python main.py directory --out directory.csv` | 2026-11-29 19:28 | 20 | $0.001389 |
| `python main.py server discord.gg/limewire` | 2026-11-29 19:28 | 1 | $0.001389 |

## 中文

本仓库用 Python 或 curl 读 Discord 公开数据：按关键词搜公开服务器，浏览服务器目录，用邀请链接读服务器资料。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 3 个接口每千次 $1.39，失败不收费。这个平台全部 4 个接口：<https://everyinfra.com/discord-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=discord_zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/discord
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search gaming --out servers.csv
python main.py directory --out directory.csv
python main.py server discord.gg/limewire
```

- `search` 查公开服务器目录，不搜服务器里的消息。
- `server` 传邀请码、discord.gg/<code> 或 discord.com/invite/<code>，只读公开信息，不会加入服务器。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=discord_zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"discord","action":"search","params":{"keyword":"gaming"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`directory`、`server` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $1.39 |
| 目录与社区发现 | `directory` | $1.39 |
| 服务器资料 | `server` | $1.39 |

- 按调用次数计费，每次约 $0.0014。失败、参数错误和鉴权失败不收费，空结果也不收费。

### 全部接口和价格

这个平台线上共 4 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $1.39 |
| 目录与社区发现 | `directory` | $1.39 |
| 服务器资料 | `server` | $1.39 |
| 用户搜索 | `search_users` | $1.39 |

每个接口的参数和返回字段：<https://everyinfra.com/discord-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=discord_zh_all>

### 返回字段

下面是这 3 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `name` | 名称。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `member_count` | 服务器总成员数。 |
| `online_count` | 当前在线数。 |
| `boost_count` | 服务器 Boost 数（成员付费加成）。 |
| `vanity_url_code` | 自定义邀请短链。 |
| `language` | 内容语言代码（如 zh、en），由平台判定，可能不准。 |
| `icon_url` | 服务器图标。 |
| `banner_url` | 横幅图。 |
| `verification_level` | 验证等级（进入门槛）。 |
| `directory_url` | 服务器目录页链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

这次实测里 `vanity_url_code` 是空的，不是每条记录都有。

完整参数和字段：<https://everyinfra.com/discord-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=discord_zh_fields_search>

#### `directory`（目录与社区发现）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `name` | 名称。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `member_count` | 服务器总成员数。 |
| `online_count` | 当前在线数。 |
| `boost_count` | 服务器 Boost 数（成员付费加成）。 |
| `vanity_url_code` | 自定义邀请短链。 |
| `language` | 内容语言代码（如 zh、en），由平台判定，可能不准。 |
| `categories` | 服务器分类。 |
| `keywords` | 关键词标签。 |
| `icon_url` | 服务器图标。 |
| `banner_url` | 横幅图。 |
| `verification_level` | 验证等级（进入门槛）。 |
| `directory_url` | 服务器目录页链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/discord-api/directory?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=discord_zh_fields_directory>

#### `server`（服务器资料）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `name` | 名称。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `member_count` | 服务器总成员数。 |
| `online_count` | 当前在线数。 |
| `boost_count` | 服务器 Boost 数（成员付费加成）。 |
| `invite_code` | 邀请码（discord.gg/ 后面那段）。 |
| `vanity_url_code` | 自定义邀请短链。 |
| `icon_url` | 服务器图标。 |
| `banner_url` | 横幅图。 |
| `verification_level` | 验证等级（进入门槛）。 |
| `nsfw_level` | NSFW 分级。 |
| `channel_name` | 频道名。 |
| `channel_type` | 频道类型（文字/语音/论坛）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/discord-api/server?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=discord_zh_fields_server>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 3 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search gaming --out servers.csv` | 2026-11-29 19:27 | 20 | $0.001389 |
| `python main.py directory --out directory.csv` | 2026-11-29 19:28 | 20 | $0.001389 |
| `python main.py server discord.gg/limewire` | 2026-11-29 19:28 | 1 | $0.001389 |

`server` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "1046979304547954728",
  "text": "The new LimeWire",
  "member_count": 1916972,
  "online_count": 30650,
  "boost_count": 8
}
```
