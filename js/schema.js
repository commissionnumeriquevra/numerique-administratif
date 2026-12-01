/* =========================================================
   SCHÉMAS DESSINÉS POUR LA PROJECTION
   Pictogrammes au trait (style illustration) + schémas qui montrent les RELATIONS :
   - hub     : un élément central, ceux qui y mènent (flèches), l'usager en bas
   - flow    : des étapes (ou une chaîne) reliées par de grosses flèches
   - versus  : bon réflexe / mauvais réflexe, côte à côte
   - take    : la phrase à retenir, en gros, en bas de la diapositive
   Tout est en SVG : net en projection, et la diapositive s'ajuste à l'écran.
   ========================================================= */
(function (AN) {
  "use strict";
  const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const INK = "#1e293b";
  const C = {
    blue: ["#dbeafe", "#2563eb"], red: ["#fee2e2", "#dc2626"], green: ["#dcfce7", "#16a34a"], yellow: ["#fef3c7", "#d97706"],
    purple: ["#ede9fe", "#7c3aed"], orange: ["#ffedd5", "#ea580c"], teal: ["#ccfbf1", "#0d9488"], gray: ["#f1f5f9", "#64748b"], pink: ["#fce7f3", "#db2777"]
  };
  const S = `stroke="${INK}" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"`;

  /* ---------- pictogrammes (toile 100 × 100) ---------- */
  const I = {
    person: c => `<circle cx="50" cy="30" r="17" fill="#fcd9b8" ${S}/><path d="M33 22c4-10 30-12 34 2-6-4-12-6-17-3-5-3-11-3-17 1z" fill="#7c4a2d" ${S}/><path d="M18 92c2-22 15-34 32-34s30 12 32 34z" fill="${c[1]}" ${S}/>`,
    user: c => `<circle cx="40" cy="26" r="14" fill="#fcd9b8" ${S}/><path d="M27 20c3-9 24-10 27 1-5-3-10-4-14-2-4-2-9-2-13 1z" fill="#7c4a2d" ${S}/><path d="M14 80c1-18 12-30 26-30s24 10 26 22" fill="${c[1]}" ${S}/><rect x="44" y="54" width="44" height="28" rx="3" fill="#cbd5e1" ${S}/><path d="M36 84h60" ${S}/><circle cx="66" cy="68" r="3" fill="${INK}"/>`,
    group: c => `<circle cx="30" cy="34" r="12" fill="#fcd9b8" ${S}/><circle cx="70" cy="34" r="12" fill="#fcd9b8" ${S}/><circle cx="50" cy="28" r="13" fill="#fcd9b8" ${S}/><path d="M10 84c1-16 9-26 20-26s16 6 18 14M90 84c-1-16-9-26-20-26s-16 6-18 14" fill="${c[0]}" ${S}/><path d="M28 88c1-18 10-30 22-30s21 12 22 30z" fill="${c[1]}" ${S}/>`,
    laptop: c => `<rect x="18" y="22" width="64" height="44" rx="4" fill="${c[0]}" ${S}/><rect x="25" y="29" width="50" height="30" rx="2" fill="#fff" ${S}/><path d="M8 74h84l-6 8H14z" fill="#cbd5e1" ${S}/>`,
    monitor: c => `<rect x="12" y="16" width="76" height="52" rx="5" fill="${c[0]}" ${S}/><rect x="19" y="23" width="62" height="38" rx="2" fill="#fff" ${S}/><path d="M42 68l-4 14h24l-4-14M32 84h36" fill="#cbd5e1" ${S}/>`,
    phone: c => `<rect x="30" y="10" width="40" height="80" rx="8" fill="${c[0]}" ${S}/><rect x="36" y="20" width="28" height="54" rx="2" fill="#fff" ${S}/><circle cx="50" cy="82" r="3" fill="${INK}"/>`,
    tablet: c => `<rect x="18" y="12" width="64" height="78" rx="8" fill="${c[0]}" ${S}/><rect x="25" y="20" width="50" height="60" rx="2" fill="#fff" ${S}/><circle cx="50" cy="85" r="2.5" fill="${INK}"/>`,
    mouse: c => `<rect x="30" y="14" width="40" height="70" rx="20" fill="${c[0]}" ${S}/><path d="M50 14v26M30 40h40" ${S}/><path d="M32 38V34a18 18 0 0 1 18-20v26z" fill="${c[1]}" ${S}/>`,
    keyboard: c => `<rect x="8" y="28" width="84" height="44" rx="6" fill="${c[0]}" ${S}/>${[0, 1, 2].map(r => [0, 1, 2, 3, 4, 5].map(k => `<rect x="${15 + k * 12}" y="${35 + r * 11}" width="8" height="7" rx="1.5" fill="#fff" stroke="${INK}" stroke-width="2"/>`).join("")).join("")}`,
    box: c => `<rect x="12" y="44" width="76" height="32" rx="7" fill="${c[0]}" ${S}/><path d="M28 44V22M72 44V22" ${S}/><circle cx="28" cy="60" r="3.5" fill="#22c55e"/><circle cx="40" cy="60" r="3.5" fill="#22c55e"/><circle cx="52" cy="60" r="3.5" fill="#f59e0b"/><path d="M20 84h8M72 84h8" ${S}/>`,
    wifi: c => `<path d="M14 42a52 52 0 0 1 72 0M26 55a35 35 0 0 1 48 0M38 68a17 17 0 0 1 24 0" fill="none" stroke="${c[1]}" stroke-width="7" stroke-linecap="round"/><circle cx="50" cy="80" r="6" fill="${c[1]}"/>`,
    antenna: c => `<path d="M50 40L32 92M50 40l18 52M38 74h24" fill="none" ${S}/><circle cx="50" cy="36" r="6" fill="${c[1]}" ${S}/><path d="M30 20a28 28 0 0 0 0 32M70 20a28 28 0 0 1 0 32M20 12a42 42 0 0 0 0 48M80 12a42 42 0 0 1 0 48" fill="none" stroke="${c[1]}" stroke-width="4" stroke-linecap="round"/>`,
    cloud: c => `<path d="M28 74a16 16 0 0 1 0-32 22 22 0 0 1 42-6 18 18 0 0 1 4 38z" fill="${c[0]}" ${S}/>`,
    globe: c => `<circle cx="50" cy="50" r="36" fill="${c[0]}" ${S}/><path d="M14 50h72M50 14c-14 18-14 54 0 72M50 14c14 18 14 54 0 72M20 32h60M20 68h60" fill="none" stroke="${INK}" stroke-width="2.5"/>`,
    building: c => `<path d="M10 40L50 16l40 24z" fill="${c[0]}" ${S}/><rect x="16" y="40" width="68" height="44" fill="#fef3c7" ${S}/>${[24, 40, 56, 72].map(x => `<rect x="${x - 4}" y="50" width="8" height="12" fill="#fff" stroke="${INK}" stroke-width="2.5"/>`).join("")}<rect x="43" y="66" width="14" height="18" fill="#fff" ${S}/><path d="M8 88h84" ${S}/><path d="M50 16V4" ${S}/><path d="M50 4h12v8H50" fill="${c[1]}" stroke="${INK}" stroke-width="2"/>`,
    shield: c => `<path d="M50 8l34 12v26c0 22-14 38-34 46-20-8-34-24-34-46V20z" fill="#fff" ${S}/><path d="M50 8l-34 12v26c0 22 14 38 34 46z" fill="#3b5bdb" opacity=".9"/><path d="M50 8l34 12v26c0 22-14 38-34 46z" fill="#e03131" opacity=".9"/><path d="M50 14v72" stroke="#fff" stroke-width="16"/><path d="M50 8l34 12v26c0 22-14 38-34 46-20-8-34-24-34-46V20z" fill="none" ${S}/><circle cx="50" cy="46" r="12" fill="#fff" ${S}/><path d="M50 40v10M46 46h8" stroke="${INK}" stroke-width="3"/>`,
    key: c => `<circle cx="30" cy="50" r="16" fill="${c[0]}" ${S}/><circle cx="30" cy="50" r="5" fill="#fff" ${S}/><path d="M46 50h40M76 50v12M66 50v9" fill="none" ${S}/>`,
    lock: c => `<path d="M32 46V34a18 18 0 0 1 36 0v12" fill="none" ${S}/><rect x="22" y="46" width="56" height="42" rx="6" fill="${c[0]}" ${S}/><circle cx="50" cy="64" r="5" fill="${INK}"/><path d="M50 66v10" ${S}/>`,
    envelope: c => `<rect x="12" y="24" width="76" height="52" rx="5" fill="${c[0]}" ${S}/><path d="M12 28l38 28 38-28" fill="none" ${S}/>`,
    inbox: c => `<path d="M12 50l12-30h52l12 30v30H12z" fill="${c[0]}" ${S}/><path d="M12 50h22l4 10h24l4-10h22" fill="none" ${S}/>`,
    document: c => `<path d="M24 10h38l16 16v64H24z" fill="#fff" ${S}/><path d="M62 10v16h16" fill="none" ${S}/><path d="M33 42h34M33 54h34M33 66h22" stroke="${c[1]}" stroke-width="4" stroke-linecap="round"/>`,
    pdf: c => `<path d="M24 10h38l16 16v64H24z" fill="#fff" ${S}/><path d="M62 10v16h16" fill="none" ${S}/><rect x="16" y="50" width="44" height="22" rx="4" fill="${c[1]}" ${S}/><text x="38" y="66" text-anchor="middle" font-size="14" font-weight="900" fill="#fff">PDF</text>`,
    folder: c => `<path d="M10 28h28l8 8h44v46H10z" fill="${c[0]}" ${S}/><path d="M10 42h80" ${S}/>`,
    trash: c => `<path d="M24 30h52l-5 58H29z" fill="${c[0]}" ${S}/><path d="M18 30h64M40 30v-8h20v8M40 42v34M60 42v34" fill="none" ${S}/>`,
    usb: c => `<rect x="34" y="34" width="32" height="56" rx="6" fill="${c[0]}" ${S}/><rect x="40" y="10" width="20" height="24" fill="#e5e7eb" ${S}/><rect x="45" y="17" width="4" height="5" fill="${INK}"/><rect x="52" y="17" width="4" height="5" fill="${INK}"/>`,
    printer: c => `<rect x="28" y="10" width="44" height="26" fill="#fff" ${S}/><rect x="12" y="36" width="76" height="34" rx="6" fill="${c[0]}" ${S}/><rect x="28" y="58" width="44" height="32" fill="#fff" ${S}/><path d="M36 70h28M36 80h20" stroke="${INK}" stroke-width="3"/>`,
    magnifier: c => `<circle cx="42" cy="42" r="24" fill="${c[0]}" ${S}/><path d="M60 60l24 24" stroke="${INK}" stroke-width="9" stroke-linecap="round"/>`,
    link: c => `<rect x="10" y="38" width="44" height="24" rx="12" fill="none" stroke="${c[1]}" stroke-width="7"/><rect x="46" y="38" width="44" height="24" rx="12" fill="none" stroke="${INK}" stroke-width="7"/>`,
    hook: c => `<path d="M52 8v56a16 16 0 1 1-32 0" fill="none" stroke="${INK}" stroke-width="6" stroke-linecap="round"/><path d="M20 64l-6-10" stroke="${INK}" stroke-width="6" stroke-linecap="round"/><rect x="44" y="4" width="16" height="10" rx="3" fill="${c[1]}" ${S}/>`,
    pirate: c => `<circle cx="50" cy="40" r="20" fill="#cbd5e1" ${S}/><path d="M26 36h48" stroke="${INK}" stroke-width="4"/><path d="M30 34c2-16 38-16 40 0z" fill="${INK}"/><rect x="34" y="38" width="12" height="9" rx="3" fill="${INK}"/><circle cx="60" cy="43" r="3" fill="${INK}"/><path d="M42 52c5 3 11 3 16 0" fill="none" ${S}/><path d="M16 92c2-18 16-28 34-28s32 10 34 28z" fill="${INK}"/>`,
    warning: c => `<path d="M50 10l42 76H8z" fill="${c[0]}" ${S}/><path d="M50 36v24" stroke="${INK}" stroke-width="7" stroke-linecap="round"/><circle cx="50" cy="72" r="4.5" fill="${INK}"/>`,
    check: c => `<circle cx="50" cy="50" r="38" fill="${C.green[0]}" ${S}/><path d="M32 52l12 12 24-28" fill="none" stroke="${C.green[1]}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>`,
    cross: c => `<circle cx="50" cy="50" r="38" fill="${C.red[0]}" ${S}/><path d="M36 36l28 28M64 36L36 64" stroke="${C.red[1]}" stroke-width="8" stroke-linecap="round"/>`,
    clock: c => `<circle cx="50" cy="52" r="36" fill="${c[0]}" ${S}/><path d="M50 30v24l14 8" fill="none" ${S}/><path d="M24 14l-10 10M76 14l10 10" ${S}/>`,
    euro: c => `<circle cx="50" cy="50" r="38" fill="${c[0]}" ${S}/><path d="M64 34a18 18 0 1 0 0 32M28 46h28M28 56h26" fill="none" stroke="${c[1]}" stroke-width="6" stroke-linecap="round"/>`,
    card: c => `<rect x="10" y="24" width="80" height="52" rx="7" fill="${c[0]}" ${S}/><path d="M10 38h80" stroke="${INK}" stroke-width="8"/><rect x="18" y="52" width="16" height="12" rx="2" fill="#fcd34d" ${S}/><path d="M42 62h36" stroke="${INK}" stroke-width="3"/>`,
    idcard: c => `<rect x="8" y="22" width="84" height="56" rx="7" fill="${c[0]}" ${S}/><circle cx="30" cy="44" r="8" fill="#fcd9b8" ${S}/><path d="M18 66c2-8 6-12 12-12s10 4 12 12" fill="${c[1]}" ${S}/><path d="M50 40h32M50 52h28M50 64h20" stroke="${INK}" stroke-width="3.5" stroke-linecap="round"/>`,
    health: c => `<rect x="8" y="22" width="84" height="56" rx="7" fill="${C.green[0]}" ${S}/><path d="M26 40v20M16 50h20" stroke="${C.green[1]}" stroke-width="7" stroke-linecap="round"/><path d="M48 42h34M48 56h26" stroke="${INK}" stroke-width="3.5" stroke-linecap="round"/>`,
    family: c => `<circle cx="34" cy="30" r="11" fill="#fcd9b8" ${S}/><circle cx="66" cy="30" r="11" fill="#fcd9b8" ${S}/><circle cx="50" cy="56" r="8" fill="#fcd9b8" ${S}/><path d="M16 80c1-16 8-26 18-26 5 0 8 2 10 4M84 80c-1-16-8-26-18-26-5 0-8 2-10 4" fill="${c[0]}" ${S}/><path d="M38 90c1-12 5-20 12-20s11 8 12 20z" fill="${c[1]}" ${S}/>`,
    tax: c => `<path d="M24 10h38l16 16v64H24z" fill="#fff" ${S}/><path d="M62 10v16h16" fill="none" ${S}/><circle cx="50" cy="58" r="16" fill="${c[0]}" ${S}/><path d="M57 50a9 9 0 1 0 0 16M42 56h12M42 61h11" fill="none" stroke="${c[1]}" stroke-width="3.5" stroke-linecap="round"/>`,
    house: c => `<path d="M12 46L50 16l38 30" fill="none" ${S}/><path d="M20 40v46h60V40" fill="${c[0]}" ${S}/><rect x="42" y="60" width="16" height="26" fill="#fff" ${S}/>`,
    parcel: c => `<path d="M14 32l36-16 36 16v40L50 88 14 72z" fill="${c[0]}" ${S}/><path d="M14 32l36 16 36-16M50 48v40M32 24l36 16" fill="none" ${S}/>`,
    gift: c => `<rect x="14" y="38" width="72" height="50" fill="${c[0]}" ${S}/><rect x="10" y="28" width="80" height="14" fill="${c[1]}" ${S}/><path d="M50 28v60" stroke="${INK}" stroke-width="4"/><path d="M50 28c-6-14-22-14-20-4 2 6 14 4 20 4zM50 28c6-14 22-14 20-4-2 6-14 4-20 4z" fill="#fff" ${S}/>`,
    call: c => `<path d="M30 14l12 18-8 8c4 10 12 18 22 22l8-8 18 12-6 14c-30 0-58-28-58-58z" fill="${c[0]}" ${S}/>`,
    sms: c => `<rect x="30" y="16" width="40" height="76" rx="8" fill="#e2e8f0" ${S}/><path d="M8 18h44v24H26l-8 8v-8H8z" fill="${c[0]}" ${S}/><text x="30" y="35" text-anchor="middle" font-size="13" font-weight="900" fill="${INK}">• • • •</text>`,
    password: c => `<rect x="8" y="34" width="84" height="32" rx="8" fill="#fff" ${S}/>${[24, 38, 52, 66].map(x => `<circle cx="${x}" cy="50" r="5" fill="${INK}"/>`).join("")}<path d="M80 40v20" stroke="${c[1]}" stroke-width="3"/>`,
    browser: c => `<rect x="8" y="14" width="84" height="72" rx="6" fill="#fff" ${S}/><path d="M8 32h84" ${S}/><circle cx="17" cy="23" r="3" fill="#ef4444"/><circle cx="27" cy="23" r="3" fill="#f59e0b"/><circle cx="37" cy="23" r="3" fill="#22c55e"/><rect x="18" y="40" width="64" height="10" rx="5" fill="${c[0]}" stroke="${INK}" stroke-width="2.5"/><path d="M18 62h40M18 72h28" stroke="#94a3b8" stroke-width="4" stroke-linecap="round"/>`,
    search: c => `<rect x="6" y="32" width="88" height="36" rx="18" fill="#fff" ${S}/><circle cx="26" cy="50" r="8" fill="none" stroke="${c[1]}" stroke-width="4"/><path d="M32 56l6 6" stroke="${c[1]}" stroke-width="4" stroke-linecap="round"/><path d="M46 50h34" stroke="#94a3b8" stroke-width="4" stroke-linecap="round"/>`,
    cookie: c => `<path d="M50 12a38 38 0 1 0 38 38 12 12 0 0 1-14-14 12 12 0 0 1-12-12 12 12 0 0 1-12-12z" fill="#f3d19c" ${S}/>${[[38, 40], [56, 58], [36, 64], [62, 40]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="4" fill="#7c4a2d"/>`).join("")}`,
    virus: c => `<circle cx="50" cy="50" r="22" fill="${C.red[0]}" ${S}/>${[0, 45, 90, 135, 180, 225, 270, 315].map(a => { const r = a * Math.PI / 180; return `<path d="M${50 + 22 * Math.cos(r)} ${50 + 22 * Math.sin(r)}L${50 + 34 * Math.cos(r)} ${50 + 34 * Math.sin(r)}" ${S}/><circle cx="${50 + 37 * Math.cos(r)}" cy="${50 + 37 * Math.sin(r)}" r="4" fill="${C.red[1]}"/>`; }).join("")}<circle cx="44" cy="46" r="4" fill="${INK}"/><circle cx="57" cy="52" r="3" fill="${INK}"/>`,
    question: c => `<circle cx="50" cy="50" r="38" fill="${c[0]}" ${S}/><path d="M38 40a12 12 0 1 1 18 10c-4 3-6 5-6 10" fill="none" stroke="${c[1]}" stroke-width="7" stroke-linecap="round"/><circle cx="50" cy="72" r="4.5" fill="${c[1]}"/>`,
    idea: c => `<path d="M50 10a26 26 0 0 0-16 46c4 4 4 8 4 12h24c0-4 0-8 4-12a26 26 0 0 0-16-46z" fill="#fef08a" ${S}/><path d="M40 78h20M42 88h16" ${S}/>`,
    stop: c => `<path d="M34 8h32l24 24v32L66 88H34L10 64V32z" fill="${C.red[1]}" ${S}/><path d="M28 50h44" stroke="#fff" stroke-width="10" stroke-linecap="round"/>`,
    eye: c => `<path d="M6 50c12-20 28-30 44-30s32 10 44 30c-12 20-28 30-44 30S18 70 6 50z" fill="#fff" ${S}/><circle cx="50" cy="50" r="15" fill="${c[1]}" ${S}/><circle cx="50" cy="50" r="6" fill="${INK}"/>`,
    download: c => `<path d="M50 12v48M30 42l20 20 20-20" fill="none" stroke="${c[1]}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><path d="M16 66v18h68V66" fill="none" ${S}/>`,
    upload: c => `<path d="M50 64V16M30 34l20-20 20 20" fill="none" stroke="${c[1]}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><path d="M16 66v18h68V66" fill="none" ${S}/>`,
    attach: c => `<path d="M64 30L36 58a8 8 0 0 0 12 12l30-30a16 16 0 0 0-22-22L24 50a24 24 0 0 0 34 34l24-24" fill="none" stroke="${c[1]}" stroke-width="6" stroke-linecap="round"/>`,
    copy: c => `<rect x="14" y="10" width="46" height="58" rx="5" fill="#fff" ${S}/><rect x="40" y="32" width="46" height="58" rx="5" fill="${c[0]}" ${S}/>`,
    star: c => `<path d="M50 10l12 26 28 3-21 19 6 28-25-14-25 14 6-28-21-19 28-3z" fill="#fde047" ${S}/>`,
    heart: c => `<path d="M50 86S12 62 12 36a18 18 0 0 1 38-6 18 18 0 0 1 38 6c0 26-38 50-38 50z" fill="${c[0]}" ${S}/>`,
    calendar: c => `<rect x="12" y="18" width="76" height="70" rx="6" fill="#fff" ${S}/><path d="M12 36h76" ${S}/><rect x="12" y="18" width="76" height="18" rx="6" fill="${c[1]}" ${S}/><path d="M32 10v16M68 10v16" ${S}/>${[[30, 52], [50, 52], [70, 52], [30, 70], [50, 70]].map(([x, y]) => `<rect x="${x - 6}" y="${y - 6}" width="12" height="12" rx="2" fill="${c[0]}" stroke="${INK}" stroke-width="2"/>`).join("")}`,
    cart: c => `<path d="M8 16h14l10 46h50l8-32H28" fill="none" ${S}/><circle cx="38" cy="80" r="7" fill="${c[0]}" ${S}/><circle cx="74" cy="80" r="7" fill="${c[0]}" ${S}/>`,
    hand: c => `<path d="M30 92V50l-8-10a6 6 0 0 1 9-8l9 9V16a6 6 0 0 1 12 0v26-30a6 6 0 0 1 12 0v30-24a6 6 0 0 1 12 0v28-18a6 6 0 0 1 12 0v34c0 18-10 30-26 30z" fill="#fcd9b8" ${S}/>`,
    bulb: c => I.idea(c),
    screen: c => I.monitor(c),
    refresh: c => `<path d="M76 40a28 28 0 1 0 2 22" fill="none" stroke="${c[1]}" stroke-width="7" stroke-linecap="round"/><path d="M80 20v22H58" fill="none" stroke="${c[1]}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>`,
    plug: c => `<path d="M36 8v20M64 8v20" ${S}/><rect x="24" y="28" width="52" height="30" rx="6" fill="${c[0]}" ${S}/><path d="M50 58v20c0 8 8 12 20 12" fill="none" ${S}/>`,
    cafe: c => `<path d="M16 40h56v26a20 20 0 0 1-20 20H36a20 20 0 0 1-20-20z" fill="${c[0]}" ${S}/><path d="M72 46h6a10 10 0 0 1 0 20h-8" fill="none" ${S}/><path d="M32 30c0-8 6-8 6-16M48 30c0-8 6-8 6-16" fill="none" stroke="#94a3b8" stroke-width="3.5" stroke-linecap="round"/>`,
    signal: c => `${[0, 1, 2, 3].map(i => `<rect x="${14 + i * 20}" y="${70 - i * 16}" width="12" height="${16 + i * 16}" rx="2" fill="${i < 3 ? c[1] : "#e2e8f0"}" ${S}/>`).join("")}`,
    battery: c => `<rect x="10" y="32" width="72" height="36" rx="6" fill="#fff" ${S}/><rect x="82" y="42" width="8" height="16" rx="2" fill="${INK}"/><rect x="16" y="38" width="40" height="24" rx="3" fill="${c[1]}"/>`,
    data: c => `<ellipse cx="50" cy="24" rx="30" ry="10" fill="${c[0]}" ${S}/><path d="M20 24v52c0 6 14 10 30 10s30-4 30-10V24M20 50c0 6 14 10 30 10s30-4 30-10" fill="none" ${S}/>`
  };
  const icon = (name, color = "blue", size = 100) => {
    const f = I[name] || I.question;
    return `<svg class="sch-ic" viewBox="0 0 100 100" width="${size}" height="${size}" aria-hidden="true">${f(C[color] || C.blue)}</svg>`;
  };
  // pictogramme imbriqué dans un SVG parent (x, y = coin haut-gauche)
  const g = (name, color, x, y, size) => `<g transform="translate(${x} ${y}) scale(${size / 100})">${(I[name] || I.question)(C[color] || C.blue)}</g>`;

  /* ---------- texte multi-ligne en SVG ---------- */
  function wrap(text, max) {
    const words = String(text || "").replace(/<[^>]+>/g, "").split(/\s+/).filter(Boolean), out = [];
    let line = "";
    words.forEach(w => { if ((line + " " + w).trim().length > max && line) { out.push(line); line = w; } else line = (line + " " + w).trim(); });
    if (line) out.push(line);
    return out;
  }
  const T = (x, y, text, { size = 26, weight = 800, max = 18, color = INK, lh = 1.18, anchor = "middle", cls = "" } = {}) =>
    wrap(text, max).map((l, i) => `<text class="${cls}" x="${x}" y="${y + i * size * lh}" text-anchor="${anchor}" font-size="${size}" font-weight="${weight}" fill="${color}">${esc(l)}</text>`).join("");

  const ARROWS = `<defs>${Object.entries(C).map(([k, v]) => `<marker id="ah-${k}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="${v[1]}"/></marker>`).join("")}<marker id="ah-ink" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="${INK}"/></marker></defs>`;
  const curve = (x1, y1, x2, y2, color = "ink", bend = 0.25, both = false) => {
    const mx = (x1 + x2) / 2, my = (y1 + y2) / 2, dx = x2 - x1, dy = y2 - y1;
    const cx = mx - dy * bend, cy = my + dx * bend;
    const col = color === "ink" ? INK : (C[color] || C.blue)[1];
    return `<path d="M${x1} ${y1}Q${cx} ${cy} ${x2} ${y2}" fill="none" stroke="${col}" stroke-width="6" stroke-linecap="round" marker-end="url(#ah-${color})"${both ? ` marker-start="url(#ah-${color})"` : ""}/>`;
  };
  const reveal = r => (r != null ? ` data-reveal="${r}"` : "");
  const PAL = ["blue", "orange", "pink", "teal", "red", "purple", "green", "yellow"];

  /* ---------- HUB : tout converge vers un élément central ----------
     hub({ center:{icon,label,sub,color}, around:[{icon,label,color}], bottom:{icon,label,sub}, side:{title,items:[{icon,label}]}, arrows:"in"|"out"|"both" }) */
  function hub(o) {
    const W = 1200, n = o.around.length, top = 8;
    const cy = 318, cx = 600, R = 92;
    const H = 520;
    let svg = ARROWS;
    // 1. ce qui mène au centre : une rangée en haut, sur toute la largeur
    const colW = W / n;
    o.around.forEach((a, i) => {
      const x = colW * i + colW / 2, col = a.color || PAL[i % PAL.length];
      const lines = wrap(a.label, 15).length;
      const yEnd = top + 108 + lines * 34 + (a.sub ? 26 : 0);
      // flèche du bas de l'étiquette vers le bord du cercle central
      const ang = Math.atan2(yEnd + 10 - cy, x - cx);
      const tx = cx + (R + 16) * Math.cos(ang), ty = cy + (R + 16) * Math.sin(ang);
      svg += `<g${reveal(a.r ?? o.r1)}>${g(a.icon, col, x - 52, top, 104)}${T(x, top + 140, a.label, { size: 31, max: 15 })}${a.sub ? T(x, top + 140 + lines * 36, a.sub, { size: 21, weight: 600, max: 22, color: "#475569" }) : ""}
        ${o.arrows === "out" ? curve(tx, ty, x, yEnd + 14, col, (x - cx) / 4000) : curve(x, yEnd + 14, tx, ty, col, -(x - cx) / 4000, o.arrows === "both")}</g>`;
    });
    // 2. le centre (son nom juste dessous)
    const c = o.center, ccol = (C[c.color] || C.blue)[1];
    svg += `<g${reveal(c.r)}><circle cx="${cx}" cy="${cy}" r="${R}" fill="#fff" stroke="${ccol}" stroke-width="7"/>${g(c.icon, c.color || "blue", cx - 64, cy - 66, 128)}
      ${T(cx, cy + R + 44, c.label, { size: 40, weight: 900, max: 22 })}${c.sub ? T(cx, cy + R + 76, c.sub, { size: 23, weight: 600, max: 40, color: "#334155" }) : ""}</g>`;
    // 3. à droite : ce qu'on utilise pour passer (facultatif)
    if (o.side) {
      const k = o.side.items.length, x0 = 860, y0 = cy - 10;
      svg += `<g${reveal(o.side.r)}>${o.side.items.map((it, i) => `${g(it.icon, it.color || "gray", x0 + i * 112 - 40, y0 - 40, 80)}${T(x0 + i * 112, y0 + 66, it.label, { size: 22, max: 11 })}`).join("")}
        ${T(x0 + (k - 1) * 56, y0 + 108, o.side.title, { size: 23, weight: 800, max: 30, color: "#334155" })}${curve(x0 - 58, y0, cx + R + 18, cy - 4, "gray", 0.04)}</g>`;
    }
    // 4. à gauche : l'usager, relié au centre dans les deux sens
    if (o.bottom) {
      const b = o.bottom, bx = 190;
      svg += `<g${reveal(b.r)}>${g(b.icon, b.color || "red", bx - 70, cy - 86, 140)}${T(bx, cy + 86, b.label, { size: 36, weight: 900, max: 14 })}${b.sub ? T(bx, cy + 120, b.sub, { size: 22, weight: 600, max: 26, color: "#334155" }) : ""}
        ${curve(bx + 92, cy - 14, cx - R - 18, cy - 14, "gray", 0)}${curve(cx - R - 18, cy + 14, bx + 92, cy + 14, "gray", 0)}</g>`;
    }
    return `<svg class="sch sch-hub" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(o.alt || c.label)}">${svg}</svg>`;
  }

  /* ---------- FLOW : des étapes reliées par de grosses flèches (HTML : le texte se replie et reste lisible) ----------
     flow([{icon,label,sub,color}], { numbers:true, links:["par câble", …], reveal:true }) */
  function flow(steps, o = {}) {
    const n = steps.length;
    const cells = steps.map((s, i) => {
      const col = s.color || PAL[i % PAL.length];
      const step = `<div class="sch-step c-${col}"${reveal(o.reveal ? i + 1 : s.r)}>
        ${o.numbers !== false ? `<b class="sch-num n-${col}">${i + 1}</b>` : ""}${icon(s.icon, col, 100)}<h3>${s.label}</h3>${s.sub ? `<p>${s.sub}</p>` : ""}</div>`;
      const arrow = i < n - 1 ? `<div class="sch-arrow"${reveal(o.reveal ? i + 2 : steps[i + 1].r)}>${o.links?.[i] ? `<small>${o.links[i]}</small>` : ""}<span>➜</span></div>` : "";
      return step + arrow;
    }).join("");
    return `<div class="sch-flow n${n}${o.cls ? " " + o.cls : ""}"${o.r != null ? reveal(o.r) : ""} role="group" aria-label="${esc(o.alt || "Étapes")}" style="grid-template-columns:${steps.map(() => "1fr").join(" auto ")}">${cells}</div>`;
  }

  /* ---------- NOTE : un encadré horizontal avec un grand pictogramme ---------- */
  const note = (iconName, color, html, r) => `<div class="sch-note c-${color}"${reveal(r)}>${icon(iconName, color, 76)}<div>${html}</div></div>`;

  /* ---------- VERSUS : bon réflexe / piège ----------
     versus({ title, icon, items:[…], color:"green" }, { title, icon, items, color:"red" }) */
  function versus(a, b, o = {}) {
    // tone : "ok" (bon réflexe, vert), "ko" (piège, rouge), "info" (cas à part, bleu)
    const side = (s, tone, r) => `<div class="sch-vs ${tone}"${reveal(r)}>
      <div class="sch-vs-head">${icon(s.icon || (tone === "ok" ? "check" : tone === "ko" ? "cross" : "idea"), s.color || (tone === "ok" ? "green" : tone === "ko" ? "red" : "blue"), 86)}<h3>${s.title}</h3></div>
      <ul>${(s.items || []).map(t => `<li><span>${tone === "ok" ? "✓" : tone === "ko" ? "✗" : "→"}</span><div>${t}</div></li>`).join("")}</ul></div>`;
    const toneOf = (s, def) => s.tone || (s.ok === true ? "ok" : s.ok === false ? "ko" : def);
    return `<div class="sch-versus">${side(a, toneOf(a, "ok"), o.r1 ?? 1)}${side(b, toneOf(b, "ko"), o.r2 ?? 2)}</div>`;
  }

  /* ---------- CARTES illustrées (grands pictogrammes + texte court) ---------- */
  function cards(list, o = {}) {
    return `<div class="sch-cards n${list.length}">${list.map((c, i) => `<div class="sch-card c-${c.color || PAL[i % PAL.length]}"${reveal(o.reveal ? i + 1 : c.r)}>
      ${o.numbers ? `<b class="sch-num">${i + 1}</b>` : ""}${icon(c.icon, c.color || PAL[i % PAL.length], o.size || 96)}<h3>${c.label}</h3>${c.sub ? `<p>${c.sub}</p>` : ""}</div>`).join("")}</div>`;
  }

  /* ---------- phrase à retenir ---------- */
  const take = (text, r) => `<p class="sch-take"${reveal(r)}>${text}</p>`;

  AN.sch = { icon, hub, flow, versus, cards, take, note, ICONS: Object.keys(I), COLORS: Object.keys(C) };
})(window.AN);
