// Confere se toda referência "Livro cap:verso" citada em data/*.js existe no texto dado (pasta <n>.json).
import fs from 'fs';
const [, , DATA, BIB] = process.argv;
const AB = 'Gn Êx Lv Nm Dt Js Jz Rt 1Sm 2Sm 1Rs 2Rs 1Cr 2Cr Ed Ne Et Jó Sl Pv Ec Ct Is Jr Lm Ez Dn Os Jl Am Ob Jn Mq Na Hc Sf Ag Zc Ml Mt Mc Lc Jo At Rm 1Co 2Co Gl Ef Fp Cl 1Ts 2Ts 1Tm 2Tm Tt Fm Hb Tg 1Pe 2Pe 1Jo 2Jo 3Jo Jd Ap'.split(' ');
const N = Object.fromEntries(AB.map((a, i) => [a, i + 1]));
const cache = {}; const txt = (n) => (cache[n] ??= JSON.parse(fs.readFileSync(`${BIB}/${n}.json`, 'utf8')));
const re = new RegExp(`(?<![\\wÀ-ú])(${AB.map((a) => a.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|')})\\.? (\\d+:[\\d\\-–,:; ab]+)`, 'g');
let total = 0; const erros = [];
for (const f of fs.readdirSync(DATA).filter((f) => f.endsWith('.js'))) {
  const src = fs.readFileSync(`${DATA}/${f}`, 'utf8');
  for (const m of src.matchAll(re)) {
    const n = N[m[1]]; let cap = null;
    for (let parte of m[2].split(';')) {
      parte = parte.trim(); if (!parte) continue;
      if (/^\d+:/.test(parte)) { const [c, r] = parte.split(/:(.*)/s); cap = c; parte = r; }
      else if (!/^\d/.test(parte)) break;
      else { // depois de ";" sem ":" = capítulo(s) inteiro(s), ex.: "Jó 2:11; 4–5; 15"
        for (const c of parte.split(/[-–,]/).map((x) => x.trim()).filter((x) => /^\d+$/.test(x))) { total++; if (!txt(n)[c]) erros.push(`${f}: ${m[1]} cap. ${c} (de "${m[0].trim()}")`); }
        continue;
      }
      for (let pedaco of parte.split(',')) {
        pedaco = pedaco.trim().replace(/[ab]$/, ''); if (!pedaco) continue;
        // intervalo entre capítulos (ex.: 4:18-5:2) ou dentro do capítulo
        const [ini, fim] = pedaco.split(/[-–]/);
        const checar = (c, v) => { total++; const t = txt(n)[c]; if (!t || !t[v]) erros.push(`${f}: ${m[1]} ${c}:${v} (de "${m[0].trim()}")`); };
        if (!/^\d+$/.test(ini)) continue;
        checar(cap, ini);
        if (fim) { if (fim.includes(':')) { const [c2, v2] = fim.split(':'); checar(c2, v2); cap = c2; } else if (/^\d+$/.test(fim)) checar(cap, fim); }
      }
    }
  }
}
console.log(`refs conferidas: ${total}; não encontradas: ${erros.length}`);
erros.forEach((e) => console.log('  ' + e));
