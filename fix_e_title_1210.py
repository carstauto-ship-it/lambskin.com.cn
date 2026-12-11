#!/usr/bin/env python3
"""E 站 lambskin.com.cn 标题超长（>60）修剪，幂等，口径对齐 A 站 fix_a_title_len.py：
1) 去掉 " | CARSTAUTO Lambskin" / " | CARSTAUTO" 品牌后缀；
2) 仍超长则按词边界硬截到 <=60，去尾部 em dash / 连字符 / 逗号 / 空格；
3) 同步 og:title（无 twitter:title）。
默认 dry-run；--apply 才写盘。
用法：python3 fix_e_title_1210.py [--apply]
"""
import argparse, html, os, re

MAX = 60
REPO = os.path.expanduser("~/workspace/lambskin.com.cn")


def shrink(title):
    t = title.strip()
    t = re.sub(r"\s*\|\s*CARSTAUTO(?:\s+Lambskin)?$", "", t).strip()
    if len(t) <= MAX:
        return t
    cut = t[:MAX].rsplit(" ", 1)[0].rstrip("—-·– ,")
    return cut


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()

    changed, samples, remain = 0, [], []
    for dp, dn, fn in os.walk(REPO):
        if ".git" in dp.split(os.sep):
            continue
        for name in fn:
            if not name.endswith(".html"):
                continue
            p = os.path.join(dp, name)
            rel = os.path.relpath(p, REPO)
            h = open(p, encoding="utf-8", errors="replace").read()
            m = re.search(r"<title>(.*?)</title>", h, re.S)
            if not m:
                continue
            orig = re.sub(r"\s+", " ", m.group(1)).strip()
            if len(orig) <= MAX:
                continue
            new = shrink(orig)
            if not new or len(new) > MAX:
                remain.append((rel, len(new), new))
                continue
            if len(samples) < 25:
                samples.append((rel, len(orig), len(new), new))
            changed += 1
            if a.apply:
                h2 = h.replace("<title>%s</title>" % m.group(1), "<title>%s</title>" % new, 1)
                # title 捕获串本身已是 HTML 转义态，og:title 保持同串，不再二次 escape
                h2 = re.sub(r'(property="og:title" content=")[^"]*(")',
                            lambda mm: mm.group(1) + new + mm.group(2), h2, count=1)
                open(p, "w", encoding="utf-8").write(h2)

    print("mode=", "APPLY" if a.apply else "DRY-RUN", " 待改标题=", changed, " 仍超限=", len(remain))
    for rel, o, n, new in samples:
        print(f"  {o}->{n}  {rel}\n        {new}")
    for rel, n, new in remain:
        print("  REMAIN", rel, n, new)


if __name__ == "__main__":
    main()
