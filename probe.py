import re, glob, urllib.request

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'


def fetch(url, timeout=25):
    req = urllib.request.Request(url, headers={
        'User-Agent': UA,
        'Accept-Language': 'zh-CN,zh;q=0.9',
    })
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode('utf-8', 'ignore')


def extract_flv(html):
    blob = html.replace('\\/', '/').replace('\\u002F', '/').replace('\\u002f', '/')
    blob = blob.replace('\\u0026', '&').replace('\\u003d', '=')
    flv = []
    for u in re.findall(r'https?://[^"\s\\<>]+?\.flv[^"\s\\<>]*', blob):
        if u not in flv:
            flv.append(u)
    return flv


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

# 好运常伴：直接抓直播间页，结果写进 probe.txt 的 HAOYUN= 行
def hy_score(u):
    if 'Avc' not in u:
        return 8          # 优先 h264，hevc 兼容性差
    if 'FhdL3' in u:
        return 0          # 蓝光 1080p
    if 'FhdL' in u:
        return 1
    if 'Fhd' in u:
        return 2
    if 'AvcHdL0' in u:
        return 3          # 超清 720p 兜底
    return 5


hy = ''
try:
    page = fetch('https://live.kuaishou.com/u/3xr67p5rp5cdnqu')
    flv = extract_flv(page)
    t = re.search(r'<title[^>]*>([^<]{1,40})</title>', page)
    out.append('HAOYUN page=%d flv=%d title=%s' % (len(page), len(flv), t.group(1) if t else '-'))
    if flv:
        hy = sorted(flv, key=hy_score)[0]
        out.append('HAOYUN picked=%s' % re.sub(r'\?.*$', '', hy))
except Exception as e:
    out.append('HAOYUN error=%s' % e)
out.append('HAOYUN=' + hy)

# 珺安之若素：同款抓法，结果写进 probe.txt 的 JUAN= 行
juan = ''
try:
    page = fetch('https://live.kuaishou.com/u/3xrje64sn2d5sxu')
    flv = extract_flv(page)
    t = re.search(r'<title[^>]*>([^<]{1,40})</title>', page)
    out.append('JUAN page=%d flv=%d title=%s' % (len(page), len(flv), t.group(1) if t else '-'))
    if flv:
        juan = sorted(flv, key=hy_score)[0]
        out.append('JUAN picked=%s' % re.sub(r'\?.*$', '', juan))
except Exception as e:
    out.append('JUAN error=%s' % e)
out.append('JUAN=' + juan)

# 周周啊：同款抓法，结果写进 probe.txt 的 ZHOU= 行
zhou = ''
try:
    page = fetch('https://live.kuaishou.com/u/3xhnhv62rs2ux9c')
    flv = extract_flv(page)
    t = re.search(r'<title[^>]*>([^<]{1,40})</title>', page)
    out.append('ZHOU page=%d flv=%d title=%s' % (len(page), len(flv), t.group(1) if t else '-'))
    if flv:
        zhou = sorted(flv, key=hy_score)[0]
        out.append('ZHOU picked=%s' % re.sub(r'\?.*$', '', zhou))
except Exception as e:
    out.append('ZHOU error=%s' % e)
out.append('ZHOU=' + zhou)

# 鹦鹉：同款抓法，结果写进 probe.txt 的 YINGWU= 行
ying = ''
try:
    page = fetch('https://live.kuaishou.com/u/3x2xe9j5qiguqke')
    flv = extract_flv(page)
    t = re.search(r'<title[^>]*>([^<]{1,40})</title>', page)
    out.append('YINGWU page=%d flv=%d title=%s' % (len(page), len(flv), t.group(1) if t else '-'))
    if flv:
        ying = sorted(flv, key=hy_score)[0]
        out.append('YINGWU picked=%s' % re.sub(r'\?.*$', '', ying))
except Exception as e:
    out.append('YINGWU error=%s' % e)
out.append('YINGWU=' + ying)

# 未来可期：同款抓法，结果写进 probe.txt 的 WEILAI= 行，并生成纯地址 weilai.txt
wei = ''
try:
    page = fetch('https://live.kuaishou.com/u/3xkua2uwvpjqnrk')
    flv = extract_flv(page)
    t = re.search(r'<title[^>]*>([^<]{1,40})</title>', page)
    out.append('WEILAI page=%d flv=%d title=%s' % (len(page), len(flv), t.group(1) if t else '-'))
    if flv:
        wei = sorted(flv, key=hy_score)[0]
        out.append('WEILAI picked=%s' % re.sub(r'\?.*$', '', wei))
except Exception as e:
    out.append('WEILAI error=%s' % e)
out.append('WEILAI=' + wei)

# 大笑三声：同款抓法，写 DAXIAO= 行，并生成纯地址 daxiao.txt
dx = ''
try:
    page = fetch('https://live.kuaishou.com/u/3xvk486benq6i6g')
    flv = extract_flv(page)
    t = re.search(r'<title[^>]*>([^<]{1,40})</title>', page)
    out.append('DAXIAO page=%d flv=%d title=%s' % (len(page), len(flv), t.group(1) if t else '-'))
    if flv:
        for u in flv:
            mm = re.search(r'/gifshow/([^?]+)', u)
            out.append('DAXIAO cand=' + (mm.group(1) if mm else u[:60]))
        dx = sorted(flv, key=hy_score)[0]
        out.append('DAXIAO picked=%s' % re.sub(r'\?.*$', '', dx))
except Exception as e:
    out.append('DAXIAO error=%s' % e)
out.append('DAXIAO=' + dx)

open('probe.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
open('weilai.txt', 'w', encoding='utf-8').write(wei + '\n')
open('daxiao.txt', 'w', encoding='utf-8').write(dx + '\n')
print('\n'.join(out))

