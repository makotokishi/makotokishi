/* AIR STAGE — lower pages: smooth scroll, page curtain, reveals, parallax, forms. */
(() => {
const root = document.documentElement;
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches && !location.hash.includes('motion');
const hasGsap = !!(window.gsap && window.ScrollTrigger);
if (!hasGsap || reduce) root.classList.remove('js');
const curtain = document.getElementById('curtain');
const hdr = document.getElementById('hdr');

/* ---------- menu ---------- */
{
  const menu = document.getElementById('menu'), btn = document.querySelector('.menu-btn');
  const set = open => {
    menu.classList.toggle('open', open);
    menu.setAttribute('aria-hidden', String(!open));
    btn.setAttribute('aria-expanded', String(open));
    if (window.__lenis) open ? window.__lenis.stop() : window.__lenis.start();
    root.style.overflow = open ? 'hidden' : '';
    if (open) menu.querySelector('nav a').focus(); else btn.focus({ preventScroll: true });
  };
  btn.addEventListener('click', () => set(true));
  menu.querySelector('.close').addEventListener('click', () => set(false));
  addEventListener('keydown', e => { if (e.key === 'Escape' && menu.classList.contains('open')) set(false); });
}

/* ---------- news tabs (works without motion too) ---------- */
document.querySelectorAll('[data-tabs]').forEach(tabs => {
  const rows = [...document.querySelectorAll(tabs.dataset.tabs + ' [data-k]')];
  tabs.querySelectorAll('button').forEach(b => b.addEventListener('click', () => {
    tabs.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', String(x === b)));
    const k = b.dataset.k;
    rows.forEach(r => {
      const show = k === 'all' || r.dataset.k === k;
      if (show && r.hidden) { r.hidden = false; if (hasGsap && !reduce) gsap.fromTo(r, { autoAlpha: 0, y: 20 }, { autoAlpha: 1, y: 0, duration: .8, ease: 'expo.out' }); }
      else if (!show) r.hidden = true;
    });
    if (window.ScrollTrigger) ScrollTrigger.refresh();
  }));
});

/* ---------- forms: input -> confirm -> thanks ---------- */
document.querySelectorAll('form[data-flow]').forEach(form => {
  const box = form.closest('[data-formbox]');
  const conf = box.querySelector('.confirm'), dl = conf.querySelector('dl');
  const steps = box.querySelectorAll('.flow li');
  const step = n => steps.forEach((s, i) => i === n ? s.setAttribute('aria-current', 'step') : s.removeAttribute('aria-current'));
  // pre-select from the URL (?area=infra / ?job=infra)
  const q = new URLSearchParams(location.search);
  q.forEach((v, k) => form.querySelectorAll(`[name="${k}"]`).forEach(el => {
    if (el.type === 'checkbox' || el.type === 'radio') { if (el.value === v) el.checked = true; }
    else if (el.tagName === 'SELECT') { [...el.options].forEach(o => { if (o.value === v) el.value = v; }); }
  }));
  const fields = [...form.querySelectorAll('.fld')];
  const check = f => {
    const els = [...f.querySelectorAll('input,select,textarea')];
    let ok = true;
    if (f.matches('fieldset[data-req]')) ok = els.some(e => e.checked);
    else els.forEach(e => { if (!e.checkValidity()) ok = false; });
    f.classList.toggle('bad', !ok);
    return ok;
  };
  fields.forEach(f => f.addEventListener('change', () => f.classList.contains('bad') && check(f)));
  form.addEventListener('submit', e => {
    e.preventDefault();
    const bad = fields.filter(f => !check(f));
    const agree = form.querySelector('.agree input');
    if (agree && !agree.checked) { agree.closest('.agree').classList.add('bad'); bad.push(agree.closest('.agree')); }
    if (bad.length) {
      const el = bad[0].querySelector('input,select,textarea') || bad[0];
      window.__lenis ? window.__lenis.scrollTo(bad[0], { offset: -140, duration: 1 }) : bad[0].scrollIntoView({ block: 'center' });
      setTimeout(() => el.focus({ preventScroll: true }), 300);
      return;
    }
    dl.innerHTML = fields.map(f => {
      const label = (f.querySelector('label,legend').childNodes[0].textContent || '').trim();
      const els = [...f.querySelectorAll('input,select,textarea')];
      let v = els.filter(x => (x.type !== 'checkbox' && x.type !== 'radio') || x.checked).map(x => x.type === 'file' ? [...x.files].map(z => z.name).join('、') : (x.type === 'checkbox' || x.type === 'radio') ? x.parentElement.textContent.trim() : x.tagName === 'SELECT' ? (x.value ? x.selectedOptions[0].textContent : '') : x.value).filter(Boolean).join('、');
      const d = document.createElement('dd'); d.textContent = v || '（未入力）';
      return `<div><dt>${label}</dt>${d.outerHTML}</div>`;
    }).join('');
    form.style.display = 'none'; conf.style.display = 'flex'; step(1);
    const top = box.getBoundingClientRect().top + scrollY - 120;
    window.__lenis ? window.__lenis.scrollTo(top, { duration: 1 }) : scrollTo(0, top);
    if (hasGsap && !reduce) gsap.from(conf.children, { autoAlpha: 0, y: 30, stagger: .08, duration: 1, ease: 'expo.out' });
  });
  form.querySelector('.agree input')?.addEventListener('change', e => e.target.closest('.agree').classList.toggle('bad', !e.target.checked));
  conf.querySelector('[data-back]').addEventListener('click', () => { conf.style.display = 'none'; form.style.display = ''; step(0); });
  conf.querySelector('[data-send]').addEventListener('click', () => go(form.dataset.flow));
});

/* ---------- page curtain: leave ---------- */
const go = href => {
  if (/(^|\/)index\.html/.test(href)) { try { sessionStorage.setItem('as-return', '1'); } catch (e) {} }
  if (!hasGsap || reduce || !curtain) { location.href = href; return; }
  curtain.style.visibility = 'visible';
  gsap.timeline({ onComplete: () => { location.href = href; } })
    .fromTo(curtain, { clipPath: 'inset(100% 0% 0% 0%)' }, { clipPath: 'inset(0% 0% 0% 0%)', duration: .75, ease: 'expo.inOut' })
    .fromTo(curtain.querySelector('span'), { autoAlpha: 0, y: 10 }, { autoAlpha: 1, y: 0, duration: .4 }, '-=.35');
};
document.addEventListener('click', e => {
  const a = e.target.closest('a[href]');
  if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || a.target === '_blank') return;
  const href = a.getAttribute('href');
  if (href.startsWith('#')) {
    const el = href === '#top' ? 0 : document.querySelector(href);
    if (el !== null && window.__lenis) { e.preventDefault(); window.__lenis.scrollTo(el, { duration: 1.6, offset: -100 }); }
    return;
  }
  if (/^(https?:|mailto:|tel:)/.test(href)) return;
  e.preventDefault(); go(href);
});
addEventListener('pageshow', e => { if (e.persisted && curtain) { curtain.style.visibility = 'hidden'; } });

if (!hasGsap || reduce) { if (curtain) curtain.style.visibility = 'hidden'; return; }

/* ---------- motion ---------- */
gsap.registerPlugin(ScrollTrigger);
const ease = 'expo.out';

let lenis = null;
if (window.Lenis) {
  lenis = new Lenis({ lerp: 0.085, wheelMultiplier: 0.9 });
  window.__lenis = lenis;
  lenis.on('scroll', ScrollTrigger.update);
  gsap.ticker.add(t => lenis.raf(t * 1000));
  gsap.ticker.lagSmoothing(0);
}

// header hides on the way down
let lastY = 0;
ScrollTrigger.create({ start: 0, end: 'max', onUpdate: s => { const y = s.scroll(); hdr.classList.toggle('hide', y > lastY && y > 300); lastY = y; } });

// enter: the curtain lifts, then the hero writes itself in
const intro = gsap.timeline({ defaults: { ease, duration: 1.4 } });
if (curtain) intro.to(curtain, { clipPath: 'inset(0% 0% 100% 0%)', duration: 1.1, ease: 'expo.inOut', onComplete: () => { curtain.style.visibility = 'hidden'; } });
const ph = document.querySelector('.ph, .article, .done');
if (ph) {
  intro.from(ph.querySelectorAll('.line>span'), { yPercent: 115, stagger: 0.1, duration: 1.5 }, '-=.55')
       .from(ph.querySelectorAll('[data-i]'), { autoAlpha: 0, y: 26, stagger: 0.08, clearProps: 'opacity,visibility,transform' }, '-=1.2');
  const vl = ph.querySelector('.vlabel');
  if (vl) intro.from(vl, { x: 80, autoAlpha: 0, duration: 2 }, '<');
  const im = ph.querySelector('.im, .thumb');
  if (im) intro.fromTo(im, { clipPath: 'inset(100% 0% 0% 0%)' }, { clipPath: 'inset(0% 0% 0% 0%)', duration: 1.6, ease: 'expo.inOut' }, '-=1.5')
              .from(im.querySelector('img'), { scale: 1.3, duration: 2.2 }, '<');
  const mk = ph.querySelector('.mark');
  if (mk) mk.querySelectorAll('circle,path').forEach((p, i) => { const L = p.getTotalLength(); gsap.fromTo(p, { strokeDasharray: L, strokeDashoffset: L }, { strokeDashoffset: 0, duration: 1.4, delay: 1 + i * .5, ease: 'power2.inOut' }); });
}
// parallax on hero / thumbs
document.querySelectorAll('.ph .im img, .thumb img').forEach(img => gsap.to(img, { yPercent: -10, ease: 'none', scrollTrigger: { trigger: img.parentElement, start: 'top top', end: 'bottom top', scrub: 1.2 } }));

// headings: masked line reveal
document.querySelectorAll('main .line').forEach(l => { if (l.closest('.ph, .article, .done')) return;
  gsap.from(l.children, { yPercent: 115, duration: 1.4, ease, scrollTrigger: { trigger: l, start: 'top 88%' } }); });

// generic fade-up, staggered by parent group
const groups = new Map();
document.querySelectorAll('[data-r]').forEach(el => { const g = el.closest('[data-g]') || el; if (!groups.has(g)) groups.set(g, []); groups.get(g).push(el); });
groups.forEach((els, g) => gsap.fromTo(els, { autoAlpha: 0, y: 48 }, { autoAlpha: 1, y: 0, duration: 1.4, ease, stagger: 0.12, scrollTrigger: { trigger: g, start: 'top 85%' } }));

// pictures: open like a shutter, then drift
document.querySelectorAll('.wide, .pic, .tile .im').forEach((box, i) => {
  const img = box.querySelector('img');
  const dir = box.classList.contains('wide') ? 'inset(0% 50% 0% 50%)' : (i % 2 ? 'inset(0% 0% 0% 100%)' : 'inset(100% 0% 0% 0%)');
  gsap.fromTo(box, { clipPath: dir }, { clipPath: 'inset(0% 0% 0% 0%)', duration: 1.8, ease: 'expo.inOut', scrollTrigger: { trigger: box, start: 'top 82%' } });
  if (box.classList.contains('wide') || box.classList.contains('pic'))
    gsap.fromTo(img, { yPercent: -12 }, { yPercent: 0, ease: 'none', scrollTrigger: { trigger: box, start: 'top bottom', end: 'bottom top', scrub: 1.2 } });
  else gsap.from(img, { scale: 1.25, duration: 2.2, ease, scrollTrigger: { trigger: box, start: 'top 82%' } });
});

// marquee: drifts on its own, speeds up with scroll
document.querySelectorAll('.marquee .tr').forEach((tr, i) => {
  tr.innerHTML += tr.innerHTML;
  const dir = i % 2 ? 1 : -1;
  const loop = gsap.fromTo(tr, { xPercent: dir < 0 ? 0 : -50 }, { xPercent: dir < 0 ? -50 : 0, duration: 40, ease: 'none', repeat: -1 });
  ScrollTrigger.create({ trigger: tr, start: 'top bottom', end: 'bottom top', onUpdate: s => { gsap.to(loop, { timeScale: 1 + Math.min(Math.abs(s.getVelocity()) / 300, 6), duration: .2, overwrite: true }); gsap.to(loop, { timeScale: 1, duration: 1.2, delay: .2, overwrite: false }); } });
});

// list rows slide in; numbers count; rule lines draw
document.querySelectorAll('.list, .nlist, .faq, .spec tbody, .svc, .tl').forEach(l => gsap.from(l.children, { autoAlpha: 0, y: 40, stagger: 0.08, duration: 1.2, ease, scrollTrigger: { trigger: l, start: 'top 85%' } }));
document.querySelectorAll('.reason').forEach(r => gsap.from(r, { autoAlpha: 0, y: 40, duration: 1.2, ease, scrollTrigger: { trigger: r, start: 'top 85%' } }));
document.querySelectorAll('.count').forEach(c => { const to = +c.dataset.to; const o = { v: 0 };
  gsap.to(o, { v: to, duration: 2.2, ease: 'power3.out', scrollTrigger: { trigger: c, start: 'top 85%' }, onUpdate: () => { c.textContent = Math.round(o.v); } }); });
document.querySelectorAll('.steps').forEach(s => {
  gsap.fromTo(s, { '--p': 0 }, { '--p': 1, ease: 'none', scrollTrigger: { trigger: s, start: 'top 80%', end: 'bottom 60%', scrub: 1 } });
  gsap.from(s.children, { autoAlpha: 0, y: 40, stagger: 0.15, duration: 1.2, ease, scrollTrigger: { trigger: s, start: 'top 80%' } });
});

// cursor-following preview over solution lists
document.querySelectorAll('[data-peek]').forEach(list => {
  const peek = document.createElement('div'); peek.className = 'peek'; peek.setAttribute('aria-hidden', 'true');
  const items = [...list.querySelectorAll('[data-img]')];
  items.forEach(it => { const im = new Image(); im.src = it.dataset.img; im.alt = ''; peek.appendChild(im); });
  document.body.appendChild(peek);
  const xTo = gsap.quickTo(peek, 'x', { duration: .7, ease: 'power3' }), yTo = gsap.quickTo(peek, 'y', { duration: .7, ease: 'power3' });
  const rTo = gsap.quickTo(peek, 'rotation', { duration: .9, ease: 'power3' });
  let px = 0;
  list.addEventListener('mousemove', e => { xTo(e.clientX + 32); yTo(e.clientY - 120); rTo(Math.max(-8, Math.min(8, (e.clientX - px) * .4))); px = e.clientX; });
  items.forEach((it, i) => {
    it.addEventListener('mouseenter', () => { peek.querySelectorAll('img').forEach((m, j) => m.classList.toggle('on', i === j)); gsap.to(peek, { autoAlpha: 1, scale: 1, duration: .5, ease: 'power3' }); });
  });
  list.addEventListener('mouseleave', () => gsap.to(peek, { autoAlpha: 0, scale: .85, duration: .4 }));
  gsap.set(peek, { autoAlpha: 0, scale: .85, visibility: 'visible' });
});

// subtle magnetic pull on big CTA links
document.querySelectorAll('.big').forEach(b => {
  const xTo = gsap.quickTo(b, 'x', { duration: .8, ease: 'elastic.out(1,.4)' }), yTo = gsap.quickTo(b, 'y', { duration: .8, ease: 'elastic.out(1,.4)' });
  b.addEventListener('mousemove', e => { const r = b.getBoundingClientRect(); xTo((e.clientX - r.left - r.width / 2) * .2); yTo((e.clientY - r.top - r.height / 2) * .3); });
  b.addEventListener('mouseleave', () => { xTo(0); yTo(0); });
});

// horizontal drift for the vertical label as you scroll
document.querySelectorAll('.ph .vlabel').forEach(v => gsap.to(v, { yPercent: 40, ease: 'none', scrollTrigger: { trigger: v.closest('.ph'), start: 'top top', end: 'bottom top', scrub: 1 } }));

addEventListener('load', () => ScrollTrigger.refresh());
})();
