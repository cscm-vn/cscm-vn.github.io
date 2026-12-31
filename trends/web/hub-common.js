/* Shared nav, data loading & helpers for every hub page (Vietnamese UI). */
const HUB = {cache:{}};
HUB.get = async (f) => HUB.cache[f] ||= fetch("data/" + f, {cache: "no-cache"}).then(r => r.ok ? r.json() : null).catch(() => null);
HUB.esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
HUB.strip = s => String(s || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/đ/g, "d");
HUB.num = (v, d) => v == null ? "–" : Number(v).toLocaleString("vi-VN", {maximumFractionDigits: d ?? (Math.abs(v) < 100 ? 2 : 0)});
HUB.pct = v => v == null ? '<span class="mute">–</span>' : `<span class="${v > 0 ? "up" : v < 0 ? "down" : ""}">${v > 0 ? "▲" : v < 0 ? "▼" : ""}${Math.abs(v).toFixed(Math.abs(v) < 10 ? 2 : 1).replace(".", ",")}%</span>`;
HUB.date = s => s ? s.slice(0, 10).split("-").reverse().join("/") : "";
HUB.qs = k => new URLSearchParams(location.search).get(k);
HUB.regPill = r => r === "hn" ? '<span class="pill hn">Hà Nội / Bắc</span>' : r === "hcm" ? '<span class="pill hcm">TP.HCM / Nam</span>' : r === "world" ? '<span class="pill">Thế giới</span>' : "";
HUB.tax = async () => {
  const t = await HUB.get("taxonomy.json"); if (!t) return null;
  if (!t.byId) { t.byId = {}; for (const n of t.tree) { t.byId[n.id] = {...n, level: 1}; for (const c of n.children) t.byId[c.id] = {...c, level: 2, parent: n}; } }
  return t;
};
HUB.flatTip = x => `Nguồn vẫn tải được hằng ngày nhưng con số không đổi ${x.flat_days} ngày${x.flat_open ? ` (chưa đổi lần nào kể từ khi bắt đầu theo dõi ${HUB.date(x.flat_since)})` : ` (từ ${HUB.date(x.flat_since)})`}.` + (x.frozen ? " Trang nguồn có thể chưa cập nhật – đối chiếu báo giá NCC/nhà máy trước khi dùng." : " Bảng giá niêm yết của NCC thường ít thay đổi.");
HUB.flat = (x, inline) => !x || !x.flat_days ? "" : `<span class="flatp${x.frozen ? " fz" : ""}" title="${HUB.esc(HUB.flatTip(x))}">${x.frozen ? "⚠ đứng giá" : "không đổi"} từ ${HUB.date(x.flat_since).slice(0, 5)}${inline ? "" : ` · ${x.flat_days} ngày`}</span>`;
HUB.catLink = (id, label) => `<a href="danh-muc.html?c=${encodeURIComponent(id)}">${HUB.esc(label)}</a>`;
HUB.crumb = async (parts) => { const el = document.getElementById("crumb"); if (el) el.innerHTML = [`<a href="index.html">Trang chủ</a>`, ...parts].join(" › "); };
HUB.nav = () => HUB._navP ||= HUB._nav();  // idempotent: mọi lời gọi dùng chung 1 lần dựng
HUB._nav = async () => {
  if (!document.querySelector("link[rel=icon]")) { const l = document.createElement("link"); l.rel = "icon"; l.type = "image/svg+xml"; l.href = "favicon.svg"; document.head.appendChild(l); }
  const host = document.getElementById("hubnav"); if (!host) return;
  const page = document.body.dataset.page || ""; const t = await HUB.tax(); const cfg = await HUB.get("site-config.json") || {};
  const fc = cfg.forecast_page;
  const L = [["gia.html","Bảng giá","gia"],["dieu-chinh.html","Điều chỉnh giá HĐ","dieuchinh","hot"],[fc || "#", "Dự báo" + (fc ? "" : " (sắp có)"),"dubao"],["xu-huong.html","Xu hướng","xuhuong"],["thi-truong.html","Thị trường","thitruong"],["scm.html","SCM","scm"],["nha-thau.html","Nhà thầu & CĐT","nhathau"],["thang.html","Tháng/năm","thang"],["hop-dong.html","Hợp đồng","hopdong"],["huong-dan.html","Hướng dẫn","huongdan"]];
  host.innerHTML = `<div class="hn-bar"><div class="hn-in"><a class="skip" href="#main">Bỏ qua điều hướng</a><button class="hn-burger" aria-label="Mở menu" aria-expanded="false">☰</button>
   <a class="hn-logo" href="index.html" aria-label="Trang chủ – Masterise Construction SCM Hub"><span class="hn-mark" aria-hidden="true"><img src="masterise-logo.svg" alt="" width="27" height="38" decoding="async"><span class="hn-glint"></span></span><span class="hn-word"><b>Masterise</b><small><span class="hn-long">Construction </span>SCM Hub</small></span></a>
   <nav class="hn-links" aria-label="Điều hướng chính"><button class="hn-mega-btn" aria-expanded="false" aria-haspopup="true">Danh mục ▾</button>${L.map(([h,l,k,x]) => `<a href="${h}" class="${[k===page?"on":"",x||""].join(" ").trim()}"${x ? ' title="Theo dõi giá thị trường so với đơn giá HĐ tổng thầu (CTD/NTC) – vượt ngưỡng điều chỉnh"' : k === "hopdong" ? ' title="Hợp đồng & Pháp lý"' : ""}>${x ? "⚖️ " : ""}${l}${x ? '<span class="hn-badge" hidden></span>' : ""}</a>`).join("")}</nav>
   <div class="hn-search"><input type="search" placeholder="Tìm vật tư, tin… (/)" aria-label="Tìm kiếm"><div class="hn-res"></div></div></div>
   <div class="mega"><div class="mega-in">${t ? t.tree.map(n => `<div><h4>${n.icon} ${HUB.catLink(n.id, n.name)}</h4><ul>${n.children.map(c => `<li>${HUB.catLink(c.id, c.name)}</li>`).join("")}</ul></div>`).join("") : ""}</div></div></div>`;
  HUB.get("dieu-chinh-summary.json").then(d => { const S = d?.contracts?.[0]?.summary?.all, b = host.querySelector(".hn-badge"); if (!S || !b) return;
    const n = Math.max(S.ctd.down, S.ntc.down); if (!n) return; b.textContent = n; b.title = `${S.ctd.down} mục vượt ngưỡng GIẢM vs CTD, ${S.ntc.down} vs NTC (2 miền)`; b.hidden = false; });
  const mega = host.querySelector(".mega"), links = host.querySelector(".hn-links");
  host.querySelector(".hn-mega-btn").onclick = e => { e.stopPropagation(); e.currentTarget.setAttribute("aria-expanded", mega.classList.toggle("open")); };
  host.querySelector(".hn-burger").onclick = e => { e.stopPropagation(); e.currentTarget.setAttribute("aria-expanded", links.classList.toggle("open")); };
  document.addEventListener("click", e => { if (!host.contains(e.target)) { mega.classList.remove("open"); links.classList.remove("open"); res.style.display = "none"; } });
  const inp = host.querySelector("input"), res = host.querySelector(".hn-res");
  document.addEventListener("keydown", e => { if (e.key === "/" && document.activeElement.tagName !== "INPUT") { e.preventDefault(); inp.focus(); } if (e.key === "Escape") { res.style.display = "none"; mega.classList.remove("open"); } });
  let idx = null;
  inp.oninput = async () => {
    const q = HUB.strip(inp.value.trim()); if (q.length < 2) { res.style.display = "none"; return; }
    if (!idx) { const [h, tr, mk] = await Promise.all([HUB.get("hub.json"), HUB.get("trends.json"), HUB.get("market.json")]); idx = [];
      idx.push({k: "Trang", t: "Điều chỉnh giá HĐ tổng thầu – giá thị trường vs đơn giá CTD/NTC, vượt ngưỡng", u: "dieu-chinh.html"});
      idx.push({k: "Trang", t: "Hợp đồng & Pháp lý – luật xây dựng, NĐ 210/2026, FIDIC, chống bán phá giá, tranh chấp, hỏi đáp", u: "hop-dong.html"});
      if (t) for (const id in t.byId) idx.push({k: "Danh mục", t: t.byId[id].name, u: `danh-muc.html?c=${id}`});
      const mt = await (window.MT ? window.MT.load() : new Promise(r => { const sc = document.createElement("script"); sc.src = "mt-group.js?v=20261022b"; sc.onload = () => r(window.MT.load()); sc.onerror = () => r(null); document.head.appendChild(sc); })); const MT = window.MT;
      if (mt) for (const n of mt.nodes) if (n.level >= 2 && h?.items?.some(x => MT.path(x.id, x.category).some(p => p.code === n.code))) idx.push({k: "Nhóm giá", t: MT.chain(n.code).map(p => p.name_vi).join(" › "), u: `gia.html?nhom=${encodeURIComponent(n.code)}`});
      for (const x of h?.items || []) idx.push({k: "Giá", t: `${x.name}${x.region ? " – " + x.region : ""}`, g: mt ? MT.text(x.id, x.category) : "", u: `mat-hang.html?id=${encodeURIComponent(x.id)}`});
      for (const x of tr?.items || []) idx.push({k: "Xu hướng", t: x.title, u: `xu-huong.html?id=${x.id}`});
      for (const x of mk?.items || []) idx.push(x.org_type ? {k: x.org_type === "contractor" ? "Nhà thầu" : "Chủ đầu tư", t: x.title, u: `nha-thau.html?t=${x.org_type}&org=${encodeURIComponent(x.org)}`} : {k: "Thị trường", t: x.title, u: `thi-truong.html?id=${x.id}`});
      const scm = await HUB.get("scm.json"); for (const c of scm?.categories || []) idx.push({k: "SCM", t: `${c.name} – cung cầu & sourcing`, u: `scm.html?c=${c.id}`});
      idx.forEach(x => x.s = HUB.strip(x.t + " " + (x.g || ""))); }
    const words = q.split(/\s+/); const hits = idx.filter(x => words.every(w => x.s.includes(w))).slice(0, 25);
    res.innerHTML = hits.length ? hits.map(x => `<a href="${x.u}"><span class="k">${x.k}</span>${HUB.esc(x.t)}</a>`).join("") : '<div style="padding:10px" class="mute">Không tìm thấy</div>';
    res.style.display = "block";
  };
  inp.onkeydown = e => { if (e.key === "Enter") { const a = res.querySelector("a"); if (a) location.href = a.href; } };
  HUB.views();
};
// Lượt xem (GoatCounter public counter API + views-daily.json do workflow tạo). Lỗi => ẩn, không ném lỗi.
HUB.views = async () => {
  if (HUB._viewsOn || document.querySelector(".hn-views-wrap")) return; HUB._viewsOn = true;
  const GC = "https://cscm-vn.goatcounter.com/counter/", nf = new Intl.NumberFormat("vi-VN"), SINCE = "2026-10-22";
  const get = async (u, raw) => { try { const c = new AbortController(); const t = setTimeout(() => c.abort(), 6000);
    const r = await fetch(raw ? u : GC + u, {signal: c.signal, credentials: "omit"}); clearTimeout(t); if (!r.ok) return null;
    const j = await r.json(); return raw ? j : (+String(j.count).replace(/\D/g, "") || 0); } catch (e) { return null; } };
  const ymd = d => new Intl.DateTimeFormat("en-CA", {timeZone: "Asia/Ho_Chi_Minh"}).format(d);  // ngày giờ VN
  const day = ymd(new Date()), next = ymd(new Date(Date.now() + 864e5));
  const home = /(^|\/)(index\.html)?$/.test(location.pathname);
  const snapP = get("views-daily.json?t=" + Math.floor(Date.now() / 6e5), true);
  let [tot, today, p1, p2, snap] = await Promise.all([get(`TOTAL.json?start=${SINCE}&end=${next}`), get(`TOTAL.json?start=${day}&end=${next}`),
    home ? get("%2F.json") : null, home ? get("%2Findex.html.json") : null, snapP]);
  // Bộ đếm công khai GoatCounter có cache, bản chụp views-daily.json có thể mới hơn: luôn lấy số lớn hơn để nút & biểu đồ khớp nhau.
  const sd = Array.isArray(snap?.days) ? snap.days : [], sT = Math.max(Number(snap?.total) || 0, sd.reduce((a, x) => a + (x.d >= SINCE ? x.n || 0 : 0), 0)), sN = sd.find(x => x.d === day)?.n;
  if (sd.length) { tot = Math.max(tot ?? 0, sT); if (sN != null) today = Math.max(today ?? 0, sN); }
  if (tot == null || document.querySelector(".hn-views-wrap")) return;
  const wrap = document.createElement("div"); wrap.className = "hn-views-wrap";
  const it = (l, v, tip) => v == null ? "" : `<span title="${tip || ""}"><small>${l}</small><b>${nf.format(v)}</b></span>`;
  wrap.innerHTML = `<button type="button" class="hn-views" aria-expanded="false" aria-controls="hn-vchart" title="Xem xu hướng 30 ngày">
    <i aria-hidden="true">◉</i>${it("Lượt xem hôm nay", today, "Theo ngày giờ Việt Nam")}${it("Tổng lượt xem", tot, "Toàn trang, từ 22/10/2026 (số mới nhất giữa bộ đếm trực tiếp và bản chụp)")}${home && (p1 != null || p2 != null) ? it("Trang chủ", (p1 || 0) + (p2 || 0)) : ""}<em aria-hidden="true">▾</em></button>
    <div class="hn-vchart" id="hn-vchart" hidden></div>`;
  document.body.appendChild(wrap);
  const btn = wrap.querySelector("button"), box = wrap.querySelector(".hn-vchart"); let loaded = false;
  btn.onclick = async () => {
    const open = box.hidden; box.hidden = !open; btn.setAttribute("aria-expanded", open);
    if (!open || loaded) return; loaded = true; box.innerHTML = '<div class="vc-empty">Đang tải…</div>';
    const d = await snapP;
    if (!d || !Array.isArray(d.days) || !d.days.length) { box.innerHTML = '<div class="vc-empty">Chưa có dữ liệu xu hướng.</div>'; return; }
    const days = d.days.map(x => ({...x}));
    if (days.length && days[days.length - 1].d < day) {
      let t = new Date(days[days.length - 1].d + "T00:00:00Z");
      for (let i = 0; i < 366; i++) {
        t = new Date(t.getTime() + 864e5);
        const k = t.toISOString().slice(0, 10);
        if (k > day) break;
        days.push({d: k, n: null});
      }
      days.splice(0, Math.max(0, days.length - 30));
    }
    const current = days.find(x => x.d === day);
    if (current && today != null) current.n = Math.max(current.n || 0, today);
    const D = days.map(x => x.d < SINCE ? {...x, pre: true, n: null} : x), max = Math.max(1, ...D.map(x => x.n || 0)), W = 600, H = 120, bw = W / D.length;
    const lab = s => { const [y, m, dd] = s.split("-"); return `${dd}/${m}`; };
    const desc = x => `${lab(x.d)}/${x.d.slice(0, 4)}: ${x.pre ? "trước khi bắt đầu đo (22/10/2026)" : x.n == null ? "chưa có số liệu" : nf.format(x.n) + " lượt xem"}`;
    const upd = String(d.updated || ""), updL = upd ? `${upd.slice(11, 16)} ${upd.slice(8, 10)}/${upd.slice(5, 7)}` : "";
    const HINT = "Rê chuột/chạm vào cột để xem số";
    const bars = D.map((x, k) => { const h = x.n ? Math.max(2, x.n / max * (H - 8)) : 0;
      return `<g class="vb" data-k="${k}"><rect x="${k * bw}" y="0" width="${bw}" height="${H}" fill="transparent"/>` +
        (x.n == null ? `<rect class="${x.pre ? "na pre" : "na"}" x="${k * bw + bw * .2}" y="${H - 2}" width="${bw * .6}" height="2"/>` : `<rect x="${k * bw + bw * .15}" y="${H - h}" width="${bw * .7}" height="${h}" rx="2"/>`) +
        `<title>${desc(x)}</title></g>`; }).join("");
    const sum = D.reduce((s, x) => s + (x.n || 0), 0);
    box.innerHTML = `<div class="vc-h"><b>Lượt xem theo ngày</b><span>30 ngày gần nhất · ${nf.format(sum)} lượt${updL ? ` (bản chụp ${updL})` : ""}</span></div>
      <svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="none" role="img" aria-label="Biểu đồ lượt xem 30 ngày">${bars}</svg>
      <div class="vc-x"><span>${lab(D[0].d)}</span><span class="vc-tip" aria-live="polite">${HINT}</span><span>${lab(D[D.length - 1].d)}</span></div>
      <div class="vc-f">Theo giờ Việt Nam · biểu đồ là bản chụp lúc ${updL || "–"}${today != null ? '; hôm nay ' + nf.format(today) + ' lượt' : ''}${D.some(x => x.pre) ? " · vạch mờ: chưa bắt đầu đo" : ""}</div>`;
    const rect = box.getBoundingClientRect();
    if (rect.bottom > window.innerHeight || rect.top < 0) wrap.scrollIntoView({block: "nearest", behavior: "auto"});
    const tip = box.querySelector(".vc-tip");
    box.querySelectorAll(".vb").forEach(g => { const x = D[+g.dataset.k];
      const show = () => { box.querySelectorAll(".vb.on").forEach(e => e.classList.remove("on")); g.classList.add("on");
        tip.textContent = desc(x); };
      g.addEventListener("mouseenter", show); g.addEventListener("click", e => { e.stopPropagation(); show(); }); });
    const reset = () => { box.querySelectorAll(".vb.on").forEach(e => e.classList.remove("on")); tip.textContent = HINT; };
    box.querySelector("svg").addEventListener("mouseleave", reset); document.addEventListener("click", e => { if (!box.contains(e.target)) reset(); });
  };
};
HUB.sidebar = async (el, active, counts) => {
  if (!el) return; const t = await HUB.tax(); if (!t) return; const act = t.byId[active]; const open = act ? (act.level === 1 ? act.id : act.parent.id) : null;
  el.innerHTML = `<button class="chip side-toggle" onclick="this.nextElementSibling.hidden=!this.nextElementSibling.hidden">☰ Cây danh mục</button><div>` + t.tree.map(n => {
    const c = n.children.reduce((s, x) => s + (counts?.[x.id] || 0), 0);
    return `<details ${n.id === open ? "open" : ""}><summary class="${n.id === active ? "on" : ""}">${n.icon} ${HUB.esc(n.name)}</summary>
    <a href="danh-muc.html?c=${n.id}" class="${n.id === active ? "on" : ""}"><i>Tổng quan nhóm</i><span class="cnt">${c || ""}</span></a>` +
    n.children.map(x => `<a href="danh-muc.html?c=${x.id}" class="${x.id === active ? "on" : ""}">${HUB.esc(x.name)}<span class="cnt">${counts?.[x.id] || ""}</span></a>`).join("") + "</details>";
  }).join("") + "</div>";
  if (innerWidth < 900) { const d = el.querySelector(".side-toggle + div"); d.hidden = true; }
};
HUB.foot = (extra) => { const f = document.getElementById("foot"); if (f) f.innerHTML = `${extra || ""} Giá tham khảo từ nguồn công khai, chưa VAT/vận chuyển trừ khi ghi chú; không thay thế báo giá chính thức. Xu hướng do nhóm mua sắm & trợ lý nghiên cứu, mỗi mục có nguồn để kiểm chứng.`; };
document.addEventListener("DOMContentLoaded", HUB.nav);
/* "Mới hôm nay" + nhãn MỚI (data/fresh.json do trends/fresh.py sinh). Lọc theo giờ của người xem: nhãn tự mất sau 24 giờ kể từ `ts`. */
HUB.FRESH_MS = 24 * 3600e3;
HUB.normUrl = u => String(u || "").trim().replace(/^https?:\/\/(www\.)?/i, "").split("#")[0].replace(/\/+$/, "");
HUB.short = (s, n) => (s = String(s || "")).length > n ? s.slice(0, n - 1).trimEnd() + "…" : s;
HUB.hm = ts => { const d = new Date(ts); return isNaN(d) ? "" : d.toLocaleString("vi-VN", {timeZone: "Asia/Ho_Chi_Minh", hour: "2-digit", minute: "2-digit", day: "2-digit", month: "2-digit"}); };
HUB.fresh = () => HUB._freshP ||= HUB.get("fresh.json").then(f => {
  if (!f) return null; const now = Date.now(), live = x => now - Date.parse(x.ts) < HUB.FRESH_MS && Date.parse(x.ts) <= now + 36e5;
  const news = (f.news || []).filter(live), prices = (f.prices || []).filter(live);
  const byUrl = new Map(), byNews = new Map(), byPrice = new Map();
  for (const x of news) { if (x.u) byUrl.set(x.u, x); byNews.set(x.kind + ":" + x.id, x); }
  for (const x of prices) byPrice.set(x.id, x);
  return {...f, news, prices, byUrl, byNews, byPrice};
});
HUB.newTag = (x, kind) => {
  const s = document.createElement("span"); s.className = "newtag"; s.textContent = "MỚI"; s.dataset.exp = Date.parse(x.ts) + HUB.FRESH_MS;
  s.title = kind === "price" ? `Giá đổi trong 24 giờ qua (${HUB.hm(x.ts)}): ${HUB.num(x.old)} → ${HUB.num(x.new)} ${x.unit || ""}${x.pct != null ? ` (${x.pct > 0 ? "+" : ""}${String(x.pct).replace(".", ",")}%)` : ""}`
                            : `Tin mới trong 24 giờ qua – ${x.est ? "ngày " + HUB.date(x.date) : "lên trang lúc " + HUB.hm(x.ts)}`;
  return s;
};
HUB._tagIn = (box, x, kind, after) => {
  if (!box || box.dataset.newtag) return; box.dataset.newtag = kind;
  const t = HUB.newTag(x, kind);
  if (kind === "news" && after && /^H[23]$/.test(after.tagName) && box.contains(after)) after.appendChild(t); else if (after === box) box.appendChild(t); else if (after && box.contains(after)) after.after(t); else (box.querySelector("td") || box).appendChild(t);
};
HUB.decorate = async (root) => {
  const F = await HUB.fresh(); if (!F || (!F.news.length && !F.prices.length)) return; root = root || document.body;
  if (document.body.dataset.page === "home" && root === document.body) HUB.freshStrip(F);
  root.querySelectorAll?.('[id^="t-"],[id^="m-"]').forEach(c => { const x = F.byNews.get((c.id[0] === "t" ? "trend:" : "market:") + c.id.slice(2)); if (x) HUB._tagIn(c, x, "news", c.querySelector("h3 a") || c.querySelector("h3, h2, b")); });
  root.querySelectorAll?.("a[href]").forEach(a => {
    if (a.closest("#hubnav, #freshbar, .newtag-skip, .hl")) return;
    const h = a.getAttribute("href"); let x = null, kind = "news", m;
    if ((m = h.match(/^mat-hang\.html\?id=([^&#]+)/))) { x = F.byPrice.get(decodeURIComponent(m[1])); kind = "price"; }
    else if ((m = h.match(/^xu-huong\.html\?id=([^&#]+)/))) x = F.byNews.get("trend:" + m[1]);
    else if ((m = h.match(/^thi-truong\.html\?id=([^&#]+)/))) x = F.byNews.get("market:" + m[1]);
    else if (/^https?:/i.test(h)) x = F.byUrl.get(HUB.normUrl(h));
    if (!x) return;
    const box = a.closest(kind === "price" ? "tr, .hk, li" : "li, tr, .card, .hk") || a;
    if (kind === "news" && box.classList?.contains("card") && box.querySelectorAll("a[href^='http']").length > 1 && !a.closest("h3")) return;  // thẻ có nhiều nguồn: chỉ gắn theo tiêu đề
    if (box === a && !a.classList.contains("hk")) { if (a.dataset.newtag) return; a.dataset.newtag = kind; a.insertAdjacentElement("afterend", HUB.newTag(x, kind)); }
    else HUB._tagIn(box, x, kind, a);
  });
  root.querySelectorAll?.("button.hist[data-id]").forEach(b => { const x = F.byPrice.get(b.dataset.id), tr = b.closest("tr"); if (x && tr) HUB._tagIn(tr, x, "price", tr.querySelector("td.name")?.firstChild); });
  root.querySelectorAll?.("tr.mtg-h[data-c]").forEach(g => {  // bảng giá nhóm master data: nhóm đang thu gọn vẫn thấy có giá mới bên trong
    const c = g.dataset.c, tb = g.closest("tbody, table"); if (!tb) return;
    const rows = [...tb.querySelectorAll('tr[data-newtag="price"]')].filter(r => (r.dataset.p || "").split(" ").includes(c)); if (!rows.length || g.dataset.newn == rows.length) return;
    g.dataset.newn = rows.length; g.querySelector(".newtag")?.remove();
    const exp = Math.max(...rows.map(r => +(r.querySelector(".newtag")?.dataset.exp || 0))), t = document.createElement("span");
    t.className = "newtag"; t.dataset.exp = exp; t.textContent = `MỚI ${rows.length}`; t.title = `${rows.length} mã trong nhóm đổi giá trong 24 giờ qua`;
    (g.querySelector(".mtg-n") || g.querySelector("td")).after(t);
  });
  if (/mat-hang\.html$/.test(location.pathname)) { const x = F.byPrice.get(HUB.qs("id")), h1 = document.querySelector("main h1"); if (x && h1 && !h1.dataset.newtag) { h1.dataset.newtag = "price"; h1.appendChild(HUB.newTag(x, "price")); } }
};
HUB.freshStrip = (F) => {
  const host = document.getElementById("freshbar"); if (!host || host.dataset.done) return; host.dataset.done = 1;
  const E = HUB.esc, ed = F.news.filter(x => x.kind === "trend" || x.kind === "market"), pol = F.news.filter(x => x.kind === "policy"), rss = F.news.filter(x => x.kind === "feed").sort((a, b) => (b.score || 0) - (a.score || 0));
  const P = F.prices, upd = F.prices_updated || F.built;
  const nl = x => `<li><a class="fb-t" href="${E(x.kind === "trend" || x.kind === "market" ? x.href : x.url)}"${x.kind === "trend" || x.kind === "market" ? "" : ' target="_blank" rel="noopener"'}>${E(x.title)}</a> <span class="small mute">${E(HUB.short(x.src, 34))} · ${x.est ? HUB.date(x.date) : HUB.hm(x.ts)}</span></li>`;
  const pl = x => `<li><a href="mat-hang.html?id=${encodeURIComponent(x.id)}">${E(x.name)}</a>${x.region ? ` <span class="small mute">${E(x.region)}</span>` : ""} <span class="fb-p">${HUB.num(x.old)} → <b>${HUB.num(x.new)}</b> <span class="small mute">${E(x.unit || "")}</span> ${HUB.pct(x.pct)}</span></li>`;
  const sm = innerWidth < 700, more = (L, n, f) => (n = sm ? Math.min(n, 3) : n, L.length <= n ? L.map(f).join("") : L.slice(0, n).map(f).join("") + `<template>${L.slice(n).map(f).join("")}</template><li><button type="button" class="chip fb-x">+ ${L.length - n} mục nữa</button></li>`);
  const col = (t, L, n, f, extra) => L.length ? `<div class="fb-c"><h3>${t} <span class="fb-n">${L.length}</span></h3><ul>${more(L, n, f)}</ul>${extra || ""}</div>` : "";
  const nNews = ed.length + pol.length + rss.length;
  host.innerHTML = `<div class="fb-h"><b>🆕 Mới hôm nay</b><span>Cập nhật lúc <b>${HUB.hm(upd)}</b> (giờ VN) · trong 24 giờ qua: <b>${nNews}</b> tin, <b>${P.length}</b> giá thay đổi</span><button type="button" class="chip fb-tg" aria-expanded="true">Thu gọn</button></div>
   <div class="fb-b">${col("📰 Tin biên tập", ed, 6, nl)}${col("⚖️ Luật & chính sách", pol, 4, nl)}${col("💹 Giá thay đổi", P, 8, pl, '<p class="small mute">Xếp theo mức đổi lớn nhất. Giá so với lần ghi trước của chính mã đó.</p>')}${col("🛰️ Tin tự động (RSS)", rss, 5, nl, '<p class="small"><a href="thi-truong.html#feed">Xem toàn bộ tin RSS →</a></p>')}
   ${!nNews && !P.length ? '<p class="mute">Chưa có tin hay giá mới trong 24 giờ qua.</p>' : ""}</div>`;
  host.hidden = false;
  host.querySelectorAll(".fb-x").forEach(b => b.onclick = () => { const li = b.closest("li"), tp = li.previousElementSibling; tp.insertAdjacentHTML("afterend", tp.innerHTML); tp.remove(); li.remove(); });
  const tg = host.querySelector(".fb-tg"), body = host.querySelector(".fb-b"), K = "fb-collapsed";
  const set = c => { body.hidden = c; tg.textContent = c ? "Mở rộng" : "Thu gọn"; tg.setAttribute("aria-expanded", !c); try { localStorage.setItem(K, c ? "1" : ""); } catch (e) {} };
  tg.onclick = () => set(!body.hidden); try { if (localStorage.getItem(K)) set(true); } catch (e) {}
};
HUB._freshObs = () => {
  let q = null; const run = () => { q = null; HUB.decorate(); };
  new MutationObserver(ms => { if (ms.some(m => [...m.addedNodes].some(n => n.nodeType === 1 && !n.classList?.contains("newtag")))) q ||= setTimeout(run, 120); }).observe(document.body, {childList: true, subtree: true});
  run();
  setInterval(() => document.querySelectorAll(".newtag").forEach(t => { if (Date.now() > +t.dataset.exp) t.remove(); }), 60e3);  // nhãn tự mất khi quá 24 giờ
};
document.addEventListener("DOMContentLoaded", HUB._freshObs);
