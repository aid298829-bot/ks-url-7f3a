import re, glob

out = []
best = ''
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
    t = re.search(r'<title[^>]*>([^<]{1,40})</title>', html)
    out.append('%s | size=%d | flv=%d | title=%s' % (f, len(html), len(flv), t.group(1) if t else '-'))
    for u in flv[:8]:
        mm = re.search(r'/gifshow/([^?]+)', u)
        out.append('    ' + (mm.group(1) if mm else u[:60]))
    if not best:
        cand = ''
        for u in flv:
            if 'ShowAvcHdL0' in u:
                cand = u
                break
        if not cand:
            for u in flv:
                if 'ShowAvc' in u and 'HdL0' in u:
                    cand = u
                    break
        if not cand and flv:
            cand = flv[0]
        if cand:
            best = cand
            out.append('    TITLE_OK=' + (t.group(1) if t else '-'))

if best:
    open('zhaocai.txt', 'w', encoding='utf-8').write(best + '\n')
else:
    open('zhaocai.txt', 'w', encoding='utf-8').write('\n')
open('probe.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
