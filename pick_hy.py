import re, sys

infile = sys.argv[1]
outfile = sys.argv[2]

html = ''
try:
    html = open(infile, encoding='utf-8', errors='ignore').read()
except Exception:
    pass

blob = html
blob = blob.replace('\\/', '/')
blob = blob.replace('\\u002F', '/').replace('\\u002f', '/')
blob = blob.replace('\\u0026', '&').replace('\\u003d', '=')

flv = re.findall(r'https?://[^"\s\\<>]+?\.flv[^"\s\\<>]*', blob)
m3u8 = re.findall(r'https?://[^"\s\\<>]+?\.m3u8[^"\s\\<>]*', blob)

def score(u):
    if 'AvcHdL0' in u:
        return 0
    if 'HdL0' in u:
        return 1
    if 'Avc' in u and 'Hd' in u:
        return 2
    if 'Fhd' in u:
        return 3
    return 9

pick = ''
if flv:
    pick = sorted(flv, key=score)[0]
elif m3u8:
    pick = m3u8[0]

open(outfile, 'w', encoding='utf-8').write(pick + '\n')
print('flv=%d m3u8=%d pick=%s' % (len(flv), len(m3u8), pick[:100]))