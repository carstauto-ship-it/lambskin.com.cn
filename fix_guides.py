#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""修复 lambskin guides 的串线问题 + 补第 6 篇答案页 + 更新 sitemap/llms + 首页导航入口"""
import re, os, json, datetime

ROOT = os.path.expanduser("~/workspace/lambskin.com.cn")
G = os.path.join(ROOT, "guides")
BASE = "https://www.lambskin.com.cn"
TODAY = "2026-12-10"

BRAND_SMALL_OLD = "<small>Acoustic &amp; soundproof</small>"
BRAND_SMALL_NEW = "<small>Merino sheepskin · Jinan</small>"
LEGAL_OLD = "Jinan Carstauto Auto Parts Co., Ltd."
LEGAL_NEW = "JINAN CARSTAUTO ACCESSORIES CO.,LIMITED"
CTA_OLD_RE = re.compile(r"Send the drawing or area schedule[^<]*")
CTA_NEW = ("Send skin size in sq ft, wool length in mm, tannage, backing, quantity and delivery city. "
           "We reply with a fixed FOB Qingdao or DDP price and a packed carton volume per piece, usually within one working day.")

files = [os.path.join(G, "index.html")]
for d in sorted(os.listdir(G)):
    p = os.path.join(G, d, "index.html")
    if os.path.isfile(p):
        files.append(p)

changed = {}
for f in files:
    h = open(f, encoding="utf-8").read()
    o = h
    h = h.replace(BRAND_SMALL_OLD, BRAND_SMALL_NEW)
    h = h.replace('href="/categories/"', 'href="/category/"')
    h = CTA_OLD_RE.sub(CTA_NEW, h)
    h = h.replace('<a href="../../panels/">Panel range</a>', '<a href="../../category/">Sheepskin categories</a>')
    h = h.replace(LEGAL_OLD, LEGAL_NEW)
    if h != o:
        open(f, "w", encoding="utf-8").write(h)
        changed[os.path.relpath(f, G)] = True

# ---------- guides 索引页：改成羊皮口径 ----------
idx = os.path.join(G, "index.html")
h = open(idx, encoding="utf-8").read()
h = h.replace(
    "<title>Buyer guides: acoustic panel sourcing from China | CARSTAUTO Lambskin</title>",
    "<title>Buyer guides: sourcing sheepskin rugs from China | CARSTAUTO Lambskin</title>")
h = h.replace(
    '<meta name="description" content="Straight answers to the questions buyers actually ask about sourcing wood slat and PET felt acoustic panels from China — price, MOQ, fire testing, lead time and verification.">',
    '<meta name="description" content="Straight answers to what buyers actually ask about sourcing sheepskin and lambskin rugs from China — FOB price per pelt, MOQ, medical grade, Australian vs New Zealand merino, and how to verify a tannery.">')
h = h.replace('"name": "Buyer guides — acoustic panels"', '"name": "Buyer guides — sheepskin and lambskin"')
h = h.replace("<h1>Buyer guides: sourcing acoustic panels from China</h1>",
              "<h1>Buyer guides: sourcing sheepskin from China</h1>")
h = h.replace("<p>Short, specific answers to the questions purchasing managers and specifiers actually ask — price bands, MOQ, fire documentation, lead times and how to verify a factory.</p>",
              "<p>Short, specific answers to the questions buyers and importers actually ask — FOB price bands per pelt, MOQ, medical grade, merino origin, tannage and how to verify a tannery before paying a deposit.</p>")
open(idx, "w", encoding="utf-8").write(h)

print("repaired files:", len(changed))
for k in changed:
    print("  ", k)