# Converte os USX da Open Nova Bíblia Viva para o formato do app: {cap: {verso: texto}}
import sys, os, re, json
import xml.etree.ElementTree as ET
SRC, DST = sys.argv[1], sys.argv[2]
CODES = 'GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB PSA PRO ECC SNG ISA JER LAM EZK DAN HOS JOL AMO OBA JON MIC NAM HAB ZEP HAG ZEC MAL MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JN 2JN 3JN JUD REV'.split()
os.makedirs(DST, exist_ok=True)
perdas = []
SKIP_PARA = {'h','toc1','toc2','toc3','mt1','s1','qa'}
for n, code in enumerate(CODES, 1):
    root = ET.parse(os.path.join(SRC, code.lower() + '.usx')).getroot()
    out = {}; cur = None; cap = None; pend = []  # pend: texto antes do 1º verso (títulos de salmo, falantes)
    def add(t):
        global cur
        if not t: return
        if cur is None:
            if t.strip(): pend.append(t)
            return
        c, v = cur
        out.setdefault(c, {}).setdefault(v, '')
        out[c][v] += t
    def walk(el, ctx):
        global cur, cap
        tag = el.tag
        if tag == 'note': 
            add(el.tail); return
        if tag == 'chapter':
            if el.get('number'): cap = el.get('number')
            add(el.tail); return
        if tag == 'verse':
            if el.get('sid'):
                c, v = el.get('sid').split(' ')[1].split(':')
                cur = (c, v)
                if pend:
                    out.setdefault(c, {})[v] = ' '.join(p.strip() for p in pend) + ' '
                    pend.clear()
            elif el.get('eid'):
                cur = None
            add(el.tail); return
        if tag == 'book':
            return
        if tag == 'para':
            st = el.get('style')
            if st in SKIP_PARA:
                if el.text and el.text.strip(): perdas.append((code, cap, st, el.text.strip()))
                add(el.tail) if False else None
                return
            if st == 'd':  # título do salmo: vai na chave "0" do capítulo
                out.setdefault(cap, {})['0'] = ''.join(el.itertext()).strip()
                return
            if st == 'sp':
                t = (el.text or '').strip()
                if cur is None: pend.append(t + ' ')
                else: add(' ' + t + ' ')
                return
            add(el.text)
            for ch in el: walk(ch, ctx)
            add(' ')
            return
        # char e outros
        add(el.text)
        for ch in el: walk(ch, ctx)
        add(el.tail)
    for ch in root: walk(ch, None)
    if pend: perdas.append((code, cap, 'pend', ' | '.join(pend)))
    # limpeza
    res = {}
    for c in sorted(out, key=int):
        res[c] = {}
        for v in sorted(out[c], key=int):
            t = re.sub(r'\s+', ' ', out[c][v]).strip()
            t = re.sub(r'\s+([,.;:!?])', r'\1', t)
            res[c][v] = t
    json.dump(res, open(os.path.join(DST, f'{n}.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
for p in perdas: print('PERDA', p)
