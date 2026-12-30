/* KYREFA landing page — small, dependency-free enhancements. */
(() => {
  'use strict';

  /* ---- Site settings: edit these two lines, nothing else is needed --- */
  const SETTINGS = {
    // The book's Amazon link (e.g. https://www.amazon.com/dp/XXXXXXXXXX).
    // While empty, every buy button stays hidden and the page simply describes the book.
    amazonUrl: 'https://www.amazon.com/dp/B0HXL9PG4D',
    // Free Kit (kit.com) form endpoint, e.g. https://app.kit.com/forms/1234567/subscriptions
    // While empty, the email sign-up form stays hidden.
    newsletterEndpoint: ''
  };

  if (SETTINGS.amazonUrl) {
    
    document.querySelectorAll('.js-buy').forEach(el => { el.hidden = false; });
    document.querySelectorAll('.js-nobuy').forEach(el => { el.hidden = true; });
  }

  /* ---- Header: shadow on scroll + mobile menu --------------------------- */
  const header = document.querySelector('.site-header');
  const onScroll = () => header.classList.toggle('is-scrolled', window.scrollY > 8);
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  const toggle = document.querySelector('.nav-toggle');
  const links = document.getElementById('nav-links');
  toggle.addEventListener('click', () => {
    const open = links.classList.toggle('is-open');
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  });
  links.addEventListener('click', e => {
    if (e.target.closest('a')) { links.classList.remove('is-open'); toggle.setAttribute('aria-expanded', 'false'); }
  });

  /* ---- Reveal on scroll ------------------------------------------------- */
  const reveals = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(entries => {
      entries.forEach(en => { if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    reveals.forEach(el => io.observe(el));
  } else reveals.forEach(el => el.classList.add('is-in'));

  /* ---- Gallery: filters, show more, lightbox ---------------------------- */
  const gallery = document.getElementById('gallery');
  if (gallery) {
  const moreBtn = document.getElementById('gallery-more');
  const chips = document.querySelectorAll('.chip');
  let expanded = false;

  chips.forEach(chip => chip.addEventListener('click', () => {
    chips.forEach(c => c.setAttribute('aria-pressed', String(c === chip)));
    const f = chip.dataset.filter;
    gallery.querySelectorAll('li').forEach(li => { li.hidden = f !== 'all' && li.dataset.cat !== f; });
    const collapse = f === 'all' && !expanded;
    gallery.classList.toggle('is-collapsed', collapse);
    if (moreBtn) moreBtn.parentElement.hidden = !collapse;
  }));
  if (moreBtn) moreBtn.addEventListener('click', () => {
    expanded = true; gallery.classList.remove('is-collapsed'); moreBtn.parentElement.hidden = true;
  });

  const lb = document.getElementById('lightbox');
  const lbImg = document.getElementById('lb-img');
  const lbCap = document.getElementById('lb-cap');
  let current = 0;
  const visibleButtons = () => [...gallery.querySelectorAll('li')]
    .filter(li => !li.hidden && getComputedStyle(li).display !== 'none')
    .map(li => li.querySelector('.page-btn'));
  const show = i => {
    const list = visibleButtons(); if (!list.length) return;
    current = (i + list.length) % list.length;
    const b = list[current];
    lbImg.src = b.dataset.full; lbImg.alt = b.querySelector('img').alt; lbCap.textContent = b.dataset.cap;
  };
  gallery.addEventListener('click', e => {
    const b = e.target.closest('.page-btn'); if (!b) return;
    show(visibleButtons().indexOf(b));
    if (typeof lb.showModal === 'function') lb.showModal(); else window.open(b.dataset.full, '_blank');
  });
  document.getElementById('lb-prev').addEventListener('click', () => show(current - 1));
  document.getElementById('lb-next').addEventListener('click', () => show(current + 1));
  document.getElementById('lb-close').addEventListener('click', () => lb.close());
  lb.addEventListener('click', e => { if (e.target === lb) lb.close(); });
  lb.addEventListener('keydown', e => {
    if (e.key === 'ArrowLeft') show(current - 1);
    if (e.key === 'ArrowRight') show(current + 1);
  });
  }

  /* ---- Book previews: no right-click save / drag on page images -------- */
  document.addEventListener('contextmenu', e => { if (e.target.closest('.gallery img, .lightbox img, .feature-pages img')) e.preventDefault(); });
  document.addEventListener('dragstart', e => { if (e.target.closest('.gallery img, .lightbox img, .feature-pages img')) e.preventDefault(); });

  /* ---- Newsletter (only shown once an endpoint is set) ---------------- */
  const form = document.getElementById('newsletter');
  const msg = document.getElementById('nl-msg');
  if (form && SETTINGS.newsletterEndpoint) {
    form.hidden = false;
    form.addEventListener('submit', async e => {
      e.preventDefault();
      const email = form.email_address.value.trim();
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { msg.textContent = 'Please enter a valid email address.'; form.email_address.focus(); return; }
      msg.textContent = 'Joining…';
      const body = new FormData(form);
      try {
        const res = await fetch(SETTINGS.newsletterEndpoint, { method: 'POST', headers: { Accept: 'application/json' }, body });
        if (!res.ok) throw new Error(res.status);
      } catch {
        // Some providers don't allow cross-site reads; the sign-up still goes through.
        try { await fetch(SETTINGS.newsletterEndpoint, { method: 'POST', mode: 'no-cors', body }); }
        catch { msg.textContent = 'Something went wrong — please try again.'; return; }
      }
      msg.textContent = 'Thank you! Please check your inbox to confirm. 💌';
      form.reset();
    });
  }

  /* ---- Online coloring studio ------------------------------------------ */
  const canvas = document.getElementById('color-canvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d', { willReadFrequently: true });
  const W = canvas.width, H = canvas.height, N = W * H;
  const INK = 150;                 // luminance below this = outline (a wall for the fill)
  const COLORS = ['#FF6B5B', '#FF9F43', '#FFB833', '#FFE066', '#8BD45E', '#20B5A8', '#5BC0F8', '#4655C8',
                  '#9B6BE0', '#FF8FC7', '#B5774B', '#7A4A2B', '#F5D6B4', '#9AA0B5', '#3A3F5C', '#FFFFFF'];
  const NAMES = ['Coral', 'Orange', 'Sunshine', 'Lemon', 'Leaf green', 'Teal', 'Sky blue', 'Indigo',
                 'Purple', 'Pink', 'Caramel', 'Chocolate', 'Peach', 'Gray', 'Night', 'White'];
  let lum = null;                  // Uint8Array of line-art luminance
  let fill = new Uint8ClampedArray(N * 3);
  let history = [];
  let color = COLORS[0];
  let erasing = false;
  const loading = document.getElementById('canvas-loading');
  const out = ctx.createImageData(W, H);

  // Palette
  const pal = document.getElementById('palette');
  COLORS.forEach((c, i) => {
    const b = document.createElement('button');
    b.className = 'swatch'; b.style.background = c; b.setAttribute('role', 'radio');
    b.setAttribute('aria-checked', String(i === 0)); b.setAttribute('aria-label', NAMES[i]);
    b.addEventListener('click', () => {
      color = c; erasing = false; eraserBtn.setAttribute('aria-pressed', 'false');
      pal.querySelectorAll('.swatch').forEach(s => s.setAttribute('aria-checked', String(s === b)));
    });
    pal.appendChild(b);
  });
  const eraserBtn = document.getElementById('tool-eraser');
  eraserBtn.addEventListener('click', () => {
    erasing = !erasing; eraserBtn.setAttribute('aria-pressed', String(erasing));
  });

  const hexToRgb = h => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];

  function render() {
    const d = out.data;
    for (let i = 0, j = 0, k = 0; i < N; i++, j += 3, k += 4) {
      const l = lum[i] / 255;      // multiply fill by line art: smooth, gap-free edges
      d[k] = fill[j] * l; d[k + 1] = fill[j + 1] * l; d[k + 2] = fill[j + 2] * l; d[k + 3] = 255;
    }
    ctx.putImageData(out, 0, 0);
  }

  function load(src) {
    loading.hidden = false;
    const img = new Image();
    img.onload = () => {
      ctx.clearRect(0, 0, W, H); ctx.drawImage(img, 0, 0, W, H);
      const px = ctx.getImageData(0, 0, W, H).data;
      lum = new Uint8Array(N);
      for (let i = 0; i < N; i++) lum[i] = px[i * 4];
      fill = new Uint8ClampedArray(N * 3).fill(255); history = [];
      render(); loading.hidden = true;
    };
    img.src = src;
  }

  function floodFill(x, y, rgb) {
    let seed = y * W + x;
    if (lum[seed] < INK) {           // tapped on a line: look for the nearest open pixel
      let found = -1;
      for (let r = 1; r <= 6 && found < 0; r++)
        for (let dy = -r; dy <= r && found < 0; dy++)
          for (let dx = -r; dx <= r; dx++) {
            const nx = x + dx, ny = y + dy;
            if (nx >= 0 && ny >= 0 && nx < W && ny < H && lum[ny * W + nx] >= INK) { found = ny * W + nx; break; }
          }
      if (found < 0) return false;
      seed = found;
    }
    const s3 = seed * 3;
    if (fill[s3] === rgb[0] && fill[s3 + 1] === rgb[1] && fill[s3 + 2] === rgb[2]) return false;
    history.push(fill.slice()); if (history.length > 20) history.shift();
    const seen = new Uint8Array(N);
    const stack = [seed];
    while (stack.length) {
      let p = stack.pop();
      const py = (p / W) | 0;
      let lx = p; while (lx % W > 0 && lum[lx - 1] >= INK && !seen[lx - 1]) lx--;
      let up = false, down = false;
      for (let q = lx; q < py * W + W && lum[q] >= INK && !seen[q]; q++) {
        seen[q] = 1; const q3 = q * 3; fill[q3] = rgb[0]; fill[q3 + 1] = rgb[1]; fill[q3 + 2] = rgb[2];
        if (py > 0) { const a = q - W; const ok = lum[a] >= INK && !seen[a]; if (ok && !up) { stack.push(a); up = true; } else if (!ok) up = false; }
        if (py < H - 1) { const b = q + W; const ok = lum[b] >= INK && !seen[b]; if (ok && !down) { stack.push(b); down = true; } else if (!ok) down = false; }
      }
    }
    return true;
  }

  canvas.addEventListener('click', e => {
    if (!lum) return;
    const r = canvas.getBoundingClientRect();
    const x = Math.floor((e.clientX - r.left) * W / r.width);
    const y = Math.floor((e.clientY - r.top) * H / r.height);
    if (x < 0 || y < 0 || x >= W || y >= H) return;
    if (floodFill(x, y, erasing ? [255, 255, 255] : hexToRgb(color))) render();
  });
  document.getElementById('tool-undo').addEventListener('click', () => { if (history.length) { fill = history.pop(); render(); } });
  document.getElementById('tool-clear').addEventListener('click', () => {
    if (!lum) return; history.push(fill.slice()); fill = new Uint8ClampedArray(N * 3).fill(255); render();
  });
  document.getElementById('tool-save').addEventListener('click', () => {
    canvas.toBlob(blob => {
      const a = document.createElement('a'); a.href = URL.createObjectURL(blob);
      a.download = 'my-kyrefa-coloring-page.png'; document.body.appendChild(a); a.click(); a.remove();
      setTimeout(() => URL.revokeObjectURL(a.href), 2000);
    });
  });
  const pickers = document.querySelectorAll('.picker');
  pickers.forEach(p => p.addEventListener('click', () => {
    pickers.forEach(o => o.setAttribute('aria-pressed', String(o === p)));
    load(p.dataset.src);
  }));

  // Load the first page only when the studio is near the viewport.
  const first = document.querySelector('.picker[aria-pressed="true"]').dataset.src;
  if ('IntersectionObserver' in window) {
    const so = new IntersectionObserver(en => { if (en[0].isIntersecting) { load(first); so.disconnect(); } }, { rootMargin: '600px' });
    so.observe(canvas);
  } else load(first);
})();
