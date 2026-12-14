"""Lemmy API 示例（Lemmy API in Python）。

  python main.py search linux --out search.csv            # 搜帖子 / search posts
  python main.py community technology --out community.csv # 社区帖子 / community posts
  python main.py comments technology --out comments.csv   # 社区评论 / comments
"""
import argparse

from everyinfra import fetch, report

SORTS = ["active", "hot", "most_comments", "new", "new_comments", "top"]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="按关键词搜帖子 / search posts")
    s.add_argument("keyword")
    s.add_argument("--sort", choices=SORTS, help="排序 / sort order")
    s.add_argument("--instance", help="实例域名，默认 lemmy.world / instance")
    c = sub.add_parser("community", help="社区的帖子 / a community's posts")
    c.add_argument("community")
    c.add_argument("--sort", choices=SORTS, help="排序 / sort order")
    co = sub.add_parser("comments", help="社区帖子下的评论 / comments on a community's posts")
    co.add_argument("community")
    co.add_argument("--max-comments", type=int, help="每个帖子最多读几条评论，1-200 / comments per post")
    for x in (s, c, co):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "search":
        params = {"keyword": a.keyword, **({"sort": a.sort} if a.sort else {}), **({"instance": a.instance} if a.instance else {})}
        rows, charged = fetch("search", params)
    elif a.cmd == "community":
        params = {"community": a.community, **({"sort": a.sort} if a.sort else {})}
        rows, charged = fetch("community", params)
    else:
        params = {"community": a.community, **({"max_comments": a.max_comments} if a.max_comments else {})}
        rows, charged = fetch("comments", params)
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
