/* =========================================================
   Espace formateur (« Master hub »)
   Tout est mis à jour en direct : aucune actualisation manuelle.
   ========================================================= */
(function (AN) {
  "use strict";
  const { $, $$, esc, uid, levelName, pct, timeAgo, toast, show, confirmBox, promptBox } = AN.util;
  const C = AN.catalog;

  const T = {
    store: null, teacher: null, unsub: null, tick: null,
    data: { workshops: [], missions: [], messages: [], templates: [], prefs: {} },
    activeWid: null, view: "dashboard", thread: null, helpSeen: new Set(), editingTemplate: null, firstLoad: true
  };

  const ONLINE_MS = 100000, IDLE_MS = 3 * 60000;
  const seatName = s => s.displayName || `Place ${s.index + 1}`;
  const isOnline = s => s.claimed && s.studentUid && Date.now() - (s.lastSeen || 0) < ONLINE_MS;
  const groups = () => T.data.workshops;
  const active = () => groups().find(w => w.id === T.activeWid) || null;
  const missionsOf = sid => T.data.missions.filter(m => m.seatId === sid);
  const messagesOf = sid => T.data.messages.filter(m => m.seatId === sid).sort((a, b) => a.createdAt - b.createdAt);
  const unreadOf = sid => T.data.messages.filter(m => m.seatId === sid && m.from === "student" && !m.readByTeacher).length;
  const missionLabel = m => m.type === "custom" ? (m.custom?.title || "Mission personnalisée") : C.label(m.type);
  const quickReplies = () => AN.quickReplies.resolve(T.data.prefs.quickReplies);
  /** Sélecteur de catégorie + boutons des réponses de cette catégorie (messagerie). */
  function qrPicker() {
    const list = quickReplies();
    const cats = AN.quickReplies.categories.filter(c => list.some(r => r.cat === c.id));
    if (!cats.some(c => c.id === T.qrCat)) T.qrCat = cats[0]?.id;
    const opts = cats.map(c => `<option value="${c.id}" ${c.id === T.qrCat ? "selected" : ""}>${esc(c.label)} (${list.filter(r => r.cat === c.id).length})</option>`).join("");
    const chips = list.map((r, i) => r.cat === T.qrCat ? `<button type="button" data-qr="${i}" title="${esc(r.text)}">${esc(r.title)}</button>` : "").join("");
    return `<div class="qr-picker"><label class="sr-only" for="qrCat">Catégorie de réponses rapides</label><select id="qrCat" class="cyber-select">${opts}</select></div><div class="qr-chips">${chips}</div>`;
  }
  function sortedGroups(list = groups()) {
    return [...list].sort((a, b) => (b.favorite === true) - (a.favorite === true) || (a.archived === true) - (b.archived === true) || (a.order || 0) - (b.order || 0));
  }
  function seatProgress(sid) {
    const ms = missionsOf(sid);
    return { total: ms.length, done: ms.filter(m => m.status === "done").length, p: pct(ms.filter(m => m.status === "done").length, ms.length) };
  }
  function seatStatus(s) {
    if (!s.claimed && !s.displayName) return { cls: "free", label: "Place libre" };
    if (s.help?.requested) return { cls: "help", label: "✋ Aide demandée" };
    if (!isOnline(s)) return { cls: "off", label: "Hors ligne" };
    if (s.activity && Date.now() - (s.activity.at || 0) > IDLE_MS) return { cls: "idle", label: "Inactif depuis " + timeAgo(s.activity.at).replace("il y a ", "") };
    return { cls: "on", label: "En ligne" };
  }

  /* ======================= CONNEXION ======================= */
  async function start(store, teacher) {
    T.store = store; T.teacher = teacher; T.firstLoad = true; T.helpSeen = new Set();
    document.body.classList.add("teacher-on");
    $("#teacherHello").textContent = "Bonjour 👋";
    $("#teacherSub").textContent = teacher.demo ? "Mode démonstration — les données restent dans ce navigateur." : `Connecté : ${teacher.email}. Tout est synchronisé en temps réel.`;
    const foot = $("#syncStatus");
    foot.innerHTML = store.mode === "demo" ? `<span class="status-dot amber"></span><span>Mode démo (ce navigateur)</span>` : `<span class="status-dot"></span><span>Firebase synchronisé</span>`;
    show("teacherDashboard");
    switchView("dashboard");
    T.unsub = store.watchTeacher(teacher.uid, d => onData(d));
    T.tick = setInterval(() => { if (["live", "dashboard"].includes(T.view)) render(); }, 20000);
  }
  async function stop() {
    T.unsub && T.unsub(); clearInterval(T.tick);
    await T.store?.signOut();
    Object.assign(T, { store: null, teacher: null, unsub: null, activeWid: null, thread: null });
    document.body.classList.remove("teacher-on");
    show("landing");
  }

  function onData(d) {
    T.data = d;
    // groupe actif par défaut
    if (!active()) T.activeWid = (sortedGroups().find(w => !w.archived) || sortedGroups()[0])?.id || null;
    // nouvelles demandes d'aide
    const helpSeats = [];
    groups().forEach(w => w.seats.forEach(s => { if (s.help?.requested) helpSeats.push({ w, s }); }));
    helpSeats.forEach(({ s }) => {
      const key = s.id + ":" + s.help.at;
      if (!T.helpSeen.has(key)) {
        T.helpSeen.add(key);
        if (!T.firstLoad) { toast(`✋ ${seatName(s)} demande de l'aide (${s.help.where || ""})`, "help", 9000); beep(); }
      }
    });
    T.firstLoad = false;
    render();
  }
  function beep() {
    try {
      const ctx = new (window.AudioContext || window.webkitAudioContext)();
      const o = ctx.createOscillator(), g = ctx.createGain();
      o.connect(g); g.connect(ctx.destination); o.frequency.value = 880; g.gain.value = 0.06;
      o.start(); setTimeout(() => { o.frequency.value = 1175; }, 140); setTimeout(() => { o.stop(); ctx.close(); }, 300);
    } catch (e) {}
  }

  /* ======================= NAVIGATION ======================= */
  function switchView(name) {
    T.view = name;
    $$(".teacher-view").forEach(v => v.classList.toggle("active", v.id === "tv-" + name));
    $$(".teacher-nav-btn").forEach(b => { const on = b.dataset.view === name; b.classList.toggle("active", on); b.setAttribute("aria-current", on ? "page" : "false"); });
    render();
  }
  function render() {
    if (!T.teacher) return;
    renderBadges();
    renderGroupPicker();
    renderSession();
    renderProgress();
    ({ dashboard: renderDashboard, live: renderLive, groups: renderGroups, participants: renderParticipants, missions: renderMissions, chapters: renderChapters, messages: renderMessages, stats: renderStats, analytics: renderAnalytics, quick: renderQuick })[T.view]?.();
  }
  /* ---------- séance en cours : distingue les essais « en atelier » et « à la maison » ---------- */
  /* L'atelier reste « en cours » seulement tant que la console du formateur est ouverte :
     elle prolonge la séance de 15 min en 15 min. Console fermée → l'atelier se termine tout seul
     (au plus 15 min après), et rien ne reste ouvert à la maison. Durée maximale : 4 h. */
  const SESSION_STEP = 15 * 60 * 1000, SESSION_MAX = 4 * 3600 * 1000;
  const sessionOn = w => !!(w?.session && Date.now() >= w.session.start && Date.now() < w.session.end);
  function renderSession() {
    const b = $("#sessionBtn"); if (!b) return;
    const w = active(); b.disabled = !w;
    if (sessionOn(w)) { b.textContent = "🟢 Atelier en cours · Terminer l'atelier"; b.classList.add("on"); }
    else { b.textContent = "🏫 Démarrer l'atelier"; b.classList.remove("on"); }
  }
  async function startSession(w, silent = false) {
    if (!w || sessionOn(w)) return;
    const now = Date.now();
    await T.store.updateWorkshop(w.id, { session: { start: now, end: now + SESSION_STEP } });
    if (!silent) toast("Atelier démarré : les missions du chapitre s'ouvrent en séance. Pensez à cliquer sur « Terminer » à la fin ; sinon l'atelier se termine tout seul dès que vous fermez cette page.", "good", 7000);
  }
  // battement de cœur : prolonge les ateliers en cours tant que cette page est ouverte
  async function keepSessionsAlive() {
    const now = Date.now();
    for (const w of groups() || []) {
      if (!sessionOn(w)) continue;
      const cap = w.session.start + SESSION_MAX;
      if (w.session.end - now < 10 * 60 * 1000 && w.session.end < cap) {
        try { await T.store.updateWorkshop(w.id, { session: { ...w.session, end: Math.min(cap, now + SESSION_STEP) } }); } catch (e) { console.warn(e); }
      }
    }
  }
  async function toggleSession() {
    const w = active(); if (!w) return;
    try {
      if (sessionOn(w)) { await T.store.updateWorkshop(w.id, { session: { ...w.session, end: Date.now() } }); toast("Atelier terminé : les prochains essais seront notés « à la maison ».", "good"); }
      else await startSession(w);
    } catch (e) { toast(e.message, "bad"); }
  }
  function renderBadges() {
    const unread = T.data.messages.filter(m => m.from === "student" && !m.readByTeacher).length;
    const help = groups().reduce((n, w) => n + w.seats.filter(s => s.help?.requested).length, 0);
    const set = (v, n, cls = "") => { const b = $(`.teacher-nav-btn[data-view="${v}"] .nav-badge`); if (b) { b.textContent = n || ""; b.className = "nav-badge " + (n ? "on " + cls : ""); } };
    set("messages", unread);
    set("live", help, "help");
    document.title = (help ? `✋ ${help} — ` : unread ? `(${unread}) ` : "") + "Atelier numérique — Formateur";
  }
  function renderGroupPicker() {
    const sel = $("#activeGroupSelect");
    const list = sortedGroups().filter(w => !w.archived || w.id === T.activeWid);
    sel.innerHTML = list.length ? list.map(w => `<option value="${w.id}" ${w.id === T.activeWid ? "selected" : ""}>${w.favorite ? "★ " : ""}${esc(w.name)} — code ${esc(w.code)}</option>`).join("") : `<option value="">Aucun groupe — créez-en un</option>`;
    sel.disabled = !list.length;
    $$("[data-needs-group]").forEach(el => el.classList.toggle("hidden", !active()));
  }

  /* ======================= TABLEAU DE BORD ======================= */
  function renderDashboard() {
    const all = groups();
    const seats = all.flatMap(w => w.seats);
    const set = (id, v) => { const el = $("#" + id); if (el) el.textContent = String(v); };
    set("metricGroups", all.filter(w => !w.archived).length);
    set("metricOnline", seats.filter(isOnline).length);
    set("metricMissions", T.data.missions.filter(m => m.status !== "done").length);
    set("metricMessages", T.data.messages.filter(m => m.from === "student" && !m.readByTeacher).length);
    set("metricHelp", seats.filter(s => s.help?.requested).length);
    const q = ($("#teacherGlobalSearch").value || "").toLowerCase().trim();
    const f = $("#groupFilterStatus").value;
    const list = sortedGroups().filter(w => {
      if (q && !w.name.toLowerCase().includes(q) && !w.seats.some(s => (s.displayName || "").toLowerCase().includes(q)) && !w.code.includes(q)) return false;
      if (f === "active" && w.archived) return false;
      if (f === "favorite" && !w.favorite) return false;
      if (f === "archived" && !w.archived) return false;
      return true;
    });
    $("#groupCards").innerHTML = list.length ? list.slice(0, 8).map(w => {
      const online = w.seats.filter(isOnline).length, claimed = w.seats.filter(s => s.displayName).length;
      const help = w.seats.filter(s => s.help?.requested).length;
      return `<article class="geek-group-card ${w.favorite ? "favorite" : ""} ${w.archived ? "archived" : ""} ${w.id === T.activeWid ? "current" : ""}">
        <div class="group-card-top"><div><div class="group-card-title">${esc(w.name)}</div><div class="group-card-meta">Code <b class="mono">${esc(w.code)}</b> · ${claimed}/${w.seats.length} inscrits · ${online} en ligne</div></div><span>${help ? `<span class="help-chip">✋ ${help}</span>` : w.favorite ? "★" : w.archived ? "ARCH" : "●"}</span></div>
        <div class="group-card-actions"><button class="icon-btn" data-g="open" data-id="${w.id}">▶ Suivre en direct</button><button class="icon-btn" data-g="rename" data-id="${w.id}">✎ Renommer</button><button class="icon-btn" data-g="fav" data-id="${w.id}">${w.favorite ? "Retirer ★" : "Favori ★"}</button><button class="icon-btn" data-g="archive" data-id="${w.id}">${w.archived ? "Réactiver" : "Archiver"}</button></div>
      </article>`;
    }).join("") : `<div class="empty-state">${all.length ? "Aucun groupe ne correspond." : "Bienvenue ! Commencez par créer un groupe dans « Groupes »."}</div>`;

    // fil d'activité réel
    const seatById = {}; all.forEach(w => w.seats.forEach(s => { seatById[s.id] = { s, w }; }));
    const ev = [];
    T.data.missions.forEach(m => {
      const x = seatById[m.seatId]; if (!x) return;
      if (m.status === "done" && m.completedAt) ev.push({ t: m.completedAt, html: `<strong>${esc(seatName(x.s))}</strong> a terminé « ${esc(missionLabel(m))} »${m.score?.total ? ` · quiz ${m.score.score}/${m.score.total}` : ""}`, cls: "good" });
      else if (m.startedAt) ev.push({ t: m.startedAt, html: `<strong>${esc(seatName(x.s))}</strong> a commencé « ${esc(missionLabel(m))} »`, cls: "" });
    });
    T.data.messages.filter(m => m.from === "student").forEach(m => { const x = seatById[m.seatId]; if (x) ev.push({ t: m.createdAt, html: `<strong>${esc(seatName(x.s))}</strong> a écrit : « ${esc(m.text.slice(0, 60))}${m.text.length > 60 ? "…" : ""} »`, cls: "msg" }); });
    Object.values(seatById).forEach(({ s }) => { if (s.help?.requested) ev.push({ t: s.help.at, html: `<strong>${esc(seatName(s))}</strong> demande de l'aide (${esc(s.help.where || "")})`, cls: "help" }); });
    ev.sort((a, b) => b.t - a.t);
    $("#activityFeed").innerHTML = ev.length ? ev.slice(0, 10).map(e => `<div class="activity-item ${e.cls}">${e.html}<br><small>${timeAgo(e.t)}</small></div>`).join("") : '<div class="empty-state">Aucune activité pour le moment.</div>';
  }

  /* ======================= EN DIRECT ======================= */
  function renderLive() {
    const w = active();
    const box = $("#liveGrid");
    // ne pas redessiner pendant que le formateur manipule une carte (menu ouvert, liste de niveau)
    if (box.querySelector("details[open]") || (box.contains(document.activeElement) && document.activeElement.tagName === "SELECT")) { T.pendingLive = true; return; }
    T.pendingLive = false;
    if (!w) { box.innerHTML = `<div class="empty-state">Créez un groupe pour suivre la séance en direct.</div>`; $("#liveSummary").textContent = ""; return; }
    const seats = w.seats;
    const help = seats.filter(s => s.help?.requested).length;
    $("#liveSummary").innerHTML = `<b>${seats.filter(isOnline).length}</b> en ligne · <b>${seats.filter(s => s.displayName).length}</b>/${seats.length} inscrits${help ? ` · <span class="help-chip">✋ ${help} demande${help > 1 ? "s" : ""} d'aide</span>` : ""}`;
    const order = s => (s.help?.requested ? 0 : isOnline(s) ? 1 : s.displayName ? 2 : 3);
    box.innerHTML = [...seats].sort((a, b) => order(a) - order(b) || a.index - b.index).map(s => {
      const st = seatStatus(s);
      const pr = seatProgress(s.id);
      const act = s.activity && isOnline(s) ? s.activity : null;
      const unread = unreadOf(s.id);
      return `<article class="live-card ${st.cls}">
        <header><div><h3>${esc(seatName(s))}</h3><span class="seat-code mono" title="Code participant">${esc(s.seatCode)}</span></div><span class="live-status ${st.cls}">${esc(st.label)}</span></header>
        ${s.help?.requested ? `<div class="help-banner">✋ Besoin d'aide · ${esc(s.help.where || "")} · ${timeAgo(s.help.at)}<button class="cyber-btn primary small" data-s="resolve" data-id="${s.id}">J'arrive ✓</button></div>` : ""}
        <div class="live-activity">${act ? `${C.icon(act.type)} <b>${esc(act.label)}</b><div class="step-dots">${Array.from({ length: act.total || 1 }, (_, i) => `<i class="${i < act.step ? "done" : i === act.step ? "cur" : ""}"></i>`).join("")}</div><small>étape ${Math.min(act.step + 1, act.total)} / ${act.total} · ${timeAgo(act.at)}</small>` : `<span class="muted">${s.displayName ? (isOnline(s) ? "Sur son espace" : "Vu " + timeAgo(s.lastSeen)) : "En attente de connexion"}</span>`}</div>
        <div class="participant-progress-line"><span>Missions ${pr.done}/${pr.total}</span><strong>${pr.p}%</strong></div>
        <div class="progress-track"><span style="width:${pr.p}%"></span></div>
        <div class="live-actions">
          <select class="cyber-select small" data-s-change="level" data-id="${s.id}" aria-label="Niveau de ${esc(seatName(s))}">${Object.entries(AN.util.LEVELS).map(([k, v]) => `<option value="${k}" ${s.level === k ? "selected" : ""}>${v}</option>`).join("")}</select>
          <button class="icon-btn" data-s="assign" data-id="${s.id}">+ Mission</button>
          <button class="icon-btn ${unread ? "unread" : ""}" data-s="msg" data-id="${s.id}">✉ ${unread ? unread : ""}</button>
          <details class="more"><summary class="icon-btn" aria-label="Plus d'actions">⋯</summary><div class="more-menu">
            <button class="icon-btn warning-action" data-s="disconnect" data-id="${s.id}">Déconnecter</button>
            <button class="icon-btn" data-s="reset" data-id="${s.id}">Réinitialiser la progression</button>
            <button class="icon-btn danger-action" data-s="delete" data-id="${s.id}">Libérer la place (nouveau code)</button></div></details>
        </div>
      </article>`;
    }).join("");
  }

  /* ======================= GROUPES ======================= */
  function renderGroups() {
    const list = sortedGroups();
    $("#groupsManager").innerHTML = list.length ? list.map((w, i) => `
      <div class="group-manager-row ${w.archived ? "archived" : ""}">
        <div><div class="group-manager-name">${w.favorite ? "★ " : ""}${esc(w.name)}</div><div class="group-manager-meta">Code <b class="mono">${esc(w.code)}</b> · ${w.seats.length} place(s) · créé le ${new Date(w.createdAt).toLocaleDateString("fr-FR")}</div></div>
        <div class="group-card-actions">
          <button class="icon-btn" data-g="up" data-id="${w.id}" ${i === 0 ? "disabled" : ""} aria-label="Monter">↑</button><button class="icon-btn" data-g="down" data-id="${w.id}" ${i === list.length - 1 ? "disabled" : ""} aria-label="Descendre">↓</button>
          <button class="icon-btn" data-g="open" data-id="${w.id}">▶ Direct</button>
          <button class="icon-btn" data-g="print" data-id="${w.id}">🖨 Codes</button>
          <button class="icon-btn" data-g="project" data-id="${w.id}">📽 Projeter</button>
          <button class="icon-btn" data-g="seat" data-id="${w.id}">+ Place</button>
          <button class="icon-btn" data-g="rename" data-id="${w.id}">✎</button>
          <button class="icon-btn" data-g="fav" data-id="${w.id}">${w.favorite ? "★" : "☆"}</button>
          <button class="icon-btn" data-g="archive" data-id="${w.id}">${w.archived ? "Réactiver" : "Archiver"}</button>
          <button class="icon-btn danger-action" data-g="delete" data-id="${w.id}">Supprimer</button>
        </div>
      </div>`).join("") : '<div class="empty-state">Aucun groupe pour le moment.</div>';
  }

  async function groupAction(action, id) {
    const w = groups().find(x => x.id === id); if (!w) return;
    const S = T.store;
    try {
      if (action === "open") { T.activeWid = id; switchView("live"); }
      else if (action === "rename") { const n = await promptBox({ title: "Renommer le groupe", label: "Nouveau nom", value: w.name }); if (n) await S.updateWorkshop(id, { name: n.slice(0, 60) }); }
      else if (action === "fav") await S.updateWorkshop(id, { favorite: !w.favorite });
      else if (action === "archive") await S.updateWorkshop(id, { archived: !w.archived });
      else if (action === "up" || action === "down") {
        const list = sortedGroups(); const i = list.findIndex(x => x.id === id); const j = action === "up" ? i - 1 : i + 1;
        if (j < 0 || j >= list.length) return;
        const reordered = [...list]; [reordered[i], reordered[j]] = [reordered[j], reordered[i]];
        await Promise.all(reordered.map((g, k) => g.order !== k ? S.updateWorkshop(g.id, { order: k }) : null));
      }
      else if (action === "seat") { await S.addSeat(id); toast("Place ajoutée.", "good"); }
      else if (action === "print") printCodes(w);
      else if (action === "project") project(w);
      else if (action === "delete") {
        if (!(await confirmBox({ title: `Supprimer « ${w.name} » ?`, text: "Le groupe, ses places, missions, messages et réussites seront définitivement effacés. Les codes ne fonctionneront plus.", ok: "Supprimer définitivement", danger: true }))) return;
        await S.deleteWorkshop(id);
        if (T.activeWid === id) T.activeWid = null;
        toast("Groupe supprimé.", "good");
      }
    } catch (e) { console.error(e); toast(e.message, "bad", 7000); }
  }

  function appUrl() { return location.protocol.startsWith("http") ? location.origin + location.pathname.replace(/index\.html$/, "") : "(adresse de l'application)"; }
  function printCodes(w) {
    AN.util.printHTML(`<div class="codes-sheet">${w.seats.map(s => `
      <div class="code-card"><div class="code-card-title">Atelier numérique — ${esc(w.name)}</div>
        <ol><li>Ouvrez : <b>${esc(appUrl())}</b></li><li>Cliquez sur « Je participe à l'atelier »</li><li>Tapez vos deux codes :</li></ol>
        <div class="code-pair"><div><small>Code de l'atelier</small><b>${esc(w.code)}</b></div><div><small>Mon code personnel</small><b>${esc(s.seatCode)}</b></div></div>
        <div class="code-card-foot">Place n°${s.index + 1} · Gardez ce papier pour la prochaine séance</div></div>`).join("")}</div>`);
  }
  function project(w) {
    const o = $("#projector");
    o.innerHTML = `<div class="projector-inner"><p>Allez sur</p><div class="proj-url">${esc(appUrl())}</div><p>puis « Je participe à l'atelier »</p><p>Code de l'atelier</p><div class="proj-code">${esc(w.code.slice(0, 3))} ${esc(w.code.slice(3))}</div><p class="proj-small">Votre code personnel (4 chiffres) est sur votre papier.</p><button class="cyber-btn secondary" id="closeProjector">Fermer (Échap)</button></div>`;
    o.classList.remove("hidden");
    const close = () => { o.classList.add("hidden"); document.removeEventListener("keydown", esc_); };
    const esc_ = e => { if (e.key === "Escape") close(); };
    document.addEventListener("keydown", esc_);
    $("#closeProjector").addEventListener("click", close);
    $("#closeProjector").focus();
  }

  /* ======================= ACTIONS SUR UNE PLACE ======================= */
  async function seatAction(action, sid, value) {
    const w = groups().find(g => g.seats.some(s => s.id === sid)); if (!w) return;
    const s = w.seats.find(x => x.id === sid);
    const S = T.store, name = seatName(s);
    try {
      if (action === "resolve") { await S.updateSeat(w.id, sid, { help: null }); toast(`${name} sait que vous arrivez.`, "good"); }
      else if (action === "level") { await S.updateSeat(w.id, sid, { level: value }); toast(`Niveau de ${name} : ${levelName(value)}`, "good"); }
      else if (action === "assign") { T.activeWid = w.id; switchView("missions"); $$("#assignSeats input").forEach(i => { i.checked = i.value === sid; }); updateAssignAll(); $("#missionTemplate").focus(); }
      else if (action === "msg") { T.activeWid = w.id; T.thread = sid; switchView("messages"); }
      else if (action === "disconnect") {
        if (!(await confirmBox({ title: `Déconnecter ${name} ?`, text: "Son travail reste enregistré. Il pourra se reconnecter avec ses codes.", ok: "Déconnecter" }))) return;
        await S.updateSeat(w.id, sid, { claimed: false, studentUid: "", lastSeen: 0, activity: null, help: null });
      }
      else if (action === "reset") {
        if (!(await confirmBox({ title: `Réinitialiser ${name} ?`, text: "Ses missions, réussites et son historique de quiz seront effacés. Son nom, son code et ses messages sont conservés.", ok: "Réinitialiser", danger: true }))) return;
        await S.clearSeatData(w.id, sid, { messages: false });
      }
      else if (action === "delete") {
        if (!(await confirmBox({ title: `Libérer la place de ${name} ?`, text: "Progression et messages supprimés, ancien code désactivé. La place reçoit un nouveau code.", ok: "Libérer la place", danger: true }))) return;
        await S.regenerateSeat(w.id, sid);
        if (T.thread === sid) T.thread = null;
        toast("Place libérée avec un nouveau code.", "good");
      }
    } catch (e) { console.error(e); toast(e.message, "bad", 7000); }
  }

  /* ======================= PARTICIPANTS ======================= */
  function renderParticipants() {
    const q = ($("#participantSearch").value || "").toLowerCase().trim();
    const cards = [];
    sortedGroups().forEach(w => w.seats.filter(s => s.displayName).forEach(s => {
      if (q && !s.displayName.toLowerCase().includes(q) && !w.name.toLowerCase().includes(q)) return;
      const pr = seatProgress(s.id), st = seatStatus(s);
      const done = missionsOf(s.id).filter(m => m.status === "done");
      cards.push(`<article class="participant-profile-card">
        <div class="pp-head"><h3>${esc(s.displayName)}</h3><span class="live-status ${st.cls}">${esc(st.label)}</span></div>
        <div class="meta">${esc(w.name)} · ${levelName(s.level)} · code <span class="mono">${esc(s.seatCode)}</span></div>
        <div class="participant-progress-line"><span>Progression</span><strong>${pr.p}%</strong></div>
        <div class="progress-track"><span style="width:${pr.p}%"></span></div>
        <div class="pp-done">${done.length ? done.map(m => `<span class="chip" title="${esc(missionLabel(m))}">${C.icon(m.type)}${m.score?.total ? ` ${m.score.score}/${m.score.total}` : ""}</span>`).join("") : "<small>Aucune mission terminée</small>"}</div>
        <div class="participant-actions"><button class="icon-btn" data-s="assign" data-id="${s.id}">+ Mission</button><button class="icon-btn" data-s="msg" data-id="${s.id}">✉ Message</button><button class="icon-btn warning-action" data-s="disconnect" data-id="${s.id}">Déconnecter</button><button class="icon-btn" data-s="reset" data-id="${s.id}">Réinitialiser</button><button class="icon-btn danger-action" data-s="delete" data-id="${s.id}">Libérer</button></div>
      </article>`);
    }));
    $("#participantsDirectory").innerHTML = cards.length ? cards.join("") : '<div class="empty-state">Aucun participant inscrit pour le moment.</div>';
  }

  /* ======================= MISSIONS ======================= */
  function renderMissions() {
    const w = active();
    // sélecteur de mission (une seule fois par changement de modèles)
    const sel = $("#missionTemplate");
    const prev = sel.value;
    const fam = C.families();
    sel.innerHTML = Object.entries(fam).map(([f, types]) => `<optgroup label="${esc(f)}">${types.map(t => `<option value="m:${t}">${C.icon(t)} ${esc(C.label(t))}</option>`).join("")}</optgroup>`).join("")
      + `<optgroup label="Parcours (missions enchaînées)">${Object.entries(C.parcours).map(([k, p]) => `<option value="p:${k}">${p.icon} ${esc(p.label)}</option>`).join("")}</optgroup>`
      + (T.data.templates.length ? `<optgroup label="Mes missions personnalisées">${T.data.templates.map(t => `<option value="t:${t.id}">✏️ ${esc(t.title)}</option>`).join("")}</optgroup>` : "");
    if (prev && [...sel.options].some(o => o.value === prev)) sel.value = prev;
    describeChoice();

    const seatsBox = $("#assignSeats");
    const checked = new Set($$("#assignSeats input:checked").map(i => i.value));
    seatsBox.innerHTML = w ? w.seats.map(s => `<label class="seat-check ${s.displayName ? "" : "free"}"><input type="checkbox" value="${s.id}" ${checked.has(s.id) ? "checked" : ""}><span>${esc(seatName(s))}${s.displayName ? ` <small>${levelName(s.level)}</small>` : " <small>(libre)</small>"}</span></label>`).join("") : '<div class="empty-state">Choisissez ou créez un groupe.</div>';
    updateAssignAll();

    // missions en cours du groupe
    $("#assignedList").innerHTML = w ? w.seats.filter(s => missionsOf(s.id).length).map(s => `
      <div class="assigned-row"><strong>${esc(seatName(s))}</strong><div class="assigned-chips">${missionsOf(s.id).sort((a, b) => a.createdAt - b.createdAt).map(m => `<span class="chip ${m.status} ${!AN.gate.opened(m) ? "is-locked" : ""}">${!AN.gate.opened(m) ? "🔒 " : m.home ? "🏠 " : ""}${C.icon(m.type)} ${esc(m.type === "custom" ? missionLabel(m) : C.missions[m.type]?.short || m.type)} · ${m.status === "done" ? "✓" : m.status === "in_progress" ? "en cours" : "à faire"}<button class="chip-x" data-lock-mission="${m.id}" data-seat="${s.id}" aria-label="${!AN.gate.opened(m) ? "Ouvrir cette mission" : "Verrouiller cette mission (en atelier)"}" title="${!AN.gate.opened(m) ? "Ouvrir" : "Verrouiller"}">${!AN.gate.opened(m) ? "🔓" : "🔒"}</button><button class="chip-x" data-del-mission="${m.id}" data-seat="${s.id}" aria-label="Retirer la mission">✕</button></span>`).join("")}</div></div>`).join("") || '<div class="empty-state">Aucune mission attribuée dans ce groupe.</div>' : "";

    renderUnlock();
    renderTemplates();
  }
  /* ---------- verrou formateur : ouvrir en séance ---------- */
  const missionKey = m => (m.type === "custom" ? "c:" + (m.custom?.templateId || m.custom?.title || m.id) : "m:" + m.type);
  function lockedByType(w) {
    const out = {};
    (w?.seats || []).forEach(s => missionsOf(s.id).filter(m => !AN.gate.opened(m) && !w.levels?.[missionKey(m)]).forEach(m => { const k = missionKey(m); (out[k] ||= { k, m, list: [] }).list.push({ m, s }); }));
    return Object.values(out);
  }
  /* ---------- suivi commun : niveaux ouverts pour le groupe (workshop.levels) ---------- */
  const parcoursOfType = t => Object.entries(C.parcours).find(([, p]) => p.steps.includes(t));
  /** Premier passage en suivi de groupe : on reprend les niveaux déjà commencés par quelqu'un du groupe. */
  function seedLevels(w) {
    if (w.levels) return { ...w.levels };
    const lv = {};
    w.seats.forEach(s => missionsOf(s.id).filter(m => m.startedAt || m.completedAt || m.status === "done" || !m.locked).forEach(m => {
      const k = missionKey(m), at = m.startedAt || m.completedAt || m.createdAt || Date.now();
      lv[k] = Math.min(lv[k] || Infinity, at);
    }));
    return lv;
  }
  /** Donne un parcours aux participants nommés qui ne l'ont pas encore (arrivés en retard, absents le jour où il a été donné). */
  async function giveParcours(w, pKey) {
    const p = C.parcours[pKey]; if (!p) return 0;
    const targets = w.seats.filter(s => s.displayName && !missionsOf(s.id).some(m => m.parcoursLabel === p.label));
    if (!targets.length) return 0;
    const list = [];
    targets.forEach(s => { const pid = uid().slice(0, 12); p.steps.forEach((t, i) => list.push(AN.model.newMission({ workshopId: w.id, seatId: s.id, teacherUid: w.teacherUid, level: s.level || "beginner", type: t, parcoursId: pid, parcoursLabel: p.label, order: i, locked: true }))); });
    await T.store.assignMissions(list);
    return targets.length;
  }
  async function openLevel(w, k, silent = false) {
    const lv = seedLevels(w);
    lv[k] = Date.now();
    await startSession(w, true); // ouvrir un niveau = l'atelier a commencé
    await T.store.updateWorkshop(w.id, { levels: lv });
    w.levels = lv;
    const pe = k.startsWith("m:") ? parcoursOfType(k.slice(2)) : null;
    const added = pe ? await giveParcours(w, pe[0]) : 0;
    if (!silent) toast(`Niveau ouvert pour tout le groupe : chacun le voit en premier, « 📍 niveau du groupe ». Les absents le retrouveront « à rattraper ».${added ? ` (${added} participant(s) ont reçu le chapitre.)` : ""}`, "good", 7000);
  }
  async function closeLevel(w, k) {
    if (!w.levels?.[k]) return;
    if (!(await confirmBox({ title: "Refermer ce niveau pour le groupe ?", text: "Ceux qui l'ont déjà commencé le gardent. Les autres ne le verront plus avant que vous le rouvriez.", ok: "Refermer" }))) return;
    const lv = { ...w.levels }; delete lv[k];
    await T.store.updateWorkshop(w.id, { levels: lv });
  }
  /** Pour un participant : niveaux ouverts au groupe qu'il n'a pas encore réussis (absence, retard). */
  function behindOf(w, sid, p) {
    if (!w?.levels) return 0;
    const last = p.steps.filter(t => w.levels["m:" + t]).sort((a, b) => w.levels["m:" + b] - w.levels["m:" + a])[0]; // le niveau du jour ne compte pas comme un retard
    return missionsOf(sid).filter(m => m.parcoursLabel === p.label && m.type !== last && w.levels[missionKey(m)] && !(m.status === "done" || m.completedAt)).length;
  }
  function renderUnlock() {
    const el = $("#unlockList"); if (!el) return;
    const w = active(); const rows = lockedByType(w);
    el.innerHTML = rows.length ? `<ul class="unlock-list">${rows.map(r => `<li><span>${C.icon(r.m.type)} <b>${esc(r.m.type === "custom" ? missionLabel(r.m) : C.label(r.m.type))}</b> <small>· verrouillée pour ${r.list.length} participant(s)</small></span>
        <button type="button" class="cyber-btn primary" data-open-key="${esc(r.k)}">🔓 Ouvrir pour le groupe</button></li>`).join("")}</ul>`
      : `<p class="muted">Aucune mission verrouillée dans ce groupe : tout ce qui est attribué est ouvert, en atelier comme à la maison.</p>`;
  }
  async function openKey(k) {
    const w = active(); if (!w) return;
    try { await openLevel(w, k); } catch (e) { toast(e.message, "bad"); }
  }
  function describeChoice() {
    const v = $("#missionTemplate").value || "";
    const [k, id] = v.split(":");
    let html = "";
    if (k === "p") html = `Parcours : ${C.parcours[id].steps.map(t => `${C.icon(t)} ${esc(C.missions[t].short)}`).join(" → ")}. Chaque mission se débloque quand la précédente est terminée.`;
    else if (k === "t") { const t = T.data.templates.find(x => x.id === id); html = t ? `${esc((t.instructions || "").slice(0, 140))}${t.questions?.length ? ` · ${t.questions.length} question(s)` : ""}` : ""; }
    else if (k === "m") html = `Fiche-mémo : ${esc((C.memos[id] || [])[0] || "")}`;
    $("#missionDescription").innerHTML = html;
  }
  function updateAssignAll() {
    const boxes = $$("#assignSeats input");
    const all = $("#assignAll");
    if (!all) return;
    all.checked = boxes.length > 0 && boxes.every(b => b.checked);
    all.indeterminate = boxes.some(b => b.checked) && !all.checked;
  }
  async function assign() {
    const w = active(); if (!w) return toast("Choisissez d'abord un groupe.", "bad");
    const seatIds = $$("#assignSeats input:checked").map(i => i.value);
    if (!seatIds.length) return toast("Cochez au moins un participant.", "bad");
    const [k, id] = $("#missionTemplate").value.split(":");
    const levelMode = $("#missionLevel").value;
    const where = $('input[name="assignWhere"]:checked')?.value || "class";
    const gate = { locked: where === "class", home: where === "home" };
    const list = [];
    seatIds.forEach(sid => {
      const s = w.seats.find(x => x.id === sid);
      const level = levelMode === "seat" ? (s.level || "beginner") : levelMode;
      const base = { workshopId: w.id, seatId: sid, teacherUid: w.teacherUid, level, ...gate };
      if (k === "m") list.push(AN.model.newMission({ ...base, type: id }));
      else if (k === "p") { const p = C.parcours[id]; const pid = uid().slice(0, 12); p.steps.forEach((t, i) => list.push(AN.model.newMission({ ...base, type: t, parcoursId: pid, parcoursLabel: p.label, order: i }))); }
      else if (k === "t") {
        const t = T.data.templates.find(x => x.id === id); if (!t) return;
        list.push(AN.model.newMission({ ...base, type: "custom", custom: { templateId: t.id, title: t.title, instructions: t.instructions, link: t.link || "", message: t.message || null, questions: t.questions || [] } }));
      }
    });
    try {
      await T.store.assignMissions(list);
      const label = k === "p" ? C.parcours[id].label : k === "t" ? T.data.templates.find(x => x.id === id)?.title : C.label(id);
      await Promise.all(seatIds.map(sid => T.store.sendMessage(w.id, sid, AN.model.newMessage({ workshopId: w.id, seatId: sid, teacherUid: w.teacherUid, from: "system", subject: "Nouvelle mission", text: `${gate.home ? "🏠 Une mission à faire à la maison vous attend" : gate.locked ? "Une nouvelle mission vous attend (nous la découvrirons ensemble en atelier)" : "Une nouvelle mission vous attend"} : ${label}.` }))));
      toast(`Mission attribuée à ${seatIds.length} participant${seatIds.length > 1 ? "s" : ""}.`, "good");
    } catch (e) { console.error(e); toast(e.message, "bad", 7000); }
  }

  /* ======================= CHAPITRES ======================= */
  function chapterStats(ch) {
    const w = active(); if (!w || !ch.parcours) return null;
    const p = C.parcours[ch.parcours];
    const seats = w.seats.filter(s => s.displayName);
    const per = seats.map(s => { const ms = missionsOf(s.id).filter(m => m.parcoursLabel === p.label); return { s, total: ms.length, done: ms.filter(m => m.status === "done").length }; }).filter(x => x.total);
    return { seats: seats.length, started: per.length, finished: per.filter(x => x.done === x.total).length, per };
  }
  function renderChapters() {
    const gpos = groupPos(active());
    $("#chapterList").innerHTML = AN.chapters.all.map(ch => {
      if (ch.soon) return `<article class="chapter-card soon"><div class="chapter-icon" aria-hidden="true">${ch.icon}</div><div><h3>${esc(ch.title)}</h3><p>${esc(ch.summary)}</p><span class="chip">Bientôt</span></div></article>`;
      const p = C.parcours[ch.parcours], st = chapterStats(ch);
      return `<article class="chapter-card" style="--ch:${ch.color}">
        <div class="chapter-icon" aria-hidden="true">${ch.icon}</div>
        <div class="chapter-main"><h3>${esc(ch.title)} <small>${esc(ch.duration || "")}</small></h3><p>${esc(ch.summary)}</p>
          <ol class="chapter-levels">${(() => { const w = active(), lv = w?.levels || {}; const last = p.steps.filter(t => lv["m:" + t]).sort((a, b) => lv["m:" + b] - lv["m:" + a])[0];
            return p.steps.map(t => { const k = "m:" + t, at = lv[k];
              const state = at ? `<span class="lv-state ${t === last ? "is-today" : ""}">${t === last ? "📍 niveau du groupe" : "✅ ouvert"} · ${new Date(at).toLocaleDateString("fr-FR")}<button type="button" class="chip-x" data-close-key="${k}" title="Refermer ce niveau pour le groupe" aria-label="Refermer ce niveau pour le groupe">✕</button></span>`
                : st?.started ? `<button type="button" class="mini-open" data-open-key="${k}" title="Tout le groupe fera ce niveau ; les absents le retrouveront à rattraper">🔓 Ouvrir pour le groupe</button>` : "";
              return `<li class="${at ? "is-open" : ""}">${C.icon(t)} ${esc(C.missions[t].short)} ${state}</li>`; }).join(""); })()}</ol>
          ${st ? `<div class="chapter-progress">${st.started ? `▸ ${st.started} / ${st.seats} participant(s) ont ce chapitre · ${st.finished} l'ont terminé${st.per.length ? `<div class="chapter-people">${st.per.map(x => { const b = behindOf(active(), x.s.id, p); return `<span class="chip ${x.done === x.total ? "done" : ""} ${b ? "behind" : ""}" title="${b ? `${b} niveau(x) ouvert(s) au groupe pas encore réussi(s)` : ""}">${esc(seatName(x.s))} ${x.done}/${x.total}${b ? ` · ⏪ ${b} à rattraper` : ""}</span>`; }).join("")}</div>` : ""}` : "Pas encore donné à ce groupe."}</div>` : ""}
          <div class="chapter-actions">
            ${(ch.lessons || [{ id: "", title: "Projeter la leçon", icon: "📽" }]).map((l, k) => `<button class="cyber-btn ${k ? "secondary" : "primary"} ${gpos.done[`${ch.id}:${l.id}`] ? "gm-done" : gpos.next?.key === `${ch.id}:${l.id}` ? "gm-isnext" : ""}" data-ch="lesson" data-id="${ch.id}" data-lesson="${l.id}" type="button" title="${gpos.done[`${ch.id}:${l.id}`] ? `Faite avec ce groupe le ${new Date(gpos.done[`${ch.id}:${l.id}`]).toLocaleDateString("fr-FR")}` : gpos.next?.key === `${ch.id}:${l.id}` ? "Prochaine séance de ce groupe" : ""}">${gpos.done[`${ch.id}:${l.id}`] ? "✅ " : gpos.next?.key === `${ch.id}:${l.id}` ? "📍 " : ""}${l.icon || "📽"} ${esc(l.title)}</button>`).join("")}
            ${(ch.demos || [{ type: ch.demo, label: "Niveau 1 ensemble" }]).map(d => `<button class="cyber-btn secondary" data-ch="demo" data-id="${ch.id}" data-type="${d.type}" type="button">👥 ${esc(d.label)}</button>`).join("")}
            <button class="cyber-btn secondary" data-ch="assign" data-id="${ch.id}" type="button">🚀 Donner au groupe</button>
          </div></div></article>`;
    }).join("");
  }
  async function assignChapter(id) {
    const ch = AN.chapters.get(id), w = active();
    if (!w) return toast("Choisissez d'abord un groupe.", "bad");
    const p = C.parcours[ch.parcours];
    const seats = w.seats.filter(s => s.displayName);
    if (!seats.length) return toast("Aucun participant n'est encore connecté dans ce groupe.", "bad");
    const already = new Set(seats.filter(s => missionsOf(s.id).some(m => m.parcoursLabel === p.label)).map(s => s.id));
    const targets = seats.filter(s => !already.has(s.id));
    if (!targets.length) return toast("Tous les participants ont déjà ce chapitre.", "info");
    const first = !p.steps.some(t => w.levels?.["m:" + t]);
    if (!(await confirmBox({ title: `Donner le chapitre « ${ch.title} » ?`, text: `${targets.length} participant(s) recevront les ${p.steps.length} niveaux.${first ? " Le niveau 1 s'ouvre tout de suite pour tout le groupe." : ""} Ensuite, c'est vous qui ouvrez chaque niveau « pour le groupe » (onglet Chapitres) : tout le monde fait le même, et ceux qui étaient absents retrouvent les niveaux manqués « à rattraper ». Un niveau commencé en atelier reste ouvert à la maison ; les autres restent verrouillés chez soi.${already.size ? ` (${already.size} participant(s) l'ont déjà.)` : ""}`, ok: "Donner le chapitre" }))) return;
    const list = [];
    targets.forEach(s => {
      const pid = uid().slice(0, 12);
      p.steps.forEach((t, i) => list.push(AN.model.newMission({ workshopId: w.id, seatId: s.id, teacherUid: w.teacherUid, level: s.level || "beginner", type: t, parcoursId: pid, parcoursLabel: p.label, order: i, locked: true })));
    });
    try {
      await T.store.assignMissions(list);
      await Promise.all(targets.map(s => T.store.sendMessage(w.id, s.id, AN.model.newMessage({ workshopId: w.id, seatId: s.id, teacherUid: w.teacherUid, from: "system", subject: "Nouveau chapitre", text: `Le chapitre « ${ch.title} » vous attend : ${p.steps.length} niveaux. Ouvrez « Mes missions » et commencez par le niveau 1.` }))));
      if (first) await openLevel(w, "m:" + p.steps[0], true);
      toast(`Chapitre donné à ${targets.length} participant(s).${first ? " Le niveau 1 est ouvert pour tout le groupe." : ""}`, "good", 6000);
      AN.lesson.close();
    } catch (e) { console.error(e); toast(e.message, "bad", 7000); }
  }
  /** Lance un jeu en direct dans la diapositive projetée (groupe actif). */
  function launchGame(gameId, el, done) {
    const w = active();
    if (!w) { toast("Choisissez d'abord le groupe actif (en haut de l'espace formateur).", "bad", 6000); return null; }
    if (!w.seats.some(s => s.displayName)) toast("Aucun participant connecté pour l'instant : ils pourront rejoindre en cours de jeu.", "info", 6000);
    return AN.live.host(gameId, el, { store: T.store, workshop: w, onEnd: done, players: () => (active()?.seats || []).filter(s => s.displayName && isOnline(s)).length });
  }
  function chapterAction(action, id, lesson, type) {
    if (action === "lesson") AN.lesson.open(id, { lesson, onDemo: (cid, t) => chapterAction("demo", cid, null, t), onAssign: assignChapter, onGame: launchGame, onSlide: trackSlide });
    else if (action === "demo") AN.lesson.demo(id, { type, onAssign: assignChapter });
    else if (action === "assign") assignChapter(id);
  }

  /* ======================= OÙ EN EST CHAQUE GROUPE =======================
     workshop.parcours = { done: { "email:s3": date }, current: "email:s4" (commencée), pinned: "wifi:s1" (choisie par le formateur) }
     Une séance est « faite » quand le formateur arrive à sa dernière diapositive avec ce groupe actif. */
  const allLessons = () => AN.chapters.all.filter(c => !c.soon).flatMap(c => (c.lessons || []).map((l, k) => ({ key: `${c.id}:${l.id}`, ch: c, l, k, n: (c.lessons || []).length })));
  const lessonName = x => `${x.ch.icon} ${x.ch.title} · ${x.l.title.replace(/^Séance (\d+)\s*:\s*/, "Séance $1 — ")}`;
  function groupPos(w) {
    const pr = w?.parcours || {}, done = pr.done || {}, list = allLessons(), find = k => list.find(x => x.key === k);
    const idx = k => list.findIndex(x => x.key === k);
    // dernière séance faite : la plus récente ; à date égale, la plus avancée dans le programme
    const lastKey = Object.keys(done).filter(k => idx(k) >= 0).sort((a, b) => (done[b] - done[a]) || (idx(b) - idx(a)))[0];
    const last = lastKey ? find(lastKey) : null;
    let next = null, why = "";
    if (pr.pinned && !done[pr.pinned] && find(pr.pinned)) { next = find(pr.pinned); why = "choisie par vous"; }
    if (!next && last) {
      next = list.find(x => x.ch.id === last.ch.id && !done[x.key]) || null; why = "suite du chapitre";
      if (!next) { // chapitre fini : le premier chapitre suivant pas encore fait (puis on reprend du début)
        const start = idx(last.key);
        next = list.slice(start + 1).find(x => !done[x.key]) || list.find(x => !done[x.key]) || null; why = "chapitre suivant";
      }
    }
    if (!next && !last) { next = list[0] || null; why = "pour commencer"; }
    const chDone = c => (c.lessons || []).filter(l => done[`${c.id}:${l.id}`]).length;
    return { done, last, lastAt: lastKey ? done[lastKey] : null, next, why, chDone };
  }
  async function saveParcours(w, patch) {
    const pr = { done: {}, ...(w.parcours || {}), ...patch };
    w.parcours = pr; // affichage immédiat
    renderProgress();
    try { await T.store.updateWorkshop(w.id, { parcours: pr }); } catch (e) { toast(e.message, "bad"); }
  }
  // appelé par la leçon projetée : une séance est « faite » quand on arrive à sa dernière diapositive
  function trackSlide(i, n, lessonId, chId) {
    const w = active(); if (!w || !lessonId) return;
    const key = `${chId}:${lessonId}`, pr = w.parcours || {};
    if (i === n - 1 && !(pr.done || {})[key]) {
      saveParcours(w, { done: { ...(pr.done || {}), [key]: Date.now() }, pinned: pr.pinned === key ? null : (pr.pinned || null) });
      toast(`✅ Séance notée comme faite avec « ${w.name} ». (Erreur ? Bouton « ✎ Corriger » en haut.)`, "good", 6000);
    }
  }
  function startLesson(wid, key) {
    if (wid && wid !== T.activeWid) { T.activeWid = wid; T.thread = null; T.gmEdit = false; render(); }
    const [chId, lessonId] = key.split(":");
    const w = active();
    if (w) startSession(w, true).catch(() => {});
    chapterAction("lesson", chId, lessonId);
  }
  const dateFr = t => new Date(t).toLocaleDateString("fr-FR");
  function markerHTML(w) {
    const g = groupPos(w);
    return `<div class="gm-main"><span class="gm-pin">📍</span>
        <div><small>Groupe « ${esc(w.name)} »</small>
          <p>${g.last ? `Dernière séance faite : <b>${esc(lessonName(g.last))}</b> <span class="muted">(le ${dateFr(g.lastAt)})</span>` : "Aucune séance faite pour l'instant."}</p>
          ${g.next ? `<p class="gm-next">➜ Prochaine : <b>${esc(lessonName(g.next))}</b> <span class="muted">(${esc(g.why)})</span></p>` : `<p class="gm-next">🎉 Toutes les séances sont faites !</p>`}</div></div>
      <div class="gm-actions">${g.next ? `<button type="button" class="cyber-btn primary" data-gm-start="${g.next.key}">▶ Démarrer cette séance</button>` : ""}
        <button type="button" class="cyber-btn secondary" data-gm-edit aria-expanded="${T.gmEdit ? "true" : "false"}">${T.gmEdit ? "✓ Fermer" : "✎ Corriger"}</button></div>
      ${T.gmEdit ? `<div class="gm-edit">
        <p class="gm-help">Cliquez sur la <b>dernière séance faite</b> par ce groupe : elle et les précédentes du chapitre passent en ✅. Recliquez sur une séance ✅ pour l'enlever. Le bouton 📍 choisit directement la prochaine séance.</p>
        ${AN.chapters.all.filter(c => !c.soon).map(c => `<div class="gm-ch"><b>${c.icon} ${esc(c.title)}</b><div class="gm-pills">${(c.lessons || []).map(l => { const k = `${c.id}:${l.id}`, d = g.done[k]; return `<span class="gm-pill ${d ? "done" : ""} ${g.next?.key === k ? "next" : ""}"><button type="button" data-gm-upto="${k}" title="${d ? "Faite le " + dateFr(d) + " — cliquer pour l'enlever" : "Le groupe a fait jusqu'à cette séance"}">${d ? "✅" : g.next?.key === k ? "📍" : "○"} ${esc(l.badge || l.title)}</button><button type="button" class="gm-pinbtn" data-gm-pin="${k}" title="En faire la prochaine séance">📍</button></span>`; }).join("")}</div></div>`).join("")}
      </div>` : ""}`;
  }
  function renderProgress() {
    const w = active(), box = $("#groupMarker");
    if (box) {
      if (!w) { box.classList.add("hidden"); box.innerHTML = ""; }
      else {
        box.classList.remove("hidden");
        const html = markerHTML(w);
        // on ne redessine que si quelque chose a changé : pas de saut de page à chaque rafraîchissement
        if (box.__html !== html) { const y = window.scrollY; box.innerHTML = html; box.__html = html; window.scrollTo(0, y); }
      }
    }
    const gp = $("#groupsProgress");
    if (gp) {
      const list = sortedGroups().filter(x => !x.archived);
      const html = list.length ? `<div class="gm-cards">${list.map(x => { const g = groupPos(x); return `<article class="gm-card ${x.id === T.activeWid ? "on" : ""}">
          <h3>${x.favorite ? "★ " : ""}${esc(x.name)}</h3>
          <div class="gm-bars">${AN.chapters.all.filter(c => !c.soon).map(c => { const n = (c.lessons || []).length, d = g.chDone(c); return `<span title="${esc(c.title)} : ${d} / ${n} séance(s)" class="${d === n && n ? "full" : d ? "part" : ""}">${c.icon}<i style="width:${n ? Math.round(100 * d / n) : 0}%"></i></span>`; }).join("")}</div>
          <p>${g.last ? `Dernière : ${esc(lessonName(g.last))} <span class="muted">· ${dateFr(g.lastAt)}</span>` : `<span class="muted">Pas encore de séance</span>`}</p>
          ${g.next ? `<p class="gm-next">➜ <b>${esc(lessonName(g.next))}</b></p><button type="button" class="cyber-btn primary" data-gm-start="${g.next.key}" data-gm-wid="${x.id}">▶ Démarrer avec ce groupe</button>` : `<p>🎉 Parcours terminé</p>`}
        </article>`; }).join("")}</div>` : `<p class="muted">Créez un groupe pour suivre sa progression.</p>`;
      if (gp.__html !== html) { gp.innerHTML = html; gp.__html = html; }
    }
  }
  async function progressClick(e) {
    const st = e.target.closest("[data-gm-start]");
    if (st) { e.preventDefault(); return startLesson(st.dataset.gmWid || T.activeWid, st.dataset.gmStart); }
    if (e.target.closest("[data-gm-edit]")) { e.preventDefault(); T.gmEdit = !T.gmEdit; return renderProgress(); }
    const w = active(); if (!w) return;
    const pin = e.target.closest("[data-gm-pin]");
    if (pin) { e.preventDefault(); await saveParcours(w, { pinned: pin.dataset.gmPin }); return toast("📍 Prochaine séance choisie pour ce groupe.", "good"); }
    const up = e.target.closest("[data-gm-upto]");
    if (up) {
      e.preventDefault();
      const k = up.dataset.gmUpto, [chId] = k.split(":"), ch = AN.chapters.get(chId);
      const done = { ...((w.parcours || {}).done || {}) };
      const keys = (ch.lessons || []).map(l => `${chId}:${l.id}`), pos = keys.indexOf(k);
      if (done[k]) keys.slice(pos).forEach(x => delete done[x]);           // enlever cette séance et les suivantes du chapitre
      else { const t = Date.now(); keys.slice(0, pos + 1).forEach((x, i) => { if (!done[x]) done[x] = t - (pos - i); }); } // jusqu'à celle-ci
      const pr = w.parcours || {};
      await saveParcours(w, { done, pinned: pr.pinned && done[pr.pinned] ? null : (pr.pinned || null) });
    }
  }

  /* ----- éditeur de missions personnalisées ----- */
  function renderTemplates() {
    $("#templateList").innerHTML = T.data.templates.length ? T.data.templates.sort((a, b) => b.createdAt - a.createdAt).map(t => `
      <div class="template-row"><div><strong>✏️ ${esc(t.title)}</strong><br><small>${esc((t.instructions || "").slice(0, 90))}${t.questions?.length ? ` · ${t.questions.length} question(s)` : ""}${t.message?.text ? " · message auto" : ""}</small></div>
      <div class="group-card-actions"><button class="icon-btn" data-tpl="edit" data-id="${t.id}">✎ Modifier</button><button class="icon-btn danger-action" data-tpl="delete" data-id="${t.id}">Supprimer</button></div></div>`).join("") : '<div class="empty-state">Aucune mission personnalisée. Créez la vôtre avec le bouton « + Nouvelle mission ».</div>';
  }
  function questionEditor(q = {}, i = 0) {
    const ch = q.choices || ["", "", ""];
    return `<fieldset class="q-edit"><legend>Question ${i + 1}</legend>
      <label>Question</label><input data-q="q" value="${esc(q.q || "")}" maxlength="200">
      ${[0, 1, 2].map(j => `<div class="q-choice"><input type="radio" name="ok${i}" value="${j}" ${(q.ok ?? 0) === j ? "checked" : ""} aria-label="Bonne réponse ${j + 1}"><input data-q="c${j}" value="${esc(ch[j] || "")}" placeholder="Réponse ${j + 1}${j === 0 ? " (cochez la bonne réponse à gauche)" : ""}" maxlength="140"></div>`).join("")}
      <label>Explication (affichée après la réponse)</label><input data-q="explain" value="${esc(q.explain || "")}" maxlength="240">
      <button type="button" class="icon-btn danger-action" data-q-remove>Retirer cette question</button></fieldset>`;
  }
  function openEditor(t = null) {
    T.editingTemplate = t ? t.id : null;
    $("#tplTitle").value = t?.title || "";
    $("#tplInstructions").value = t?.instructions || "";
    $("#tplLink").value = t?.link || "";
    $("#tplMsgSubject").value = t?.message?.subject || "";
    $("#tplMsgText").value = t?.message?.text || "";
    $("#tplQuestions").innerHTML = (t?.questions || []).map(questionEditor).join("");
    $("#tplEditor").classList.remove("hidden");
    $("#tplEditorTitle").textContent = t ? "Modifier la mission personnalisée" : "Nouvelle mission personnalisée";
    $("#tplTitle").focus();
  }
  async function saveTemplate() {
    const title = $("#tplTitle").value.trim(), instructions = $("#tplInstructions").value.trim();
    if (!title || !instructions) return toast("Un titre et une consigne sont nécessaires.", "bad");
    const link = $("#tplLink").value.trim();
    if (link && !/^https?:\/\//i.test(link)) return toast("Le lien doit commencer par https://", "bad");
    const questions = $$("#tplQuestions .q-edit").map((fs, i) => {
      const g = k => fs.querySelector(`[data-q="${k}"]`).value.trim();
      return { id: "c" + i + "_" + uid().slice(0, 6), q: g("q"), choices: [g("c0"), g("c1"), g("c2")].filter(Boolean), ok: Number(fs.querySelector(`input[type=radio]:checked`)?.value || 0), explain: g("explain") };
    }).filter(q => q.q && q.choices.length >= 2);
    questions.forEach(q => { if (q.ok >= q.choices.length) q.ok = 0; });
    const subject = $("#tplMsgSubject").value.trim(), text = $("#tplMsgText").value.trim();
    const t = { id: T.editingTemplate || uid(), teacherUid: T.teacher.uid, title: title.slice(0, 80), instructions: instructions.slice(0, 2000), link, message: text ? { subject: subject || "Message", text: text.slice(0, 2000) } : null, questions, createdAt: T.data.templates.find(x => x.id === T.editingTemplate)?.createdAt || Date.now() };
    try { await T.store.saveTemplate(t); toast("Mission personnalisée enregistrée.", "good"); $("#tplEditor").classList.add("hidden"); T.editingTemplate = null; }
    catch (e) { toast(e.message, "bad"); }
  }

  /* ======================= MESSAGERIE ======================= */
  function renderMessages() {
    const w = active();
    const list = $("#teacherConversations");
    if (!w) { list.innerHTML = ""; $("#teacherThread").innerHTML = '<div class="empty-state">Choisissez un groupe.</div>'; return; }
    const seats = w.seats.filter(s => s.displayName || messagesOf(s.id).length);
    if (T.thread && !w.seats.some(s => s.id === T.thread)) T.thread = null;
    list.innerHTML = `<button class="conversation-item ${T.thread === "__all" ? "active" : ""}" data-thread="__all"><strong>📣 Tout le groupe</strong><br><small>Message à tous les inscrits</small></button>`
      + (seats.length ? seats.map(s => { const u = unreadOf(s.id); const last = messagesOf(s.id).slice(-1)[0]; return `<button class="conversation-item ${T.thread === s.id ? "active" : ""}" data-thread="${s.id}"><strong>${esc(seatName(s))}</strong>${u ? `<span class="nav-badge on">${u}</span>` : ""}<br><small>${last ? esc(last.text.slice(0, 40)) : "Code " + esc(s.seatCode)}</small></button>`; }).join("") : '<div class="empty-state small">Aucun participant inscrit.</div>');
    const th = $("#teacherThread");
    if (!T.thread) { th.innerHTML = '<div class="empty-state">Choisissez une conversation.</div>'; th.dataset.thread = ""; return; }
    const ms = T.thread === "__all" ? [] : messagesOf(T.thread);
    const who = m => m.from === "teacher" ? "Vous" : m.from === "system" ? "Simulateur" : esc(seatName(w.seats.find(s => s.id === T.thread) || {}));
    const msgsHTML = T.thread === "__all" ? '<div class="empty-state small">Le message sera envoyé à chaque participant inscrit du groupe.</div>' : ms.length ? ms.map(m => `<div class="bubble ${m.from === "teacher" ? "me" : "them"} ${m.from === "system" ? "auto" : ""}"><div class="bubble-meta">${who(m)} · ${timeAgo(m.createdAt)}</div><strong>${esc(m.subject || "Message")}</strong><br>${esc(m.text).replace(/\n/g, "<br>")}</div>`).join("") : '<div class="empty-state small">Aucun message.</div>';
    const unread = ms.filter(m => m.from === "student" && !m.readByTeacher).map(m => m.id);
    if (unread.length) T.store.markRead(w.id, T.thread, unread, "teacher").catch(() => {});
    if (th.dataset.thread === T.thread && th.querySelector(".thread-compose")) {
      // même conversation : on ne touche pas à la zone de saisie (brouillon et curseur conservés)
      const tm = th.querySelector(".thread-messages"); tm.innerHTML = msgsHTML; tm.scrollTop = tm.scrollHeight;
      if (!th.querySelector(".quick-replies").contains(document.activeElement)) th.querySelector(".quick-replies").innerHTML = qrPicker();
      return;
    }
    th.dataset.thread = T.thread;
    th.innerHTML = `<div class="thread-messages">${msgsHTML}</div>
      <div class="thread-compose"><div class="quick-replies">${qrPicker()}</div>
      <label class="sr-only" for="teacherReplyText">Votre message</label><textarea id="teacherReplyText" rows="3" placeholder="Écrire une réponse… (Ctrl + Entrée pour envoyer)"></textarea>
      <button class="cyber-btn primary" id="sendTeacherReply">Envoyer</button></div>`;
    const tm = th.querySelector(".thread-messages"); tm.scrollTop = tm.scrollHeight;
  }
  async function sendReply() {
    const w = active(); const ta = $("#teacherReplyText"); const text = ta.value.trim();
    if (!w || !text || !T.thread) return;
    const targets = T.thread === "__all" ? w.seats.filter(s => s.displayName).map(s => s.id) : [T.thread];
    if (!targets.length) return toast("Aucun participant inscrit dans ce groupe.", "bad");
    const cat = T.qrPicked ? AN.quickReplies.category(T.qrPicked) : null;
    const subject = cat && !["formateur", "perso"].includes(cat.id) ? cat.subject : (T.thread === "__all" ? "Message du formateur (à tout le groupe)" : "Message du formateur");
    ta.value = ""; T.qrPicked = null;
    try {
      await Promise.all(targets.map(sid => T.store.sendMessage(w.id, sid, AN.model.newMessage({ workshopId: w.id, seatId: sid, teacherUid: w.teacherUid, from: "teacher", subject, text }))));
      if (T.thread === "__all") toast(`Message envoyé à ${targets.length} participant(s).`, "good");
    } catch (e) { ta.value = text; toast(e.message, "bad"); }
  }

  /* ======================= STATISTIQUES ======================= */
  function renderStats() {
    const w = active();
    const scope = $("#statsScope").value;
    const ws = scope === "all" ? groups() : w ? [w] : [];
    const seats = ws.flatMap(g => g.seats.filter(s => s.displayName).map(s => ({ ...s, wname: g.name })));
    const ids = new Set(seats.map(s => s.id));
    const ms = T.data.missions.filter(m => ids.has(m.seatId));
    const done = ms.filter(m => m.status === "done");
    const scored = done.filter(m => m.score?.total);
    const avgQuiz = scored.length ? Math.round(scored.reduce((a, m) => a + m.score.score / m.score.total, 0) / scored.length * 100) : 0;
    const progress = seats.map(s => seatProgress(s.id));
    const set = (id, v) => { $("#" + id).textContent = v; };
    set("statProgress", (progress.length ? Math.round(progress.reduce((a, p) => a + p.p, 0) / progress.length) : 0) + "%");
    set("statCompleted", pct(done.length, ms.length) + "%");
    set("statQuiz", avgQuiz + "%");
    set("statAttention", progress.filter(p => p.total && p.p < 50).length);

    $("#statsParticipants").innerHTML = seats.length ? seats.map(s => { const p = seatProgress(s.id); return `<div class="stats-participant-row"><div class="who"><strong>${esc(s.displayName)}</strong><small>${esc(s.wname)} · ${p.done}/${p.total} missions</small></div><div class="progress-track"><span style="width:${p.p}%"></span></div><div class="stats-percent">${p.p}%</div></div>`; }).join("") : '<div class="stats-empty">Aucune statistique pour le moment.</div>';

    const byType = {};
    ms.forEach(m => { const b = (byType[m.type] ||= { n: 0, done: 0, sc: 0, st: 0 }); b.n++; if (m.status === "done") b.done++; if (m.score?.total) { b.sc += m.score.score; b.st += m.score.total; } });
    const rows = Object.entries(byType).sort((a, b) => b[1].n - a[1].n);
    $("#statsMissions").innerHTML = rows.length ? `<table class="cyber-table"><thead><tr><th>Mission</th><th>Attribuées</th><th>Terminées</th><th>Réussite quiz</th></tr></thead><tbody>${rows.map(([t, b]) => `<tr><td>${C.icon(t)} ${esc(C.missions[t]?.short || t)}</td><td>${b.n}</td><td>${pct(b.done, b.n)}%</td><td>${b.st ? pct(b.sc, b.st) + "%" : "—"}</td></tr>`).join("")}</tbody></table>` : '<div class="stats-empty">Aucune mission attribuée.</div>';
  }
  function exportCsv() {
    const rows = [["Groupe", "Code groupe", "Participant (pseudo)", "Niveau", "Mission", "Niveau mission", "Statut", "Score quiz", "Terminée le"]];
    groups().forEach(w => w.seats.filter(s => s.displayName).forEach(s => {
      const ms = missionsOf(s.id);
      if (!ms.length) rows.push([w.name, w.code, s.displayName, levelName(s.level), "", "", "", "", ""]);
      ms.forEach(m => rows.push([w.name, w.code, s.displayName, levelName(s.level), missionLabel(m), levelName(m.level), m.status === "done" ? "terminée" : m.status === "in_progress" ? "en cours" : "à faire", m.score?.total ? `${m.score.score}/${m.score.total}` : "", m.completedAt ? new Date(m.completedAt).toLocaleDateString("fr-FR") : ""]));
    }));
    const csv = "﻿" + rows.map(r => r.map(c => `"${String(c).replace(/"/g, '""')}"`).join(";")).join("\r\n");
    AN.util.downloadBlob(`bilan_atelier_${new Date().toISOString().slice(0, 10)}.csv`, new Blob([csv], { type: "text/csv;charset=utf-8" }));
  }

  /* ======================= SUIVI DES COMPÉTENCES (AN.learning) =======================
     Indicateurs retenus d'après le dossier pédagogique : réussite sans aide, réussite différée (≥ 7 j),
     transfert sur une autre mission, trajectoire de l'aide, étapes bloquantes, patinage, calibration.
     Jamais le temps passé, la vitesse ou le nombre de clics. */
  const LG_TONE = { 0: "none", 3: "aided", 4: "auto", 5: "auto", 6: "solid", 7: "solid", 8: "real" };
  function lgParticipants() {
    const out = [];
    groups().forEach(w => w.seats.filter(s => s.displayName).forEach(s => out.push({ id: s.id, name: s.displayName, wid: w.id, w, seat: s, group: w.name })));
    return out;
  }
  function lgSignals(prof) {
    const sig = [];
    prof.forEach(p => {
      const d = AN.learning.decide(p);
      if (p.last?.spin) sig.push({ k: "spin", p, txt: `Blocage répété sur « ${p.sk.label} » au dernier essai` });
      if (p.reviewWeak) sig.push({ k: "low", p, txt: `Révision express ratée sur « ${p.sk.label} » (${p.lastRev.s}/${p.lastRev.t}) : la compétence s'efface` });
      else if (d?.kind === "simplify" && !p.last?.spin) sig.push({ k: "low", p, txt: `Réussite faible sur « ${p.sk.label} »` });
      if (p.calib === "under") sig.push({ k: "under", p, txt: `Réussit seul(e) « ${p.sk.label} » mais ne s'en sent pas capable : à rassurer` });
      if (p.calib === "over") sig.push({ k: "over", p, txt: `Se dit autonome sur « ${p.sk.label} », réussite encore fragile : proposer une vérification` });
      if (p.due) sig.push({ k: "due", p, txt: `Rappel espacé à faire : « ${p.sk.label} »` });
    });
    return sig;
  }
  function renderAnalytics() {
    const L = AN.learning;
    const people = lgParticipants();
    const sel = $("#analyticsParticipant");
    const selected = sel.value;
    sel.innerHTML = people.length
      ? `<option value="">Tout le groupe — qui regarder en priorité ?</option>` + people.map(p => `<option value="${p.id}">${esc(p.name)} (${esc(p.group)})</option>`).join("")
      : `<option value="">Aucun participant</option>`;
    if (selected && people.some(p => p.id === selected)) sel.value = selected;
    $("#lgLegend").innerHTML = `<ol class="lg-stages">${[3, 4, 5, 6, 7, 8].map(k => `<li class="t-${LG_TONE[k]}"><b>${esc(L.STAGES[k].short)}</b></li>`).join("")}</ol>
      <p><b>Avec aide</b> = au moins un indice 💡 demandé, ou le formateur appelé pendant l'essai (pour les essais faits avant le 29/11/2026 : niveau Débutant, où l'astuce était toujours affichée). <b>Réussi</b> = au moins 70 % des critères réussis du premier coup (14/20).
      <b>Retenu</b> = réussi sans aide au moins 7 jours après une réussite précédente. <b>Réutilisé</b> = réussi sans aide sur au moins 2 missions différentes de la compétence.
      <b>Autonomie réelle</b> : vous seul pouvez la valider, après l'avoir observée sur une vraie démarche.</p>
      <p><b>Règles de suggestion</b> (dossier, section 9) : blocage ou réussite faible → <i>simplifier</i> ; réussi seulement avec aide → <i>retirer l'aide</i> (niveau Intermédiaire) ; 1 réussite sans aide → <i>répéter</i> ; plusieurs réussites → <i>vérifier à 7 jours</i> ; retenu → <i>autre situation</i> (transfert proche). Rappels espacés : 3 j, puis 7, 14, 30 j selon la solidité.</p>
      <p><b>États</b> (6 derniers essais notés) : <b>🔴 En difficulté</b> = réussite moyenne sous 10/20, ou 2 blocages répétés ou plus · <b>🌟 Très à l'aise</b> = au moins 17/20 en moyenne, au moins 60 % réussis sans aide, sans blocage, et au moins 1 compétence retenue (ou 3 réussies seul) · <b>🟢 Progresse bien</b> = au moins 14/20, au moins 30 % sans aide, sans blocage ni révision ratée · <b>🟠 À accompagner</b> = les autres cas · <b>⚪</b> = moins de 2 essais notés. Le temps passé n'entre jamais dans le calcul.</p>
      <h4>Les estimations (2e dossier : modèles d'apprentissage adaptatif)</h4>
      <p><b>« A appris le geste »</b> — maîtrise estimée par <i>Bayesian Knowledge Tracing</i> (modèle validé depuis 1995), version à crédit partiel : une réussite seule compte 1, avec indice 0,6, avec le formateur 0,2, un échec 0. Deux réussites seules d'affilée → ≈ 97 % ; une seule → ≈ 71 % : c'est ainsi qu'on distingue une réussite ponctuelle d'un apprentissage. Paramètres fixes (ceux de l'exemple du dossier) : nos effectifs sont trop petits pour les estimer sans risque. Souris et clavier : un faux clic pèse moins (étourderie 0,20 au lieu de 0,10).</p>
      <p><b>« S'en souvient aujourd'hui »</b> — mémoire estimée par une courbe d'oubli en loi de puissance (bien établie) avec l'algorithme <i>FSRS</i> (poids par défaut). FSRS a été mis au point sur des cartes de révision, pas sur des gestes informatiques : c'est une <b>piste prometteuse</b>, pas une certitude. Seul le 1er essai d'une journée compte comme rappel (refaire dans la foulée aide à corriger, pas à retenir). Les révisions express comptent aussi.</p>
      <p><b>Prérequis</b> — une carte dessinée à partir des référentiels (avis d'expert) : ${Object.entries(AN.knowledge.PREREQ).filter(([, v]) => v.length).map(([k, v]) => `${L.skill(k).icon} ← ${v.map(x => L.skill(x).icon).join(" ")}`).join(" · ")}. Elle sert seulement quand quelqu'un bloque : si une base est fragile, l'application propose de la revoir d'abord. Le dossier rappelle qu'un parcours dans un ordre imposé ne permet pas de prouver ces liens par les données : fiez-vous à votre observation.</p>
      <p><b>Erreurs récurrentes</b> — le même point manqué sur au moins 2 essais (comptées depuis le 29/11/2026). <b>Patinage</b> — 4 essais ou plus sans réussite : on arrête la boucle. <b>Évitement de l'aide</b> — 2 échecs de suite sans ouvrir d'indice. Ces seuils sont des choix d'ingénierie, pas des normes.</p>
      <p><b>Vous gardez la main</b> : « ✋ Écarter 7 jours » retire une suggestion (pour le participant aussi) ; le <b>rythme des rappels</b> du groupe se règle en haut ; l'autonomie réelle reste votre décision. Rien n'est jamais classé : les tableaux sont dans l'ordre alphabétique.</p>
      <p class="muted">Les mesures portent sur les simulations de l'application. Elles ne remplacent pas votre observation, et un seul essai ne dit pas tout.</p>`;
    const rs = $("#lgRetention"); if (rs) { const w = active(); rs.disabled = !w; rs.value = String(w?.retention || 0.9); }

    // Vue groupe : préparer le prochain atelier, état de chacun, tableau détaillé
    const rows = people.map(pp => {
      const ms = missionsOf(pp.id);
      const ov = L.overview(ms, pp.seat, Date.now(), pp.w);
      return { pp, ms, ov, prof: ov.prof, sig: lgSignals(ov.prof) };
    });
    $("#lgGroup").innerHTML = rows.length ? lgNextWorkshop(rows) + lgStatusBoard(rows) + lgGroupTable(rows)
      + `<details class="lg-matrix-wrap"><summary>Stade par compétence, pour tout le groupe</summary>${lgMatrix(rows)}</details>`
      : `<p class="muted">Aucun participant pour le moment.</p>`;

    const p = people.find(x => x.id === sel.value);
    if (!p) { $("#analyticsContent").classList.add("hidden"); $("#analyticsNotAvailable").classList.remove("hidden"); $("#analyticsNotAvailable").textContent = "Choisissez un participant pour voir son suivi détaillé."; return; }
    const missions = missionsOf(p.id);
    const prof = L.profileFor(missions, p.seat, p.w);
    $("#analyticsNotAvailable").classList.add("hidden");
    const box = $("#analyticsContent"); box.classList.remove("hidden");
    if (!prof.some(x => x.att.length)) { box.innerHTML = `<p class="muted">${esc(p.name)} n'a encore terminé aucune mission notée. Le suivi apparaîtra après la première.</p>`; return; }

    const ov = L.overview(missions, p.seat, Date.now(), p.w);
    const attempts = prof.flatMap(x => x.att);
    const helpN = attempts.filter(a => a.help > 0).length, spinN = attempts.filter(a => a.spin > 0).length;
    const autoTraj = attempts.slice(-6).map(a => a.aided ? "avec aide" : "seul(e)").join(" → ");
    const confs = attempts.filter(a => a.conf != null);
    box.innerHTML = `
      <div class="lg-fhead"><h3>${esc(p.name)} <small>${esc(p.group)} · niveau ${esc(levelName(p.seat.level || "beginner"))}</small></h3>
        <button type="button" class="cyber-btn secondary lg-cycle-btn" data-lg-cycle="${p.id}">📜 Bilan de fin de cycle</button>
        <p class="lg-status st-${ov.status}">${L.STATUS[ov.status].icon} <b>${esc(L.STATUS[ov.status].label)}</b> — ${esc(ov.why.join(" · "))}<br><small>${esc(L.STATUS[ov.status].hint)}</small></p>
        <div class="lg-kpis">
          <span><b>${prof.filter(x => x.stage >= 4).length}</b> compétence(s) réussie(s) sans aide</span>
          <span><b>${prof.filter(x => x.stage >= 6).length}</b> retenue(s) dans le temps</span>
          <span><b>${attempts.length}</b> essai(s) noté(s)</span>
          <span><b>${helpN}</b> essai(s) avec appel au formateur</span>
          <span><b>${spinN}</b> essai(s) avec blocage répété</span>
          <span><b>${ov.m.home}</b> essai(s) à la maison${ov.m.home ? `, dont <b>${ov.m.homeAuto}</b> réussi(s) sans aide` : ""}</span>
        </div>
        ${ov.m.homeGrow.length ? `<p class="lg-grow">🏠✨ Réussit maintenant <b>seul(e) à la maison</b> ce qui demandait de l'aide en atelier : ${ov.m.homeGrow.map(sk => `${sk.icon} ${esc(sk.label)}`).join(", ")}. Beau signe d'autonomie.</p>` : ""}
        ${attempts.length >= 2 ? `<p class="muted">Trajectoire de l'aide (derniers essais) : ${esc(autoTraj)}</p>` : ""}
        ${confs.length ? `<p class="muted">Confiance déclarée en fin de mission : ${confs.slice(-4).map(a => ["« pas encore »", "« avec un mémo »", "« oui, seul(e) »"][a.conf]).join(", ")}</p>` : ""}
      </div>
      <table class="cyber-table lg-table"><thead><tr><th>Compétence</th><th>Stade</th><th title="Estimations calculées par l'application à partir des essais : jamais une certitude">Estimations</th><th>Ce qui coince</th><th>Suggestion</th><th></th></tr></thead><tbody>
      ${prof.sort((a, b) => b.stage - a.stage).map(x => {
        const d = L.decide(x);
        const sug = x.skipped ? `<span class="muted">Suggestion écartée par vous jusqu'au ${dateFR(p.seat.lgSkip[x.sk.id])}.</span>`
          : d ? `<span class="lg-kind k-${d.kind}">${esc(L.KIND[d.kind] || d.kind)}</span> ${esc(d.pro)}${lgWhy(x, d, p)}` : `<span class="muted">—</span>`;
        const assignType = d?.assignType || (d?.kind === "transfer" ? d.type : d?.kind === "fade" ? d.type : null);
        const assignLvl = d?.kind === "fade" ? "intermediate" : (p.seat.level || "beginner");
        const already = assignType && missions.some(m => m.type === assignType && (d.kind !== "fade" || m.level !== "beginner"));
        return `<tr>
          <td>${x.sk.icon} <b>${esc(x.sk.label)}</b>${x.sk.ref ? `<br><small class="muted">CRCN ${esc(x.sk.ref)}</small>` : ""}</td>
          <td><span class="lg-stage t-${LG_TONE[x.stage]}">${esc(L.STAGES[x.stage].short)}</span>${x.next && x.stage < 8 ? `<br><small class="${x.due ? "lg-due" : "muted"}">Rappel ${x.due ? "à faire" : "le " + new Date(x.next).toLocaleDateString("fr-FR")}</small>` : ""}${x.atRisk ? `<br><small class="lg-risk">⚠ risque d'oubli d'ici 7 j</small>` : ""}</td>
          <td>${lgEstim(x)}</td>
          <td>${x.recurring.length || x.missed.length ? `<ul class="lg-miss">${x.recurring.slice(0, 2).map(i => `<li><b>revient ×${i.n}</b> ${esc(i.label)}</li>`).join("")}${x.missed.filter(i => !x.recurring.some(r => r.label === i.label)).slice(0, 3 - Math.min(2, x.recurring.length)).map(i => `<li>${esc(i.label)}</li>`).join("")}</ul>` : `<span class="muted">—</span>`}</td>
          <td>${sug}</td>
          <td class="lg-actions">
            ${assignType && !already ? `<button type="button" class="cyber-btn secondary" data-lg-assign="${p.id}" data-type="${assignType}" data-level="${assignLvl}">＋ Attribuer ${esc(AN.catalog.missions[assignType]?.short || assignType)}${d.kind === "fade" ? " (Intermédiaire)" : ""}</button>` : ""}
            ${d || x.skipped ? `<button type="button" class="cyber-btn ghost" data-lg-skip="${p.id}" data-skill="${x.sk.id}" title="${x.skipped ? "Rétablir la suggestion" : "Ne plus proposer cette suggestion pendant 7 jours (ni au participant, ni dans les conseils maison)"}">${x.skipped ? "↺ Rétablir la suggestion" : "✋ Écarter 7 jours"}</button>` : ""}
            <button type="button" class="cyber-btn ${x.stage === 8 ? "primary" : "secondary"}" data-lg-real="${p.id}" data-skill="${x.sk.id}">${x.stage === 8 ? "✓ Autonomie réelle validée" : "Valider l'autonomie réelle"}</button>
          </td></tr>`;
      }).join("")}</tbody></table>
      ${lgHistory(prof)}`;
  }
  const pct20 = x => (x == null ? "—" : `${Math.round(x * 20)}/20`);
  const pctN = x => (x == null ? "—" : `${Math.round(x * 100)} %`);
  const dateFR = t => (t ? new Date(t).toLocaleDateString("fr-FR", { day: "2-digit", month: "2-digit" }) : "—");
  /* estimations (jamais des certitudes) : maîtrise BKT, mémoire FSRS, nombre d'essais */
  function lgEstim(x) {
    const K = AN.knowledge;
    if (x.stage === 8) return `<small>Validée par vous</small>`;
    if (x.pL == null) return `<span class="muted">—</span>`;
    const bar = v => `<span class="lg-meter"><i style="width:${Math.round(v * 100)}%"></i></span>`;
    return `<div class="lg-est"><small>A appris le geste</small>${bar(x.pL)}<small>≈ ${Math.round(x.pL * 100)} % · ${K.certainty(x.att.length)}</small>
      ${x.mem ? `<small>S'en souvient aujourd'hui</small>${bar(x.mem.rNow)}<small>≈ ${Math.round(x.mem.rNow * 100)} % · dans 7 j ≈ ${Math.round(x.mem.r7 * 100)} %</small>` : ""}</div>`;
  }
  /* « Pourquoi cette suggestion ? » : les faits observés, la règle appliquée, son niveau de preuve */
  function lgWhy(x, d, p) {
    const K = AN.knowledge;
    const proof = { prereq: "Avis d'expert (graphe de prérequis que vous pouvez contester) : à confirmer en séance.", simplify: "Règle solide : simplifier quand la réussite est faible ou en cas de blocage (dossier 1, section 9).", fade: "Méthode solide : estompage progressif des aides (Renkl ; Kalyuga).", repeat: "Méthode solide : une réussite ponctuelle ne prouve pas l'acquis ; répéter de façon espacée.", recall: "Méthode solide : récupération espacée (Dunlosky ; Cepeda). La date exacte (FSRS) est une estimation.", transfer: "Piste raisonnable : transfert proche vers une situation voisine (Barnett & Ceci).", real: "Décision du médiateur : l'application ne valide jamais l'autonomie réelle." }[d.kind] || "";
    const prereq = x.prereqs?.length ? `Prérequis (avis d'expert) : ${x.prereqs.map(q => `${q.sk.icon} ${esc(q.sk.label)} — ${q.stage === 8 ? "validé" : q.pL == null ? "pas encore pratiqué" : `≈ ${Math.round(q.pL * 100)} %`}`).join(" · ")}` : "";
    const trace = x.km?.trace?.length ? `Évolution de la maîtrise estimée, essai après essai : ${x.km.trace.map(v => Math.round(v * 100) + " %").join(" → ")}` : "";
    return `<details class="lg-why"><summary>Pourquoi ?</summary><ul>
      ${(d.why || []).filter(Boolean).map(w => `<li>${esc(w)}</li>`).join("")}
      ${trace ? `<li>${trace}</li>` : ""}
      ${x.mem ? `<li>Prochain rappel calculé : ${new Date(x.next).toLocaleDateString("fr-FR")} (intervalle ${x.mem.ivl} j, rythme du groupe : ${RET_LABEL(p?.w?.retention)})</li>` : ""}
      ${x.hp?.avoid ? "<li>Échecs récents sans ouvrir d'indice (évitement de l'aide).</li>" : ""}
      ${x.hp?.lean ? "<li>Les dernières réussites s'appuient sur l'astuce.</li>" : ""}
      ${prereq ? `<li>${prereq}</li>` : ""}
      <li class="muted">${esc(proof)}</li>
      <li class="muted">Ce sont des estimations : vous pouvez écarter la suggestion, en choisir une autre ou valider vous-même.</li></ul></details>`;
  }
  const RET_LABEL = r => ({ 0.85: "léger", 0.9: "normal", 0.95: "soutenu" }[r || 0.9] || "normal");
  function lgNextWorkshop(rows) {
    const L = AN.learning;
    const hard = rows.filter(r => r.ov.status === "hard");
    const ready = [], reassure = [], due = [];
    rows.forEach(r => r.prof.forEach(x => {
      const d = L.decide(x);
      if (d && (d.kind === "fade" || d.kind === "transfer") && d.type) {
        const lvl = d.kind === "fade" ? "intermediate" : (r.pp.seat.level || "beginner");
        const already = r.ms.some(m => m.type === d.type && (d.kind !== "fade" || m.level !== "beginner"));
        if (!already) ready.push({ r, x, d, lvl });
      }
      if (x.calib === "under") reassure.push({ r, x });
      if (x.due) due.push({ r, x });
    }));
    const hardHTML = hard.length ? `<ul class="lg-list">${hard.map(r => {
      const x = r.prof.find(y => ["prereq", "simplify"].includes(L.decide(y)?.kind));
      return `<li><button type="button" class="link-btn" data-lg-open="${r.pp.id}">${esc(r.pp.name)}</button> — ${esc(r.ov.why[0] || "")}${x ? ` · revoir <b>${esc(x.sk.label)}</b> à ses côtés` : ""}</li>`;
    }).join("")}</ul>` : `<p class="muted">Personne en difficulté repérée.</p>`;
    const readyHTML = ready.length ? `<ul class="lg-list">${ready.map((y, i) => `<li><label><input type="checkbox" data-lg-pick="${i}" checked>
        <b>${esc(y.r.pp.name)}</b> : ${esc(AN.catalog.label(y.d.type))} ${y.d.kind === "fade" ? "<small>(niveau Intermédiaire : sans l'astuce)</small>" : "<small>(autre situation)</small>"}</label></li>`).join("")}</ul>
        <button type="button" class="cyber-btn primary" data-lg-bulk>＋ Attribuer la sélection</button>` : `<p class="muted">Aucune nouvelle mission à proposer pour l'instant.</p>`;
    lgNextWorkshop.ready = ready;
    // erreurs qui reviennent chez PLUSIEURS participants : à réexpliquer à tout le groupe (sans nommer personne)
    const gErr = {};
    rows.forEach(r => { const seen = new Set(); r.prof.forEach(x => (x.recurring || []).forEach(e => { if (seen.has(e.label)) return; seen.add(e.label); (gErr[e.label] ||= { ...e, people: 0, sk: x.sk }).people++; })); });
    const groupErr = Object.values(gErr).filter(e => e.people >= 2).sort((a, b) => b.people - a.people).slice(0, 4);
    // compétences qui risquent de s'effacer d'ici une semaine (mémoire estimée < 80 %)
    const risk = {};
    rows.forEach(r => r.prof.filter(x => x.atRisk && !x.skipped).forEach(x => { (risk[x.sk.id] ||= { sk: x.sk, n: 0 }).n++; }));
    const riskL = Object.values(risk).sort((a, b) => b.n - a.n).slice(0, 4);
    return `<section class="lg-next"><h3>🗓 Préparer le prochain atelier</h3><div class="lg-next-grid">
      <div class="lg-col c-hard"><h4>🔴 À reprendre à côté de vous</h4>${hardHTML}</div>
      <div class="lg-col c-ready"><h4>➡️ Prêts pour l'étape suivante</h4>${readyHTML}</div>
      <div class="lg-col c-group"><h4>👥 À réexpliquer à tout le groupe</h4>${groupErr.length ? `<ul class="lg-list">${groupErr.map(e => `<li>${e.sk.icon} <b>${esc(e.label)}</b> <small>— revient chez ${e.people} participants</small>${e.why ? `<br><small class="muted">${esc(e.why)}</small>` : ""}</li>`).join("")}</ul>` : `<p class="muted">Pas d'erreur commune à plusieurs personnes pour l'instant.</p>`}
        ${riskL.length ? `<h4 style="margin-top:10px">⏳ Risque d'oubli d'ici une semaine</h4><ul class="lg-list">${riskL.map(k => `<li>${k.sk.icon} ${esc(k.sk.label)} <small>— ${k.n} participant(s)</small></li>`).join("")}</ul><p class="muted"><small>Estimation (courbe d'oubli) : un petit rappel en début d'atelier suffit.</small></p>` : ""}</div>
      <div class="lg-col c-home"><h4>🏠 Pour s'entraîner à la maison</h4>
        <p>Envoyer à chaque participant, dans sa messagerie, ses conseils personnels : quelle mission refaire, sans indice ou de mémoire, et sa révision express.</p>
        <button type="button" class="cyber-btn secondary" data-lg-homeadvice>✉️ Envoyer à chacun ses conseils pour la maison</button></div>
      <div class="lg-col c-calm"><h4>🔁 Rappels et confiance</h4>
        ${due.length ? `<p><b>${due.length}</b> rappel(s) à faire : la révision express leur est proposée dans leur espace.</p><ul class="lg-list">${due.slice(0, 6).map(y => `<li>${esc(y.r.pp.name)} — ${esc(y.x.sk.label)}</li>`).join("")}</ul>` : `<p class="muted">Aucun rappel en retard.</p>`}
        ${reassure.length ? `<p><b>À rassurer</b> (réussissent seuls mais ne s'en sentent pas capables) :</p><ul class="lg-list">${reassure.map(y => `<li>${esc(y.r.pp.name)} — ${esc(y.x.sk.label)}</li>`).join("")}</ul>` : ""}
      </div></div></section>`;
  }
  function lgStatusBoard(rows) {
    const L = AN.learning;
    const order = ["hard", "support", "good", "great", "new"];
    return `<section class="lg-board"><h3>Où en est chacun ?</h3><div class="lg-board-grid">${order.map(k => {
      const rs = rows.filter(r => r.ov.status === k);
      return `<div class="lg-bcol st-${k}"><h4>${L.STATUS[k].icon} ${esc(L.STATUS[k].label)} <span>${rs.length}</span></h4>
        ${rs.map(r => `<button type="button" class="lg-chip" data-lg-open="${r.pp.id}"><b>${esc(r.pp.name)}</b><small>${esc(r.ov.why.slice(0, 2).join(" · "))}</small></button>`).join("") || `<p class="muted">—</p>`}</div>`;
    }).join("")}</div><p class="muted">Repère calculé sur les 6 derniers essais notés et les compétences (règles dans « Comment lire ce suivi ? »). Ce n'est qu'un repère : votre regard décide.</p></section>`;
  }
  function lgGroupTable(rows) {
    const L = AN.learning;
    // ordre alphabétique : on ne classe jamais les participants selon leurs résultats
    const sorted = rows.slice().sort((a, b) => a.pp.name.localeCompare(b.pp.name, "fr"));
    return `<section class="lg-gtable"><h3>Tableau détaillé du groupe</h3><div class="lg-matrix"><table class="cyber-table"><thead><tr>
      <th>Participant</th><th>État</th><th title="Missions terminées / attribuées">Missions</th><th title="Moyenne au premier essai, 6 derniers essais">Réussite récente</th>
      <th title="Part des derniers essais réussis sans indice ni appel">Sans aide</th><th title="Indices demandés par essai (derniers essais)">Indices / essai</th>
      <th>Appels formateur</th><th title="Derniers essais avec blocage répété">Blocages</th><th title="Compétences réussies sans aide / retenues dans le temps">Compétences seul(e) / retenues</th>
      <th title="Évolution entre la 1re et la 2e moitié des essais">Tendance</th><th title="Essais faits à la maison (dont réussis sans aide)">🏠 Maison</th><th>Dernier essai</th></tr></thead><tbody>
      ${sorted.map(r => { const m = r.ov.m; return `<tr><td><button type="button" class="link-btn" data-lg-open="${r.pp.id}">${esc(r.pp.name)}</button></td>
        <td>${L.STATUS[r.ov.status].icon} ${esc(L.STATUS[r.ov.status].label)}</td><td>${m.done}/${m.assigned}</td><td>${pct20(m.recentRate)}</td><td>${pctN(m.autoShare)}</td>
        <td>${m.hintsPer == null ? "—" : m.hintsPer.toFixed(1)}</td><td>${m.helpCalls}</td><td>${m.spins}</td><td>${m.acquired} / ${m.retained}</td>
        <td>${m.trend == null ? "—" : m.trend > 0 ? `↗ +${m.trend}` : m.trend < 0 ? `↘ ${m.trend}` : "→"}</td><td>${m.home ? `${m.home} <small>(${m.homeAuto} seul)</small>` : "—"}</td><td>${dateFR(m.last)}</td></tr>`; }).join("")}
      </tbody></table></div></section>`;
  }
  function lgHistory(prof) {
    const att = prof.flatMap(x => x.att.map(a => ({ ...a, sk: x.sk }))).sort((a, b) => b.at - a.at).slice(0, 15);
    if (!att.length) return "";
    const conf = ["« pas encore »", "« avec un mémo »", "« oui, seul(e) »"];
    return `<details class="lg-hist" open><summary>Historique des essais (15 derniers)</summary><div class="lg-matrix"><table class="cyber-table"><thead><tr>
      <th>Date</th><th>Lieu</th><th>Mission</th><th>Compétence</th><th>Score</th><th>Aide</th><th>Corrections</th><th>Blocage</th><th>Confiance</th></tr></thead><tbody>
      ${att.map(a => `<tr><td>${dateFR(a.at)}</td><td>${a.where === "maison" ? "🏠 maison" : a.where === "atelier" ? "🏫 atelier" : "—"}</td><td>${esc(AN.catalog.missions[a.type]?.short || AN.catalog.label(a.type))}</td><td>${a.sk.icon} ${esc(a.sk.label)}</td>
        <td class="${a.ok ? "ok" : "ko"}">${Math.round(a.pct * 20)}/20</td>
        <td>${a.aided ? `${a.hints ? `${a.hints} indice(s)` : ""}${a.hints && a.help ? " + " : ""}${a.help ? "formateur appelé" : ""}${!a.hints && !a.help ? "niveau Débutant" : ""}` : "sans aide"}</td>
        <td>${a.corr || 0}</td><td>${a.spin ? "oui" : "—"}</td><td>${a.conf != null ? conf[a.conf] : "—"}</td></tr>`).join("")}
      </tbody></table></div></details>`;
  }
  function lgMatrix(rows) {
    const L = AN.learning;
    const used = L.SKILLS.filter(sk => rows.some(r => r.prof.some(p => p.sk.id === sk.id && p.stage >= 3)));
    if (!used.length) return `<p class="muted">Pas encore de mission notée.</p>`;
    return `<div class="lg-matrix"><table class="cyber-table"><thead><tr><th>Participant</th>${used.map(sk => `<th title="${esc(sk.label)}">${sk.icon}</th>`).join("")}</tr></thead><tbody>
      ${rows.map(r => `<tr><td><button type="button" class="link-btn" data-lg-open="${r.pp.id}">${esc(r.pp.name)}</button></td>${used.map(sk => { const p = r.prof.find(x => x.sk.id === sk.id); return `<td>${p && p.stage >= 3 ? `<span class="lg-dot t-${LG_TONE[p.stage]}" title="${esc(L.STAGES[p.stage].short)}">${p.stage}</span>` : ""}</td>`; }).join("")}</tr>`).join("")}
      </tbody></table><p class="muted">3 = avec aide · 4 = sans aide · 5 = plusieurs fois · 6 = retenu · 7 = réutilisé · 8 = autonomie réelle</p></div>`;
  }
  function homeAdvice(r) {
    const L = AN.learning, lines = [];
    const order = { prereq: 0, simplify: 1, fade: 2, repeat: 3, recall: 4, transfer: 5, real: 6 };
    r.prof.map(x => ({ x, d: L.decide(x) })).filter(y => y.d && ["prereq", "simplify", "fade", "repeat", "recall"].includes(y.d.kind))
      .filter(y => { const m = r.ms.find(mm => mm.id === y.d.missionId); return m && AN.gate.opened(m); })
      .sort((a, b) => order[a.d.kind] - order[b.d.kind]).slice(0, 3).forEach(y => lines.push(`• ${y.x.sk.icon} ${y.x.sk.label} : ${y.d.me}`));
    if (r.prof.some(x => x.due)) lines.push("• Une révision express de 3 minutes vous attend en haut de « Mon espace ».");
    if (!lines.length) return null;
    return `Bonjour ${r.pp.name},\n\nPour vous entraîner à la maison d'ici le prochain atelier :\n${lines.join("\n")}\n\nUn peu, mais souvent : 10 minutes deux ou trois fois dans la semaine valent mieux qu'une longue séance. Si une étape bloque, demandez un indice 💡, ou notez votre question pour l'atelier.`;
  }
  async function lgAction(e) {
    const sk = e.target.closest("[data-lg-skip]");
    if (sk) {
      const p = lgParticipants().find(x => x.id === sk.dataset.lgSkip); if (!p) return;
      const cur = { ...(p.seat.lgSkip || {}) }, id = sk.dataset.skill;
      if (cur[id] && cur[id] > Date.now()) delete cur[id]; else cur[id] = Date.now() + 7 * 86400000;
      try { await T.store.updateSeat(p.wid, p.id, { lgSkip: cur }); toast(cur[id] ? "Suggestion écartée pendant 7 jours : ni le participant ni les conseils maison ne la verront." : "Suggestion rétablie.", "good"); }
      catch (er) { toast(er.message, "bad"); }
      return;
    }
    const cy = e.target.closest("[data-lg-cycle]");
    if (cy) { const p = lgParticipants().find(x => x.id === cy.dataset.lgCycle); if (p) AN.cycle.show({ name: p.name, group: p.group, missions: missionsOf(p.id), seat: p.seat, workshop: p.w, forTeacher: true }); return; }
    if (e.target.closest("[data-lg-homeadvice]")) {
      const rows = lgParticipants().map(pp => { const ms = missionsOf(pp.id); return { pp, ms, prof: AN.learning.profileFor(ms, pp.seat, pp.w) }; })
        .map(r => ({ r, text: homeAdvice(r) })).filter(x => x.text);
      if (!rows.length) return toast("Pas encore de conseil à envoyer : il faut au moins une mission notée.", "info");
      if (!(await AN.util.confirmBox({ title: `Envoyer les conseils maison à ${rows.length} participant(s) ?`, text: `Exemple pour ${rows[0].r.pp.name} : ${rows[0].text.replace(/\n+/g, " ").slice(0, 260)}…`, ok: "Envoyer" }))) return;
      try {
        for (const x of rows) await T.store.sendMessage(x.r.pp.wid, x.r.pp.id, AN.model.newMessage({ workshopId: x.r.pp.wid, seatId: x.r.pp.id, teacherUid: x.r.pp.w.teacherUid, from: "teacher", subject: "🏠 Pour vous entraîner à la maison", text: x.text }));
        toast(`Conseils envoyés à ${rows.length} participant(s).`, "good");
      } catch (err) { toast(err.message, "bad"); }
      return;
    }
    if (e.target.closest("[data-lg-bulk]")) {
      const list = (lgNextWorkshop.ready || []).filter((y, i) => $(`[data-lg-pick="${i}"]`)?.checked);
      if (!list.length) return toast("Cochez au moins une mission.", "bad");
      if (!(await AN.util.confirmBox({ title: `Attribuer ${list.length} mission(s) ?`, text: list.map(y => `${y.r.pp.name} : ${C.label(y.d.type)}`).join(" · "), ok: "Attribuer" }))) return;
      try {
        await T.store.assignMissions(list.map(y => AN.model.newMission({ workshopId: y.r.pp.wid, seatId: y.r.pp.id, teacherUid: y.r.pp.w.teacherUid, type: y.d.type, level: y.lvl })));
        for (const y of list) await T.store.sendMessage(y.r.pp.wid, y.r.pp.id, AN.model.newMessage({ workshopId: y.r.pp.wid, seatId: y.r.pp.id, teacherUid: y.r.pp.w.teacherUid, from: "system", subject: "Nouvelle mission", text: `Une nouvelle mission vous attend : ${C.label(y.d.type)}.` }));
        toast(`${list.length} mission(s) attribuée(s).`, "good");
      } catch (err) { toast(err.message, "bad"); }
      return;
    }
    const open = e.target.closest("[data-lg-open]");
    if (open) { $("#analyticsParticipant").value = open.dataset.lgOpen; renderAnalytics(); $("#analyticsContent").scrollIntoView({ behavior: "smooth", block: "start" }); return; }
    const as = e.target.closest("[data-lg-assign]");
    if (as) {
      const p = lgParticipants().find(x => x.id === as.dataset.lgAssign); if (!p) return;
      const type = as.dataset.type, level = as.dataset.level;
      if (!(await AN.util.confirmBox({ title: "Attribuer cette mission ?", text: `${C.label(type)} — niveau ${levelName(level)}, à ${p.name}.`, ok: "Attribuer" }))) return;
      try {
        await T.store.assignMissions([AN.model.newMission({ workshopId: p.wid, seatId: p.id, teacherUid: p.w.teacherUid, type, level })]);
        await T.store.sendMessage(p.wid, p.id, AN.model.newMessage({ workshopId: p.wid, seatId: p.id, teacherUid: p.w.teacherUid, from: "system", subject: "Nouvelle mission", text: `Une nouvelle mission vous attend : ${C.label(type)}.` }));
        toast(`Mission attribuée à ${p.name}.`, "good");
      } catch (err) { toast(err.message, "bad"); }
      return;
    }
    const rv = e.target.closest("[data-lg-real]");
    if (rv) {
      const p = lgParticipants().find(x => x.id === rv.dataset.lgReal); if (!p) return;
      const v = { ...(p.seat.validated || {}) }, k = rv.dataset.skill;
      if (v[k]) delete v[k]; else v[k] = Date.now();
      try { await T.store.updateSeat(p.wid, p.id, { validated: v }); p.seat.validated = v; renderAnalytics(); toast(v[k] ? "Autonomie réelle validée." : "Validation retirée.", "good"); }
      catch (err) { toast(err.message, "bad"); }
    }
  }
  function exportAnalyticsCsv() {
    const L = AN.learning;
    const rows = [["Groupe", "Participant", "Compétence", "Repère CRCN", "Stade", "Essais notés", "Réussis", "Réussis sans aide", "Appels au formateur", "Blocages répétés", "Essais à la maison", "Maîtrise estimée (estimation)", "Mémoire aujourd'hui (estimation)", "Erreur récurrente", "Rappel prévu", "Ce qui coince", "Suggestion"]];
    lgParticipants().forEach(p => L.profileFor(missionsOf(p.id), p.seat, p.w).filter(x => x.att.length).forEach(x => {
      const d = L.decide(x);
      rows.push([p.group, p.name, x.sk.label, x.sk.ref, L.STAGES[x.stage].short, x.att.length, x.succN, x.autoN, x.help, x.spin, x.att.filter(a => a.where === "maison").length, x.pL == null ? "" : Math.round(x.pL * 100) + " %", x.mem ? Math.round(x.mem.rNow * 100) + " %" : "", (x.recurring || []).map(e => `${e.label} (×${e.n})`).join(" | "), x.next ? new Date(x.next).toLocaleDateString("fr-FR") : "", x.missed.map(i => i.label).join(" | "), d ? d.pro : ""]);
    }));
    if (rows.length === 1) return toast("Pas encore de mission notée à exporter.", "bad");
    const csv = "﻿" + rows.map(r => r.map(c => `"${String(c ?? "").replace(/"/g, '""')}"`).join(";")).join("\r\n");
    AN.util.downloadBlob(`suivi_competences_${new Date().toISOString().slice(0, 10)}.csv`, new Blob([csv], { type: "text/csv;charset=utf-8" }));
  }

  /* ======================= RÉPONSES RAPIDES ======================= */
  function renderQuick() {
    const list = quickReplies();
    $("#quickReplyManager").innerHTML = AN.quickReplies.categories.map(c => {
      const items = list.map((r, i) => ({ r, i })).filter(x => x.r.cat === c.id);
      if (!items.length && c.id !== "perso") return "";
      return `<details class="qr-category" ${T.qrOpen?.has(c.id) ? "open" : ""} data-qr-cat="${c.id}">
        <summary><span>${esc(c.label)}</span><small>${items.length} réponse(s)</small></summary>
        <div class="qr-category-body">
          ${items.map(({ r, i }) => `<article><div class="qr-head"><strong>${esc(r.title)}</strong><span><button class="icon-btn" data-qr-edit="${i}" aria-label="Modifier ${esc(r.title)}">✎</button><button class="icon-btn danger-action" data-qr-del="${i}" aria-label="Supprimer ${esc(r.title)}">✕</button></span></div><p>${esc(r.text)}</p></article>`).join("") || '<div class="empty-state small">Aucune réponse personnelle pour l\'instant.</div>'}
          <button class="cyber-btn secondary qr-add" data-qr-add="${c.id}" type="button">+ Ajouter dans cette catégorie</button>
        </div></details>`;
    }).join("");
  }
  async function editQuick(i, cat = "perso") {
    const list = [...quickReplies()];
    const r = i == null ? { title: "", text: "", cat } : list[i];
    const title = await promptBox({ title: i == null ? "Nouvelle réponse rapide" : "Modifier la réponse", label: "Titre (court)", value: r.title });
    if (!title) return;
    const text = await promptBox({ title: "Texte du message", label: "Texte envoyé au participant ({date}, {date+15}, {num} et {code} sont remplis automatiquement)", value: r.text });
    if (!text) return;
    if (i == null) list.push({ cat, title, text }); else list[i] = { ...r, title, text };
    (T.qrOpen ||= new Set()).add(r.cat);
    await T.store.savePrefs(T.teacher.uid, { quickReplies: list }).catch(e => toast(e.message, "bad"));
  }

  /* ======================= LIAISON ======================= */
  function bind() {
    $$(".teacher-nav-btn").forEach(b => b.addEventListener("click", () => switchView(b.dataset.view)));
    $$("[data-jump]").forEach(b => b.addEventListener("click", () => switchView(b.dataset.jump)));
    $("#teacherLogoutBtn").addEventListener("click", stop);
    $("#newGroupBtn").addEventListener("click", () => { switchView("groups"); $("#workshopName").focus(); });
    $("#groupMarker")?.addEventListener("click", progressClick);
    $("#groupsProgress")?.addEventListener("click", progressClick);
    $("#sessionBtn")?.addEventListener("click", toggleSession);
    setInterval(() => { renderSession(); keepSessionsAlive(); }, 60000);
    $("#activeGroupSelect").addEventListener("change", e => { T.activeWid = e.target.value; T.thread = null; $("#teacherThread").dataset.thread = ""; render(); });
    $("#teacherGlobalSearch").addEventListener("input", renderDashboard);
    $("#groupFilterStatus").addEventListener("change", renderDashboard);
    $("#participantSearch").addEventListener("input", renderParticipants);
    $("#statsScope").addEventListener("change", renderStats);
    $("#exportCsvBtn").addEventListener("click", exportCsv);
    $("#analyticsParticipant").addEventListener("change", renderAnalytics);
    $("#exportAnalyticsBtn").addEventListener("click", exportAnalyticsCsv);
    $("#tv-analytics").addEventListener("click", lgAction);
    $("#lgRetention")?.addEventListener("change", async e => {
      const w = active(); if (!w) return;
      try { await T.store.updateWorkshop(w.id, { retention: +e.target.value }); toast(`Rythme des rappels du groupe « ${w.name} » : ${RET_LABEL(+e.target.value)}.`, "good"); }
      catch (er) { toast(er.message, "bad"); }
    });
    $("#livePrint").addEventListener("click", () => active() && printCodes(active()));
    $("#liveProject").addEventListener("click", () => active() && project(active()));

    $("#createWorkshopBtn").addEventListener("click", async () => {
      const name = ($("#workshopName").value.trim() || "Groupe du " + new Date().toLocaleDateString("fr-FR")).slice(0, 60);
      const count = Number($("#seatCount").value);
      const btn = $("#createWorkshopBtn"); btn.disabled = true;
      try {
        const w = await T.store.createWorkshop(T.teacher.uid, { name, count });
        T.activeWid = w.id;
        $("#workshopInfo").innerHTML = `<strong>Groupe créé : ${esc(w.name)}</strong> — code atelier <b class="mono">${esc(w.code)}</b>. Imprimez les codes ou projetez le code de l'atelier.`;
        $("#workshopInfo").classList.remove("hidden");
        toast("Groupe créé.", "good");
      } catch (e) { toast(e.message, "bad", 8000); }
      finally { btn.disabled = false; }
    });

    // délégation : actions de groupes et de places (toutes vues confondues)
    $("#teacherDashboard").addEventListener("click", e => {
      const g = e.target.closest("[data-g]"); if (g) return groupAction(g.dataset.g, g.dataset.id);
      const chb = e.target.closest("[data-ch]"); if (chb) return chapterAction(chb.dataset.ch, chb.dataset.id, chb.dataset.lesson || null, chb.dataset.type || null);
      const s = e.target.closest("[data-s]"); if (s) { s.closest("details")?.removeAttribute("open"); return seatAction(s.dataset.s, s.dataset.id); }
      const t = e.target.closest(".conversation-item[data-thread]"); if (t) { T.thread = t.dataset.thread; return renderMessages(); }
      const qr = e.target.closest("[data-qr]"); if (qr) { const r = quickReplies()[qr.dataset.qr]; const ta = $("#teacherReplyText"); ta.value = AN.quickReplies.fill(r.text); T.qrPicked = r.cat; ta.focus(); return; }
      if (e.target.closest("#sendTeacherReply")) return sendReply();
      const ok = e.target.closest("[data-open-key]"); if (ok) return openKey(ok.dataset.openKey);
      const ck = e.target.closest("[data-close-key]"); if (ck) { const w = active(); return w && closeLevel(w, ck.dataset.closeKey).catch(er => toast(er.message, "bad")); }
      const lk = e.target.closest("[data-lock-mission]");
      if (lk) { const w = active(); const m = missionsOf(lk.dataset.seat).find(x => x.id === lk.dataset.lockMission); if (m) return T.store.updateMission(w.id, lk.dataset.seat, m.id, { locked: !m.locked }).catch(er => toast(er.message, "bad")); return; }
      const dm = e.target.closest("[data-del-mission]");
      if (dm) {
        const w = active();
        return confirmBox({ title: "Retirer cette mission ?", text: "Elle disparaîtra de l'espace du participant.", ok: "Retirer", danger: true }).then(ok => ok && T.store.deleteMission(w.id, dm.dataset.seat, dm.dataset.delMission).catch(er => toast(er.message, "bad")));
      }
      const tp = e.target.closest("[data-tpl]");
      if (tp) {
        const t = T.data.templates.find(x => x.id === tp.dataset.id);
        if (tp.dataset.tpl === "edit") return openEditor(t);
        return confirmBox({ title: `Supprimer « ${t.title} » ?`, text: "Les missions déjà attribuées restent visibles chez les participants.", ok: "Supprimer", danger: true }).then(ok => ok && T.store.deleteTemplate(t.id));
      }
      const qe = e.target.closest("[data-qr-edit]"); if (qe) return editQuick(Number(qe.dataset.qrEdit));
      const qa = e.target.closest("[data-qr-add]"); if (qa) return editQuick(null, qa.dataset.qrAdd);
      const qd = e.target.closest("[data-qr-del]");
      if (qd) {
        const r = quickReplies()[Number(qd.dataset.qrDel)];
        return confirmBox({ title: `Supprimer « ${r.title} » ?`, ok: "Supprimer", danger: true }).then(ok => {
          if (!ok) return;
          (T.qrOpen ||= new Set()).add(r.cat);
          const list = quickReplies().filter((_, i) => i !== Number(qd.dataset.qrDel));
          return T.store.savePrefs(T.teacher.uid, { quickReplies: list }).catch(er => toast(er.message, "bad"));
        });
      }
    });
    $("#teacherDashboard").addEventListener("change", e => {
      const s = e.target.closest("[data-s-change]"); if (s) return seatAction(s.dataset.sChange, s.dataset.id, s.value);
      if (e.target.id === "assignAll") { $$("#assignSeats input").forEach(i => { i.checked = e.target.checked; }); return; }
      if (e.target.closest("#assignSeats")) return updateAssignAll();
      if (e.target.id === "missionTemplate") return describeChoice();
      if (e.target.id === "qrCat") { T.qrCat = e.target.value; e.target.closest(".quick-replies").innerHTML = qrPicker(); return $("#qrCat")?.focus(); }
    });
    $("#teacherDashboard").addEventListener("keydown", e => { if (e.target.id === "teacherReplyText" && e.key === "Enter" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); sendReply(); } });
    $("#liveGrid").addEventListener("focusout", () => setTimeout(() => { if (T.pendingLive && T.view === "live") renderLive(); }, 50));
    $("#liveGrid").addEventListener("toggle", e => { if (!e.target.open && T.pendingLive) setTimeout(renderLive, 50); }, true);
    $("#assignMissionBtn").addEventListener("click", assign);
    $("#newTemplateBtn").addEventListener("click", () => openEditor());
    $("#tplAddQuestion").addEventListener("click", () => {
      const n = $$("#tplQuestions .q-edit").length;
      if (n >= 6) return toast("6 questions maximum.", "info");
      $("#tplQuestions").insertAdjacentHTML("beforeend", questionEditor({}, n));
    });
    $("#tplQuestions").addEventListener("click", e => { if (e.target.closest("[data-q-remove]")) e.target.closest(".q-edit").remove(); });
    $("#tplSave").addEventListener("click", saveTemplate);
    $("#tplCancel").addEventListener("click", () => { $("#tplEditor").classList.add("hidden"); T.editingTemplate = null; });
    $("#addQuickReply").addEventListener("click", () => editQuick(null, "perso"));
    $("#quickReplyManager").addEventListener("toggle", e => { const d = e.target.closest("[data-qr-cat]"); if (!d) return; T.qrOpen ||= new Set(); d.open ? T.qrOpen.add(d.dataset.qrCat) : T.qrOpen.delete(d.dataset.qrCat); }, true);
    $("#resetQuickReplies").addEventListener("click", async () => { if (await confirmBox({ title: "Rétablir les réponses par défaut ?", ok: "Rétablir" })) T.store.savePrefs(T.teacher.uid, { quickReplies: [] }); });
  }

  /* Index Firestore manquant : on affiche le lien de création en un clic */
  const indexLinks = new Set();
  AN.on("index-needed", url => {
    indexLinks.add(url);
    const box = $("#setupAlerts");
    box.innerHTML = `<strong>⚙ Réglage Firebase à terminer (une seule fois)</strong>
      <p>Firebase a besoin de ${indexLinks.size > 1 ? indexLinks.size + " index" : "un index"} pour suivre vos groupes en direct. Cliquez sur ${indexLinks.size > 1 ? "chaque lien" : "le lien"}, puis sur <b>Enregistrer</b> dans la console Firebase. Patientez quelques minutes, puis rechargez cette page.</p>
      <ol>${[...indexLinks].map((u, i) => `<li><a href="${esc(u)}" target="_blank" rel="noopener">Créer l'index n°${i + 1} ↗</a></li>`).join("")}</ol>`;
    box.classList.remove("hidden");
  });

  AN.teacher = { bind, start, stop, state: T };
})(window.AN);
