/* Paginador do motor B&M 2.0 (GUIA 14.3).
 * Um fluxo é um <div class="fonte" data-fluxo="X"> com os blocos em ordem e uma ou mais
 * <div class="cols" data-fluxo="X" data-ordem="N"> (altura fixa) nas páginas.
 * 1) Na fonte, com a largura de uma coluna, parágrafo a parágrafo: limita a 2 as linhas
 *    hifenizadas seguidas (GUIA 9.3.10) e escolhe o menor ajuste de espaçamento que evita
 *    linhas frouxas (espaço médio > 0,5 em); tira os hífens opcionais não usados.
 * 2) Distribui os blocos pelos contêineres: parágrafo e lista quebram entre linhas (≥ 2 antes
 *    e ≥ 2 depois); box, tabela, figura, cartão e cabeçalho de Sequência não quebram;
 *    título nunca fica sozinho no pé nem com o fundo nos últimos 25% da coluna; o bloco de
 *    habilidade mantém nome, etiquetas e 3 linhas juntos.
 * 3) Justificação e limpeza de hífens no resto do documento (etiquetas, grades e tetos incluídos).
 * Devolve um relatório: blocos que não couberam (continuação no livro).
 */
(function () {
  const SHY = '­';
  // .introduz: parágrafo curto que termina em dois-pontos e apresenta a tabela ou a lista seguinte
  const PEGA = 'h2, h3, h4, .faixa-grupo, .seq-cab, .legenda, .tags, .introduz';
  const INTEIRO = '.box, .tabela, figure, .cartao, .seq-cab, .citacao, .faixa-grupo, .grade, .inteiro';

  function textNodes(el) {
    const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    const out = []; let n;
    while ((n = w.nextNode())) out.push(n);
    return out;
  }
  // retângulo de um caractere. Na fronteira de uma quebra, o Chrome devolve também um retângulo
  // vazio no fim da linha anterior; vale o de maior largura (o glifo de fato)
  function charRect(node, i) {
    const r = document.createRange(); r.setStart(node, i); r.setEnd(node, i + 1);
    const q = r.getClientRects(); if (!q.length) return null;
    let m = q[0]; for (const x of q) if (x.width > m.width) m = x;
    return m;
  }
  // 1. hífens opcionais e justificação
  // tira os hífens opcionais que não estão em fim de linha (qualquer elemento)
  function limparNaoUsados(el) {
    textNodes(el).forEach(t => {
      if (t.data.indexOf(SHY) < 0) return;
      let s = t.data, i = s.lastIndexOf(SHY);
      while (i >= 0) {
        const a = i > 0 ? charRect(t, i - 1) : null;
        const b = i + 1 < s.length ? charRect(t, i + 1) : null;
        // o par do corte entre contêineres (hífen opcional + U+2010 gravado por partirP) fica, como nos outros fins de linha
        if (s[i + 1] !== '\u2010' && !(a && b && b.top > a.top + 2)) { s = s.slice(0, i) + s.slice(i + 1); }
        i = s.lastIndexOf(SHY, i - 1);
      }
      if (s !== t.data) t.data = s;
    });
  }
  function linhasTopo(p) {
    const linhas = [];
    textNodes(p).forEach(t => {
      const r = document.createRange(); r.selectNodeContents(t);
      for (const q of r.getClientRects()) if (q.width > 0 && !linhas.some(v => Math.abs(v - q.top) < 2)) linhas.push(q.top);
    });
    return linhas.sort((x, y) => x - y);
  }
  // fins de linha com hífen, em ordem
  function finsHifen(p) {
    const fins = [];
    textNodes(p).forEach(t => {
      for (let i = t.data.indexOf(SHY); i >= 0; i = t.data.indexOf(SHY, i + 1)) {
        const a = charRect(t, i - 1), b = i + 1 < t.data.length ? charRect(t, i + 1) : null;
        if (a && b && b.top > a.top + 2) fins.push({ t, i, top: a.top });
      }
    });
    return fins.sort((x, y) => x.top - y.top);
  }
  function corridas(p) {
    const fins = finsHifen(p); if (fins.length < 3) return { n: 0, fins, linhas: null };
    const linhas = linhasTopo(p);
    const idx = f => linhas.findIndex(v => Math.abs(v - f.top) < 2);
    let n = 0, primeira = null;
    for (let k = 2; k < fins.length; k++) {
      if (idx(fins[k]) === idx(fins[k - 1]) + 1 && idx(fins[k - 1]) === idx(fins[k - 2]) + 1) { n++; if (!primeira) primeira = fins[k]; }
    }
    return { n, primeira };
  }
  // limita a 2 as linhas hifenizadas seguidas (GUIA 9.3.10)
  function limitarHifens(p) {
    for (let volta = 0; volta < 8; volta++) {
      const c = corridas(p);
      if (!c.n) return;
      const f = c.primeira;
      let s = f.t.data, a = f.i, b = f.i;
      while (a > 0 && !/\s/.test(s[a - 1])) a--;
      while (b < s.length && !/\s/.test(s[b])) b++;
      f.t.data = s.slice(0, a) + s.slice(a, b).split(SHY).join('') + s.slice(b);
    }
  }
  // folga das linhas justificadas: largura média dos espaços de cada linha, em em (a última linha não conta)
  function folga(p) {
    const fs = parseFloat(getComputedStyle(p).fontSize) || 13.3;
    const porLinha = [];
    textNodes(p).forEach(t => {
      for (let i = t.data.indexOf(' '); i >= 0; i = t.data.indexOf(' ', i + 1)) {
        const q = charRect(t, i); if (!q || q.width <= 0.1) continue;
        let l = porLinha.find(v => Math.abs(v.top - q.top) < 2);
        if (!l) { l = { top: q.top, soma: 0, n: 0 }; porLinha.push(l); }
        l.soma += q.width; l.n++;
      }
    });
    if (porLinha.length < 2) return { n50: 0, n65: 0, max: 0 };
    porLinha.sort((x, y) => x.top - y.top);
    const ult = linhasTopo(p); const ultimaTop = ult[ult.length - 1];
    let n50 = 0, n65 = 0, max = 0;
    porLinha.forEach(l => {
      if (Math.abs(l.top - ultimaTop) < 2) return;
      const g = l.soma / l.n / fs;
      if (g > 0.5) n50++; if (g > 0.65) n65++; if (g > max) max = g;
    });
    return { n50, n65, max };
  }
  // escolhe, por parágrafo, o menor ajuste de espaçamento que evita linhas frouxas
  // (faixa de justificação: entrelinha de letras −1,2% a +0,6%, espaço entre palavras até −0,04 em)
  const VARIANTES = [[0, 0], [-0.006, 0], [0.006, 0], [0, -0.03], [-0.006, -0.03], [-0.012, 0], [-0.012, -0.03], [0, -0.04], [-0.012, -0.04], [0.012, 0], [-0.018, 0], [0.006, -0.03]];
  function justificar(root) {
    // células de tabela entram também: o limite de 2 linhas hifenizadas seguidas vale nelas (GUIA 9.3.10)
    root.querySelectorAll('p, li, td:not(:has(p, li)), th:not(:has(p, li))').forEach(p => {
      if (p.dataset.just) return;            // já tratado (fluxos paginados não se mexem depois)
      p.dataset.just = '1';
      if (getComputedStyle(p).textAlign !== 'justify') { limitarHifens(p); limparNaoUsados(p); return; }
      const orig = p.innerHTML;
      const tentar = (ls, ws, limitar) => {
        p.innerHTML = orig;
        p.style.letterSpacing = ls ? ls + 'em' : '';
        p.style.wordSpacing = ws ? ws + 'em' : '';
        if (limitar) limitarHifens(p);
        const f = folga(p), c = corridas(p).n;
        return f.n65 * 100 + f.n50 * 12 + c * 30 + Math.abs(ls) * 400 + Math.abs(ws) * 60 + Math.max(0, f.max - 0.45) * 20;
      };
      let melhor = { v: [0, 0], lim: true, nota: tentar(0, 0, true) };
      if (melhor.nota >= 12) {
        for (const lim of [true, false]) for (const v of VARIANTES) {
          if (lim && v[0] === 0 && v[1] === 0) continue;
          const n = tentar(v[0], v[1], lim);
          if (n < melhor.nota) melhor = { v, lim, nota: n };
        }
      }
      tentar(melhor.v[0], melhor.v[1], melhor.lim);
      limparNaoUsados(p);
    });
  }

  // 2. distribuição
  function transborda(c) { return c.scrollWidth > c.clientWidth + 1 || c.scrollHeight > c.clientHeight + 1; }
  function ladoDir(c) { return c.getBoundingClientRect().right; }
  // posição do elemento na coluna da página: a coluna vai do topo ao pé da mancha, mesmo quando o
  // contêiner começa mais abaixo (arte ou título no alto da página), como mede o auditor (GUIA 14.5)
  function colunaGeo(c, el) {
    const m = (c.closest('.mancha') || c).getBoundingClientRect(), e = el.getBoundingClientRect();
    return { rel: (e.top - m.top) / m.height, base: (e.bottom - m.top) / m.height };
  }
  function linhasDe(el) {
    const tops = [];
    textNodes(el).forEach(t => {
      const r = document.createRange(); r.selectNodeContents(t);
      for (const q of r.getClientRects()) if (q.width > 0 && !tops.some(v => Math.abs(v.top - q.top) < 2 && Math.abs(v.left - q.left) < 60)) tops.push({ top: q.top, left: q.left, right: q.right });
    });
    return tops;
  }
  // parte um parágrafo no ponto em que ele sai do contêiner; devolve o resto ou null
  function partirP(p, c) {
    const lim = ladoDir(c) - 1;
    const nodes = textNodes(p);
    let corte = null;
    for (const t of nodes) {
      const re = /\S+/g; let m;
      while ((m = re.exec(t.data))) {
        const q = charRect(t, m.index);
        if (q && q.left >= lim) { corte = { t, i: m.index }; break; }
        // palavra hifenizada na virada da coluna: começa dentro e termina fora. O corte vem no hífen opcional que o
        // navegador usou (a parte de dentro fica com hífen visível), e a última linha desta parte continua cheia
        const z = m[0].length > 1 ? charRect(t, m.index + m[0].length - 1) : null;
        if (z && z.left >= lim) {
          let k = -1;
          for (let j = m.index; j < m.index + m[0].length - 1; j++) {
            if (t.data[j] !== SHY) continue;
            const w = charRect(t, j + 1);
            if (w && w.left >= lim) { k = j; break; }
          }
          corte = k >= 0 ? { t, i: k + 1, hifen: true } : { t, i: m.index };
          break;
        }
      }
      if (corte) break;
    }
    if (!corte) return null;
    const r = document.createRange(); r.setStart(corte.t, corte.i); r.setEndAfter(p.lastChild);
    const frag = r.extractContents();
    const resto = p.cloneNode(false); resto.classList.add('cont'); resto.appendChild(frag);
    // corte no hífen opcional: o fim desta parte mostra o hífen
    const hifenar = () => { if (corte.hifen) corte.t.data = corte.t.data.slice(0, -1) + SHY + '\u2010'; };
    const desfazer = () => { if (corte.hifen) corte.t.data = corte.t.data.slice(0, -2) + SHY; p.append(...resto.childNodes); };
    hifenar();
    // órfã/viúva: pelo menos 2 linhas de cada lado
    const antes = linhasDe(p).length;
    p.after(resto);
    const depois = linhasDe(resto).length;
    if (antes < 2) { desfazer(); resto.remove(); return 'inteiro'; }
    resto.remove();
    if (depois < 2) {
      // devolve uma linha: refaz a quebra uma palavra antes, até sobrar 2 linhas no resto
      desfazer();
      return 'menos-uma';
    }
    // o parágrafo continua no contêiner seguinte: a última linha desta parte é linha cheia, justificada
    if (getComputedStyle(p).textAlign === 'justify') p.style.textAlignLast = 'justify';
    return resto;
  }
  function moverPegajosos(c, alvo) {
    const prev = [];
    let e = c.lastElementChild;
    while (e && e.matches(PEGA)) { prev.unshift(e); e = e.previousElementSibling; }
    prev.forEach(x => alvo.unshift(x));
    prev.forEach(x => x.remove());
  }
  function fluir(fonte, conts) {
    const fila = Array.from(fonte.children);
    fila.forEach(b => b.remove());
    let ci = 0; const sobra = [];
    while (fila.length) {
      const b = fila.shift();
      if (ci >= conts.length) { sobra.push(b); continue; }
      const c = conts[ci];
      c.appendChild(b);
      // título nos últimos 25% da coluna vai para a coluna seguinte
      // título com o fundo nos últimos 25% da coluna vai para a coluna seguinte (GUIA 14.5: mede-se pelo fundo).
      // Nome de habilidade não segue esta regra: basta nome, etiquetas e 3 linhas juntos (GUIA 11.1, decisão em visual-v2 §5)
      if (b.matches('h2, h3, h4, .seq-cab, .faixa-grupo') && colunaGeo(c, b).base > 0.75) b.style.breakBefore = 'column';
      if (!transborda(c)) continue;
      // não coube
      if (b.matches('p') && !b.closest(INTEIRO)) {
        let resto = partirP(b, c);
        if (resto === 'menos-uma') {
          // tenta de novo com o contêiner um pouco mais baixo para forçar o corte uma linha antes
          const h = c.style.height; c.style.height = (c.getBoundingClientRect().height - 16) + 'px';
          resto = partirP(b, c); c.style.height = h;
          if (resto === 'menos-uma' || resto === 'inteiro') resto = null;
        }
        if (resto && resto !== 'inteiro') { ci++; fila.unshift(resto); continue; }
      }
      if (b.matches('ul.lista, ol.lista')) {
        const itens = Array.from(b.children);
        const lim = ladoDir(c) - 1; const fora = itens.filter(li => li.getBoundingClientRect().left >= lim || li.getBoundingClientRect().right > lim + 2);
        if (fora.length && fora.length < itens.length) {
          const nova = b.cloneNode(false); fora.forEach(li => nova.appendChild(li));
          if (b.matches('ol')) nova.setAttribute('start', itens.length - fora.length + 1);
          if (!transborda(c)) { ci++; fila.unshift(nova); continue; }
          fora.forEach(li => b.appendChild(li));
        }
      }
      if (b.matches('.hab')) {
        // abre o bloco de habilidade: nome, etiquetas e 3 linhas ficam juntos
        const filhos = Array.from(b.children);
        const lim = ladoDir(c) - 1;
        const ps = filhos.filter(x => x.matches('p'));
        const primeiro = ps[0];
        const linhasPrim = primeiro ? linhasDe(primeiro).filter(l => l.left < lim) : [];
        if (primeiro && linhasPrim.length >= 3) {
          const nova = b.cloneNode(false); nova.classList.add('cont');
          let achou = false;
          for (const f of filhos) {
            if (achou) { nova.appendChild(f); continue; }
            if (f.getBoundingClientRect().right > lim + 2 || f.getBoundingClientRect().left >= lim) {
              if (f.matches('p')) {
                const r = partirP(f, c);
                if (r && typeof r !== 'string') { nova.appendChild(r); achou = true; continue; }
              }
              nova.appendChild(f); achou = true;
            }
          }
          if (nova.children.length && !transborda(c)) { ci++; fila.unshift(nova); continue; }
          Array.from(nova.childNodes).forEach(x => b.appendChild(x));
        }
      }
      // vai inteiro para o próximo contêiner, levando os títulos que ficariam órfãos
      b.remove(); b.style.breakBefore = '';
      fila.unshift(b);
      moverPegajosos(c, fila);
      ci++;
    }
    return sobra.length;
  }

  // justificação vertical leve: coluna que fecha cedo (título empurrado ou bloco que não se parte)
  // ganha até 4 mm a mais entre os seus blocos, sem passar de 60% do vão, para não deixar buraco no pé
  const MM = 96 / 25.4;
  function emplumar(c, continua) {
    const cr = c.getBoundingClientRect(), meio = cr.left + cr.width / 2;
    const filhos = Array.from(c.children);
    const cols = [filhos.filter(k => k.getBoundingClientRect().right <= meio + 1),
                  filhos.filter(k => k.getBoundingClientRect().left >= meio - 1)];
    cols.forEach((col, n) => {
      if (col.length < 2) return;
      if (n === 0 && !cols[1].length) return;        // nada depois: é fim de fluxo, não pluma
      if (n === 1 && !continua) return;
      const ult = col[col.length - 1];
      const vao = cr.bottom - ult.getBoundingClientRect().bottom;
      if (vao < 4 * MM) return;            // auditoria r4: vão de 4 mm ou mais já se reparte (antes, 12 mm)
      const alvos = col.slice(0, -1).filter(k => !k.matches('h2, h3, h4, .faixa-grupo, .seq-cab'));
      if (!alvos.length) return;
      // até 2,5 mm por intervalo: ar maior que isso fica desigual ao lado da coluna vizinha
      // vão pequeno (até 8 mm) fecha quase todo, deixando 0,5 mm; vão maior fica com 40% de folga (auditoria r5)
      const extra = Math.min(vao < 8 * MM ? vao - 0.5 * MM : vao * 0.6, 2.5 * MM * alvos.length) / alvos.length;
      const antes = alvos.map(k => k.style.marginBottom);
      alvos.forEach(k => { k.style.marginBottom = (parseFloat(getComputedStyle(k).marginBottom) + extra) + 'px'; });
      const prim2 = cols[1][0];
      // a regra dos 25% vale depois do ar: nenhum título pode descer para o último quarto da coluna
      const tituloBaixo = col.some(k => k.matches('h2, h3, h4, .seq-cab, .faixa-grupo') && colunaGeo(c, k).base > 0.75);
      if (transborda(c) || tituloBaixo || (n === 0 && prim2 && prim2.getBoundingClientRect().left < meio)) {
        alvos.forEach((k, i) => { k.style.marginBottom = antes[i]; });   // não coube: desfaz
      }
    });
  }

  // colunas equilibradas com blocos inteiros (cartão, box, item de lista) raramente terminam na mesma altura:
  // fixa a altura do balanço e reparte a diferença nos intervalos da coluna mais curta (até 2,5 mm por intervalo)
  function igualarPes(c) {
    const cr = c.getBoundingClientRect(), meio = cr.left + cr.width / 2;
    // listas que atravessam as colunas contam item a item
    const filhos = Array.from(c.children).flatMap(k => k.matches('ul, ol') ? Array.from(k.children) : [k]);
    const cols = [filhos.filter(k => k.getBoundingClientRect().right <= meio + 1),
                  filhos.filter(k => k.getBoundingClientRect().left >= meio - 1)];
    if (!cols[0].length || !cols[1].length) return;
    const fundo = cols.map(col => Math.max(...col.map(k => k.getBoundingClientRect().bottom)));
    const curta = fundo[0] < fundo[1] ? 0 : 1, dif = Math.abs(fundo[0] - fundo[1]);
    if (dif < 1.5 * MM || dif > 14 * MM) return;
    const alvos = cols[curta].slice(0, -1);
    if (!alvos.length) return;
    const extra = Math.min(dif / alvos.length, 2.5 * MM);
    c.style.height = cr.height + 'px'; c.style.columnFill = 'auto';
    const antes = alvos.map(k => k.style.marginBottom);
    alvos.forEach(k => { k.style.marginBottom = (parseFloat(getComputedStyle(k).marginBottom) + extra) + 'px'; });
    const prim = cols[1][0];
    if (transborda(c) || prim.getBoundingClientRect().left < meio || (curta === 0 && cols[0].some(k => k.getBoundingClientRect().left >= meio - 1))) {
      alvos.forEach((k, i) => { k.style.marginBottom = antes[i]; });
      c.style.height = ''; c.style.columnFill = '';
    }
  }

  window.paginarTudo = function () {
    const rel = {};
    // antes dos fluxos: o que já está nas páginas (tabelas de pé, boxes, legendas) recebe a justificação e o limite
    // de hífens primeiro, porque isso muda a altura delas e, com ela, a dos contêineres que dividem a mancha
    document.querySelectorAll('.page').forEach(pg => justificar(pg));
    document.querySelectorAll('.fonte').forEach(f => {
      justificar(f);
      const id = f.dataset.fluxo;
      const conts = Array.from(document.querySelectorAll(`.cols[data-fluxo="${id}"]`))
        .sort((a, b) => (+a.dataset.ordem) - (+b.dataset.ordem));
      rel[id] = fluir(f, conts);
      f.remove();
      // fim de seção: o último contêiner com data-fim="equilibrar" fecha com as colunas equilibradas
      const usados = conts.filter(c => c.children.length);
      const ult = usados[usados.length - 1];
      usados.forEach(c => { if (!(c === ult && c.dataset.fim === 'equilibrar')) emplumar(c, c !== ult || rel[id] > 0); });
      if (ult && ult.dataset.fim === 'equilibrar') { ult.style.columnFill = 'balance'; ult.style.height = 'auto'; ult.style.flex = 'none'; igualarPes(ult); }
    });
    // fora dos fluxos: o que ainda não foi tratado (nada mexe nos fluxos já paginados, marcados com data-just)
    document.querySelectorAll('.page').forEach(pg => justificar(pg));
    document.querySelectorAll('.cols.equilibrar:not([data-fluxo])').forEach(igualarPes);
    limparNaoUsados(document.body);
    return rel;
  };
})();
