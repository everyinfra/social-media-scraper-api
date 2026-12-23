# Social Media Scraper API

[English](#english) · [中文](#中文)

## English

Read public data from 20 platforms with Python or curl. Each platform has its own folder that runs on its own. You need one EveryInfra API key and no platform account or cookie.

| Platform | What the example reads | Per 1,000 calls | All endpoints |
|---|---|---|---|
| [X (Twitter)](twitter/) | Search posts by keyword, read a single post and its replies, and look up an account's profile and posts | $0.56 to $0.79 | [30](https://everyinfra.com/en/twitter-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=twitter_en_table) |
| [Reddit](reddit/) | Search posts by keyword, read a single post and its comments, list a subreddit's posts, and look up a user's profile | $0.56 to $0.79 | [25](https://everyinfra.com/en/reddit-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=reddit_en_table) |
| [Pinterest](pinterest/) | Search Pins by keyword, read a single Pin, and look up an account's profile, Pins and boards | $1.39 | [35](https://everyinfra.com/en/pinterest-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=pinterest_en_table) |
| [Telegram](telegram/) | Look up a public channel's profile and posts, and search public channel messages by keyword | $0.56 | [10](https://everyinfra.com/en/telegram-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=telegram_en_table) |
| [Discord](discord/) | Search public servers by keyword, browse the server directory, and read a server's details from an invite link | $1.39 | [4](https://everyinfra.com/en/discord-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=discord_en_table) |
| [Snapchat](snapchat/) | Read a public creator's profile, current public stories, Spotlight videos, and one video's details | $1.39 | [4](https://everyinfra.com/en/snapchat-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=snapchat_en_table) |
| [Bluesky](bluesky/) | Read a user's profile, posts, and followers, and search people by keyword | $1.39 | [5](https://everyinfra.com/en/bluesky-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=bluesky_en_table) |
| [Mastodon](mastodon/) | Read an account's profile and posts, the posts under a hashtag, and an instance's trending posts | $1.39 | [5](https://everyinfra.com/en/mastodon-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=mastodon_en_table) |
| [Truth Social](truth-social/) | Read an account's profile and posts, a single post, and trending posts | $1.39 | [5](https://everyinfra.com/en/truth-social-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=truth_social_en_table) |
| [Tumblr](tumblr/) | Read the posts under a tag, a blog's profile, and the blog's posts | $1.39 to $12.79 | [4](https://everyinfra.com/en/tumblr-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=tumblr_en_table) |
| [Medium](medium/) | Read the articles under a tag, an author's articles, and a publication's articles | $1.39 | [3](https://everyinfra.com/en/medium-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=medium_en_table) |
| [Substack](substack/) | Search newsletters by keyword and read a newsletter's profile, its posts, one post, and its comments | $1.39 | [7](https://everyinfra.com/en/substack-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=substack_en_table) |
| [Patreon](patreon/) | Browse creators by category and read a creator's profile, membership tiers, and public posts | $1.39 | [4](https://everyinfra.com/en/patreon-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=patreon_en_table) |
| [Product Hunt](producthunt/) | Read the leaderboard and a product's details, launch comments, and user reviews | $1.39 to $2.78 | [4](https://everyinfra.com/en/producthunt-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=producthunt_en_table) |
| [GitHub](github/) | Read a repository's details, its issues and pull requests and its contributors, and look up a user's profile and repositories | $0.96 | [9](https://everyinfra.com/en/github-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=github_en_table) |
| [DeviantArt](deviantart/) | Search artworks by keyword and read popular artworks, an artist's gallery, and an artist's profile | $1.39 | [4](https://everyinfra.com/en/deviantart-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=deviantart_en_table) |
| [Lemmy](lemmy/) | Search posts by keyword, read a community's posts, and read the comments on a community's posts | $1.39 | [4](https://everyinfra.com/en/lemmy-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lemmy_en_table) |
| [Gab](gab/) | Read an account's profile and public posts, a single post, and the replies to a post | $1.39 | [4](https://everyinfra.com/en/gab-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=gab_en_table) |
| [Lobsters](lobsters/) | Read the front page, the newest stories and a tag's stories, plus a story's details, its comments, and a user's profile | $0.79 | [6](https://everyinfra.com/en/lobsters-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lobsters_en_table) |
| [LowEndTalk](lowendtalk/) | Read the latest discussions and a category's discussions, plus a discussion's opening post and its comments | $0.79 | [4](https://everyinfra.com/en/lowendtalk-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lowendtalk_en_table) |

The last column is the number of live endpoints for that platform, 176 in total.

### Quick start

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/twitter
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search "camping gear"
```

For another platform, go to its folder. The commands are in that folder's README. Create the API key in the console: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=en_quickstart#quickstart>

### Claude and Cursor (MCP)

The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. EveryInfra runs the server, so you install no local program.

Claude Code:

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor and other clients that read `mcp.json` ([examples/mcp.json](examples/mcp.json)):

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Custom connectors in Claude on the web and desktop, and ChatGPT, accept only a URL. Enter <https://api.everyinfra.com/mcp/all>, sign in to EveryInfra when asked, and allow access. You do not need to enter a key. Full steps: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=en_mcp>

### Price

Billing is per call, with no monthly fee. Set per-key USD spend caps and RPM limits in the console. A few endpoints count "this item does not exist" as one call, and the platform's README says so. Prices: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=en_pricing>

Follow applicable law and each platform's terms when you use the data. When you use personal information such as nicknames and avatars, keep only the fields you need.

## 中文

20 个平台的公开数据，用 Python 或 curl 读。每个平台一个目录，能单独运行。只需一把 EveryInfra API Key，不用平台账号和 Cookie。

| 平台 | 示例里有什么 | 每千次 | 全部接口 |
|---|---|---|---|
| [X (Twitter)](twitter/) | 按关键词搜帖子，读单条帖子和回复，查账号资料和他发布的帖子 | $0.56 到 $0.79 | [30](https://everyinfra.com/twitter-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=twitter_zh_table) |
| [Reddit](reddit/) | 按关键词搜帖子，读单帖和评论，看社区（subreddit）帖子，查用户资料 | $0.56 到 $0.79 | [25](https://everyinfra.com/reddit-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=reddit_zh_table) |
| [Pinterest](pinterest/) | 按关键词搜 Pin，读单个 Pin，查账号资料、他发布的 Pin 和画板 | $1.39 | [35](https://everyinfra.com/pinterest-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=pinterest_zh_table) |
| [Telegram](telegram/) | 查公开频道资料和频道帖子，按关键词搜公开频道消息 | $0.56 | [10](https://everyinfra.com/telegram-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=telegram_zh_table) |
| [Discord](discord/) | 按关键词搜公开服务器，浏览服务器目录，用邀请链接读服务器资料 | $1.39 | [4](https://everyinfra.com/discord-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=discord_zh_table) |
| [Snapchat](snapchat/) | 读公开创作者的资料、当前公开故事、Spotlight 视频列表和单条视频详情 | $1.39 | [4](https://everyinfra.com/snapchat-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=snapchat_zh_table) |
| [Bluesky](bluesky/) | 读用户资料、发帖、粉丝列表，按关键词搜人 | $1.39 | [5](https://everyinfra.com/bluesky-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=bluesky_zh_table) |
| [Mastodon](mastodon/) | 读账号资料、账号的嘟文、话题标签下的嘟文和实例热门 | $1.39 | [5](https://everyinfra.com/mastodon-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=mastodon_zh_table) |
| [Truth Social](truth-social/) | 读账号资料、账号的帖子、单条帖子和热门帖子 | $1.39 | [5](https://everyinfra.com/truth-social-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=truth_social_zh_table) |
| [Tumblr](tumblr/) | 读标签下的帖子、博客资料和博客的帖子 | $1.39 到 $12.79 | [4](https://everyinfra.com/tumblr-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=tumblr_zh_table) |
| [Medium](medium/) | 读某个标签下的文章、作者的文章列表和刊物的文章列表 | $1.39 | [3](https://everyinfra.com/medium-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=medium_zh_table) |
| [Substack](substack/) | 按关键词搜专栏，读专栏资料、文章列表、单篇文章和评论 | $1.39 | [7](https://everyinfra.com/substack-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=substack_zh_table) |
| [Patreon](patreon/) | 按分类浏览创作者，读创作者资料、会员档位和公开帖子 | $1.39 | [4](https://everyinfra.com/patreon-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=patreon_zh_table) |
| [Product Hunt](producthunt/) | 读热榜，读产品资料、发布讨论和用户评价 | $1.39 到 $2.78 | [4](https://everyinfra.com/producthunt-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=producthunt_zh_table) |
| [GitHub](github/) | 读仓库详情、Issue 与 PR 列表和贡献者，查用户资料和用户名下的仓库 | $0.96 | [9](https://everyinfra.com/github-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=github_zh_table) |
| [DeviantArt](deviantart/) | 按关键词搜作品，读热门作品、创作者画廊和创作者资料 | $1.39 | [4](https://everyinfra.com/deviantart-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=deviantart_zh_table) |
| [Lemmy](lemmy/) | 按关键词搜帖子，读社区的帖子和社区帖子下的评论 | $1.39 | [4](https://everyinfra.com/lemmy-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lemmy_zh_table) |
| [Gab](gab/) | 读账号资料、账号的公开帖子、单条帖子和帖子的回复 | $1.39 | [4](https://everyinfra.com/gab-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=gab_zh_table) |
| [Lobsters](lobsters/) | 读首页热门、最新帖子和标签下的帖子，帖子详情、评论和用户资料 | $0.79 | [6](https://everyinfra.com/lobsters-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lobsters_zh_table) |
| [LowEndTalk](lowendtalk/) | 读最新讨论和分类下的讨论，讨论正文和评论 | $0.79 | [4](https://everyinfra.com/lowendtalk-api?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=lowendtalk_zh_table) |

「全部接口」一列是这个平台在线上一共有多少个接口，这 20 个平台合计 176 个。

### 快速开始

```bash
git clone https://github.com/everyinfra/social-media-scraper-api.git
cd social-media-scraper-api/twitter
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search "camping gear"
```

换平台就进另一个目录，命令写在那个目录的 README 里。API Key 在控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=zh_quickstart#quickstart>

### 接进 Claude、Cursor（MCP）

远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key；服务器由 EveryInfra 运行，不用装本地程序。

Claude Code：

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor 等读 `mcp.json` 的客户端（[examples/mcp.json](examples/mcp.json)）：

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Claude 网页版和桌面版的自定义连接器、ChatGPT 只能填网址：填 <https://api.everyinfra.com/mcp/all>，连接时登录 EveryInfra 并允许，不用填 Key。完整步骤见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=zh_mcp>

### 怎么收费

按调用次数计费，没有月费。支持在控制台设置单 Key 消费上限与 RPM 速率限制。个别接口查到「内容不存在」也算一次调用，写在那个平台的 README 里。价格见 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=social-media-scraper-api&utm_content=zh_pricing>

用数据时请遵守所在地法律和平台条款，用到昵称、头像等个人信息时只留业务用得上的字段。

<!-- ecosystem-shelf -->
## Official EveryInfra Ecosystem (156 Platforms · 1,595 Structured APIs)

- **Cloud CLI** (no local Chrome/cookies): [`everyinfra/everyinfra-cli`](https://github.com/everyinfra/everyinfra-cli) (`npx @everyinfra/cli` · `uvx --from everyinfra-cli everyinfra`)
- **Dify Marketplace Official Plugin**: [EveryInfra on Dify Marketplace](https://marketplace.dify.ai/plugins/everyinfra/everyinfra)
- **n8n Verified Community Node**: [`n8n-nodes-everyinfra@0.2.3`](https://github.com/everyinfra/n8n-nodes-everyinfra)
- **Official Chrome Extension**: [EveryInfra on Chrome Web Store](https://chromewebstore.google.com/detail/gnmkblkcbedikacekhcbjklafgdifknk)
- **MCP Server & SDKs** (Node · Python · Go · Ruby · LangChain · CrewAI · LlamaIndex · Haystack · PydanticAI · OpenAI Agents · Vercel AI): [`everyinfra/everyinfra-agent-plugins`](https://github.com/everyinfra/everyinfra-agent-plugins)
- **Full API Docs & Console**: [everyinfra.com/en/docs](https://everyinfra.com/en/docs?ref=d1-repo-socapi-b1)
<!-- /ecosystem-shelf -->

## Updates

One data API test like the ones above, every day on Telegram: [t.me/everyinfra](https://t.me/everyinfra)

每天一条数据接口实测，发在 Telegram 频道：[t.me/everyinfra](https://t.me/everyinfra)

<!-- company-info -->
## Company

EveryInfra LLC · 30 N Gould St, Ste N, Sheridan, WY 82801, USA · +1 (307) 418-3419 · [everyinfra.com](https://everyinfra.com/en/market?ref=d1-repo-socapi-b1)
<!-- /company-info -->

## License

MIT
