# 小红书 23 接口实战 Cookbook（Xiaohongshu / RedNote 23-API Cookbook）

> **23 个同步（sync）接口，免账号、免 Cookie、免本地浏览器**：21 项标准接口 **$5.56 / 1K**，蒲公英内容广场（`pgy_content_square`）**$16.00 / 1K**，视频字幕（`transcript`）**$16.67 / 1K**，**同步调用失败不收费**（同一把 Key 通用 184 平台 / 1,914 项能力 + 17 种 AI 搜索）。  
> **[🔑 免费注册领 API Key (控制台)](https://everyinfra.com/app?ref=d1-xhs-app-1227)** · **[⚡ 免注册秒买 Key ($10起)](https://everyinfra.com/prepaid?ref=d1-xhs-prepaid-1227)** · **[📖 23 项接口文档](https://everyinfra.com/en/xiaohongshu-api?ref=d1-xhs-api-1227)** · **[💲 透明价目](https://everyinfra.com/en/pricing?ref=d1-xhs-price-1227)** · **[🤖 远程 MCP](https://everyinfra.com/en/mcp-server?ref=d1-xhs-mcp-1227)** · [YouTube 60 秒速览](https://www.youtube.com/watch?v=k8MffCphXJY)

---

## 1. 六大商业高频场景代码配方（Python / Official SDK）

安装最新官方 SDK（零第三方依赖，内置 `Idempotency-Key` 与指数退避）：

```bash
pip install everyinfra        # v0.4.2 官方 Python SDK & CLI
export EVERYINFRA_API_KEY="ei_..."
```

```python
import os
from everyinfra import EveryInfra

ei = EveryInfra(os.environ["EVERYINFRA_API_KEY"])

# 场景 1：笔记搜索（支持多维排序与 page_token 游标翻页）— $5.56 / 1K
notes = ei.data("xiaohongshu", "search", keyword="露营装备", sort="general")

# 场景 2：评论批量导出（comments_batch，一次多条笔记 URL）— $5.56 / 1K
note_urls = [item["url"] for item in notes.get("data", {}).get("items", [])[:5] if item.get("url")]
comments = ei.data("xiaohongshu", "comments_batch", urls=note_urls)

# 场景 3：蒲公英达人内容广场筛选（pgy_content_square）— $16.00 / 1K
creators = ei.data("xiaohongshu", "pgy_content_square", keyword="美妆测评")

# 场景 4：品牌/达人账号检索与竞品发帖追踪 — $5.56 / 1K
users = ei.data("xiaohongshu", "search_users", keyword="露营")
posts = ei.data("xiaohongshu", "user_posts", user_id="<user_id>")

# 场景 5：小红书商品选品与买家评价 — $5.56 / 1K
products = ei.data("xiaohongshu", "product_search", keyword="防晒霜")
reviews = ei.data("xiaohongshu", "reviews", product_id="<product_id>")

# 场景 6：热榜与话题舆情监控 — $5.56 / 1K
hot = ei.data("xiaohongshu", "trending")
```

---

## 2. 官方深度生产指南（BL-330 – BL-337 全系列）

- [小红书搜索 API：多维排序、游标翻页与增量管道](https://everyinfra.com/en/blog/xiaohongshu-search-api-filters-sort-pagination?ref=d1-xhs-api-1227)
- [小红书评论批量导出 API：多链接与楼中楼实战](https://everyinfra.com/en/blog/xiaohongshu-comments-batch-export-api-guide?ref=d1-xhs-api-1227)
- [小红书蒲公英达人 API：内容广场筛选与投放评估](https://everyinfra.com/en/blog/xiaohongshu-pugongying-influencer-creator-api?ref=d1-xhs-api-1227)
- [小红书品牌舆情 API：话题危机监测与去重成本模型](https://everyinfra.com/en/blog/xiaohongshu-brand-sentiment-hashtag-monitoring-api?ref=d1-xhs-api-1227)
- [小红书竞品账号追踪 API：真实游标翻页与改版监控](https://everyinfra.com/en/blog/xiaohongshu-competitor-tracking-user-posts-api?ref=d1-xhs-api-1227)
- [小红书电商选品 API：商品销量、SKU 评价与退费基准](https://everyinfra.com/en/blog/xiaohongshu-ecommerce-product-search-reviews-api?ref=d1-xhs-api-1227)
- [Qovia 小红书 API 替代：翻页与账单对比](https://everyinfra.com/en/blog/qovia-xiaohongshu-api-alternative?ref=d1-xhs-api-1227)
- [小红书数据 API 对比：10 家实测与月账](https://everyinfra.com/en/blog/xiaohongshu-api-providers-comparison?ref=d1-xhs-api-1227)

---

## 3. 官方工作流与 AI Agent 货架（开箱即用）

| 生态 | 官方包 / 入口 | 小红书支持 |
|---|---|---|
| **n8n 工作流** | [`n8n-nodes-everyinfra@0.2.12`](https://www.npmjs.com/package/n8n-nodes-everyinfra) | 内置 5 个小红书零 JSON 预设 + 2 套商业工作流模板（`comments_batch` / `pgy_content_square`） |
| **LangChain / LangGraph** | [`langchain-everyinfra@0.1.1`](https://pypi.org/project/langchain-everyinfra/) | 专属 `EveryInfraXiaohongshuTool`（6 场景一键调用） |
| **LlamaIndex** | [`llama-index-tools-everyinfra`](https://pypi.org/project/llama-index-tools-everyinfra/) | `EveryInfraToolSpec.xiaohongshu_workflow()` |
| **CrewAI** | [`crewai-everyinfra`](https://pypi.org/project/crewai-everyinfra/) | `EveryInfraXiaohongshuTool` + `get_everyinfra_tools()` |
| **Claude Code / Cursor / Codex MCP** | [`everyinfra/everyinfra-agent-plugins`](https://github.com/everyinfra/everyinfra-agent-plugins) | Remote MCP `https://api.everyinfra.com/mcp`（免本地安装） |

获取 API Key：[everyinfra.com/app](https://everyinfra.com/app?ref=d1-xhs-app-1227) · 完整文档：[everyinfra.com/en/docs](https://everyinfra.com/en/docs?ref=d1-xhs-api-1227)
