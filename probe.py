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
    blocked = ('\u8bf7\u6c42\u8fc7\u5feb' in html) or ('\u64cd\u4f5c\u592a\u5feb' in html)
    pid = []
    for m in re.finditer(r'"(principalId|userId|liveStreamId|authorId)"\s*:\s*"?([A-Za-z0-9_\-]{4,32})"?', blob):
        v = m.group(1) + '=' + m.group(2)
        if v not in pid:
            pid.append(v)
    out.append('%s | size=%d | blocked=%s | flv=%d | ids=%s | url=%s' % (
        f, len(html), blocked, len(flv), ','.join(pid[:6]), pick))

open('probe.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
