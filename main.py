"""小红书 API 示例（Xiaohongshu / RedNote API in Python）。

  python main.py search 露营装备 --out notes.csv          # 按关键词搜笔记 / search notes
  python main.py note "<笔记链接>"                          # 笔记详情 / note detail
  python main.py comments "<笔记链接>" --out comments.csv  # 笔记评论 / comments
  python main.py user <user_id>                            # 博主主页 / creator profile
  python main.py posts <user_id> --pages 2 --out posts.csv # 博主的笔记，翻 2 页 / a creator's notes

笔记链接用搜索结果里的 url（带 xsec_token），不要手动删掉参数。
Use the note url from search results as is; keep its xsec_token query parameter.
"""
import argparse

from everyinfra import fetch, report

SORTS = ["relevance", "newest", "most_liked", "most_commented", "most_collected"]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="按关键词搜笔记 / search notes by keyword")
    s.add_argument("keyword")
    s.add_argument("--sort", choices=SORTS, help="排序 / sort order")
    n = sub.add_parser("note", help="笔记详情 / one note")
    n.add_argument("url")
    c = sub.add_parser("comments", help="笔记评论 / comments of one note")
    c.add_argument("url")
    u = sub.add_parser("user", help="博主主页 / creator profile")
    u.add_argument("user_id")
    ps = sub.add_parser("posts", help="博主发布的笔记 / a creator's notes")
    ps.add_argument("user_id")
    for x in (s, c, ps):
        x.add_argument("--pages", type=int, default=1, help="最多翻几页，每页算一次调用 / max pages, one call each")
    for x in (s, n, c, u, ps):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "search":
        params = {"keyword": a.keyword, **({"sort": a.sort} if a.sort else {})}
        rows, charged = fetch("search", params, a.pages)
    elif a.cmd == "note":
        rows, charged = fetch("note", {"url": a.url})
    elif a.cmd == "comments":
        rows, charged = fetch("comments", {"url": a.url}, a.pages)
    elif a.cmd == "user":
        rows, charged = fetch("profile", {"user_id": a.user_id})
    else:
        rows, charged = fetch("user_posts", {"user_id": a.user_id}, a.pages)
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
