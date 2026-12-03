import re

html = ''
try:
    html = open('page.html', encoding='utf-8', errors='ignore').read()
except Exception:
    pass

blob = html
blob = blob.replace('\\/', '/')
blob = blob.replace('\\u002F', '/').replace('\\u002f', '/')
blob = blob.replace('\\u0026', '&').replace('\\u003d', '=')

flv = re.findall(r'https?://[^"\s\\<>]+?\.flv[^"\s\\<>]*', blob)
m3u8 = re.findall(r'https?://[^"\s\\<>]+?\.m3u8[^"\s\\<>]*', blob)

pick = ''
for u in flv:
    if 'GameAvcHdL0' in u:
        pick = u
        break
if not pick and flv:
    pick = flv[0]
if not pick and m3u8:
    pick = m3u8[0]

open('url.txt', 'w', encoding='utf-8').write(pick + '\n')
print('flv=%d m3u8=%d len=%d' % (len(flv), len(m3u8), len(pick)))
