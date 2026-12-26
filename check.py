"""races.json 검사: python3 check.py  (잘못되면 이유를 말하고 멈춘다)"""
import datetime, json, re, sys
D = json.load(open('races.json', encoding='utf-8'))
C = {'풀', '32km', '하프', '10K', '5K'}
R = {'서울','부산','대구','인천','광주','대전','울산','세종','경기','강원','충북','충남','전북','전남','경북','경남','제주'}
bad, ids, names = [], set(), set()
if D.get('v') != 1: bad.append('v는 1이어야 함')
datetime.date.fromisoformat(D['at'])
for x in D['races']:
    n = x.get('n', '?')
    if set(x) != set('id d h n c r p o f a u'.split()): bad.append(f'{n}: 항목 이름이 다름')
    if not re.fullmatch(r'[a-z0-9]{2,12}', x['id']) or x['id'] in ids: bad.append(f'{n}: id 문제')
    ids.add(x['id'])
    datetime.date.fromisoformat(x['d'])
    if (x['d'], n) in names: bad.append(f'{n}: 겹침')
    names.add((x['d'], n))
    if x['h'] and not re.fullmatch(r'\d\d:\d\d', x['h']): bad.append(f'{n}: 시각')
    if not x['c'] or not set(x['c']) <= C: bad.append(f'{n}: 종목 {x["c"]}')
    if x['r'] not in R: bad.append(f'{n}: 지역 {x["r"]}')
    if x['u'] and not x['u'].startswith('https://'): bad.append(f'{n}: 주소')
    if any(len(str(v)) > 80 for k, v in x.items() if k not in ('u', 'c')) or re.search('[<>]', json.dumps(x)): bad.append(f'{n}: 글이 길거나 기호')
if len(D['races']) < 10: bad.append('대회가 너무 적음')
print('\n'.join(bad) or f'좋아요: {len(D["races"])}개, {D["at"]} 확인'); sys.exit(bool(bad))
