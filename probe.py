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
    flv = []
    for u in re.findall(r'https?://[^"\s\\<>]+?\.flv[^"\s\\<>]*', blob):
        if u not in flv:
            flv.append(u)
    out.append('%s | size=%d | flv=%d' % (f, len(html), len(flv)))
    for u in flv[:10]:
        mm = re.search(r'/gifshow/([^?]+)', u)
        out.append('    ' + (mm.group(1) if mm else u[:60]))
    t = re.search(r'<title[^>]*>([^<]{1,40})</title>', html)
    if t:
        out.append('    title=' + t.group(1))

open('probe.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
