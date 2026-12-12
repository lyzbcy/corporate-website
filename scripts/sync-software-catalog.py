"""python scripts/sync-software-catalog.py CENTER --entry entry.html [--blog BLOG]
Use the released desktop catalog and the current public web snapshot. No runtime data.
"""
import argparse
import json
import re
import shutil
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WEB = 'https://lyzbcy.top/'
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('center', type=Path)
parser.add_argument('--entry', required=True, type=Path)
parser.add_argument('--blog', type=Path)
args = parser.parse_args()
products = json.loads((args.center/'catalog/products.json').read_text(encoding='utf-8-sig'))['products']
html = args.entry.read_text(encoding='utf-8-sig')
apps = json.loads(re.search(r'const software=(\[.*?\]);', html).group(1))
web = {app['id']: app for app in apps}
aliases = {'paid-to-watch': 'laoyu-desk-tv'}
assets = ROOT/'assets/img/software-center'
assets.mkdir(parents=True, exist_ok=True)
public = []
for product in products:
    if any(product.get(k) for k in ['private','hidden','unlisted','disabled']) or product.get('visibility','public') != 'public':
        continue
    item = {k: product[k] for k in ('id','name','summary','category','kind','stage')}
    pid = item['id']
    if not re.fullmatch('[a-z0-9-]+', pid):
        raise ValueError(pid)
    route = aliases.get(pid, pid)
    app = web.get(route)
    if app:
        item['siteUrl'] = WEB + '#project/' + route
    else:
        item['siteUrl'] = product['siteUrl']
    if not item['siteUrl'].startswith((WEB,'https://github.com/lyzbcy/','https://lyzbcy.github.io/')):
        raise ValueError('Check public URL for ' + pid)
    if pid == 'laoyu-sync' and app and '正式版' in app['stage']:
        item['stage'] = '正式版'
    if item['kind'] == 'skill':
        item['stage'] = '使用指南' if not app else '可安装 Skill'
    if item['kind'] == 'desktop':
        systems = app['platforms'] if app else product['supportedPlatforms']
        item['platform'] = ' / '.join({'win32':'Windows','darwin':'macOS','linux':'Linux'}[s] for s in systems)
    else:
        item['platform'] = 'Agent Skill' if item['kind'] == 'skill' else '网页'
    if product.get('iconImage'):
        icon = Path(product['iconImage'])
        if icon.parent.as_posix() != 'assets/products' or icon.suffix not in ('.webp','.png'):
            raise ValueError(icon)
        target = assets/icon.name
        shutil.copyfile(args.center/'ui'/icon,target)
        item['iconImage'] = target.relative_to(ROOT).as_posix()
    public.append(item)
if len(public) < len(web) or len({p['id'] for p in public}) != len(public):
    raise ValueError('Check catalog for missing or duplicate entries')
data = {'source':'捞鱼软件中心公开产品目录','updated':date.today().isoformat(),
        'center':{'downloadUrl':WEB+'#download/launcher','releaseUrl':'https://github.com/lyzbcy/laoyu-software-center-downloads/releases/latest'},
        'products':public}
for site in [ROOT, args.blog]:
    if site:
        (site/'_data/software.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print('Public products:',len(public))
