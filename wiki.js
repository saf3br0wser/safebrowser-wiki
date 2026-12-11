/* SafeBrowser Wiki: sidebar toggle on phones and instant search over search.json */
(() => {
  const body = document.body, btn = document.querySelector('.sbtn'), side = document.getElementById('side');
  if (btn) btn.addEventListener('click', () => {
    const open = body.classList.toggle('sopen');
    btn.setAttribute('aria-expanded', open);
  });
  document.addEventListener('click', e => {
    if (body.classList.contains('sopen') && !side.contains(e.target) && !btn.contains(e.target)) { body.classList.remove('sopen'); btn.setAttribute('aria-expanded', false); }
  });
  const cur = side && side.querySelector('[aria-current=page]');
  if (cur && side.scrollHeight > side.clientHeight) side.scrollTop = cur.offsetTop - side.clientHeight / 2;  // only the sidebar scrolls, never the page

  const q = document.getElementById('q'), res = document.getElementById('res');
  if (!q) return;
  let idx = null, sel = -1;
  const norm = t => t.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
  const esc = t => t.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const load = async () => { if (!idx) { try { idx = await (await fetch('/search.json')).json(); } catch (e) { idx = await (await fetch('search.json')).json(); } idx.forEach(a => { a.nt = norm(a.t); a.nx = norm(a.d + ' ' + a.x); }); } };
  q.addEventListener('focus', load);
  const show = async () => {
    await load();
    const words = norm(q.value).split(/\s+/).filter(Boolean);
    if (!words.length) { res.hidden = true; return; }
    const re = words.map(w => new RegExp('(^|[^a-z0-9])' + w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')));
    const hits = idx.map(a => {
      if (!re.every(r => r.test(a.nt) || r.test(a.nx))) return null;
      const score = re.reduce((s, r) => s + (r.test(a.nt) ? 10 : 0) + (r.test(a.nx) ? 1 : 0), 0);
      return { a, score };
    }).filter(Boolean).sort((x, y) => y.score - x.score).slice(0, 8);
    sel = -1;
    res.innerHTML = hits.length
      ? hits.map(({ a }) => `<a href="/${a.s}.html"><b>${esc(a.t)}</b><small>${esc(a.c)} · ${esc(a.d)}</small></a>`).join('')
      : '<div class="none">No article found. Try another word.</div>';
    res.hidden = false;
  };
  q.addEventListener('input', show);
  q.addEventListener('keydown', e => {
    const links = [...res.querySelectorAll('a')];
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
      e.preventDefault(); if (!links.length) return;
      sel = (sel + (e.key === 'ArrowDown' ? 1 : -1) + links.length) % links.length;
      links.forEach((l, i) => l.classList.toggle('on', i === sel));
    } else if (e.key === 'Enter') {
      const l = links[sel >= 0 ? sel : 0]; if (l) location.href = l.href;
    } else if (e.key === 'Escape') { res.hidden = true; q.blur(); }
  });
  document.addEventListener('click', e => { if (!e.target.closest('.search')) res.hidden = true; });
})();
