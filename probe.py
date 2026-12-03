import re, glob

out = []
for f in sorted(glob.glob('f*.html')):
    html = ''
    try:
        html = open(f, encoding='utf-8', errors='ignore').read()
    except Exception:
        pass
    blob = html.replace('\\/', '/').replace('\\u002F', '/').replace('\\u002f', '/')
    blob = blob.replace('\\u0026', '&').replace('\\u003d', '=')
    flv = re.findall(r'https?://[^"\s\\<>]+?\.flv[^"\s\\<>]*', blob)
    pick = ''
    for u in flv:
        if 'GameAvcHdL0' in u:
            pick = u
            break
    if not pick and flv:
        pick = flv[0]
    flat = re.sub(r'\s+', ' ', html)[:220]
    out.append('%s | size=%d | flv=%d | url=%s\n    head=%s' % (
        f, len(html), len(flv), pick, flat))

open('probe.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
