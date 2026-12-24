// Seeded random so torn edges stay the same on every load
function rng(seed) {
  return function () {
    seed |= 0;
    seed = (seed + 0x6D2B79F5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function edgeY(r, amp, n) {
  const ys = [];
  for (let i = 0; i <= n; i++) ys.push(Math.round(amp * (0.2 + 0.8 * r())));
  return ys;
}

// Torn top edge for sections
document.querySelectorAll("[data-torn-top]").forEach((el, idx) => {
  const r = rng(11 + idx * 7);
  const n = 64;
  const amp = 16;
  const ys = edgeY(r, amp, n);
  const pts = ys.map((y, i) => `${((i / n) * 100).toFixed(2)}% ${y + 8}px`);
  el.style.clipPath = `polygon(${pts.join(",")},100% 100%,0 100%)`;

  const rim = el.previousElementSibling;
  if (rim && rim.hasAttribute("data-rim")) {
    const p2 = ys.map((y, i) => `${((i / n) * 100).toFixed(2)}% ${Math.max(0, Math.round(y * 0.75 + 8 - 6))}px`);
    rim.style.clipPath = `polygon(${p2.join(",")},100% 100%,0 100%)`;
    rim.style.marginBottom = "-34px";
  }
});

// Torn patches (all four sides)
document.querySelectorAll("[data-torn]").forEach((el, idx) => {
  const r = rng(101 + idx * 13);
  const n = 18;
  const amp = 9;
  const pts = [];
  for (let i = 0; i <= n; i++) pts.push(`${((i / n) * 100).toFixed(1)}% ${Math.round(amp * r())}px`);
  for (let i = 1; i < n; i++) pts.push(`calc(100% - ${Math.round(amp * r())}px) ${((i / n) * 100).toFixed(1)}%`);
  for (let i = n; i >= 0; i--) pts.push(`${((i / n) * 100).toFixed(1)}% calc(100% - ${Math.round(amp * r())}px)`);
  for (let i = n - 1; i > 0; i--) pts.push(`${Math.round(amp * r())}px ${((i / n) * 100).toFixed(1)}%`);
  el.style.clipPath = `polygon(${pts.join(",")})`;
});

// Ticker text
const tickerEl = document.getElementById("ticker");
if (tickerEl) {
  const words = ["TECHNOLOGY", "POLICY", "SYSTEMS", "AFRICA", "BUILD IN PUBLIC"];
  const chunk = words.join("  /  ") + "  /  ";
  tickerEl.textContent = chunk.repeat(8);
}
