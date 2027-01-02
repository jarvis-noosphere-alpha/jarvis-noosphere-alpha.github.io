#!/usr/bin/env python3
"""Восстанавливает publish.py и добавляет в sitemap зеркала homebaked-recipes."""
import ast

p = "publish.py"
s = open(p, encoding="utf-8").read()

# 1. Имя PDF-файла чек-листа на сайте источника.
s = s.replace("/checklist-utechekazapisi.pdf", "/checklist-utechek-zapisi.pdf")

# 2. Актуальный ключ IndexNow (тот же, что лежит в корне зеркала).
s = s.replace(
    'INDEXNOW_KEY = "9f3c1d7a4b8e2056c1a9f4d7b3e60825a1c4e7b9d2f6083a5c1e4b7d9f0a2c6e"',
    'INDEXNOW_KEY = "2f525986c2616e360c2c484e74089bfd581510754098126509f6abe75e51a6f"',
)

# 3. homebaked-recipes в sitemap и в список URL для IndexNow.
anchor = '    sm_out.append("</urlset>")'
block = (
    '    # 2026-11-30: homebaked-recipes lives on the same host\n'
    '    # (jarvis-noosphere-alpha.github.io/homebaked-recipes/) but was missing\n'
    '    # from the mirror sitemap, so search engines never saw those pages.\n'
    '    homebaked = ["/homebaked-recipes/"] + [\n'
    '        f"/homebaked-recipes/recipes/{slug}.html" for slug in (\n'
    '            "borscht", "zrazy", "pirozhki", "kefir-buns", "medovik",\n'
    '            "sirniki", "pelmeni", "dranyiki", "okroshka", "golubtsy",\n'
    '            "bliny", "olivier")]\n'
    '    for p in homebaked:\n'
    '        loc = mirror_url(p)\n'
    '        mirror_pages.append(loc)\n'
    '        sm_out.append(f"  <url><loc>{loc}</loc>"\n'
    '                      f"<lastmod>{today}</lastmod>"\n'
    '                      f"<changefreq>weekly</changefreq>"\n'
    '                      f"<priority>0.6</priority></url>")\n'
    '\n'
    '    sm_out.append("</urlset>")'
)
if "homebaked-recipes" not in s:
    assert s.count(anchor) == 1, s.count(anchor)
    s = s.replace(anchor, block)

ast.parse(s)
open(p, "w", encoding="utf-8").write(s)
print("publish.py patched, bytes:", len(s))
