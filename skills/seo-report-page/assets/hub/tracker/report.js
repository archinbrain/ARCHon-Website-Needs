(() => {
  const $ = (x) => document.getElementById(x), el = $('fresh'), at = Date.parse(el.dataset.at);
  let zone = el.dataset.zone;
  try { new Intl.DateTimeFormat('en', { timeZone: zone }); } catch { zone = 'UTC'; }
  const f = new Intl.DateTimeFormat('en-GB', { timeZone: zone, weekday: 'short', day: 'numeric', month: 'short', hour: 'numeric', minute: '2-digit', second: '2-digit', hour12: true });
  const hm = new Intl.DateTimeFormat('en-US', { timeZone: zone, hour: 'numeric', minute: '2-digit' }), city = zone.split('/').pop().replace(/_/g, ' ');
  const set = (e, t) => { if (e.textContent !== t) e.textContent = t; };
  const tick = () => {
    const now = Date.now(), p = Object.fromEntries(f.formatToParts(now).map((x) => [x.type, x.value]));
    set($('clock'), `${p.weekday} ${p.day} ${p.month}, ${p.hour}:${p.minute}:${p.second} ${p.dayPeriod.toUpperCase()} ${city}`);
    if (!at) return;
    const m = Math.max(0, Math.round((now - at) / 6e4)), h = Math.round(m / 60), n = m < 60 ? m : h < 48 ? h : Math.round(h / 24), u = m < 60 ? 'minute' : h < 48 ? 'hour' : 'day', late = h > 36;
    set(el, 'Site checked ' + (m < 1 ? 'just now' : n + ' ' + u + (n === 1 ? '' : 's') + ' ago, ' + hm.format(at)) + '.');
    set($('live').lastChild, late ? 'LATE' : 'LIVE'); $('live').className = late ? 'late' : 'on';
  };
  tick(); setInterval(tick, 1000);

  const root = document.documentElement, dark = () => (root.dataset.theme || (matchMedia('(prefers-color-scheme:dark)').matches ? 'dark' : 'light')) === 'dark';
  try { const saved = localStorage.getItem('report-mode'); if (saved === 'dark' || saved === 'light') root.dataset.theme = saved; } catch {}
  $('mode').addEventListener('click', () => { root.dataset.theme = dark() ? 'light' : 'dark'; try { localStorage.setItem('report-mode', root.dataset.theme); } catch {} });

  const surface = $('surface'), day = $('day'), all = [...day.options], runs = [...document.querySelectorAll('.run')], none = $('no-run');
  const show = () => {
    let hit = false;
    for (const r of runs) { r.hidden = !(r.dataset.surface === surface.value && r.dataset.date === day.value); hit ||= !r.hidden; }
    none.hidden = hit;
  };
  const pick = () => {
    const mine = all.filter((o) => o.dataset.surface === surface.value);
    day.replaceChildren(...(mine.length ? mine : [new Option('No reading yet', '')]));
    day.disabled = !mine.length; day.selectedIndex = 0; show();
  };
  surface.addEventListener('change', pick); day.addEventListener('change', show); pick();

  // One open tip at a time. Escape or a click elsewhere closes it.
  const tips = [...document.querySelectorAll('.info')], close = (keep) => tips.forEach((t) => { if (t !== keep) t.open = false; });
  document.addEventListener('click', (e) => close(e.target.closest('.info')));
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') close(); });
  for (const c of document.querySelectorAll('.stack tbody td')) c.dataset.l = c.closest('table').rows[0].cells[c.cellIndex].textContent;

  const links = [...document.querySelectorAll('.side nav a')], spots = links.map((a) => $(a.hash.slice(1)));
  const spy = () => {
    let k = 0;
    spots.forEach((s, i) => { if (i && s.getBoundingClientRect().top < 140) k = i; });
    links.forEach((a, i) => (i === k ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current')));
  };
  // Works inside an embedded frame too, where a plain # link may leave the report.
  links.forEach((a, i) => a.addEventListener('click', (e) => { e.preventDefault(); spots[i].scrollIntoView(); }));
  addEventListener('scroll', spy, { passive: true }); spy();
})();
