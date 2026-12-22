// 悬停 / 键盘聚焦提示框，全站评测页共用
export function tip() {
  let el = document.getElementById('tip'); if (!el) { el = document.createElement('div'); el.id = 'tip'; el.setAttribute('role', 'tooltip'); document.body.append(el); }
  const box = el; const show = (t: HTMLElement, x: number, y: number) => { box.innerHTML = t.dataset.tip!; const w = box.offsetWidth, h = box.offsetHeight; box.style.left = Math.max(8, Math.min(innerWidth - w - 8, x - w / 2)) + 'px'; box.style.top = (y - h - 16 < 8 ? y + 20 : y - h - 16) + 'px'; box.style.opacity = '1'; };
  const hit = (e: Event) => (e.target as HTMLElement)?.closest?.('[data-tip]') as HTMLElement | null;
  addEventListener('pointermove', (e) => { const t = hit(e); t ? show(t, e.clientX, e.clientY) : (box.style.opacity = '0'); });
  addEventListener('focusin', (e) => { const t = hit(e); if (t) { const r = t.getBoundingClientRect(); show(t, r.left + r.width / 2, r.top); } }); addEventListener('focusout', () => (box.style.opacity = '0')); addEventListener('scroll', () => (box.style.opacity = '0'), { passive: true });
}
