"""Merge facts and page copy into src/template.html.

Writes index.html (a standalone page, served by GitHub Pages) and
build/artifact.html (the same page as a body fragment, for hosts that supply
their own document skeleton). Prints independent checks of the numbers the
page computes at runtime, so a data change that shifts them is visible.
"""
import html, json, math, pathlib

here = pathlib.Path(__file__).parent
f = json.loads((here / 'data/facts.json').read_text())
copy = here / 'data/copy'
c1 = json.loads((copy / 'copy1.json').read_text())
c2 = json.loads((copy / 'copy2.json').read_text())
c3 = json.loads((copy / 'copy3.json').read_text())

ui = dict(c1['ui'])
ui.update(c2['labels'])
ui.update(c3)
ui['huang_tl_zh'] = c2['huang_tl_zh']
c4 = json.loads((copy / 'copy4.json').read_text())
for k in ['src_lede', 'src_verify_head', 'src_verify', 'src_books_head', 'route_stat_places', 'route_works',
          'huang_chibi', 'budget_source', 'toc_head']:
    for lg in ('zh', 'en'):
        ui[f'{k}_{lg}'] = c4[f'{k}_{lg}']
for lg in ('zh', 'en'):
    ui[f'src_conv_{lg}'] = ui[f'src_conv_{lg}'][:3] + [c4[f'src_conv_distance_{lg}']]
c1['stations']['s14']['zh_body'] = c4['s14_zh_body']
c1['stations']['s14']['en_body'] = c4['s14_en_body']
c1['works']['w13'] = {'en_title': c4['w13_en_title'], 'en_gloss': c4['w13_en_gloss']}

pinyin = {
 '眉山': 'Meishan', '汴京': 'Bianjing', '凤翔': 'Fengxiang', '杭州': 'Hangzhou', '密州': 'Mizhou', '徐州': 'Xuzhou',
 '湖州': 'Huzhou', '黄州': 'Huangzhou', '金陵': 'Jinling', '常州': 'Changzhou', '登州': 'Dengzhou (Penglai)', '颍州': 'Yingzhou',
 '扬州': 'Yangzhou', '定州': 'Dingzhou', '惠州': 'Huizhou', '儋州': 'Danzhou', '成都': 'Chengdu', '剑门': 'Jianmen',
 '汉中': 'Hanzhong', '长安': "Chang'an", '洛阳': 'Luoyang', '乐山': 'Leshan', '宜宾': 'Yibin', '重庆': 'Chongqing',
 '奉节': 'Fengjie', '江陵': 'Jiangling', '襄阳': 'Xiangyang', '邓州': 'Dengzhou (Henan)', '宿州': 'Suzhou (Anhui)',
 '泗州': 'Sizhou', '镇江': 'Zhenjiang', '九江': 'Jiujiang', '鄂州': 'Ezhou', '陈州': 'Chenzhou', '苏州': 'Suzhou',
 '海州': 'Haizhou', '济南': 'Jinan', '青州': 'Qingzhou', '蔡州': 'Caizhou', '光州': 'Guangzhou (Henan)', '麻城': 'Macheng',
 '安庆': 'Anqing', '庐山': 'Mount Lu', '大名': 'Daming', '真定': 'Zhending', '汝州': 'Ruzhou', '当涂': 'Dangtu',
 '虔州': 'Qianzhou', '大庾岭': 'Dayu Pass', '韶州': 'Shaozhou', '广州': 'Guangzhou', '梧州': 'Wuzhou', '藤州': 'Tengzhou',
 '雷州': 'Leizhou', '琼州': 'Qiongzhou', '廉州': 'Lianzhou',
 '长江': 'Yangtze', '淮河': 'Huai River', '运河': 'Grand Canal', '东海': 'East China Sea', '黄海': 'Yellow Sea',
 '渤海': 'Bohai Sea', '南海': 'South China Sea',
 '乌台': 'Crow Terrace', '翰林学士': 'Hanlin', '礼部尚书': 'Minister of Rites',
 '渑池': c4['w01_place_en'], '琼州海峡': c4['w15_place_en'], '镇江金山': c4['w16_place_en'],
}

geo = {
 'coast': [
  [124.5, 40.1], [124.3, 39.85], [123.2, 39.6], [122.3, 39.25], [121.6, 38.85], [121.15, 38.75], [121.5, 39.4], [122.0, 40.2],
  [122.2, 40.65], [121.9, 40.9], [121.1, 40.85], [120.8, 40.6], [119.6, 39.9], [118.9, 39.2], [117.75, 39.0], [117.6, 38.4],
  [118.95, 37.75], [119.0, 37.15], [119.5, 37.1], [119.9, 37.2], [120.3, 37.65], [120.75, 37.82], [121.4, 37.55], [122.1, 37.5],
  [122.7, 37.4], [122.4, 36.9], [121.5, 36.75], [121.1, 36.6], [120.35, 36.05], [119.95, 35.85], [119.55, 35.35], [119.35, 34.75],
  [119.9, 34.3], [120.45, 33.75], [120.75, 33.2], [120.95, 32.75], [121.3, 32.4], [121.9, 31.8], [121.5, 31.45], [121.95, 31.05],
  [121.95, 30.85], [121.3, 30.7], [120.95, 30.5], [120.6, 30.4], [120.4, 30.3], [120.7, 30.15], [121.2, 30.3], [121.75, 30.0],
  [122.0, 29.9], [121.95, 29.45], [121.95, 29.2], [121.6, 28.95], [121.55, 28.6], [121.45, 28.25], [121.0, 28.05], [120.85, 27.9],
  [120.7, 27.75], [120.55, 27.45], [120.3, 27.15], [120.15, 26.8], [119.7, 26.25], [119.65, 25.95], [119.75, 25.55], [119.1, 25.3],
  [118.75, 24.85], [118.1, 24.45], [117.65, 24.1], [117.4, 23.7], [116.7, 23.3], [116.3, 22.95], [115.35, 22.75], [114.85, 22.65],
  [114.6, 22.55], [114.1, 22.5], [113.8, 22.6], [113.65, 22.8], [113.55, 22.3], [113.55, 22.15], [112.85, 21.85], [111.95, 21.75],
  [110.95, 21.45], [110.4, 21.2], [110.45, 20.6], [110.2, 20.25], [109.9, 20.5], [109.75, 21.05], [109.1, 21.45], [108.65, 21.7],
  [108.35, 21.6], [107.95, 21.55], [107.4, 21.25], [106.7, 20.7], [106.0, 19.95], [105.75, 19.2], [105.65, 18.6], [106.3, 18.0],
  [106.6, 17.5]],
 'hainan': [[110.3, 20.05], [110.7, 20.05], [111.0, 19.75], [110.65, 19.2], [110.45, 18.75], [110.1, 18.4], [109.55, 18.2],
  [109.1, 18.35], [108.65, 18.65], [108.6, 19.15], [108.95, 19.55], [109.3, 19.85], [109.65, 19.95], [110.0, 20.05]],
 'taiwan': [[121.5, 25.3], [121.95, 25.0], [121.85, 24.5], [121.6, 23.9], [121.35, 23.1], [120.9, 22.3], [120.75, 21.95],
  [120.6, 22.3], [120.25, 22.6], [120.1, 23.0], [120.15, 23.6], [120.4, 24.2], [120.75, 24.75], [121.05, 25.05]],
 'yangtze': [[104.62, 28.77], [105.44, 28.89], [106.55, 29.56], [107.39, 29.7], [108.0, 30.3], [108.4, 30.8], [108.9, 30.95],
  [109.47, 31.02], [109.88, 31.07], [110.35, 31.05], [111.28, 30.7], [111.75, 30.42], [112.24, 30.33], [112.4, 29.72],
  [112.9, 29.82], [113.15, 29.45], [113.6, 29.85], [114.3, 30.57], [114.87, 30.42], [115.4, 30.18], [115.6, 29.85],
  [116.0, 29.74], [116.55, 29.9], [117.05, 30.5], [117.8, 30.95], [118.37, 31.35], [118.5, 31.7], [118.78, 32.08],
  [119.15, 32.25], [119.45, 32.24], [120.28, 31.92], [120.6, 31.95], [120.9, 31.95], [121.3, 31.85], [121.85, 31.65]],
 'minjiang': [[103.62, 31.0], [103.8, 30.6], [103.83, 30.05], [103.77, 29.55], [103.95, 29.2], [104.62, 28.77]],
 'huai': [[113.5, 32.4], [114.1, 32.2], [114.9, 32.3], [115.6, 32.45], [116.3, 32.5], [116.9, 32.65], [117.4, 32.95],
  [117.9, 33.15], [118.52, 33.05], [119.0, 33.5], [119.6, 33.8], [120.25, 34.15]],
 'canal': [
  [[114.31, 34.80], [115.0, 34.6], [115.65, 34.41], [116.98, 33.64], [118.52, 33.05]],
  [[119.15, 33.5], [119.45, 32.8], [119.42, 32.39], [119.42, 32.26]],
  [[119.45, 32.2], [119.97, 31.81], [120.3, 31.57], [120.62, 31.3], [120.75, 30.75], [120.16, 30.27]]],
 'labels': [['长江', [110.6, 31.4], 0], ['淮河', [116.0, 32.78], 0], ['运河', [116.05, 34.32], 34],
  ['东海', [122.3, 26.3], 0], ['黄海', [123.0, 35.0], 0], ['渤海', [120.1, 38.75], 0], ['南海', [115.0, 19.6], 0]],
}

data = {
 'ui': ui,
 'copy': {'stations': c1['stations'], 'works': c1['works'], 'office_en': c2['office_en']},
 'stations': f['stations'], 'places': f['places'], 'tier_segments': f['tier_segments'], 'gaps': f['gaps'],
 'works': f['works'], 'hero_poem': f['hero_poem'], 'huangzhou': f['huangzhou'], 'sources': f['sources'],
 'pinyin': pinyin, 'geo': geo,
}

# independent checks of the numbers the page computes
def hav(a, b):
    r = math.pi / 180
    dlat, dlon = (b[1] - a[1]) * r, (b[0] - a[0]) * r
    x = math.sin(dlat / 2) ** 2 + math.cos(a[1] * r) * math.cos(b[1] * r) * math.sin(dlon / 2) ** 2
    return 2 * 6371 * math.asin(math.sqrt(x))
km = 0
st = f['stations']
for i in range(1, len(st)):
    leg = [st[i - 1]['place'], *st[i]['via'], st[i]['place']]
    for a, b in zip(leg, leg[1:]):
        km += hav(f['places'][a], f['places'][b])
segs = f['tier_segments']
total = sum(b - a for a, b, *_ in segs)
ban = sum(b - a for a, b, t, *_ in segs if t == 1)
def tier_at(t):
    for a, b, tier, *_ in segs:
        if a <= t <= b:
            return tier
n_ban = sum(1 for w in f['works'] if tier_at(w['t']) == 1)
missing = sorted({n for s in st for n in [s['place'], *s['via']] if n not in f['places']})
print(f'km={km:.0f} rounded={round(km/100)*100} places={len({s["place"] for s in st})} stops={len(st)} '
      f'ban_share={ban/total:.3f} works_in_ban={n_ban}/{len(f["works"])} missing_coords={missing}')
print('no-pinyin:', sorted({n for s in st for n in [s['place'], *s['via']]} - set(pinyin)))

fragment = (here / 'src/template.html').read_text().replace(
    '/*__DATA__*/null', json.dumps(data, ensure_ascii=False, separators=(',', ':')))
(here / 'build').mkdir(exist_ok=True)
(here / 'build/artifact.html').write_text(fragment)

# The template opens with head elements (title, fonts, style); the rest is body.
cut = fragment.index('</style>') + len('</style>')
head = fragment[:cut].replace('<meta name="claude:viewport-fit-sides" content="cover">\n', '')
page = ('<!doctype html>\n<html lang="zh-CN">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
        f'<meta name="description" content="{html.escape(c1["ui"]["hero_lede_zh"])}">\n'
        f'{head}\n</head>\n<body>{fragment[cut:]}</body>\n</html>\n')
(here / 'index.html').write_text(page)
print('bytes', len(page.encode()))
