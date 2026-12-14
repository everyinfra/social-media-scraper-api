# Lemmy API

[English](#english) · [中文](#中文)

## English

This repo reads public Lemmy data with Python or curl. You can search posts by keyword, read a community's posts, and read the comments on a community's posts. You need one EveryInfra API key and no platform account or cookie. These 3 capabilities cost $1.39 per 1,000 calls, and failed calls are not charged. All 4 capabilities: <https://everyinfra.com/en/lemmy-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lemmy_en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/lemmy
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search linux --out search.csv
python main.py community technology --out community.csv
python main.py comments technology --out comments.csv
```

- Every command queries lemmy.world by default; `search` takes `--instance` for another instance, and a community on another instance is written name@instance.
- `comments` reads a community's posts and expands their comments; it does not take a single post link.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lemmy_en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"lemmy","action":"search","params":{"keyword":"linux"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `community` and `comments` are in [examples/curl.sh](examples/curl.sh).

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $1.39 |
| `community` | $1.39 |
| `comments` | $1.39 |

- Billing is per call, about $0.0014 each. Failed calls, parameter errors and authentication failures are not charged, and neither are empty results.
- `search` is billed by the rows you ask for: every 20 rows count as one call, and blocks that come back with no rows are not charged.
- `community` is billed by the rows you ask for: every 20 rows count as one call, and blocks that come back with no rows are not charged.
- `comments` is billed by the rows you ask for: every 10 rows count as one call, and blocks that come back with no rows are not charged.

### All endpoints and prices

4 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Search | `search` | $1.39 |
| Community | `community` | $1.39 |
| News feed | `feed` | $1.39 |
| Comments | `comments` | $1.39 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/lemmy-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lemmy_en_all>

### Fields

These are the fields that the 3 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `body` | Body text. |
| `url` | Link to the record on the platform. |
| `community` | Community name. |
| `community_url` | Community link. |
| `instance` | The instance (server) it belongs to. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_url` | Link to the author's profile on the platform. |
| `score` | Net score (upvotes minus downvotes). |
| `upvote_count` | Number of upvotes. |
| `downvote_count` | Number of downvotes. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `is_nsfw` | Whether it is adult (NSFW) content. |
| `is_locked` | Whether it is locked (new comments not allowed). |
| `is_featured` | Whether it is pinned as featured. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `external_url` | External link the post points to. |
| `thumbnail_url` | Thumbnail link, lower resolution than image_url. |
| `embed_title` | Title of the external link. |
| `updated_at` | Edit time. |

All parameters and fields: <https://everyinfra.com/en/lemmy-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lemmy_en_fields_search>

#### `community` (community)

| Field | Meaning |
|---|---|
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `body` | Body text. |
| `url` | Link to the record on the platform. |
| `external_url` | External link the post points to. |
| `community` | Community name. |
| `community_url` | Community link. |
| `instance` | The instance (server) it belongs to. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_url` | Link to the author's profile on the platform. |
| `score` | Net score (upvotes minus downvotes). |
| `upvote_count` | Number of upvotes. |
| `downvote_count` | Number of downvotes. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `thumbnail_url` | Thumbnail link, lower resolution than image_url. |
| `embed_title` | Title of the external link. |
| `is_nsfw` | Whether it is adult (NSFW) content. |
| `is_locked` | Whether it is locked (new comments not allowed). |
| `is_featured` | Whether it is pinned as featured. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `id` | The record's unique ID on the platform. |
| `updated_at` | Edit time. |

All parameters and fields: <https://everyinfra.com/en/lemmy-api/community?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lemmy_en_fields_community>

#### `comments` (comments)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_url` | Link to the author's profile on the platform. |
| `score` | Net score (upvotes minus downvotes). |
| `upvote_count` | Number of upvotes. |
| `downvote_count` | Number of downvotes. |
| `depth` | Nesting depth of the comment. |
| `is_deleted` | Whether it has been deleted. |
| `post_url` | Post link. |
| `post_title` | Post title. |
| `community` | Community name. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/lemmy-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lemmy_en_fields_comments>

### Tested

Before release, we ran the 3 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search linux --out search.csv` | 2026-12-06 09:45 | 20 | $0.001389 |
| `python main.py community technology --out community.csv` | 2026-12-06 09:45 | 20 | $0.001389 |
| `python main.py comments technology --out comments.csv` | 2026-12-06 09:45 | 10 | $0.001389 |

## 中文

本仓库用 Python 或 curl 读 Lemmy 公开数据：按关键词搜帖子，读社区的帖子和社区帖子下的评论。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 3 个接口每千次 $1.39，失败不收费。这个平台全部 4 个接口：<https://everyinfra.com/lemmy-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lemmy_zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/lemmy
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search linux --out search.csv
python main.py community technology --out community.csv
python main.py comments technology --out comments.csv
```

- 所有命令默认在 lemmy.world 上查，`search` 可用 `--instance` 换实例；跨实例的社区写成 name@instance。
- `comments` 按社区读帖子并展开评论，不按单个帖子链接查。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lemmy_zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"lemmy","action":"search","params":{"keyword":"linux"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`community`、`comments` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $1.39 |
| 社区资料 | `community` | $1.39 |
| 评论 | `comments` | $1.39 |

- 按调用次数计费，每次约 $0.0014。失败、参数错误和鉴权失败不收费，空结果也不收费。
- `search` 按要的条数计费，每 20 条算一次调用，没返回数据的部分不收费。
- `community` 按要的条数计费，每 20 条算一次调用，没返回数据的部分不收费。
- `comments` 按要的条数计费，每 10 条算一次调用，没返回数据的部分不收费。

### 全部接口和价格

这个平台线上共 4 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $1.39 |
| 社区资料 | `community` | $1.39 |
| 信息流 | `feed` | $1.39 |
| 评论 | `comments` | $1.39 |

每个接口的参数和返回字段：<https://everyinfra.com/lemmy-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lemmy_zh_all>

### 返回字段

下面是这 3 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `title` | 标题。 |
| `body` | 正文。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `community` | 社区名。 |
| `community_url` | 社区链接。 |
| `instance` | 所在实例(服务器)。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_url` | 作者在原平台的主页链接。 |
| `score` | 净得分（顶减踩）。 |
| `upvote_count` | 顶数。 |
| `downvote_count` | 踩数。 |
| `comment_count` | 评论数。 |
| `is_nsfw` | 是否为成人内容。 |
| `is_locked` | 是否锁定（禁止新评论）。 |
| `is_featured` | 是否为置顶精选。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `external_url` | 帖子指向的外部链接。 |
| `thumbnail_url` | 缩略图链接，分辨率低于 image_url。 |
| `embed_title` | 外链的标题。 |
| `updated_at` | 编辑时间。 |

完整参数和字段：<https://everyinfra.com/lemmy-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lemmy_zh_fields_search>

#### `community`（社区资料）

| 字段 | 含义 |
|---|---|
| `title` | 标题。 |
| `body` | 正文。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `external_url` | 帖子指向的外部链接。 |
| `community` | 社区名。 |
| `community_url` | 社区链接。 |
| `instance` | 所在实例(服务器)。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_url` | 作者在原平台的主页链接。 |
| `score` | 净得分（顶减踩）。 |
| `upvote_count` | 顶数。 |
| `downvote_count` | 踩数。 |
| `comment_count` | 评论数。 |
| `thumbnail_url` | 缩略图链接，分辨率低于 image_url。 |
| `embed_title` | 外链的标题。 |
| `is_nsfw` | 是否为成人内容。 |
| `is_locked` | 是否锁定（禁止新评论）。 |
| `is_featured` | 是否为置顶精选。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `id` | 该记录在原平台上的唯一标识。 |
| `updated_at` | 编辑时间。 |

完整参数和字段：<https://everyinfra.com/lemmy-api/community?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lemmy_zh_fields_community>

#### `comments`（评论）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_url` | 作者在原平台的主页链接。 |
| `score` | 净得分（顶减踩）。 |
| `upvote_count` | 顶数。 |
| `downvote_count` | 踩数。 |
| `depth` | 评论层级深度。 |
| `is_deleted` | 是否已删除。 |
| `post_url` | 帖子链接。 |
| `post_title` | 帖子标题。 |
| `community` | 社区名。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/lemmy-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lemmy_zh_fields_comments>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 3 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search linux --out search.csv` | 2026-12-06 09:45 | 20 | $0.001389 |
| `python main.py community technology --out community.csv` | 2026-12-06 09:45 | 20 | $0.001389 |
| `python main.py comments technology --out comments.csv` | 2026-12-06 09:45 | 10 | $0.001389 |

`community` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "title": "China fired satellite weapon at missile in unprecedented space test, sources say",
  "score": "77",
  "upvote_count": "78",
  "downvote_count": "1",
  "comment_count": "6",
  "posted_at": "2026-12-05T22:09:17.108640+00:00"
}
```
