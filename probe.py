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
    auth = re.search(r'"author":\{[^}]*?"id":"([^"]+)"', blob)
    name = re.search(r'"author":\{[^}]*?"name":"([^"]{1,40})"', blob)
    state = '__INITIAL_STATE__' in html
    blocked = ('\u8bf7\u6c42\u8fc7\u5feb' in html) or ('\u64cd\u4f5c\u592a\u5feb' in html)
    out.append('%s | size=%d | state=%s | blocked=%s | flv=%d | aid=%s | name=%s | url=%s' % (
        f, len(html), state, blocked, len(flv),
        auth.group(1) if auth else '-', name.group(1) if name else '-', pick))

open('probe.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
