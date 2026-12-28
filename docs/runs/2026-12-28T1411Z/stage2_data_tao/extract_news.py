import re, glob, html, sys
for f in sorted(glob.glob("AI-trading-journal/docs/runs/2026-12-28T1411Z/stage2_data_tao/news_*.html")):
    s = open(f, encoding="utf-8", errors="ignore").read()
    s = re.sub(r'(?is)<(script|style|noscript|svg|head)[^>]*>.*?</\1>', ' ', s)
    s = re.sub(r'(?s)<[^>]+>', ' ', s)
    s = html.unescape(s)
    s = re.sub(r'[ \t]+', ' ', s)
    s = re.sub(r'\n\s*\n+', '\n', s)
    print("=" * 25, f.split('/')[-1], "chars_after_strip", len(s))
    keep = []
    for l in s.split('\n'):
        l = l.strip()
        if len(l) > 35 and re.search(r'burn|TAO|supply|issuance|emission|Opentensor|V508|subnet|treasury|stak', l, re.I):
            keep.append(l)
    seen = set(); out = []
    for l in keep:
        k = l[:60]
        if k in seen: continue
        seen.add(k); out.append(l)
    print('\n'.join(out[:120]))
    print()
