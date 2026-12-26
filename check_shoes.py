"""shoes.json 검사: python3 check_shoes.py"""
import datetime, json, re, sys
D = json.load(open('shoes.json', encoding='utf-8'))
U = {'매일용', '안정화', '빠른 훈련', '대회용', '일상용'}
bad, ids, al = [], set(), {}
if D.get('v') != 1: bad.append('v는 1이어야 함')
datetime.date.fromisoformat(D['at'])
allid = {x['i'] for x in D['shoes']}
for x in D['shoes']:
    n = x.get('n', '?')
    if set(x) != set('i n k u w d p q s g b r o'.split()): bad.append(f'{n}: 항목 이름이 다름')
    if not re.fullmatch(r'[a-z0-9]{3,24}', x['i']) or x['i'] in ids: bad.append(f'{n}: id 문제')
    ids.add(x['i'])
    if x['u'] not in U: bad.append(f'{n}: 용도')
    if not 90 <= x['w'] <= 420 or not 0 <= x['d'] <= 15: bad.append(f'{n}: 무게나 굽 차이')
    if not isinstance(x['p'], int) or (x['p'] and not 30000 <= x['p'] <= 900000): bad.append(f'{n}: 가격')
    if len(x['s']) != 9 or any(v is not None and not (isinstance(v, int) and 0 <= v <= 100) for v in x['s']): bad.append(f'{n}: 점수')
    if not x['r'] or any(len(a) != 2 or not a[1].startswith('https://') for a in x['r']): bad.append(f'{n}: 근거')
    if len({a[1] for a in x['r']}) != len(x['r']): bad.append(f'{n}: 근거가 겹침')
    if x['o'] and x['o'] not in allid: bad.append(f'{n}: 최신 모델 id')
    if any(len(x[k]) > 80 for k in 'ngbq') or re.search('[<>]', json.dumps(x)): bad.append(f'{n}: 글이 길거나 기호')
    for k in x['k']:
        if k in al: bad.append(f'{n}: 별칭 {k}가 {al[k]}와 겹침')
        al[k] = n
for u in U - {'일상용'}:
    c = [x for x in D['shoes'] if x['u'] == u and not x['o'] and len(x['r']) >= 3 and sum(v is not None for v in x['s']) >= 6]
    print(u, '순위에 들 수 있는 신발', len(c))
    if len(c) < 10: bad.append(f'{u}: 10켤레가 안 됨')
print('\n'.join(bad) or f'좋아요: {len(D["shoes"])}켤레, {D["at"]} 확인'); sys.exit(bool(bad))
