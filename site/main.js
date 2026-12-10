// Menu do celular, filtro de procedimentos e entradas suaves. Sem dependências.

// Menu
const nav = document.querySelector('.nav');
const toggle = document.querySelector('.nav__toggle');
const setMenu = (open) => {
  nav.classList.toggle('aberto', open);
  toggle.setAttribute('aria-expanded', open);
  toggle.textContent = open ? 'Fechar' : 'Menu';
  document.body.style.overflow = open ? 'hidden' : '';
};
toggle.addEventListener('click', () => setMenu(!nav.classList.contains('aberto')));
nav.querySelectorAll('.nav__menu a').forEach((a) => a.addEventListener('click', () => setMenu(false)));
document.addEventListener('keydown', (e) => { if (e.key === 'Escape') setMenu(false); });

// Filtro de procedimentos: mostra os primeiros e o resto em "Ver mais"
const itens = [...document.querySelectorAll('.itens li')];
const botoes = [...document.querySelectorAll('.filtros button')];
const contagem = document.querySelector('.filtros__contagem');
const verMais = document.querySelector('.ver-mais');
const limite = () => (matchMedia('(max-width: 899px)').matches ? 4 : 8);
let atual = 'todos', aberto = false;
const filtrar = (cat, abrir = false) => {
  atual = cat; aberto = abrir;
  const doFiltro = itens.filter((li) => cat === 'todos' || li.dataset.cat === cat);
  const max = abrir ? doFiltro.length : limite();
  itens.forEach((li) => {
    const show = doFiltro.indexOf(li) > -1 && doFiltro.indexOf(li) < max;
    const novo = show && li.hidden;
    li.hidden = !show;
    li.classList.remove('entra');
    if (novo || (show && !abrir)) { void li.offsetWidth; li.classList.add('entra'); }
  });
  botoes.forEach((b) => b.setAttribute('aria-pressed', b.dataset.filtro === cat));
  const n = doFiltro.length;
  contagem.textContent = cat === 'todos' ? `${n} procedimentos` : `${n} de ${itens.length} procedimentos`;
  const resto = n - limite();
  verMais.hidden = resto <= 0;
  verMais.setAttribute('aria-expanded', abrir);
  verMais.textContent = abrir ? 'Ver menos' : `Ver mais procedimentos (+${resto})`;
};
botoes.forEach((b) => b.addEventListener('click', () => filtrar(b.dataset.filtro)));
verMais.addEventListener('click', () => {
  filtrar(atual, !aberto);
  if (!aberto) document.getElementById('procedimentos').scrollIntoView({ behavior: 'smooth' });
});
filtrar('todos');


// Entradas: escalonadas por seção; sem IntersectionObserver o conteúdo aparece direto
const reveals = document.querySelectorAll('.reveal');
if (!('IntersectionObserver' in window)) {
  reveals.forEach((el) => el.classList.add('on'));
} else {
  document.querySelectorAll('section, .hero').forEach((sec) => {
    sec.querySelectorAll('.reveal').forEach((el, i) => el.style.setProperty('--d', `${Math.min(i, 6) * 80}ms`));
  });
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('on'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px' });
  reveals.forEach((el) => io.observe(el));
}

// Antes e depois: arrastar para comparar, trocar de caso com transição e uma varredura ao aparecer
const comp = document.querySelector('.ad__comp');
if (comp) {
  const range = comp.querySelector('.ad__range');
  const antes = comp.querySelector('.ad__antes');
  const depois = comp.querySelector('.ad__depois');
  const legenda = document.querySelector('.ad__legenda');
  const casos = [...document.querySelectorAll('.ad__casos button')];
  const reduz = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let anim;
  const setPos = (v) => { comp.style.setProperty('--pos', v + '%'); range.value = v; };
  range.addEventListener('input', () => { cancelAnimationFrame(anim); setPos(range.value); });

  // varre de "depois" para "antes" e volta ao meio, para mostrar que a linha se move
  const varrer = () => {
    if (reduz) return setPos(50);
    const pontos = [[0, 50], [700, 12], [1500, 88], [2200, 50]];
    const t0 = performance.now();
    const ease = (t) => (1 - Math.cos(Math.PI * t)) / 2;
    const passo = (agora) => {
      const t = agora - t0;
      let i = pontos.findIndex((p, k) => k > 0 && t <= p[0]);
      if (i === -1) return setPos(50);
      const [ta, va] = pontos[i - 1], [tb, vb] = pontos[i];
      setPos(va + (vb - va) * ease((t - ta) / (tb - ta)));
      anim = requestAnimationFrame(passo);
    };
    anim = requestAnimationFrame(passo);
  };

  casos.forEach((b) => b.addEventListener('click', () => {
    const s = b.dataset.caso, titulo = b.dataset.titulo;
    casos.forEach((x) => x.setAttribute('aria-pressed', x === b));
    comp.classList.add('trocando');
    setTimeout(() => {
      const novoA = new Image(), novoD = new Image();
      novoA.src = `img/ad/${s}-antes.webp`; novoD.src = `img/ad/${s}-depois.webp`;
      Promise.all([novoA.decode(), novoD.decode()]).catch(() => {}).then(() => {
        antes.src = novoA.src; depois.src = novoD.src;
        antes.alt = `Antes: ${titulo}`; depois.alt = `Depois: ${titulo}`;
        legenda.textContent = titulo;
        comp.style.aspectRatio = b.dataset.proporcao || ''; // casos em paisagem (ex.: glúteo)
        comp.classList.remove('trocando');
        varrer();
      });
    }, reduz ? 0 : 300);
  }));

  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { varrer(); io.disconnect(); } }, { threshold: 0.5 });
    io.observe(comp);
  }
}

// Menu fixo: fundo claro depois da abertura; some ao descer e volta ao subir
let ultimoY = scrollY;
addEventListener('scroll', () => {
  const y = scrollY;
  nav.classList.toggle('solida', y > 40);
  if (!nav.classList.contains('aberto')) nav.classList.toggle('escondida', y > 400 && y > ultimoY);
  ultimoY = y;
}, { passive: true });

// Números da trajetória contam ao aparecer (anos ficam fixos)
const contar = (dd) => {
  const m = dd.textContent.match(/\d+/);
  if (!m || +m[0] >= 1900) return;
  const fim = +m[0], antes = dd.textContent.slice(0, m.index), depois = dd.textContent.slice(m.index + m[0].length);
  const t0 = performance.now(), dur = 1400;
  const passo = (agora) => {
    const t = Math.min((agora - t0) / dur, 1);
    dd.textContent = antes + Math.round(fim * (1 - Math.pow(1 - t, 3))) + depois;
    if (t < 1) requestAnimationFrame(passo);
  };
  requestAnimationFrame(passo);
};
if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const ioN = new IntersectionObserver((entries) => entries.forEach((e) => {
    if (e.isIntersecting) { contar(e.target); ioN.unobserve(e.target); }
  }), { threshold: 0.6 });
  document.querySelectorAll('.numeros__grupo dd').forEach((dd) => ioN.observe(dd));
}

// Catálogo: cada card abre uma janela com a foto maior, a descrição e o agendamento
const janela = document.querySelector('.proc-janela');
if (janela && janela.showModal) {
  const nomes = Object.fromEntries(botoes.map((b) => [b.dataset.filtro, b.textContent]));
  const jImg = janela.querySelector('.proc-janela__img');
  let atualLi;
  const preencher = (li) => {
    atualLi = li;
    const titulo = li.querySelector('h3').textContent;
    jImg.src = li.querySelector('img').src;
    jImg.alt = titulo;
    janela.querySelector('.proc-janela__cat').textContent = nomes[li.dataset.cat] || '';
    janela.querySelector('h2').textContent = titulo;
    janela.querySelector('.proc-janela__desc').textContent = li.querySelector('p').textContent;
    janela.querySelector('.proc-janela__agendar').setAttribute('aria-label', `Agendar consulta: ${titulo}`);
  };
  itens.forEach((li) => {
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'itens__abrir';
    b.setAttribute('aria-label', `Ver detalhes: ${li.querySelector('h3').textContent}`);
    b.addEventListener('click', () => { preencher(li); janela.showModal(); });
    li.prepend(b);
  });
  // anterior e próximo percorrem só os procedimentos do filtro escolhido
  const ir = (passo) => {
    const lista = itens.filter((li) => atual === 'todos' || li.dataset.cat === atual);
    const prox = lista[(lista.indexOf(atualLi) + passo + lista.length) % lista.length];
    janela.classList.add('trocando');
    setTimeout(() => { preencher(prox); janela.classList.remove('trocando'); }, 200);
  };
  janela.querySelectorAll('[data-ir]').forEach((b) => b.addEventListener('click', () => ir(+b.dataset.ir)));
  janela.querySelector('[data-fechar]').addEventListener('click', () => janela.close());
  janela.addEventListener('click', (e) => { if (e.target === janela) janela.close(); }); // clique fora fecha
  janela.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowRight') ir(1);
    if (e.key === 'ArrowLeft') ir(-1);
  });
}
