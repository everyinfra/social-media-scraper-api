"""Reddit API 示例（Reddit API in Python）。

  python main.py search "camping gear" --out posts.csv           # 按关键词搜帖子 / search posts
  python main.py post "<帖子链接>" --out post.json               # 单帖详情 / one post
  python main.py comments "<帖子链接>" --out comments.csv        # 帖子评论 / comments
  python main.py subreddit CampingGear --out subreddit_posts.csv # 社区帖子 / subreddit posts
  python main.py user <username>                                 # 用户资料 / user profile
"""
import argparse

from everyinfra import fetch, report

SORTS = ["relevance", "newest", "popular", "rising", "top", "controversial"]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="按关键词搜帖子 / search posts by keyword")
    s.add_argument("keyword")
    s.add_argument("--sort", choices=SORTS, help="排序 / sort order")
    po = sub.add_parser("post", help="单帖详情 / one post")
    po.add_argument("url")
    c = sub.add_parser("comments", help="帖子评论 / comments of one post")
    c.add_argument("url")
    su = sub.add_parser("subreddit", help="社区帖子 / posts of one subreddit")
    su.add_argument("subreddit")
    su.add_argument("--sort", choices=SORTS, help="排序 / sort order")
    u = sub.add_parser("user", help="用户资料 / user profile")
    u.add_argument("username")
    for x in (s, po, c, su, u):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "search":
        params = {"keyword": a.keyword, **({"sort": a.sort} if a.sort else {})}
        rows, charged = fetch("search", params)
    elif a.cmd == "post":
        rows, charged = fetch("post_detail", {"url": a.url})
    elif a.cmd == "comments":
        rows, charged = fetch("comments", {"url": a.url})
    elif a.cmd == "subreddit":
        params = {"subreddit": a.subreddit, **({"sort": a.sort} if a.sort else {})}
        rows, charged = fetch("subreddit_posts", params)
    else:
        rows, charged = fetch("profile", {"username": a.username})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
