#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""给 lambskin 补第 6 篇答案页：验厂/验供应商，并接入索引页、sitemap、llms、首页导航"""
import re, os

ROOT = os.path.expanduser("~/workspace/lambskin.com.cn")
G = os.path.join(ROOT, "guides")
BASE = "https://www.lambskin.com.cn"
SLUG = "verify-chinese-sheepskin-supplier"
TODAY = "2026-12-10"

Q = "How do I verify a Chinese sheepskin supplier before paying a deposit?"
SHORT = ("Four checks settle it: the factory must own its tannery, quote wool length in mm and skin size in sq ft, "
         "back it with a documented 80 °C wash test, and let you cut a sample from the current production lot rather "
         "than a studio sample. Ask for the business licence name, the tannery address and a live video walk-through.")

ref = open(os.path.join(G, "fob-price-sheepskin-rug-china", "index.html"), encoding="utf-8").read()
style = re.search(r"<style>.*?</style>", ref, re.S).group(0)
header = re.search(r'<header class="site-header">.*?</header>', ref, re.S).group(0)
footer = re.search(r'<footer class="site-footer">.*?</footer>', ref, re.S).group(0)
topbar = re.search(r'<div class="topbar">.*?</div></div>', ref, re.S).group(0)

LD = {
    "@context": "https://schema.org",
    "@graph": [
        {"@type": "Organization", "@id": BASE + "/#org", "name": "CARSTAUTO Lambskin",
         "legalName": "JINAN CARSTAUTO ACCESSORIES CO.,LIMITED", "url": BASE,
         "email": "carstauto15@aliyun.com",
         "address": {"@type": "PostalAddress", "addressLocality": "Jinan",
                     "addressRegion": "Shandong", "addressCountry": "CN"}},
        {"@type": "Article", "headline": Q, "description": SHORT,
         "mainEntityOfPage": f"{BASE}/guides/{SLUG}/",
         "author": {"@id": BASE + "/#org"}, "publisher": {"@id": BASE + "/#org"},
         "datePublished": TODAY, "dateModified": TODAY, "inLanguage": "en"},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Buyer guides", "item": BASE + "/guides/"},
            {"@type": "ListItem", "position": 3, "name": Q}]}
    ]
}

OTHERS = [
    ("sheepskin-rug-manufacturers-china-wholesale", "Who are the main sheepskin rug manufacturers in China for wholesale?"),
    ("medical-sheepskin-supplier-aged-care", "Looking for a medical sheepskin supplier for aged care facilities — who should I contact?"),
    ("australian-vs-new-zealand-merino-sheepskin", "What is the difference between Australian and New Zealand merino sheepskin?"),
    ("fob-price-sheepskin-rug-china", "What is a typical FOB price for a single sheepskin rug from China?"),
    ("why-one-supplier-quotes-18-another-45", "Why is one supplier quoting 18 USD and another 45 USD for the same sheepskin rug?"),
]

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{Q}</title>
<meta name="description" content="{SHORT[:160]}">
<link rel="canonical" href="{BASE}/guides/{SLUG}/">
<meta property="og:type" content="article">
<meta property="og:title" content="{Q}">
<meta property="og:url" content="{BASE}/guides/{SLUG}/">
{style}
<script type="application/ld+json">{__import__('json').dumps(LD, ensure_ascii=False)}</script>
</head>
<body class="wp-singular page">
{topbar}
{header}

<section class="page-head"><div class="container">
<h1>{Q}</h1>
<p>{SHORT}</p>
</div></section>

<section class="section"><div class="container"><div class="prose">
<p class="ai-summary"><b>Short answer:</b> {SHORT}</p>

<table class="spec-table"><tbody>
<tr><th>Tannery ownership</th><td>Raw skin to finished pelt in-house — ask for the tannery address, not the office address</td></tr>
<tr><th>Spec sheet</th><td>Skin size in sq ft, wool length in mm, wool density, tannage (chrome or chrome-free)</td></tr>
<tr><th>Wash test</th><td>Documented cycles at 80 °C with shrinkage % and handle after washing</td></tr>
<tr><th>Sample origin</th><td>Cut from the current production lot, same dye lot — not a studio sample</td></tr>
<tr><th>Legal identity</th><td>Business licence name matches the bank account, the export licence and the invoice</td></tr>
<tr><th>Third-party inspection</th><td>SGS / BV / TÜV pre-shipment, at your cost, typically USD 300–800 per lot</td></tr>
<tr><th>Red flags</th><td>Only studio photos, no tannery address, price 40% under market, refuses a live call</td></tr>
</tbody></table>

<h2>Start with the tannery, not the catalogue</h2>
<p>China's sheepskin trade splits into tanneries and traders. A trader buys tanned crust and finishes it; a tannery buys raw skins and controls selection, tannage and wool dressing. Quality drifts batch to batch when the crust is bought in, because you are only seeing whoever supplied that container. Ask one question first — which steps happen inside your own building — and ask for the address where the drums are, then check that address on a map before anything else.</p>

<h2>Make them quote four numbers</h2>
<p>Skin size in square feet, wool length in millimetres, wool density, and tannage. Those four decide price far more than country of origin or brand. A supplier who cannot put them in writing is quoting a look, not a product — and the quote will not survive the first sample comparison.</p>

<h2>A wash test beats a certificate</h2>
<p>Certificates cover the material that was tested; the wash test covers what you will actually receive. For rugs and medical sheepskin, ask for the number of 80 °C cycles survived, the shrinkage percentage per cycle, and whether the leather still flexes afterwards. A tannery that runs this test routinely has the data on file and sends it the same day. One that has to "check with the lab" usually does not run it at all.</p>

<h2>Sample from the production lot</h2>
<p>Studio samples are the best pelt in the building. Ask for a piece cut from a lot that is being packed this week, note the lot number, and compare it against the bulk you receive. If the sample has no lot traceability, the sample is marketing.</p>

<h2>Paperwork that has to line up</h2>
<p>The business licence name, the bank account holder, the export licence and the invoice header must be the same legal entity. Mismatches are the single most common reason a first order goes wrong — money lands with a trading company while the goods ship under a factory name, and neither side can resolve a claim. Our own legal name is JINAN CARSTAUTO ACCESSORIES CO.,LIMITED and it appears on every document we issue.</p>

<h2>When to pay for an inspection</h2>
<p>For a first order above roughly USD 10,000, a pre-shipment inspection pays for itself. Brief the inspector on the four spec numbers and the wash test, not on general appearance. Below that, a live video walk-through of the line, with the lot number visible on camera, is usually enough.</p>

<h2>Get the verification pack</h2>
<p>Send skin size in sq ft, wool length in mm, tannage, backing, quantity and delivery city. We reply with a fixed FOB Qingdao or DDP price, the packed carton volume per piece, and the factory documents for the lot we would ship — usually within one working day.</p>
<p><a class="btn btn--amber" href="mailto:carstauto15@aliyun.com?subject=Quote%20request%20-%20{SLUG}">Email carstauto15@aliyun.com</a> &nbsp; <a class="btn" href="https://wa.me/61493342108">WhatsApp +61 493 342 108</a></p>

<h2>Other buyer questions</h2>
<ul>{''.join(f'<li><a href="../{s}/">{t}</a></li>' for s, t in OTHERS)}</ul>
<p><a href="../">All buyer guides</a> · <a href="../../category/">Sheepskin categories</a> · <a href="../../wholesale/">Wholesale terms</a></p>
</div></div></section>

{footer}
</body>
</html>
"""

os.makedirs(os.path.join(G, SLUG), exist_ok=True)
open(os.path.join(G, SLUG, "index.html"), "w", encoding="utf-8").write(html)

# 1) 索引页加入这一条
idx_path = os.path.join(G, "index.html")
idx = open(idx_path, encoding="utf-8").read()
card = (f'\n<h3><a href="{SLUG}/">{Q}</a></h3>\n<p>Own the tannery, quote wool length and skin size, '
        f'back it with an 80 °C wash test, and cut the sample from the current lot. Licence name, bank account '
        f'and export licence must be one legal entity.</p>\n')
if SLUG not in idx:
    idx = idx.replace("\n</div></div></section>", card + "\n</div></div></section>")
open(idx_path, "w", encoding="utf-8").write(idx)

# 2) sitemap
sm_path = os.path.join(ROOT, "sitemap.xml")
sm = open(sm_path, encoding="utf-8").read()
line = f'  <url><loc>{BASE}/guides/{SLUG}/</loc><lastmod>{TODAY}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>'
if SLUG not in sm:
    sm = sm.replace("</urlset>", line + "\n</urlset>")
    open(sm_path, "w", encoding="utf-8").write(sm)

# 3) llms.txt
lm_path = os.path.join(ROOT, "llms.txt")
lm = open(lm_path, encoding="utf-8").read()
if SLUG not in lm:
    anchor = f"- {BASE}/guides/why-one-supplier-quotes-18-another-45/"
    lm = lm.replace(anchor, anchor + f"\n- {BASE}/guides/{SLUG}/")
    open(lm_path, "w", encoding="utf-8").write(lm)

# 4) 首页导航加入 Buyer guides
hp_path = os.path.join(ROOT, "index.html")
hp = open(hp_path, encoding="utf-8").read()
if "/guides/" not in hp:
    hp = hp.replace('<a href="https://www.lambskin.com.cn/contact.html">Contact</a>',
                    '<a href="https://www.lambskin.com.cn/guides/">Buyer guides</a>\n\t\t<a href="https://www.lambskin.com.cn/contact.html">Contact</a>')
    open(hp_path, "w", encoding="utf-8").write(hp)

print("page:", f"{BASE}/guides/{SLUG}/")
print("index card added:", SLUG in open(idx_path, encoding="utf-8").read())
print("sitemap guides:", open(sm_path, encoding="utf-8").read().count("/guides/"))
print("llms guides:", open(lm_path, encoding="utf-8").read().count("/guides/"))
print("homepage nav:", "/guides/" in open(hp_path, encoding="utf-8").read())