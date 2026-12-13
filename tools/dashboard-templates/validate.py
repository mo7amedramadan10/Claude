#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""مدقّق بنيوي لنماذج «لوحات المتابعة» المسلَّمة حسب docs/dashboard-template-spec.md.
الاستخدام: python3 validate.py <مجلد النماذج أو مجلد نموذج واحد>
لا يحتاج قاعدة بيانات: يفحص البنية والأنواع وتوافق جمل SQL مع الجداول والأعمدة وشكل العيّنة.
تنفيذ الجمل فعليًا على SQL Server يتم عند الدمج في المنصة."""
import json, os, re, sys

CATS = {'sales','projects','finance','hr','procurement','cx','ops','retail','banking','supply','hse','saas',
        'health','hospitality','gov','marketing','ads','social','dev','other'}
TYPES = {'kpi','bar','line','pie','funnel','table','radial-gauge','treemap','scatter','progress-table'}
COLTYPES = {'text','number','date'}
ID_RX = re.compile(r'^db-[a-z0-9]+(-[a-z0-9]+)*$')
AR_RX = re.compile(r'[؀-ۿ]')
BAD_SQL = re.compile(r'\b(insert|update|delete|drop|alter|create|exec|execute|merge|truncate|into)\b', re.I)

def strip_strings(sql):
    return re.sub(r"N?'(?:[^']|'')*'", "''", sql)

def bracketed(sql):
    return set(re.findall(r'\[([^\]]+)\]', strip_strings(sql)))

def aliases(sql):
    s = strip_strings(sql)
    return set(re.findall(r'\bAS\s+\[([^\]]+)\]', s, re.I)) | set(re.findall(r'\bAS\s+([^\s,\[\]()]+)', s, re.I))

def check(path):
    errs = []
    f = os.path.join(path, 'dashboard.json')
    if not os.path.isfile(f):
        return ['لا يوجد dashboard.json']
    try:
        d = json.load(open(f, encoding='utf-8'))
    except Exception as e:
        return [f'JSON غير صالح: {e}']
    E = errs.append
    folder = os.path.basename(os.path.normpath(path))
    did = d.get('id', '')
    if not ID_RX.match(did): E(f'id «{did}» يجب أن يبدأ بـdb- وبأحرف لاتينية صغيرة وأرقام وشرطات')
    if did != folder: E(f'id «{did}» لا يساوي اسم المجلد «{folder}»')
    if d.get('category') not in CATS: E(f'category «{d.get("category")}» ليست من القائمة الثابتة')
    for k in ('name', 'description'):
        if not d.get(k) or not AR_RX.search(d[k]): E(f'{k} مطلوب بالعربية')
    for k in ('nameEn', 'descriptionEn'):
        if not d.get(k): E(f'{k} مطلوب بالإنجليزية')
        elif AR_RX.search(d[k]): E(f'{k} فيه نص عربي')

    tables = d.get('tables') or []
    if not 1 <= len(tables) <= 5: E('tables: من 1 إلى 5 جداول')
    cols = {}     # key -> {name: type}
    for t in tables:
        k = t.get('key', '')
        if not re.match(r'^[a-z][a-z0-9_]*$', k): E(f'مفتاح الجدول «{k}» بأحرف لاتينية صغيرة')
        if k in cols: E(f'مفتاح جدول مكرر «{k}»')
        if not t.get('name'): E(f'الجدول «{k}» بلا name')
        cs = t.get('columns') or []
        if not 1 <= len(cs) <= 40: E(f'الجدول «{k}»: من 1 إلى 40 عمودًا')
        m = {}
        for c in cs:
            n = c.get('name', '')
            if not n or '[' in n or ']' in n: E(f'اسم عمود غير صالح «{n}» في «{k}»')
            if n in m: E(f'عمود مكرر «{n}» في «{k}»')
            if c.get('type') not in COLTYPES: E(f'نوع العمود «{n}» يجب أن يكون text|number|date')
            if 'values' in c and (not isinstance(c['values'], list) or not c['values']): E(f'values للعمود «{n}» قائمة غير فارغة')
            m[n] = c.get('type')
        cols[k] = m
    allcols = {n for m in cols.values() for n in m}
    used = set()

    for fl in d.get('filters') or []:
        t, c = fl.get('table'), fl.get('column')
        if t not in cols or c not in cols[t]: E(f'الفلتر «{fl.get("label")}» على عمود غير موجود {t}.{c}')
        else: used.add(c)
    if len(d.get('filters') or []) > 8: E('filters: 8 على الأكثر')

    pages = d.get('pages') or []
    if not pages: E('pages فارغة')
    seen = {}
    for p in pages:
        if not p.get('name'): E('صفحة بلا name')
        titles = set()
        ws = p.get('widgets') or []
        if not ws: E(f'الصفحة «{p.get("name")}» بلا عناصر')
        for w in ws:
            ti, ty = w.get('title', ''), w.get('type')
            where = f'«{p.get("name")}» / «{ti}»'
            if not ti: E(f'عنصر بلا title في «{p.get("name")}»')
            if ti in titles: E(f'عنوان مكرر داخل الصفحة {where}')
            titles.add(ti)
            if ty not in TYPES: E(f'نوع غير مسموح «{ty}» {where}'); continue
            sp = w.get('span', 0)
            if not isinstance(sp, int) or not 1 <= sp <= 12: E(f'span من 1 إلى 12 {where}')
            if w.get('table') not in cols: E(f'table «{w.get("table")}» غير معرّف {where}')
            sql = w.get('sql', '')
            if not sql: E(f'sql مطلوبة {where}'); continue
            if ti in seen and seen[ti] != (ty, sql): E(f'العنوان نفسه في صفحتين بجملة أو نوع مختلف {where}')
            seen[ti] = (ty, sql)
            body = strip_strings(sql)
            if ';' in body.strip().rstrip(';'): E(f'جملة واحدة فقط {where}')
            if BAD_SQL.search(body): E(f'كلمة غير مسموحة في sql {where}')
            if not re.match(r'^\s*(SELECT|WITH)\b', body, re.I): E(f'sql يجب أن تبدأ بـSELECT أو WITH {where}')
            refs = set(re.findall(r'\{([a-z][a-z0-9_]*)\}', sql))
            if not refs: E(f'sql لا تذكر أي جدول بصيغة {{key}} {where}')
            for r in refs - set(cols): E(f'sql تذكر جدولًا غير معرّف {{{r}}} {where}')
            als = aliases(sql)
            for b in bracketed(sql):
                if b in allcols: used.add(b)
                elif b not in als: E(f'عمود غير موجود [{b}] {where}')
            # أسماء أعمدة الناتج للرسوم
            if ty in ('bar', 'line'):
                if not w.get('xKey'): E(f'xKey مطلوب {where}')
                if not w.get('yKey') and not w.get('series'): E(f'yKey أو series مطلوب {where}')
                outs = [w.get('xKey')] + ([w['yKey']] if w.get('yKey') else [s.get('key') for s in w.get('series') or []])
                for o in outs:
                    if o and o not in als and o not in allcols: E(f'عمود الناتج «{o}» غير معرّف في sql {where}')
            if ty in ('kpi', 'pie', 'funnel', 'treemap', 'radial-gauge'):
                if not {'label', 'value'} <= {a.lower() for a in als}: E(f'الناتج يجب أن يكون label, value {where}')
            if ty == 'scatter' and not {'label', 'x', 'y'} <= {a.lower() for a in als}: E(f'الناتج يجب أن يكون label, x, y {where}')
            errs.extend(check_sample(w, where))
    for n in allcols - used: E(f'عمود لا يستخدمه أي عنصر أو فلتر: «{n}»')
    return errs

def nums(a): return isinstance(a, list) and all(isinstance(x, (int, float)) for x in a)

def check_sample(w, where):
    s, ty, e = w.get('sample'), w.get('type'), []
    if not isinstance(s, dict): return [f'sample مطلوب {where}']
    if ty == 'kpi':
        if not isinstance(s.get('value'), (str, int, float)): e.append(f'sample.value مطلوب {where}')
    elif ty in ('bar', 'line'):
        x, ser = s.get('x'), s.get('series')
        if not isinstance(x, list) or not x: e.append(f'sample.x مطلوب {where}')
        elif not isinstance(ser, list) or not ser or not all(nums(r) and len(r) == len(x) for r in ser):
            e.append(f'sample.series: قائمة قيم رقمية لكل سلسلة بطول x {where}')
        else:
            n = len(w.get('series') or []) or 1
            if len(ser) != n: e.append(f'عدد سلاسل sample ({len(ser)}) لا يساوي series ({n}) {where}')
    elif ty in ('pie', 'funnel', 'treemap'):
        if not isinstance(s.get('x'), list) or not nums(s.get('values')) or len(s['x']) != len(s['values']):
            e.append(f'sample: x و values بالطول نفسه {where}')
    elif ty == 'radial-gauge':
        if not isinstance(s.get('value'), (int, float)): e.append(f'sample.value رقم {where}')
    elif ty == 'scatter':
        p = s.get('points')
        if not isinstance(p, list) or not p or not all(isinstance(r, list) and len(r) == 3 for r in p):
            e.append(f'sample.points: [اسم, x, y] {where}')
    elif ty in ('table', 'progress-table'):
        c, r = s.get('columns'), s.get('rows')
        if not isinstance(c, list) or not c or not isinstance(r, list) or not r: e.append(f'sample.columns و rows مطلوبة {where}')
        elif any(not isinstance(x, list) or len(x) != len(c) for x in r): e.append(f'كل صف في sample.rows بعدد columns {where}')
        elif len(r) > 8: e.append(f'sample.rows: 8 صفوف على الأكثر {where}')
    return e

def main():
    if len(sys.argv) != 2: print(__doc__); sys.exit(2)
    root = sys.argv[1]
    dirs = [root] if os.path.isfile(os.path.join(root, 'dashboard.json')) else sorted(
        os.path.join(root, n) for n in os.listdir(root) if os.path.isdir(os.path.join(root, n)))
    bad, ids = 0, {}
    for p in dirs:
        errs = check(p)
        try: ids.setdefault(json.load(open(os.path.join(p, 'dashboard.json'), encoding='utf-8')).get('id'), []).append(p)
        except Exception: pass
        if errs:
            bad += 1
            print(f'✗ {os.path.basename(p)}')
            for x in errs: print(f'    - {x}')
    for i, ps in ids.items():
        if len(ps) > 1: bad += 1; print(f'✗ id مكرر «{i}»: {", ".join(ps)}')
    print(f'\n{len(dirs) - bad} من {len(dirs)} سليمة.')
    sys.exit(1 if bad else 0)

if __name__ == '__main__':
    main()
