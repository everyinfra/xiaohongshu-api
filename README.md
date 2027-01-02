# 小红书 API（Xiaohongshu / RedNote API）

[中文](#中文) · [English](#english) · [![GitMCP](https://img.shields.io/badge/GitMCP-Docs-111827?style=flat-square)](https://gitmcp.io/everyinfra/xiaohongshu-api) [![DeepWiki](https://img.shields.io/badge/DeepWiki-Wiki-0F172A?style=flat-square)](https://deepwiki.com/everyinfra/xiaohongshu-api)

## 中文

> **⚡ 30 秒拿 Key 开跑（23 项小红书同步接口 · `$5.56/1K` 起 · 同步调用失败不收费 · 同一把 Key 通用 184 平台 / 1,914 项 API + 17 种 AI 搜索）**  
> [🔑 免费注册领 API Key (控制台)](https://everyinfra.com/app?ref=d1-xhs-app-1227) · [⚡ 免注册秒买 Key ($10起)](https://everyinfra.com/prepaid?ref=d1-xhs-prepaid-1227) · [📖 23 项接口与参数](https://everyinfra.com/xiaohongshu-api?ref=d1-xhs-api-1227) · [💲 透明美元价目](https://everyinfra.com/pricing?ref=d1-xhs-price-1227) · [🤖 远程 MCP 接入](https://everyinfra.com/mcp-server?ref=d1-xhs-mcp-1227)

本仓库用 Python 或 curl 读小红书公开数据：按关键词搜笔记，读笔记详情和评论，查博主主页和他发布的笔记。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 5 个接口每千次 $5.56，按调用次数美元计费，支持单 Key 消费上限与速率限制。全部 21 个接口：<https://everyinfra.com/xiaohongshu-api?utm_source=github&utm_medium=example_repo&utm_campaign=xiaohongshu-api&utm_content=zh_intro>

只想下载图片和视频、导出笔记：[xiaohongshu-downloader](https://github.com/everyinfra/xiaohongshu-downloader)  
**进阶 23 接口实战配方（`comments_batch` 批量评论 + 蒲公英 `pgy_content_square` + 选品 + n8n/LangChain/LlamaIndex/CrewAI + 8 篇生产指南）**：见 [COOKBOOK.md](./COOKBOOK.md) · [视频演示](https://www.youtube.com/watch?v=k8MffCphXJY) · [官网小红书 API 专题](https://everyinfra.com/en/xiaohongshu-api?ref=d1-xhs-api-1227)

### 快速开始

```bash
git clone https://github.com/everyinfra/xiaohongshu-api.git
cd xiaohongshu-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search 露营装备 --out notes.csv
python main.py note "<笔记链接>" --out note.json
python main.py comments "<笔记链接>" --out comments.csv
python main.py user <user_id>
python main.py posts <user_id> --pages 2 --out posts.csv
```

- 笔记链接用 `search` 结果里的 `url`，连同 `xsec_token` 参数原样传入，不要删参数。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- `--pages N` 按 `next_page_token` 翻页，每翻一页算一次调用。
- `search`、`user_posts` 返回的正文可能是摘要（分别约 60 字、100 字以内），要全文用 `note`。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=xiaohongshu-api&utm_content=zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"xiaohongshu","action":"search","params":{"keyword":"露营装备"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`note`、`comments`、`profile`、`user_posts` 的写法见 [examples/curl.sh](examples/curl.sh)。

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

免安装只读远程 HTTPS MCP 端点为 `POST https://api.everyinfra.com/mcp`（中国大陆直连 `https://api-cn.everyinfra.com/mcp`，`10` 个固定元工具中 `9/10` 标注 `readOnlyHint: true`、`10/10` 标注 `destructiveHint: false`），并支持单次 `max_cost_usd`（`HTTP 422 max_cost_exceeded`）、单 Key `spend_limit_usd`（`HTTP 403`）与 24 小时 `Idempotency-Key` 去重（`HTTP 409`）。完整步骤见 <https://everyinfra.com/mcp-server?ref=d1-xhs-sec-0102>

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $5.56 |
| 笔记详情 | `note` | $5.56 |
| 评论 | `comments` | $5.56 |
| 主页或对象详情 | `profile` | $5.56 |
| 用户内容 | `user_posts` | $5.56 |

- 按调用次数计费，每次约 $0.0056，无月费，可在控制台设置单 Key 消费上限与 RPM 速率限制。
- `note`：笔记已删或不可见时也算一次调用。
- `comments`：帖子没有评论时也算一次调用。
- `--pages` 翻的每一页算一次调用。

### 全部接口和价格

这个平台线上共 21 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $5.56 |
| 主页或对象详情 | `profile` | $5.56 |
| 用户内容 | `user_posts` | $5.56 |
| 笔记详情 | `note` | $5.56 |
| 视频详情 | `video` | $5.56 |
| 评论 | `comments` | $5.56 |
| 多链接评论批量采集 | `comments_batch` | $5.56 |
| 评论回复 | `sub_comments` | $5.56 |
| 用户搜索 | `search_users` | $5.56 |
| 话题内容 | `hashtag` | $5.56 |
| 热榜 | `trending` | $5.56 |
| 商品搜索 | `product_search` | $5.56 |
| 商品详情 | `product_detail` | $5.56 |
| 评价 | `reviews` | $5.56 |
| 粉丝列表 | `followers_list` | $5.56 |
| 关注列表 | `following_list` | $5.56 |
| 搜索联想词 | `search_suggest` | $5.56 |
| 笔记发布地点 | `note_location` | $5.56 |
| 话题详情 | `hashtag_detail` | $5.56 |
| 首页分类频道 | `feed_categories` | $5.56 |
| 蒲公英内容广场搜索 | `pgy_content_square` | $16.00 |

每个接口的参数和返回字段：<https://everyinfra.com/xiaohongshu-api?utm_source=github&utm_medium=example_repo&utm_campaign=xiaohongshu-api&utm_content=zh_all>

### 返回字段

下面是这 5 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在小红书上的链接。 |
| `title` | 标题。 |
| `text` | 笔记正文或评论内容。 |
| `like_count` | 点赞数。 |
| `collect_count` | 收藏数。 |
| `comment_count` | 评论数。 |
| `share_count` | 分享/转发数。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `image_url` | 图片链接。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_id` | 作者的用户 ID，可直接传给 profile、user_posts。 |
| `avatar_url` | 头像图片链接。 |
| `author_url` | 作者主页链接，不带访问令牌，未登录的浏览器打不开；用 author_id 调 profile 返回的 url 可以直接打开。 |
| `is_video` | 是否视频笔记。 |
| `next_page_token` | 翻页游标：同一页每行的值相同，原样作为下一次请求的 page_token 就取下一页，其余参数保持不变；为空或没有这个字段表示没有下一页。 |
| `video_url` | 视频播放地址（mp4），带签名、会过期，要留存请及时下载。 |
| `duration_sec` | 视频时长，单位秒。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `is_cooperation_note` | 是否为品牌商业合作笔记（search、note）；拿不到这一项时没有这个字段。 |
| `updated_at` | 笔记最后编辑时间（search、note；ISO 8601，UTC）；没编辑过时可能与 posted_at 接近或缺省。 |
| `author_red_id` | 作者的小红书号：评论类结果（comments、comments_batch、sub_comments）是评论者的，note、search 是笔记作者的。 |
| `duration_seconds` | 时长，单位秒。 |
| `video_width` | 视频画面宽度（像素，search、video）。 |
| `video_height` | 视频画面高度（像素，search、video）。 |

完整参数和字段：<https://everyinfra.com/xiaohongshu-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=xiaohongshu-api&utm_content=zh_fields_search>

#### `note`（笔记详情）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在小红书上的链接。 |
| `title` | 标题。 |
| `text` | 笔记正文或评论内容。 |
| `like_count` | 点赞数。 |
| `collect_count` | 收藏数。 |
| `comment_count` | 评论数。 |
| `share_count` | 分享/转发数。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `ip_location` | 小红书展示的 IP 归属地（省份/国家），平台强制显示，非用户填写。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_id` | 作者的用户 ID，可直接传给 profile、user_posts。 |
| `is_video` | 是否视频笔记。 |
| `avatar_url` | 头像图片链接。 |
| `author_url` | 作者主页链接，不带访问令牌，未登录的浏览器打不开；用 author_id 调 profile 返回的 url 可以直接打开。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `images` | 图片链接列表。 |
| `tags` | 标签列表：note 是笔记的话题标签；profile 是主页上展示的个人标签（如星座、地区）；reviews 是这条评价被打上的评价标签（如 质量很好），没有时没有这个字段。 |
| `topics` | 笔记的话题列表，每项是话题名称 name 和话题页 ID topic_id；topic_id 可以直接传给 hashtag 读这个话题下的笔记。 |
| `has_goods` | 笔记是否挂了商品（note）。 |
| `is_cooperation_note` | 是否为品牌商业合作笔记（search、note）；拿不到这一项时没有这个字段。 |
| `author_red_id` | 作者的小红书号：评论类结果（comments、comments_batch、sub_comments）是评论者的，note、search 是笔记作者的。 |
| `author_is_verified` | 作者是否官方认证（note、search）。 |
| `language` | 内容语言代码（如 zh、en），由平台判定，可能不准。 |

完整参数和字段：<https://everyinfra.com/xiaohongshu-api/note?utm_source=github&utm_medium=example_repo&utm_campaign=xiaohongshu-api&utm_content=zh_fields_note>

#### `comments`（评论）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `text` | 笔记正文或评论内容。 |
| `like_count` | 点赞数。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `ip_location` | 小红书展示的 IP 归属地（省份/国家），平台强制显示，非用户填写。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_id` | 作者的用户 ID，可直接传给 profile、user_posts。 |
| `sub_comment_count` | 该条评论下的回复数（楼中楼）。 |
| `note_id` | 笔记 ID，评论类能力用它回指所属笔记。 |
| `note_url` | 所属笔记链接。 |
| `next_page_token` | 翻页游标：同一页每行的值相同，原样作为下一次请求的 page_token 就取下一页，其余参数保持不变；为空或没有这个字段表示没有下一页。 |
| `images` | 图片链接列表。 |
| `is_author` | 这条评论是不是笔记作者本人写的。 |
| `author_avatar_url` | 评论者的头像链接（comments、comments_batch、sub_comments）。 |
| `author_red_id` | 作者的小红书号：评论类结果（comments、comments_batch、sub_comments）是评论者的，note、search 是笔记作者的。 |
| `author_is_ai_agent` | 评论者是不是平台标记的 AI 账号；这次没拿到这一项时没有这个字段。 |
| `comment_tags` | 评论标签（comments、comments_batch、sub_comments），每项 type（is_author 作者、note_first 首评、user_top 置顶、product_review 商品评价等）与 text（展示文字，可能是中文或英文）；没有标签时为空数组。 |
| `sub_comments` | 评论自带的前几条回复（comments、comments_batch），每条与 sub_comments 接口的行同形；只是其中几条，总数看 sub_comment_count，要取全请调 sub_comments。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/xiaohongshu-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=xiaohongshu-api&utm_content=zh_fields_comments>

#### `profile`（主页或对象详情）

| 字段 | 含义 |
|---|---|
| `user_id` | 用户在原平台的唯一 ID。 |
| `nickname` | 用户昵称。 |
| `red_id` | 小红书号，用户自定义的可搜索 ID，区别于内部 user_id。 |
| `url` | 该记录在小红书上的链接。 |
| `bio` | 个人简介，账号自己填写的文本。 |
| `follower_count` | 粉丝数。 |
| `following_count` | 关注数。 |
| `like_collect_count` | 主页上的「获赞与收藏」：该账号笔记累计获得的点赞数与被收藏数之和。 |
| `post_count` | 发布内容总数。 |
| `gender` | 用户性别，按主页展示值给出，可能为空。 |
| `ip_location` | 小红书展示的 IP 归属地（省份/国家），平台强制显示，非用户填写。 |
| `avatar_url` | 头像图片链接。 |
| `is_verified` | 是否为平台认证账号（蓝V等）。 |
| `tags` | 标签列表：note 是笔记的话题标签；profile 是主页上展示的个人标签（如星座、地区）；reviews 是这条评价被打上的评价标签（如 质量很好），没有时没有这个字段。 |
| `like_count` | 点赞数。 |
| `collect_count` | 收藏数。 |
| `location` | 地理位置描述，原文透传，格式随平台而异。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/xiaohongshu-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=xiaohongshu-api&utm_content=zh_fields_profile>

#### `user_posts`（用户内容）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在小红书上的链接。 |
| `title` | 标题。 |
| `text` | 笔记正文或评论内容。 |
| `like_count` | 点赞数。 |
| `collect_count` | 收藏数。 |
| `comment_count` | 评论数。 |
| `share_count` | 分享/转发数。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `image_url` | 图片链接。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_id` | 作者的用户 ID，可直接传给 profile、user_posts。 |
| `avatar_url` | 头像图片链接。 |
| `author_url` | 作者主页链接，不带访问令牌，未登录的浏览器打不开；用 author_id 调 profile 返回的 url 可以直接打开。 |
| `is_video` | 是否视频笔记。 |
| `next_page_token` | 翻页游标：同一页每行的值相同，原样作为下一次请求的 page_token 就取下一页，其余参数保持不变；为空或没有这个字段表示没有下一页。 |
| `video_url` | 视频播放地址（mp4），带签名、会过期，要留存请及时下载。 |
| `duration_sec` | 视频时长，单位秒。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `images` | 图片链接列表。 |
| `is_goods_note` | 是否带货笔记（search、user_posts）。 |
| `is_pinned` | 是否作者主页置顶的笔记（user_posts）；置顶笔记排在最前面，按发布时间分析时要排除。 |
| `duration_seconds` | 时长，单位秒。 |

完整参数和字段：<https://everyinfra.com/xiaohongshu-api/user_posts?utm_source=github&utm_medium=example_repo&utm_campaign=xiaohongshu-api&utm_content=zh_fields_user_posts>

### 和小红书开放平台的区别

小红书有官方开放平台，但我们 2026-11-20 核对的公开文档里没有读公开笔记、评论、搜索结果的接口。它面向商家授权的商品、订单、电子面单，另有 OAuth 2.0 账号登录。EveryInfra 读公开内容，用一把 API Key 调，不用向小红书申请授权。

出处（2026-11-20 核对）：

- <https://open.xiaohongshu.com/document/developer/file/1>
- <https://openaccount.xiaohongshu.com/>

### 常见问题

**调用时要不要提供小红书账号或 Cookie？**

不用，请求头带 `Authorization: Bearer` 和 API Key 就能调，请求体写 `platform`、`action` 和能力参数。不用扫码、维护登录状态，也不用开浏览器。

**怎么收费？失败了收不收钱？有免费额度吗？**

按调用次数计费，每千次 $5.56 起，无月费，支持单 Key 消费上限与速率限制，详见上面「价格」；`urls` 传多个链接时每个算一次。试用额度要在控制台领取。价格见 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=xiaohongshu-api&utm_content=zh_faq>

**能把小红书接口接进 Claude、Cursor 吗？**

能，远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key，不用装本地程序。Claude、Cursor、ChatGPT、Claude Code 配置见 <https://everyinfra.com/mcp-server/xiaohongshu?utm_source=github&utm_medium=example_repo&utm_campaign=xiaohongshu-api&utm_content=zh_faq>。Agent 能自己搜小红书内容、读评论、查账号。

**用小红书数据要注意哪些合规问题？**

EveryInfra 服务条款要求你自行确保数据用法符合适用法律和相关平台条款，禁止用于违法、侵犯隐私或知识产权，或批量抓取用于骚扰、欺诈等恶意用途。用到昵称、头像等个人信息时，只留业务用得上的字段。

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 5 条。

| 命令 | 时间（UTC+8） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search 露营装备 --out notes.csv` | 2026-11-20 11:38 | 20 | $0.005556 |
| `python main.py note "<笔记链接>" --out note.json` | 2026-11-20 11:39 | 1 | $0.005556 |
| `python main.py comments "<笔记链接>" --out comments.csv` | 2026-11-20 11:39 | 2 | $0.005556 |
| `python main.py user <user_id>` | 2026-11-20 11:39 | 1 | $0.005556 |
| `python main.py posts <user_id> --pages 2 --out posts.csv` | 2026-11-20 11:39 | 42 | $0.011112 |

`note` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "6af4604f000000001400ef53",
  "title": "☝️第一次露营 先体验，真的不用买一大堆装备",
  "text": "😂 想露营，又不想买一大堆装备？我懂！\n\t\n是不是有时候看到别人露营，觉得好像很舒服？\n\t\n无须搭帐篷、煮点东西、坐在户…",
  "like_count": 57,
  "collect_count": 32,
  "comment_count": 2,
  "share_count": 15,
  "posted_at": "2026-11-11T12:32:15+00:00",
  "is_video": false,
  "ip_location": "马来西亚"
}
```

## English

> **⚡ Start in 30 Seconds (23 Sync Xiaohongshu APIs · from `$5.56/1K` USD · Failed synchronous calls are not charged · Same key unlocks 184 platforms / 1,914 APIs + 17 AI search tools)**  
> [🔑 Get API Key (Console)](https://everyinfra.com/app?ref=d1-xhs-app-1227) · [⚡ Instant Prepaid Key ($10+)](https://everyinfra.com/en/prepaid?ref=d1-xhs-prepaid-1227) · [📖 23 XHS APIs](https://everyinfra.com/en/xiaohongshu-api?ref=d1-xhs-api-1227) · [💲 Pricing (USD)](https://everyinfra.com/en/pricing?ref=d1-xhs-price-1227) · [🤖 Remote MCP Server](https://everyinfra.com/en/mcp-server?ref=d1-xhs-mcp-1227)

This repo reads public Xiaohongshu (RedNote) data with Python or curl. You can search notes by keyword, read note details and comments, and look up a creator's profile and posts. You need one EveryInfra API key and no platform account or cookie. These 5 capabilities cost $5.56 per 1,000 calls, billed pay-as-you-go in USD with per-key spend caps and RPM limits. All 21 capabilities: <https://everyinfra.com/en/xiaohongshu-api?utm_source=github&utm_medium=example_repo&utm_campaign=xiaohongshu-api&utm_content=en_intro>

To download images and videos or export notes, use [xiaohongshu-downloader](https://github.com/everyinfra/xiaohongshu-downloader).

### Quick start

```bash
git clone https://github.com/everyinfra/xiaohongshu-api.git
cd xiaohongshu-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search 露营装备 --out notes.csv
python main.py note "<note url>" --out note.json
python main.py comments "<note url>" --out comments.csv
python main.py user <user_id>
python main.py posts <user_id> --pages 2 --out posts.csv
```

- Take the note link from the `url` field of a `search` result. Pass it unchanged, with its `xsec_token` parameter. Do not remove parameters.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- `--pages N` follows `next_page_token` for N pages. Each page counts as one call.
- The text in `search` results may be a summary of about 60 characters. In `user_posts` results it may be up to about 100 characters. Use `note` for the full text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=xiaohongshu-api&utm_content=en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"xiaohongshu","action":"search","params":{"keyword":"露营装备"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `note`, `comments`, `profile`, and `user_posts` are in [examples/curl.sh](examples/curl.sh).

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

Connect the zero-install read-only remote HTTPS MCP server at `POST https://api.everyinfra.com/mcp` (`10` fixed meta-tools: `9/10 readOnlyHint: true`, `10/10 destructiveHint: false`), backed by per-request `max_cost_usd` (`HTTP 422 max_cost_exceeded`), per-key `spend_limit_usd` (`HTTP 403` via `POST /api/v1/customer-keys`), and 24-hour `Idempotency-Key` deduplication (`HTTP 409`). Full steps: <https://everyinfra.com/en/mcp-server?ref=d1-xhs-sec-0102>

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $5.56 |
| `note` | $5.56 |
| `comments` | $5.56 |
| `profile` | $5.56 |
| `user_posts` | $5.56 |

- Billing is transparent pay-as-you-go USD (about $0.0056/call, $5.56 per 1,000 calls) with per-key USD spend caps and RPM rate limits.
- `note` also counts as one call when the note is deleted or private.
- `comments` also counts as one call when the post has no comments.
- Each page fetched with `--pages` counts as one call.
- Prices for the other 12 Xiaohongshu capabilities are on the platform page: <https://everyinfra.com/en/xiaohongshu-api?utm_source=github&utm_medium=example_repo&utm_campaign=xiaohongshu-api&utm_content=en_pricing>

### All endpoints and prices

21 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Search | `search` | $5.56 |
| Details | `profile` | $5.56 |
| Posts by user | `user_posts` | $5.56 |
| Note details | `note` | $5.56 |
| Video details | `video` | $5.56 |
| Comments | `comments` | $5.56 |
| Comments from multiple URLs | `comments_batch` | $5.56 |
| Comment replies | `sub_comments` | $5.56 |
| User search | `search_users` | $5.56 |
| Hashtag | `hashtag` | $5.56 |
| Trending | `trending` | $5.56 |
| Product search | `product_search` | $5.56 |
| Product details | `product_detail` | $5.56 |
| Reviews | `reviews` | $5.56 |
| Follower list | `followers_list` | $5.56 |
| Following list | `following_list` | $5.56 |
| Search suggestions | `search_suggest` | $5.56 |
| Note location | `note_location` | $5.56 |
| Hashtag detail | `hashtag_detail` | $5.56 |
| Feed categories | `feed_categories` | $5.56 |
| Pugongying note search | `pgy_content_square` | $16.00 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/xiaohongshu-api?utm_source=github&utm_medium=example_repo&utm_campaign=xiaohongshu-api&utm_content=en_all>

### Fields

These are the fields that the 5 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | The record's link on Xiaohongshu. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Note body or comment text. note and hashtag return the full body; search and user_posts may return a truncated excerpt (up to about 60 and 100 characters respectively). |
| `like_count` | Like count. |
| `collect_count` | Save count. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `share_count` | Shares. null means not disclosed, not 0. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `image_url` | Image link. |
| `author_name` | Author's display name. |
| `author_id` | The author's user ID. |
| `avatar_url` | Avatar image link. |
| `author_url` | The author's profile link. |
| `is_video` | Whether the note is a video note. |
| `next_page_token` | Page token (search, comments, sub_comments, user_posts, search_users, hashtag): pass it back unchanged as page_token, with the other parameters the same, to fetch the next page. |
| `video_url` | Video playback link (MP4), signed and expiring; download promptly if you need to keep it. null for image notes or when not returned. |
| `duration_sec` | Video length in seconds. null for image notes or when it was not returned this time. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `is_cooperation_note` | Whether the note is a paid brand collaboration (search, note); absent when this could not be determined. |
| `updated_at` | Time the note was last edited (search, note; ISO 8601, UTC). |
| `author_red_id` | The author's Xiaohongshu ID: on comment results (comments, comments_batch, sub_comments) the commenter's, on note the note author's. |
| `duration_seconds` | Duration in seconds. null for content that is not video or audio. |
| `video_width` | Video frame width in pixels (search, video). |
| `video_height` | Video frame height in pixels (search, video). |

All parameters and fields: <https://everyinfra.com/en/xiaohongshu-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=xiaohongshu-api&utm_content=en_fields_search>

#### `note` (note details)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | The record's link on Xiaohongshu. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Note body or comment text. note and hashtag return the full body; search and user_posts may return a truncated excerpt (up to about 60 and 100 characters respectively). |
| `like_count` | Like count. |
| `collect_count` | Save count. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `share_count` | Shares. null means not disclosed, not 0. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `ip_location` | IP location (province or country) that Xiaohongshu displays; not entered by the user. |
| `author_name` | Author's display name. |
| `author_id` | The author's user ID. |
| `is_video` | Whether the note is a video note. |
| `avatar_url` | Avatar image link. |
| `author_url` | The author's profile link. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `images` | Image links. |
| `tags` | Tag list: on note, the note's topic tags; on profile, the personal tags shown on the profile page (such as star sign or region); on reviews, the review tags the store attaches, such as good quality, absent when there are none. |
| `topics` | The note's topics, each with a name and a topic_id (the topic page ID). |
| `has_goods` | Whether the note has a product attached (note). |
| `is_cooperation_note` | Whether the note is a paid brand collaboration (search, note); absent when this could not be determined. |
| `author_red_id` | The author's Xiaohongshu ID: on comment results (comments, comments_batch, sub_comments) the commenter's, on note the note author's. |
| `author_is_verified` | Whether the author is officially verified (note, search). |
| `language` | Content language code (for example zh, en) as judged by the platform; it can be wrong. |

All parameters and fields: <https://everyinfra.com/en/xiaohongshu-api/note?utm_source=github&utm_medium=example_repo&utm_campaign=xiaohongshu-api&utm_content=en_fields_note>

#### `comments` (comments)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `text` | Note body or comment text. note and hashtag return the full body; search and user_posts may return a truncated excerpt (up to about 60 and 100 characters respectively). |
| `like_count` | Like count. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `ip_location` | IP location (province or country) that Xiaohongshu displays; not entered by the user. |
| `author_name` | Author's display name. |
| `author_id` | The author's user ID. |
| `sub_comment_count` | Number of replies under this comment. |
| `note_id` | Note ID. |
| `note_url` | Link to the note the comment belongs to. |
| `next_page_token` | Page token (search, comments, sub_comments, user_posts, search_users, hashtag): pass it back unchanged as page_token, with the other parameters the same, to fetch the next page. |
| `images` | Image links. |
| `is_author` | Whether the note's author wrote this comment. null means this item was not returned this time, not false. |
| `author_avatar_url` | The commenter's avatar link (comments, comments_batch, sub_comments). |
| `author_red_id` | The author's Xiaohongshu ID: on comment results (comments, comments_batch, sub_comments) the commenter's, on note the note author's. |
| `author_is_ai_agent` | Whether the commenter is an account the platform marks as AI; absent when this item was not returned. |
| `comment_tags` | Comment tags (comments, comments_batch, sub_comments). |
| `sub_comments` | The first few replies that come with the comment (comments, comments_batch). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/xiaohongshu-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=xiaohongshu-api&utm_content=en_fields_comments>

#### `profile` (profile or object details)

| Field | Meaning |
|---|---|
| `user_id` | User's unique ID on the platform. |
| `nickname` | Display name of the account. |
| `red_id` | Xiaohongshu ID: the searchable ID the account holder chooses, different from the internal user_id. |
| `url` | The record's link on Xiaohongshu. |
| `bio` | Profile bio written by the account; may contain line breaks and emoji. |
| `follower_count` | Follower count. |
| `following_count` | Accounts followed. null means not disclosed, not 0. |
| `like_collect_count` | The profile's likes-and-saves total: likes received plus saves across the account's notes. like_count and collect_count give the two parts. |
| `post_count` | Total posts. null means not disclosed, not 0. |
| `gender` | Gender as shown on the profile; may be empty. |
| `ip_location` | IP location (province or country) that Xiaohongshu displays; not entered by the user. |
| `avatar_url` | Avatar image link. |
| `is_verified` | Whether the platform verified the account. null means it cannot be determined. |
| `tags` | Tag list: on note, the note's topic tags; on profile, the personal tags shown on the profile page (such as star sign or region); on reviews, the review tags the store attaches, such as good quality, absent when there are none. |
| `like_count` | Like count. |
| `collect_count` | Save count. |
| `location` | Location description passed through as is; the format varies by platform. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/xiaohongshu-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=xiaohongshu-api&utm_content=en_fields_profile>

#### `user_posts` (user content)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | The record's link on Xiaohongshu. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Note body or comment text. note and hashtag return the full body; search and user_posts may return a truncated excerpt (up to about 60 and 100 characters respectively). |
| `like_count` | Like count. |
| `collect_count` | Save count. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `share_count` | Shares. null means not disclosed, not 0. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `image_url` | Image link. |
| `author_name` | Author's display name. |
| `author_id` | The author's user ID. |
| `avatar_url` | Avatar image link. |
| `author_url` | The author's profile link. |
| `is_video` | Whether the note is a video note. |
| `next_page_token` | Page token (search, comments, sub_comments, user_posts, search_users, hashtag): pass it back unchanged as page_token, with the other parameters the same, to fetch the next page. |
| `video_url` | Video playback link (MP4), signed and expiring; download promptly if you need to keep it. null for image notes or when not returned. |
| `duration_sec` | Video length in seconds. null for image notes or when it was not returned this time. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `images` | Image links. |
| `is_goods_note` | Whether the note is a shoppable note that carries product links (search, user_posts). |
| `is_pinned` | Whether the note is pinned to the top of the author's profile (user_posts). |
| `duration_seconds` | Duration in seconds. null for content that is not video or audio. |

All parameters and fields: <https://everyinfra.com/en/xiaohongshu-api/user_posts?utm_source=github&utm_medium=example_repo&utm_campaign=xiaohongshu-api&utm_content=en_fields_user_posts>

### Xiaohongshu open platform vs. this API

Xiaohongshu has an official open platform. In the public docs we checked on 2026-11-20, we found no endpoint that reads public notes, comments, or search results. The open platform covers merchant-authorized products, orders, and electronic waybills. The developer portal offers OAuth 2.0 account login. EveryInfra reads public content with one API key. You do not need to apply to Xiaohongshu for authorization.

Sources (checked 2026-11-20):

- <https://open.xiaohongshu.com/document/developer/file/1>
- <https://openaccount.xiaohongshu.com/>

### FAQ

**Do I need a Xiaohongshu account or cookie to call the API?**

No. Send the `Authorization: Bearer` header with your API key. The request body holds `platform`, `action`, and the capability parameters. You do not scan a QR code, keep a login session, or open a browser.

**How much does it cost? Are failed calls charged? Is there a free allowance?**

Billing is transparent pay-as-you-go USD from $5.56 per 1,000 calls with per-key USD spend caps and RPM limits. When `urls` holds several links, each link counts as one call. Trial credit can be claimed in the console. Prices: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=xiaohongshu-api&utm_content=en_faq>

**Can I connect the Xiaohongshu API to Claude or Cursor?**

Yes. The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. You install no local program. Setup for Claude, Cursor, ChatGPT, and Claude Code: <https://everyinfra.com/en/mcp-server/xiaohongshu?utm_source=github&utm_medium=example_repo&utm_campaign=xiaohongshu-api&utm_content=en_faq>. An agent can then search Xiaohongshu content, read comments, and look up accounts by itself.

**What legal points apply when I use Xiaohongshu data?**

The EveryInfra Terms of Service require you to make sure your use of the data follows applicable law and the terms of the relevant platform. Do not use the data for anything illegal or anything that violates privacy or intellectual property rights. Do not use bulk scraping for harassment, fraud, or other abuse. When you use personal information such as nicknames and avatars, keep only the fields your business needs.

### Tested

Before release, we ran the 5 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search 露营装备 --out notes.csv` | 2026-11-20 11:38 | 20 | $0.005556 |
| `python main.py note "<note url>" --out note.json` | 2026-11-20 11:39 | 1 | $0.005556 |
| `python main.py comments "<note url>" --out comments.csv` | 2026-11-20 11:39 | 2 | $0.005556 |
| `python main.py user <user_id>` | 2026-11-20 11:39 | 1 | $0.005556 |
| `python main.py posts <user_id> --pages 2 --out posts.csv` | 2026-11-20 11:39 | 42 | $0.011112 |

<!-- ecosystem-shelf -->
## Official EveryInfra Ecosystem (184 Platforms · 1,914 Capabilities (Data APIs 164/1,842 + SEO / GEO 20/72) + 17 AI Search)

- **Cloud CLI** (no local Chrome/cookies): [`everyinfra/everyinfra-cli`](https://github.com/everyinfra/everyinfra-cli) (`npx @everyinfra/cli` · `uvx --from everyinfra-cli everyinfra`)
- **Dify Marketplace Official Plugin**: [EveryInfra on Dify Marketplace](https://marketplace.dify.ai/plugins/everyinfra/everyinfra)
- **n8n Verified Community Node**: [`n8n-nodes-everyinfra@0.2.12`](https://github.com/everyinfra/n8n-nodes-everyinfra)
- **Official Chrome Extension**: [EveryInfra on Chrome Web Store](https://chromewebstore.google.com/detail/gnmkblkcbedikacekhcbjklafgdifknk)
- **MCP Server & SDKs** (Node · Python · Go · Ruby · LangChain · CrewAI · LlamaIndex · Haystack · PydanticAI · OpenAI Agents · Vercel AI): [`everyinfra/everyinfra-agent-plugins`](https://github.com/everyinfra/everyinfra-agent-plugins)
- **Full API Docs & Console**: [everyinfra.com/en/docs](https://everyinfra.com/en/docs?ref=d1-repo-xhs-b1)
<!-- /ecosystem-shelf -->

## Updates

One data API test like the ones above, every day on Telegram: [t.me/everyinfra](https://t.me/everyinfra)

每天一条数据接口实测，发在 Telegram 频道：[t.me/everyinfra](https://t.me/everyinfra)

<!-- company-info -->
## Company

EveryInfra LLC · 30 N Gould St, Ste N, Sheridan, WY 82801, USA · +1 (307) 418-3419 · [everyinfra.com/en/xiaohongshu-api](https://everyinfra.com/en/xiaohongshu-api?ref=d1-xhs-api-1227)
<!-- /company-info -->

## License

MIT
