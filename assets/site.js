/* Chan & Co concept: menu, sole trader vs limited company estimator, message form (mailto), lazy map. */
(() => {
  const lang = document.documentElement.lang.startsWith('zh') ? 'zh' : 'en';
  const T = {
    en: {
      menu: 'Menu', close: 'Close', keep: 'you keep a year',
      profit: 'Profit', it: 'Income tax', ni: 'Class 4 National Insurance', salary: 'Salary', erni: "Employer's NI", ct: 'Corporation tax',
      div: 'Dividends', dt: 'Dividend tax', tax: 'Total tax',
      better: (w, d) => `${w} keeps about ${d} more a year, before company running costs.`,
      same: 'Roughly the same either way. Running costs and plans for the business decide it.',
      st: 'Sole trader', ltd: 'A limited company', enter: 'Enter a profit above £0.',
      subject: 'Message from the website', name: 'Name', phone: 'Phone', topic: 'About',
    },
    zh: {
      menu: '選單', close: '關閉', keep: '每年可留下',
      profit: '利潤', it: '入息稅', ni: '第 4 類國民保險', salary: '薪金', erni: '僱主國民保險', ct: '公司稅',
      div: '股息', dt: '股息稅', tax: '總稅款',
      better: (w, d) => `${w}每年約多留 ${d}（未計公司營運開支）。`,
      same: '兩者相差不大，要視乎營運開支及業務計劃決定。',
      st: '自僱', ltd: '有限公司', enter: '請輸入大於 £0 的利潤。',
      subject: '網站留言', name: '姓名', phone: '電話', topic: '事項',
    },
  };
  const t = T[lang];

  // menu
  const btn = document.querySelector('.menu-btn');
  const menu = document.getElementById('menu');
  if (btn && menu) {
    btn.addEventListener('click', () => {
      const open = btn.getAttribute('aria-expanded') !== 'true';
      btn.setAttribute('aria-expanded', open);
      menu.hidden = !open;
      btn.textContent = open ? t.close : t.menu;
      document.documentElement.classList.toggle('menu-open', open);
    });
    menu.addEventListener('click', (e) => { if (e.target.closest('a') && btn.getAttribute('aria-expanded') === 'true') btn.click(); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !menu.hidden) { btn.click(); btn.focus(); } });
  }

  // ---------------------------------------------------------------- estimator (England, 2026/27)
  // Personal allowance 12,570 (tapered £1 per £2 over 100,000); basic band 37,700; additional above 125,140.
  // Class 4 NI 6% / 2% (LPL 12,570, UPL 50,270). Dividends 10.75% / 35.75% / 39.35%, allowance £500.
  // Corporation tax 19% to £50k, 25% from £250k, marginal relief between (3/200).
  // Employer NI 15% above £5,000; no Employment Allowance for a sole-director company.
  const R = { pa: 12570, basic: 37700, addl: 125140, taper: 100000, c4lo: 0.06, c4hi: 0.02, upl: 50270,
    dr: [0.1075, 0.3575, 0.3935], dAllow: 500, st: 5000, er: 0.15, salary: 12570 };

  function allowance(total) { return Math.max(0, R.pa - Math.max(0, Math.floor((total - R.taper) / 2))); }

  // tax on non-dividend income `n` and dividends `d`, dividends sitting on top
  function personalTax(n, d) {
    const pa = allowance(n + d);
    const nTax = Math.max(0, n - pa);
    const paLeft = Math.max(0, pa - n);
    const dTax = Math.max(0, d - paLeft);
    const bandTax = (amount, start, rates) => {
      // tax `amount` of taxable income that starts at `start` in the band stack
      const edges = [R.basic, R.addl, Infinity];
      let tax = 0, pos = start, left = amount;
      for (let i = 0; i < 3 && left > 0; i++) {
        const room = Math.max(0, edges[i] - pos);
        const slice = Math.min(room, left);
        tax += slice * rates[i]; pos += slice; left -= slice;
      }
      return tax;
    };
    const it = bandTax(nTax, 0, [0.2, 0.4, 0.45]);
    const allowUsed = Math.min(R.dAllow, dTax);
    const divTax = bandTax(dTax - allowUsed, nTax + allowUsed, R.dr);
    return { it, divTax };
  }

  function soleTrader(p) {
    const { it } = personalTax(p, 0);
    const ni = Math.max(0, Math.min(p, R.upl) - R.pa) * R.c4lo + Math.max(0, p - R.upl) * R.c4hi;
    return { keep: p - it - ni, rows: [[t.it, it], [t.ni, ni]], tax: it + ni };
  }

  function limited(p) {
    let salary = R.salary;
    let erni = (salary - R.st) * R.er;
    if (p < salary + erni) { salary = p > R.st ? (p + R.st * R.er) / (1 + R.er) : p; erni = Math.max(0, salary - R.st) * R.er; }
    const cp = Math.max(0, p - salary - erni);
    let ct = 0;
    if (cp <= 50000) ct = cp * 0.19;
    else if (cp >= 250000) ct = cp * 0.25;
    else ct = cp * 0.25 - (250000 - cp) * 3 / 200;
    const div = cp - ct;
    const { it, divTax } = personalTax(salary, div);
    const keep = salary + div - it - divTax;
    const rows = [[t.salary, salary], [t.erni, erni], [t.ct, ct], [t.div, div], [t.dt, divTax]];
    if (it > 0.5) rows.push([t.it, it]);
    return { keep, rows, tax: erni + ct + divTax + it };
  }

  const gbp = (n) => '£' + Math.round(n).toLocaleString('en-GB');
  const profit = document.getElementById('profit');
  if (profit) {
    const out = {
      st: [document.getElementById('keep-st'), document.getElementById('dl-st'), document.getElementById('col-st')],
      ltd: [document.getElementById('keep-ltd'), document.getElementById('dl-ltd'), document.getElementById('col-ltd')],
    };
    const verdict = document.getElementById('verdict');
    const chips = [...document.querySelectorAll('.chips button')];
    const paint = (o, r) => {
      o[0].textContent = gbp(r.keep);
      o[0].setAttribute('aria-label', `${gbp(r.keep)} ${t.keep}`);
      o[1].innerHTML = r.rows.map(([k, v]) => `<dt>${k}</dt><dd>${gbp(v)}</dd>`).join('') + `<dt>${t.tax}</dt><dd class="tot">${gbp(r.tax)}</dd>`;
    };
    const run = () => {
      const p = Number(profit.value.replace(/[^\d.]/g, ''));
      chips.forEach((c) => c.setAttribute('aria-pressed', String(Number(c.dataset.v) === p)));
      if (!p || p <= 0) {
        out.st[0].textContent = out.ltd[0].textContent = '–';
        out.st[1].innerHTML = out.ltd[1].innerHTML = '';
        verdict.textContent = t.enter;
        return;
      }
      const a = soleTrader(p), b = limited(p);
      paint(out.st, a); paint(out.ltd, b);
      const d = b.keep - a.keep;
      out.st[2].classList.toggle('win', d < -250);
      out.ltd[2].classList.toggle('win', d > 250);
      verdict.textContent = Math.abs(d) <= 250 ? t.same : t.better(d > 0 ? t.ltd : t.st, gbp(Math.abs(d)));
    };
    profit.addEventListener('input', run);
    profit.addEventListener('blur', () => { const p = Number(profit.value.replace(/[^\d.]/g, '')); if (p) profit.value = Math.round(p).toLocaleString('en-GB'); });
    chips.forEach((c) => c.addEventListener('click', () => { profit.value = Number(c.dataset.v).toLocaleString('en-GB'); run(); }));
    run();
    window.ccEstimate = { soleTrader, limited };
  }

  // ---------------------------------------------------------------- message form -> mailto
  const form = document.getElementById('msg-form');
  if (form) {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const err = document.getElementById('f-err');
      if (!form.name.value.trim() || !form.msg.value.trim()) { err.hidden = false; (form.name.value.trim() ? form.msg : form.name).focus(); return; }
      err.hidden = true;
      const body = `${form.msg.value.trim()}\n\n${t.name}: ${form.name.value.trim()}\n${t.phone}: ${form.phone.value.trim()}\n${t.topic}: ${form.topic.value}`;
      location.href = `mailto:john@chanandco.com?subject=${encodeURIComponent(`${t.subject}: ${form.topic.value}`)}&body=${encodeURIComponent(body)}`;
    });
  }

  // ---------------------------------------------------------------- lazy map
  const box = document.getElementById('map');
  if (box && 'IntersectionObserver' in window) {
    const load = () => {
      const css = document.createElement('link');
      css.rel = 'stylesheet'; css.href = box.dataset.css; document.head.appendChild(css);
      const s1 = document.createElement('script');
      s1.src = box.dataset.js;
      s1.onload = () => {
        const s2 = document.createElement('script');
        s2.src = box.dataset.map;
        s2.onload = () => { try { window.ccMap(box); } catch (e) { /* the sketch stays */ } };
        document.head.appendChild(s2);
      };
      document.head.appendChild(s1);
    };
    const io = new IntersectionObserver((es) => { if (es.some((e) => e.isIntersecting)) { io.disconnect(); load(); } }, { rootMargin: '400px' });
    io.observe(box);
  }
})();
