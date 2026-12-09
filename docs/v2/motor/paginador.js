/* Paginador do motor B&M 2.0 (GUIA 14.3).
 * Um fluxo é um <div class="fonte" data-fluxo="X"> com os blocos em ordem e uma ou mais
 * <div class="cols" data-fluxo="X" data-ordem="N"> (altura fixa) nas páginas.
 * 1) Na fonte, com a largura de uma coluna: tira hífens opcionais não usados e limita a 2
 *    as linhas hifenizadas seguidas (GUIA 9.3.10).
 * 2) Distribui os blocos pelos contêineres: parágrafo e lista quebram entre linhas (≥ 2 antes
 *    e ≥ 2 depois); box, tabela, figura, cartão e cabeçalho de Sequência não quebram;
 *    título nunca fica sozinho no pé nem nos últimos 25% da coluna; o bloco de habilidade
 *    mantém nome, etiquetas e 3 linhas juntos.
 * 3) Mesma limpeza de hífens no resto do documento.
 * Devolve um relatório: blocos que não couberam (continuação no livro).
 */
(function () {
  const SHY = '­';
  const PEGA = 'h2, h3, h4, .faixa-grupo, .seq-cab, .legenda, .tags';
  const INTEIRO = '.box, .tabela, figure, .cartao, .seq-cab, .citacao, .faixa-grupo, .grade, .inteiro';

  function textNodes(el) {
    const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    const out = []; let n;
    while ((n = w.nextNode())) out.push(n);
    return out;
  }
  function charRect(node, i) {
    const r = document.createRange(); r.setStart(node, i); r.setEnd(node, i + 1);
    const q = r.getClientRects(); return q.length ? q[0] : null;
  }
  // 1. hífens opcionais
  function limparHifens(root) {
    root.querySelectorAll('p, li, td').forEach(p => {
      for (let volta = 0; volta < 6; volta++) {
        let mudou = false;
        // tira os que não estão em fim de linha
        textNodes(p).forEach(t => {
          let s = t.data, i = s.lastIndexOf(SHY);
          while (i >= 0) {
            const a = i > 0 ? charRect(t, i - 1) : null;
            const b = i + 1 < s.length ? charRect(t, i + 1) : null;
            if (!(a && b && b.top > a.top + 2)) { s = s.slice(0, i) + s.slice(i + 1); }
            i = s.lastIndexOf(SHY, i - 1);
          }
          if (s !== t.data) t.data = s;
        });
        // linhas hifenizadas seguidas
        const fins = [];
        textNodes(p).forEach(t => {
          for (let i = t.data.indexOf(SHY); i >= 0; i = t.data.indexOf(SHY, i + 1)) {
            const a = charRect(t, i - 1); if (a) fins.push({ t, i, top: a.top, h: a.height });
          }
        });
        if (fins.length < 3) break;
        fins.sort((x, y) => x.top - y.top);
        const linhas = [];
        p.getClientRects && textNodes(p).forEach(t => {
          const r = document.createRange(); r.selectNodeContents(t);
          for (const q of r.getClientRects()) if (!linhas.some(v => Math.abs(v - q.top) < 2)) linhas.push(q.top);
        });
        linhas.sort((x, y) => x - y);
        const idx = f => linhas.findIndex(v => Math.abs(v - f.top) < 2);
        for (let k = 2; k < fins.length; k++) {
          if (idx(fins[k]) === idx(fins[k - 1]) + 1 && idx(fins[k - 1]) === idx(fins[k - 2]) + 1) {
            const f = fins[k];
            // tira todos os hífens opcionais da palavra da 3ª linha
            let s = f.t.data, a = f.i, b = f.i;
            while (a > 0 && !/\s/.test(s[a - 1])) a--;
            while (b < s.length && !/\s/.test(s[b])) b++;
            f.t.data = s.slice(0, a) + s.slice(a, b).split(SHY).join('') + s.slice(b);
            mudou = true; break;
          }
        }
        if (!mudou) break;
      }
    });
  }

  // 2. distribuição
  function transborda(c) { return c.scrollWidth > c.clientWidth + 1 || c.scrollHeight > c.clientHeight + 1; }
  function ladoDir(c) { return c.getBoundingClientRect().right; }
  function colunaGeo(c, el) {
    const r = c.getBoundingClientRect(), e = el.getBoundingClientRect();
    return { rel: (e.top - r.top) / r.height, base: (e.bottom - r.top) / r.height };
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
      }
      if (corte) break;
    }
    if (!corte) return null;
    const r = document.createRange(); r.setStart(corte.t, corte.i); r.setEndAfter(p.lastChild);
    const frag = r.extractContents();
    const resto = p.cloneNode(false); resto.classList.add('cont'); resto.appendChild(frag);
    // órfã/viúva: pelo menos 2 linhas de cada lado
    const antes = linhasDe(p).length;
    p.after(resto);
    const depois = linhasDe(resto).length;
    if (antes < 2) { p.append(...resto.childNodes); resto.remove(); return 'inteiro'; }
    resto.remove();
    if (depois < 2) {
      // devolve uma linha: refaz a quebra uma palavra antes, até sobrar 2 linhas no resto
      p.append(...resto.childNodes);
      return 'menos-uma';
    }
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
      if (b.matches('h2, h3, h4, .seq-cab, .faixa-grupo') && colunaGeo(c, b).rel > 0.75) b.style.breakBefore = 'column';
      if (b.matches('.hab')) { const h = b.querySelector('h4'); if (h && colunaGeo(c, h).rel > 0.75) b.style.breakBefore = 'column'; }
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

  window.paginarTudo = function () {
    const rel = {};
    document.querySelectorAll('.fonte').forEach(f => {
      limparHifens(f);
      const id = f.dataset.fluxo;
      const conts = Array.from(document.querySelectorAll(`.cols[data-fluxo="${id}"]`))
        .sort((a, b) => (+a.dataset.ordem) - (+b.dataset.ordem));
      rel[id] = fluir(f, conts);
      f.remove();
      // fim de seção: o último contêiner com data-fim="equilibrar" fecha com as colunas equilibradas
      const usados = conts.filter(c => c.children.length);
      const ult = usados[usados.length - 1];
      if (ult && ult.dataset.fim === 'equilibrar') { ult.style.columnFill = 'balance'; ult.style.height = 'auto'; ult.style.flex = 'none'; }
    });
    limparHifens(document.body);
    return rel;
  };
})();
