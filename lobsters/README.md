# Lobsters API

[English](#english) · [中文](#中文)

## English

This repo reads public Lobsters data with Python or curl. You can read the front page, the newest stories and a tag's stories, plus a story's details, its comments, and a user's profile. You need one EveryInfra API key and no platform account or cookie. These 5 capabilities cost $0.79 per 1,000 calls, and failed calls are not charged. All 6 capabilities: <https://everyinfra.com/en/lobsters-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lobsters_en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/lobsters
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py hot --out hot.csv
python main.py tag rust --out tag.csv
python main.py story "<story url>" --out story.json
python main.py comments "<story url>" --out comments.csv
python main.py user jcs --out user.json
```

- For `story` and `comments`, pass a link like https://lobste.rs/s/<short_id>, or just the short_id; the `url` from a `hot` or `tag` row works.
- For `user`, pass a username (for example jcs) or https://lobste.rs/u/<username>.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- `--pages N` follows `next_page_token` for N pages. Each page counts as one call.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lobsters_en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"lobsters","action":"trending","params":{}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `tag_posts`, `post_detail`, `comments`, and `profile` are in [examples/curl.sh](examples/curl.sh).

### Price

| `action` | Per 1,000 calls |
|---|---|
| `trending` | $0.79 |
| `tag_posts` | $0.79 |
| `post_detail` | $0.79 |
| `comments` | $0.79 |
| `profile` | $0.79 |

- Billing is per call, about $0.00079 each. Failed calls, parameter errors and authentication failures are not charged, and neither are empty results.
- Each page fetched with `--pages` counts as one call.

### All endpoints and prices

6 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Trending | `trending` | $0.79 |
| Latest posts | `latest_posts` | $0.79 |
| Tag posts | `tag_posts` | $0.79 |
| Post details | `post_detail` | $0.79 |
| Comments | `comments` | $0.79 |
| Details | `profile` | $0.79 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/lobsters-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lobsters_en_all>

### Fields

These are the fields that the 5 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `trending` (trending)

| Field | Meaning |
|---|---|
| `id` | Short code of the story (such as 5kmyma) on story rows; on `comments`, the comment's short code. |
| `url` | Link on Lobsters: the story's discussion page, or on `profile` the user's profile page. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `upvote_count` | Net score, upvotes minus downvotes; the site does not show the two separately. |
| `comment_count` | Number of comments on the story. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `tags` | Array of tags. |
| `links` | The links submitted with the story. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `rank` | Position of the row in this response, from 1. |
| `collected_at` | When this data was collected (ISO 8601, UTC). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `text` | The story's own text, absent for stories that are only a link; on `comments`, the comment as plain text. |

All parameters and fields: <https://everyinfra.com/en/lobsters-api/trending?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lobsters_en_fields_trending>

#### `tag_posts` (tag posts)

| Field | Meaning |
|---|---|
| `id` | Short code of the story (such as 5kmyma) on story rows; on `comments`, the comment's short code. |
| `url` | Link on Lobsters: the story's discussion page, or on `profile` the user's profile page. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `upvote_count` | Net score, upvotes minus downvotes; the site does not show the two separately. |
| `comment_count` | Number of comments on the story. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `tags` | Array of tags. |
| `links` | The links submitted with the story. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `rank` | Position of the row in this response, from 1. |
| `collected_at` | When this data was collected (ISO 8601, UTC). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/lobsters-api/tag_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lobsters_en_fields_tag_posts>

#### `post_detail` (post details)

| Field | Meaning |
|---|---|
| `id` | Short code of the story (such as 5kmyma) on story rows; on `comments`, the comment's short code. |
| `url` | Link on Lobsters: the story's discussion page, or on `profile` the user's profile page. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `upvote_count` | Net score, upvotes minus downvotes; the site does not show the two separately. |
| `comment_count` | Number of comments on the story. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `tags` | Array of tags. |
| `links` | The links submitted with the story. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `collected_at` | When this data was collected (ISO 8601, UTC). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/lobsters-api/post_detail?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lobsters_en_fields_post_detail>

#### `comments` (comments)

| Field | Meaning |
|---|---|
| `id` | Short code of the story (such as 5kmyma) on story rows; on `comments`, the comment's short code. |
| `post_id` | Short code of the story the comment belongs to. |
| `text` | The story's own text, absent for stories that are only a link; on `comments`, the comment as plain text. |
| `text_html` | The comment as HTML, with its formatting. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `upvote_count` | Net score, upvotes minus downvotes; the site does not show the two separately. |
| `depth` | Nesting level of the comment as the page gives it; `parent_id` tells which comment it replies to. |
| `rank` | Position of the row in this response, from 1. |
| `post_comment_count` | Number of comments on the story, repeated on every comment row. |
| `collected_at` | When this data was collected (ISO 8601, UTC). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `parent_id` | Short code of the comment being replied to; present only on replies to another comment. |

All parameters and fields: <https://everyinfra.com/en/lobsters-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lobsters_en_fields_comments>

#### `profile` (profile or object details)

| Field | Meaning |
|---|---|
| `username` | Username (@handle). |
| `url` | Link on Lobsters: the story's discussion page, or on `profile` the user's profile page. |
| `display_name` | Display name; can differ from username. |
| `avatar_url` | Avatar image link. |
| `collected_at` | When this data was collected (ISO 8601, UTC). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/lobsters-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lobsters_en_fields_profile>

### Tested

Before release, we ran the 5 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py hot --out hot.csv` | 2026-12-06 01:26 | 25 | $0.000792 |
| `python main.py tag rust --out tag.csv` | 2026-12-06 01:26 | 25 | $0.000792 |
| `python main.py story "<story url>" --out story.json` | 2026-12-06 01:26 | 1 | $0.000792 |
| `python main.py comments "<story url>" --out comments.csv` | 2026-12-06 01:26 | 110 | $0.000792 |
| `python main.py user jcs --out user.json` | 2026-12-06 01:26 | 1 | $0.000792 |

## 中文

本仓库用 Python 或 curl 读 Lobsters 公开数据：读首页热门、最新帖子和标签下的帖子，帖子详情、评论和用户资料。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 5 个接口每千次 $0.79，失败不收费。这个平台全部 6 个接口：<https://everyinfra.com/lobsters-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lobsters_zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/lobsters
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py hot --out hot.csv
python main.py tag rust --out tag.csv
python main.py story "<帖子链接>" --out story.json
python main.py comments "<帖子链接>" --out comments.csv
python main.py user jcs --out user.json
```

- `story` 和 `comments` 传 https://lobste.rs/s/<short_id> 形式的链接，也可以只传 short_id；可用 `hot`、`tag` 结果里的 `url`。
- `user` 传用户名（如 jcs）或 https://lobste.rs/u/<用户名>。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- `--pages N` 按 `next_page_token` 翻页，每翻一页算一次调用。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lobsters_zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"lobsters","action":"trending","params":{}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`tag_posts`、`post_detail`、`comments`、`profile` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 首页热门 | `trending` | $0.79 |
| 标签下的帖子 | `tag_posts` | $0.79 |
| 内容详情 | `post_detail` | $0.79 |
| 评论 | `comments` | $0.79 |
| 主页或对象详情 | `profile` | $0.79 |

- 按调用次数计费，每次约 $0.00079。失败、参数错误和鉴权失败不收费，空结果也不收费。
- `--pages` 翻的每一页算一次调用。

### 全部接口和价格

这个平台线上共 6 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 首页热门 | `trending` | $0.79 |
| 最新帖子 | `latest_posts` | $0.79 |
| 标签下的帖子 | `tag_posts` | $0.79 |
| 内容详情 | `post_detail` | $0.79 |
| 评论 | `comments` | $0.79 |
| 主页或对象详情 | `profile` | $0.79 |

每个接口的参数和返回字段：<https://everyinfra.com/lobsters-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lobsters_zh_all>

### 返回字段

下面是这 5 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `trending`（首页热门）

| 字段 | 含义 |
|---|---|
| `id` | 编号：story 的 short_id（如 5kmyma，trending、latest_posts、tag_posts、post_detail），或评论的 short_id（comments）。 |
| `url` | Lobsters 上的链接：story 的讨论页（trending、latest_posts、tag_posts、post_detail），或用户主页（profile）。 |
| `title` | 标题。 |
| `upvote_count` | 净得分：赞减踩（story 和评论都有）；平台不分开给赞和踩。 |
| `comment_count` | story 的评论数（trending、latest_posts、tag_posts、post_detail）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `tags` | 标签数组。 |
| `links` | story 提交的外部链接列表（trending、latest_posts、tag_posts、post_detail）。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `rank` | 这一行在这一次结果里的位置，从 1 开始（trending、latest_posts、tag_posts、comments）。 |
| `collected_at` | 这条数据的抓取时刻（ISO 8601，UTC）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `text` | 正文：story 自带的文字（没有自带文字的链接 story 没有这个字段），或评论的纯文本（comments）。 |

完整参数和字段：<https://everyinfra.com/lobsters-api/trending?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lobsters_zh_fields_trending>

#### `tag_posts`（标签下的帖子）

| 字段 | 含义 |
|---|---|
| `id` | 编号：story 的 short_id（如 5kmyma，trending、latest_posts、tag_posts、post_detail），或评论的 short_id（comments）。 |
| `url` | Lobsters 上的链接：story 的讨论页（trending、latest_posts、tag_posts、post_detail），或用户主页（profile）。 |
| `title` | 标题。 |
| `upvote_count` | 净得分：赞减踩（story 和评论都有）；平台不分开给赞和踩。 |
| `comment_count` | story 的评论数（trending、latest_posts、tag_posts、post_detail）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `tags` | 标签数组。 |
| `links` | story 提交的外部链接列表（trending、latest_posts、tag_posts、post_detail）。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `rank` | 这一行在这一次结果里的位置，从 1 开始（trending、latest_posts、tag_posts、comments）。 |
| `collected_at` | 这条数据的抓取时刻（ISO 8601，UTC）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/lobsters-api/tag_posts?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lobsters_zh_fields_tag_posts>

#### `post_detail`（内容详情）

| 字段 | 含义 |
|---|---|
| `id` | 编号：story 的 short_id（如 5kmyma，trending、latest_posts、tag_posts、post_detail），或评论的 short_id（comments）。 |
| `url` | Lobsters 上的链接：story 的讨论页（trending、latest_posts、tag_posts、post_detail），或用户主页（profile）。 |
| `title` | 标题。 |
| `upvote_count` | 净得分：赞减踩（story 和评论都有）；平台不分开给赞和踩。 |
| `comment_count` | story 的评论数（trending、latest_posts、tag_posts、post_detail）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `tags` | 标签数组。 |
| `links` | story 提交的外部链接列表（trending、latest_posts、tag_posts、post_detail）。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `collected_at` | 这条数据的抓取时刻（ISO 8601，UTC）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/lobsters-api/post_detail?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lobsters_zh_fields_post_detail>

#### `comments`（评论）

| 字段 | 含义 |
|---|---|
| `id` | 编号：story 的 short_id（如 5kmyma，trending、latest_posts、tag_posts、post_detail），或评论的 short_id（comments）。 |
| `post_id` | 评论所在 story 的 short_id（comments）。 |
| `text` | 正文：story 自带的文字（没有自带文字的链接 story 没有这个字段），或评论的纯文本（comments）。 |
| `text_html` | 评论带格式的 HTML 原文（comments）。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `upvote_count` | 净得分：赞减踩（story 和评论都有）；平台不分开给赞和踩。 |
| `depth` | 评论的嵌套层级（comments），照页面给的数；谁回复谁以 parent_id 为准。 |
| `rank` | 这一行在这一次结果里的位置，从 1 开始（trending、latest_posts、tag_posts、comments）。 |
| `post_comment_count` | 这个 story 的评论数（comments），来自这一次的汇总。 |
| `collected_at` | 这条数据的抓取时刻（ISO 8601，UTC）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `parent_id` | 被回复的那条评论的 short_id（comments），回复别的评论时才有。 |

完整参数和字段：<https://everyinfra.com/lobsters-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lobsters_zh_fields_comments>

#### `profile`（主页或对象详情）

| 字段 | 含义 |
|---|---|
| `username` | 用户名（@handle）。 |
| `url` | Lobsters 上的链接：story 的讨论页（trending、latest_posts、tag_posts、post_detail），或用户主页（profile）。 |
| `display_name` | 显示名，可能与 username 不同。 |
| `avatar_url` | 头像图片链接。 |
| `collected_at` | 这条数据的抓取时刻（ISO 8601，UTC）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/lobsters-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lobsters_zh_fields_profile>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 5 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py hot --out hot.csv` | 2026-12-06 01:26 | 25 | $0.000792 |
| `python main.py tag rust --out tag.csv` | 2026-12-06 01:26 | 25 | $0.000792 |
| `python main.py story "<帖子链接>" --out story.json` | 2026-12-06 01:26 | 1 | $0.000792 |
| `python main.py comments "<帖子链接>" --out comments.csv` | 2026-12-06 01:26 | 110 | $0.000792 |
| `python main.py user jcs --out user.json` | 2026-12-06 01:26 | 1 | $0.000792 |

`post_detail` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "hfgpx2",
  "title": "Rex is now available to everyone",
  "upvote_count": 93,
  "comment_count": 110,
  "tags": [
    "release"
  ],
  "posted_at": "2026-12-03T18:37:43+00:00"
}
```
