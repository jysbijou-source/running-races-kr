"""courses.json 검사: python3 check_courses.py"""
import datetime, json, re, sys
D = json.load(open('courses.json', encoding='utf-8')); bad = []; ids = set()
if D.get('v') != 1: bad.append('v는 1이어야 함')
datetime.date.fromisoformat(D['at'])
R = set('서울 부산 대구 인천 광주 대전 울산 세종 경기 강원 충북 충남 전북 전남 경북 경남 제주'.split())
for x in D['courses']:
    n = x.get('n', '?')
    if set(x) != set('i n r c t q p km x w f s'.split()): bad.append(f'{n}: 항목 이름이 다름')
    if not re.fullmatch(r'[a-z0-9]{3,24}', x['i']) or x['i'] in ids: bad.append(f'{n}: id 문제')
    ids.add(x['i'])
    if x['r'] not in R: bad.append(f'{n}: 지역')
    if x['t'] not in 'LPVO' or not x['q'] or (x['t'] in 'VO' and len(x['q']) < 2) or (x['t'] in 'LP' and len(x['q']) != 1): bad.append(f'{n}: 종류와 찾을 이름')
    if not (33 <= x['p'][0] <= 38.7 and 124.5 <= x['p'][1] <= 131): bad.append(f'{n}: 위치')
    if not .8 <= x['km'] <= 45: bad.append(f'{n}: 거리')
    if not x['s'] or any(len(a) != 2 or not a[1].startswith('https://') for a in x['s']): bad.append(f'{n}: 출처')
    if len(x['n']) > 40 or any(len(x[k]) > 100 for k in 'xw') or re.search('[<>]', json.dumps(x)): bad.append(f'{n}: 글이 길거나 기호')
print('\n'.join(bad) or f'좋아요: {len(D["courses"])}곳, {D["at"]} 확인'); sys.exit(bool(bad))
