/* =========================================================
   Espace participant
   ========================================================= */
(function (AN) {
  "use strict";
  const { $, esc, levelName, toast, show, timeAgo } = AN.util;
  const C = AN.catalog;
  const SESSION = "an_student_session";

  const state = {
    store: null, uid: null, workshop: null, seat: null,
    missions: [], messages: [], achievements: [],
    unsubs: [], heartbeat: null, knownMsg: null, returnToMission: false, currentMissionId: null
  };

  /* ---------- connexion ---------- */
  async function join(workshopCode, seatCode, { silent = false } = {}) {
    const key = AN.model.joinKey(workshopCode, seatCode);
    let store;
    if (AN.DemoStore.hasJoinKey(key)) store = AN.DemoStore;
    else if (AN.FirebaseStore.isConfigured()) store = AN.FirebaseStore;
    else throw new Error("Codes non reconnus. Vérifiez les chiffres.");
    const r = await store.claimSeat(workshopCode, seatCode);
    Object.assign(state, { store, uid: r.uid, workshop: r.workshop, seat: r.seat, knownMsg: null });
    try { sessionStorage.setItem(SESSION, JSON.stringify({ workshopCode, seatCode })); } catch (e) {}
    startWatchers();
    document.body.classList.add("student-on");
    if (state.seat.displayName) { show("studentDashboard"); renderDashboard(); if (!silent) toast(`Bon retour, ${state.seat.displayName} !`, "good"); }
    else show("studentName");
  }

  function startWatchers() {
    stopWatchers();
    const { store, workshop, seat } = state;
    // Initialize analytics
    // Jeux en direct : la fenêtre de jeu s'ouvre toute seule quand le formateur lance un jeu
    AN.live.playerInit({ store, wid: workshop.id, sid: seat.id, name: () => state.seat?.displayName || "Participant" });
    if (store.watchGame) state.unsubs.push(store.watchGame(workshop.id, g => { if (state.seat?.displayName) AN.live.onGame(g); }));
    state.unsubs.push(store.watchSeat(workshop.id, seat.id, s => {
      const helpResolved = state.seat?.help?.requested && !s.help?.requested;
      state.seat = s;
      if (helpResolved) toast("Le formateur a vu votre demande d'aide 👋", "good", 6000);
      renderHelpButton();
    }, () => kicked()));
    state.unsubs.push(store.watchStudent(workshop.id, seat.id, d => {
      if (d.workshop) state.workshop = d.workshop;
      state.missions = d.missions;
      state.achievements = d.achievements;
      const incoming = d.messages.filter(m => m.from !== "student");
      if (state.knownMsg) {
        incoming.filter(m => !state.knownMsg.has(m.id)).forEach(m => toast(`📬 Nouveau message : ${m.subject}`, "info", 6000));
      }
      state.knownMsg = new Set(incoming.map(m => m.id));
      state.messages = d.messages.sort((a, b) => a.createdAt - b.createdAt);
      refreshVisible();
    }));
    const beat = () => store.updateMySeat(workshop.id, seat.id, { lastSeen: Date.now() }).catch(() => {});
    // toutes les 40 s : signe de vie, et mise à jour de l'écran (l'atelier peut se terminer tout seul)
    state.heartbeat = setInterval(() => { beat(); if (document.body.dataset.screen === "studentDashboard" && !RV) renderDashboard(); }, 40000);
  }
  function stopWatchers() {
    state.unsubs.forEach(u => { try { u(); } catch (e) {} });
    state.unsubs = [];
    clearInterval(state.heartbeat);
  }
  function reset() {
    stopWatchers();
    AN.live?.closePlayer();
    AN.missions.close();
    Object.assign(state, { store: null, uid: null, workshop: null, seat: null, missions: [], messages: [], achievements: [], knownMsg: null, currentMissionId: null });
    try { sessionStorage.removeItem(SESSION); } catch (e) {}
    document.body.classList.remove("student-on");
    renderHelpButton();
  }
  function kicked() {
    if (!state.seat) return;
    reset();
    show("studentJoin");
    const m = $("#studentJoinMsg");
    m.className = "msg bad";
    m.textContent = "Votre session a été fermée (par le formateur, ou parce que votre code a été utilisé sur un autre poste). Vous pouvez vous reconnecter avec vos codes.";
  }
  async function leave() {
    if (state.store && state.seat) await state.store.updateMySeat(state.workshop.id, state.seat.id, { lastSeen: 0, activity: null }).catch(() => {});
    await state.store?.leave();
    reset();
    show("landing");
  }
  async function resume() {
    let s = null;
    try { s = JSON.parse(sessionStorage.getItem(SESSION)); } catch (e) {}
    if (!s) return false;
    try { await join(s.workshopCode, s.seatCode, { silent: true }); return true; } catch (e) { try { sessionStorage.removeItem(SESSION); } catch (er) {} return false; }
  }

  /* ---------- API utilisée par les missions ---------- */
  const W = () => [state.workshop.id, state.seat.id];
  async function updateMission(mid, patch) {
    const m = state.missions.find(x => x.id === mid); if (m) Object.assign(m, patch);
    await state.store.updateMission(...W(), mid, patch);
  }
  async function addAchievement(key, label) { await state.store.addAchievement(...W(), key, label); }
  async function sendSystemMessage(subject, text) {
    const msg = AN.model.newMessage({ workshopId: state.workshop.id, seatId: state.seat.id, teacherUid: state.workshop.teacherUid, from: "system", subject, text });
    await state.store.sendMessage(...W(), msg);
  }
  /** Message de l'élève au formateur (ex : réponse d'une mission réelle). */
  async function sendToTeacher(subject, text) {
    const msg = AN.model.newMessage({ workshopId: state.workshop.id, seatId: state.seat.id, teacherUid: state.workshop.teacherUid, from: "student", subject, text });
    await state.store.sendMessage(...W(), msg);
  }
  function reportActivity(m, step, total) {
    if (!state.seat) return;
    state.store.updateMySeat(...W(), { lastSeen: Date.now(), activity: { missionId: m.id, type: m.type, label: m.type === "custom" ? (m.custom?.title || C.label("custom")) : C.missions[m.type]?.short || m.type, step, total, at: Date.now() } }).catch(() => {});
  }
  async function saveQuizHistory(h) {
    if (!state.seat) return;
    state.seat.quizHistory = h;
    await state.store.updateMySeat(...W(), { quizHistory: h }).catch(() => {});
  }

  /* ---------- demande d'aide ---------- */
  function renderHelpButton() {
    const b = $("#helpBtn"); if (!b) return;
    const on = !!state.seat && !!state.seat.displayName;
    b.classList.toggle("hidden", !on);
    const req = !!state.seat?.help?.requested;
    b.classList.toggle("waiting", req);
    b.innerHTML = req ? "⏳ Le formateur arrive…<small>Cliquez pour annuler</small>" : "✋ J'ai besoin d'aide";
    b.setAttribute("aria-pressed", req ? "true" : "false");
  }
  async function toggleHelp() {
    if (!state.seat) return;
    const req = !state.seat.help?.requested;
    const act = state.seat.activity;
    const help = req ? { requested: true, at: Date.now(), where: act?.label || "Mon espace" } : null;
    if (req && AN.missions.current?.ctx?._obs) AN.missions.current.ctx._obs.help++; // aide demandée pendant l'essai
    state.seat.help = help;
    renderHelpButton();
    await state.store.updateMySeat(...W(), { help, lastSeen: Date.now() }).catch(e => toast(e.message, "bad"));
    toast(req ? "Demande envoyée au formateur. Il arrive !" : "Demande d'aide annulée.", req ? "good" : "info");
  }

  /* ---------- tableau de bord ---------- */
  function orderedMissions() {
    const ms = [...state.missions];
    const groups = {};
    ms.filter(m => m.parcoursId).forEach(m => (groups[m.parcoursId] ||= []).push(m));
    Object.values(groups).forEach(g => g.sort((a, b) => a.order - b.order));
    const locked = new Set();
    Object.values(groups).forEach(g => g.forEach((m, i) => { if (g.slice(0, i).some(x => !succeeded(x))) locked.add(m.id); }));
    const solo = ms.filter(m => !m.parcoursId).sort((a, b) => succeeded(a) - succeeded(b) || b.createdAt - a.createdAt);
    return { groups, solo, locked };
  }
  /** Une mission réussie une fois reste réussie, même si on la recommence pour améliorer son score. */
  const succeeded = m => m.status === "done" || !!m.completedAt;
  const missionLabel = m => m.type === "custom" ? (m.custom?.title || C.label("custom")) : C.label(m.type);
  const on20 = (s, t) => (t ? Math.round((20 * s) / t) : 0);
  const bestOf = m => { const sc = m.score; if (!sc?.total) return null; return sc.best || { s: sc.score, t: sc.total }; };

  function scoreBadge(m) {
    const b = bestOf(m); if (!b) return "";
    const n = m.score.attempts || 1;
    return `<div class="mc-score ${AN.scoreTone ? AN.scoreTone(b.s, b.t) : ""}" title="Meilleur score"><b>${b.s}</b><span>/${b.t}</span><small>${n > 1 ? `${n} essais` : "1 essai"}</small></div>`;
  }
  function missionCard(m, locked, prevLabel, cat) {
    const label = missionLabel(m);
    const ok = succeeded(m);
    const retrying = ok && m.status !== "done";
    const b = bestOf(m);
    const perfect = b && b.s >= b.t;
    const tlock = AN.gate.locked(m, state.workshop); // verrou formateur : s'ouvre pendant l'atelier, reste ouverte ensuite
    const status = tlock ? (cat === "catchup" ? `<span class="status-tag catch">⏪ À rattraper en atelier</span>` : `<span class="status-tag">🔒 À découvrir en atelier</span>`)
      : cat === "catchup" && !ok && m.status !== "in_progress" ? `<span class="status-tag catch">⏪ À rattraper</span>`
      : locked ? `<span class="status-tag">🔒 Pas encore</span>`
      : retrying ? `<span class="status-tag doing">↺ Nouvel essai en cours</span>`
      : ok ? (b && b.s / b.t < (AN.learning?.MASTERY || 0.7) ? `<span class="status-tag doing">✓ Terminée · à retravailler</span>` : `<span class="status-tag done">✓ Réussie</span>`)
      : m.status === "in_progress" ? `<span class="status-tag doing">En cours</span>` : `<span class="status-tag">À commencer</span>`;
    const quiz = m.score?.quiz ? ` <span class="status-tag">Quiz ${m.score.quiz.s}/${m.score.quiz.t}</span>` : "";
    let actions = "";
    if (tlock) actions = "";
    else if (!locked) {
      if (!ok) actions = `<button type="button" class="primary" data-open-mission="${m.id}">${m.status === "in_progress" ? "Continuer" : "Commencer"}</button>`;
      else if (retrying) actions = `<button type="button" class="primary" data-open-mission="${m.id}">Continuer l'essai</button>`;
      else actions = `${perfect ? "" : `<button type="button" class="${b && AN.scoreTone?.(b.s, b.t) !== "good" ? "primary" : "secondary"}" data-retry-mission="${m.id}">↺ Améliorer mon score</button>`}
        <button type="button" class="ghost-btn" data-open-mission="${m.id}">Voir mon résultat</button>`;
    }
    return `<article class="mission-card ${!ok && !locked && !tlock ? "active" : ""} ${tlock ? "locked" : ""} ${ok ? "is-done" : ""} ${locked ? "locked" : ""}">
      <div class="mission-card-icon" aria-hidden="true">${locked || tlock ? "🔒" : C.icon(m.type)}</div>
      <div class="mission-card-main"><strong>${esc(label)}</strong>
        <div><span class="level-tag">${esc(levelName(m.level))}</span> ${m.home ? `<span class="status-tag home">🏠 À faire à la maison</span> ` : ""}${status}${quiz}</div>
        ${locked && !tlock ? `<small>Se débloque après : ${esc(prevLabel)}</small>` : ""}
        ${tlock ? `<small>${cat === "catchup" ? "Le groupe l'a déjà faite. Elle s'ouvrira pour vous au prochain atelier : le formateur vous aidera à la rattraper." : cat === "today" ? "C'est le niveau du groupe : on le fait ensemble au prochain atelier. Ensuite, vous pourrez le refaire chez vous." : "Elle s'ouvrira pendant l'atelier. Ensuite, vous pourrez la refaire chez vous."}</small>` : ""}
      </div>
      ${ok ? scoreBadge(m) : ""}
      <div class="mc-actions">${actions}</div>
    </article>`;
  }

  /* ---------- bilan personnel : compétences, rappels, prochaine étape ----------
     Règles du module AN.learning (stades, rappels espacés, répéter/simplifier/retirer l'aide). */
  function renderBilan() {
    const el = $("#studentBilan"); if (!el) return;
    const ms = state.missions;
    if (!ms.length) { el.innerHTML = ""; el.closest("section")?.classList.add("hidden"); return; }
    el.closest("section")?.classList.remove("hidden");
    const L = AN.learning;
    const prof = L.profileFor(ms, state.seat, state.workshop);
    const started = prof.filter(p => p.stage >= 3 || p.att.length);
    if (!started.length) {
      el.innerHTML = `<div class="bilan-lead">🌱 Terminez votre première mission : vous verrez ici ce que vous savez faire, et vos prochains pas.</div>`;
      return;
    }
    const parts = [];
    const solid = started.filter(p => p.stage >= 6).length, alone = started.filter(p => p.stage >= 4).length;
    parts.push(`<div class="bilan-lead">Vous avez commencé <b>${started.length} compétence${started.length > 1 ? "s" : ""}</b>.
      ${alone ? `Vous en réussissez <b>${alone}</b> seul(e)${solid ? `, dont <b>${solid}</b> bien retenue${solid > 1 ? "s" : ""} dans le temps` : ""}. ` : !started.some(p => p.succN) ? "Pas encore de réussite : c'est normal au début, chaque essai vous apprend quelque chose. " : "Pour l'instant, vous les réussissez avec de l'aide : c'est le début normal. "}
      Chaque mission refaite, même quelques jours plus tard, aide à retenir.</div>`);

    // 1. rappels du jour (récupération espacée)
    const due = started.filter(p => p.due).sort((a, b) => a.next - b.next).slice(0, 2);
    if (due.length) parts.push(`<div class="bilan-item recall">🔁 <span><b>Vos petits rappels du jour</b> — refaire de mémoire, c'est ce qui fait retenir :
      <ul>${due.map(p => { const m = p.ms.find(x => x.id === p.last?.missionId) || p.ms[0]; return `<li>${p.sk.icon} ${esc(p.sk.label)} <button type="button" class="secondary small" data-retry-mission="${m.id}" data-retry-level="intermediate">Refaire de mémoire</button></li>`; }).join("")}</ul></span></div>`);

    // 2. ce que je sais faire (stade par compétence)
    parts.push(`<div class="skill-list">${started.sort((a, b) => b.stage - a.stage).map(p => `
      <div class="skill-row s${p.stage}"><span class="skill-ic" aria-hidden="true">${p.sk.icon}</span>
        <span class="skill-name">${esc(p.sk.label)}</span>
        <span class="skill-steps" aria-label="${esc(L.STAGES[p.stage].me)}">${[3, 4, 5, 6, 7].map(k => `<i class="${p.stage >= k ? "on" : ""}"></i>`).join("")}</span>
        <span class="skill-stage">${esc(L.STAGES[p.stage].me)}</span></div>`).join("")}</div>`);

    // 3. LA prochaine étape conseillée (une seule, la plus utile)
    const order = { prereq: 0, simplify: 1, fade: 2, repeat: 3, recall: 4, transfer: 5, real: 6 };
    const acts = started.map(p => ({ p, d: L.decide(p) })).filter(x => x.d).sort((a, b) => order[a.d.kind] - order[b.d.kind]);
    const top = acts[0];
    if (top) {
      const d = top.d;
      // bouton : la mission choisie par la règle, au niveau d'aide conseillé (estompage progressif)
      const BTN = { prereq: "↺ Revoir cette base", simplify: "↺ La refaire", fade: "↺ La refaire sans indice", repeat: "↺ La refaire seul(e)", recall: "↺ La refaire de mémoire" };
      const btn = BTN[d.kind] && d.missionId ? `<button type="button" class="${d.kind === "fade" ? "primary" : "secondary"} small" data-retry-mission="${d.missionId}" data-retry-level="${d.level || ""}">${BTN[d.kind]}</button>`
        : d.kind === "transfer" && d.type ? (ms.some(m => m.type === d.type) ? "" : `<small class="muted">Demandez cette mission au formateur.</small>`) : "";
      parts.push(`<div class="bilan-item next">➡️ <span><b>Votre prochaine étape :</b> ${esc(d.me)} ${btn}</span></div>`);
    }
    // 4. points précis à revoir (feedback informatif : la raison, pas seulement « faux »)
    const miss = started.filter(p => p.stage <= 3 && (p.missed.length || p.recurring.length)).sort((a, b) => b.recurring.length - a.recurring.length || a.stage - b.stage).slice(0, 2);
    miss.forEach(p => {
      // d'abord les erreurs qui REVIENNENT (plusieurs essais), avec la raison : c'est le retour le plus utile
      const recur = p.recurring.slice(0, 2), recurL = new Set(recur.map(i => i.label));
      const rest = p.missed.filter(i => !recurL.has(i.label)).slice(0, 3 - recur.length);
      parts.push(`<div class="bilan-item todo">🎯 <span><b>${esc(p.sk.label)} : ce qui reste à travailler</b>
      <ul>${recur.map(i => `<li><b>Revient souvent :</b> ${esc(i.label)}${i.why ? ` — <i>${esc(i.why)}</i>` : ""}</li>`).join("")}${rest.map(i => `<li>${esc(i.label)}${i.why ? ` — <i>${esc(i.why)}</i>` : ""}</li>`).join("")}</ul></span></div>`);
    });
    // 5. progrès (comparaison avec soi-même uniquement)
    const ups = ms.map(m => { const h = m.score?.history || []; return h.length >= 2 && h[h.length - 1].s / h[h.length - 1].t > h[0].s / h[0].t ? m : null; }).filter(Boolean).slice(0, 2);
    if (ups.length) parts.push(`<div class="bilan-item up">📈 <span><b>Vous progressez :</b> ${ups.map(m => { const h = m.score.history; return `« ${esc(missionLabel(m))} » de ${on20(h[0].s, h[0].t)} à ${on20(h[h.length - 1].s, h[h.length - 1].t)}/20`; }).join(" · ")}</span></div>`);
    el.innerHTML = parts.join("");
  }

  /* ---------- révision express (≈ 3 min, sans indice) ---------- */
  let RV = null; // révision en cours : { sk, qs, i, ans, score }
  function renderReview() {
    const el = $("#studentReview"); if (!el) return;
    const card = el.closest("section");
    if (RV) return drawReview();
    if (AN.gate.groupMode(state.workshop) && AN.gate.sessionOn(state.workshop)) { card?.classList.add("hidden"); el.innerHTML = ""; return; }
    const prof = AN.learning.profileFor(state.missions, state.seat, state.workshop);
    const p = AN.review.todaySkill(prof);
    if (!p) { card?.classList.add("hidden"); el.innerHTML = ""; return; }
    card?.classList.remove("hidden");
    el.innerHTML = `<div class="rv-intro"><div class="rv-ic" aria-hidden="true">🔁</div>
      <div><strong>Révision express · 3 minutes</strong><br>Aujourd'hui : <b>${esc(p.sk.label)}</b>. ${AN.review.N} questions, sans indice : on cherche dans sa mémoire, c'est ce qui fait retenir.</div>
      <button type="button" class="primary" data-rv-start="${p.sk.id}">Commencer</button></div>`;
  }
  function drawReview() {
    const el = $("#studentReview"); const r = RV;
    if (r.i >= r.qs.length) {
      const ok = r.score / r.qs.length >= 0.75;
      el.innerHTML = `<div class="rv-done ${ok ? "good" : "todo"}"><div class="rv-score">${r.score}/${r.qs.length}</div>
        <div><strong>${ok ? "C'est bien retenu 👏" : "C'est un peu loin, et c'est normal."}</strong><br>${ok
          ? "Le prochain rappel sera plus espacé. Continuez comme ça !"
          : "Refaire la mission remet tout en place. Elle est proposée dans votre bilan, juste en dessous."}</div>
        <button type="button" class="secondary" data-rv-close>Fermer</button></div>`;
      return;
    }
    const q = r.qs[r.i];
    el.innerHTML = `<div class="rv-q"><div class="rv-head"><span>🔁 Révision : ${esc(r.sk.label)}</span><b>Question ${r.i + 1} sur ${r.qs.length}</b></div>
      <div class="rv-prompt">${q.q}</div>
      <div class="rv-choices">${q.choices.map((c, i) => `<button type="button" class="secondary ${r.ans != null ? (i === q.ok ? "right" : i === r.ans ? "wrong" : "") : ""}" data-rv-ans="${i}" ${r.ans != null ? "disabled" : ""}>${c}</button>`).join("")}</div>
      ${r.ans != null ? `<div class="alert ${r.ans === q.ok ? "good" : "bad"}">${r.ans === q.ok ? "✅ Bonne réponse ! " : "❌ Pas tout à fait : la bonne réponse est en vert. "}${q.why || ""}</div>
        <button type="button" class="primary" data-rv-next>${r.i + 1 < r.qs.length ? "Question suivante →" : "Voir mon résultat"}</button>` : ""}</div>`;
  }
  async function saveReview() {
    const r = RV, id = "rev_" + r.sk.id;
    const h = { ...(state.seat.quizHistory || {}) };
    const prev = h[id]?.hist || [];
    h[id] = { hist: [...prev, { s: r.score, t: r.qs.length, at: Date.now() }].slice(-6) };
    state.seat.quizHistory = h;
    await state.store.updateMySeat(...W(), { quizHistory: h }).catch(() => {});
  }
  function reviewClick(e) {
    const st = e.target.closest("[data-rv-start]");
    if (st) { const sk = AN.learning.skill(st.dataset.rvStart); const qs = AN.review.pick(sk.id); if (qs.length < 2) return; RV = { sk, qs, i: 0, ans: null, score: 0 }; return drawReview(); }
    const a = e.target.closest("[data-rv-ans]");
    if (a && RV && RV.ans == null) { RV.ans = +a.dataset.rvAns; if (RV.ans === RV.qs[RV.i].ok) RV.score++; return drawReview(); }
    if (e.target.closest("[data-rv-next]") && RV) { RV.i++; RV.ans = null; drawReview(); if (RV.i >= RV.qs.length) { saveReview().then(renderBilan); } return; }
    if (e.target.closest("[data-rv-close]")) { RV = null; renderReview(); renderBilan(); }
  }

  /** Recommencer une mission déjà réussie, depuis le tableau de bord. */
  function retryMission(id, level) {
    const m = state.missions.find(x => x.id === id); if (!m || AN.gate.locked(m, state.workshop)) return;
    openMission(id);
    AN.missions.restart(level ? { level } : {});
  }

  /* ---------- suivi commun du groupe : frise + « aujourd'hui / à rattraper / déjà fait / plus tard » ---------- */
  function catOf(m, today, w) {
    if (succeeded(m)) return "done";
    if (today && m.id === today.id) return "today";
    if ((AN.gate.groupMode(w) && w.levels[AN.gate.keyOf(m)]) || AN.gate.opened(m)) return "catchup";
    return "later";
  }
  function stripHTML(g, cats) {
    const TXT = { done: "fait", today: "niveau du groupe", catchup: "à rattraper", later: "prochainement" };
    return `<ol class="lvl-strip" aria-label="Où j'en suis dans ce chapitre">${g.map((m, i) => `<li class="lv-${cats[i]}" title="Niveau ${i + 1} · ${esc(missionLabel(m))} : ${TXT[cats[i]]}"><b>${cats[i] === "done" ? "✓" : cats[i] === "today" ? "📍" : cats[i] === "catchup" ? "⏪" : i + 1}</b><span>Niv. ${i + 1}</span></li>`).join("")}</ol>
      <div class="lvl-legend"><span><i class="lv-done"></i> fait</span><span><i class="lv-today"></i> niveau du groupe</span>${cats.includes("catchup") ? `<span><i class="lv-catchup"></i> à rattraper</span>` : ""}<span><i class="lv-later"></i> prochainement</span></div>`;
  }
  function groupBlock(g) {
    const w = state.workshop;
    const today = AN.gate.today(g, w);
    const cats = g.map(m => catOf(m, today, w));
    const done = cats.filter(c => c === "done").length;
    const idx = m => g.indexOf(m) + 1;
    const card = (m, cat) => missionCard(m, false, "", cat).replace('<strong>', `<strong><span class="lv-num">Niv. ${idx(m)}</span> `);
    const todayDone = today && succeeded(today);
    const catch_ = g.filter((m, i) => cats[i] === "catchup");
    const dones = g.filter((m, i) => cats[i] === "done");
    const later = g.filter((m, i) => cats[i] === "later");
    const parts = [];
    parts.push(`<div class="gp-sec today"><h3>📍 Le niveau du groupe</h3>${today
      ? (todayDone ? `<p class="gp-ok">✅ Vous avez terminé le niveau du groupe. Bravo !${catch_.length ? " Il vous reste un niveau à rattraper, juste en dessous." : " Vous pouvez le refaire pour améliorer votre score, ou attendre le groupe."}</p>${card(today, "done")}` : card(today, "today"))
      : `<p class="muted">Le formateur n'a pas encore ouvert de niveau. Il l'ouvrira pendant l'atelier : il apparaîtra ici.</p>`}</div>`);
    if (catch_.length) parts.push(`<div class="gp-sec catch"><h3>⏪ À rattraper <small>· le groupe les a faits pendant votre absence</small></h3>${catch_.map(m => card(m, "catchup")).join("")}</div>`);
    if (dones.length && !(todayDone && dones.length === 1)) parts.push(`<details class="gp-sec done"><summary>✓ Déjà faits (${dones.length}) <small>· pour revoir ou améliorer un score</small></summary>${dones.filter(m => !(todayDone && m.id === today.id)).map(m => card(m, "done")).join("")}</details>`);
    if (later.length) parts.push(`<div class="gp-sec later"><h3>🔒 Pour les prochains ateliers</h3><p class="gp-later">${later.map(m => `<span>Niv. ${idx(m)} · ${esc(C.missions[m.type]?.short || missionLabel(m))}</span>`).join("")}</p><small class="muted">On les découvrira ensemble, dans l'ordre.</small></div>`);
    return `<div class="parcours-block group-mode"><div class="parcours-head"><strong>${esc(g[0].parcoursLabel || "Parcours")}</strong><span>${done} / ${g.length} faits</span></div>
      ${stripHTML(g, cats)}${parts.join("")}</div>`;
  }
  /** Bandeau en haut : ce que le groupe fait maintenant (pendant l'atelier). */
  function nowBanner(groups) {
    const w = state.workshop;
    if (!AN.gate.groupMode(w) || !AN.gate.sessionOn(w)) return "";
    const todays = Object.values(groups).map(g => AN.gate.today(g, w)).filter(Boolean).sort((a, b) => w.levels[AN.gate.keyOf(b)] - w.levels[AN.gate.keyOf(a)]);
    const t = todays[0]; if (!t) return "";
    const ok = succeeded(t);
    return `<div class="now-banner ${ok ? "ok" : ""}"><span class="nb-ic" aria-hidden="true">📍</span><div><small>En atelier, aujourd'hui, tout le groupe fait :</small><strong>${esc(missionLabel(t))}</strong>${ok ? `<small>✅ Vous l'avez terminé.</small>` : ""}</div>
      ${ok ? "" : `<button type="button" class="primary" data-open-mission="${t.id}">${t.status === "in_progress" ? "Continuer" : "Commencer"}</button>`}</div>`;
  }

  function renderDashboard() {
    if (!state.seat) return;
    document.querySelectorAll("[data-student-name]").forEach(e => e.textContent = state.seat.displayName || "");
    $("#studentWorkshopLabel").textContent = `${state.workshop?.name || "Atelier"} · niveau ${levelName(state.seat.level || "beginner")}`;
    const { groups, solo, locked } = orderedMissions();
    const parts = [];
    const gm = AN.gate.groupMode(state.workshop);
    if (gm) parts.push(nowBanner(groups));
    Object.values(groups).forEach(g => {
      if (gm) return parts.push(groupBlock(g));
      const done = g.filter(m => m.status === "done").length;
      parts.push(`<div class="parcours-block"><div class="parcours-head"><strong>${esc(g[0].parcoursLabel || "Parcours")}</strong><span>${done} / ${g.length}</span></div>
        <div class="progress-track light"><span style="width:${(done / g.length) * 100}%"></span></div>
        ${g.map((m, i) => missionCard(m, locked.has(m.id), i ? (m.type === "custom" ? "" : C.missions[g[i - 1].type]?.short) : "")).join("")}</div>`);
    });
    solo.forEach(m => parts.push(missionCard(m, false)));
    $("#studentMissions").innerHTML = parts.length ? parts.join("") : `<div class="empty-mission"><div class="big">☕</div><p>Aucune mission pour le moment.<br>Le formateur va vous en attribuer une : elle apparaîtra ici automatiquement.</p></div>`;

    const unread = state.messages.filter(m => m.from !== "student" && !m.readByStudent).length;
    $("#studentUnread").textContent = unread ? `${unread} nouveau${unread > 1 ? "x" : ""}` : "à jour";
    $("#studentUnread").classList.toggle("alert-pill", unread > 0);
    const last = state.messages.slice(-3).reverse();
    $("#studentMessagesPreview").innerHTML = last.length ? last.map(m => `<div class="message-box ${m.from !== "student" && !m.readByStudent ? "unread" : ""}"><strong>${esc(m.subject || "Message")}</strong><br><small>${esc(m.text.slice(0, 100))}${m.text.length > 100 ? "…" : ""}</small></div>`).join("") : "<p class='muted'>Aucun message.</p>";

    const a = state.achievements;
    $("#studentAchievements").innerHTML = a.length
      ? a.sort((x, y) => (x.at || 0) - (y.at || 0)).map(x => `<div class="achievement done"><b>✓ ${esc(x.label)}</b><span>${x.at ? new Date(x.at).toLocaleDateString("fr-FR") : "Réussi"}</span></div>`).join("")
      : '<div class="achievement"><b>Votre carnet est vide</b><span>Vos réussites apparaîtront ici.</span></div>';
    $("#printCarnetBtn").classList.toggle("hidden", !state.missions.some(succeeded));
    renderReview();
    renderBilan();
  }

  function refreshVisible() {
    const screen = document.body.dataset.screen;
    if (screen === "studentDashboard") renderDashboard();
    if (screen === "studentMessages") renderMessages();
  }

  /* ---------- mission ---------- */
  function openMission(id) {
    const m = state.missions.find(x => x.id === id);
    if (!m) return;
    state.currentMissionId = id;
    show("missionScreen");
    // Start analytics tracking for this mission
    AN.missions.open(m);
  }
  function backToDashboard() {
    AN.missions.close();
    state.currentMissionId = null;
    state.store?.updateMySeat(...W(), { activity: null, lastSeen: Date.now() }).catch(() => {});
    show("studentDashboard");
    renderDashboard();
  }

  /* ---------- messagerie ---------- */
  function openMessages(fromMission = false) {
    state.returnToMission = fromMission && !!state.currentMissionId;
    $("#messagesBack").textContent = state.returnToMission ? "← Revenir à ma mission" : "← Mon espace";
    show("studentMessages");
    renderMessages();
  }
  function renderMessages() {
    const who = m => m.from === "teacher" ? "Formateur" : m.from === "system" ? "Service (simulation)" : "Moi";
    $("#studentThread").innerHTML = state.messages.length
      ? state.messages.map(m => `<div class="bubble ${m.from === "student" ? "me" : "them"} ${m.from === "system" ? "auto" : ""}"><div class="bubble-meta">${who(m)} · ${timeAgo(m.createdAt)}</div><strong>${esc(m.subject || "Message")}</strong><br>${esc(m.text).replace(/\n/g, "<br>")}</div>`).join("")
      : '<div class="empty-state">Aucun message pour le moment.</div>';
    const th = $("#studentThread"); th.scrollTop = th.scrollHeight;
    const unread = state.messages.filter(m => m.from !== "student" && !m.readByStudent).map(m => m.id);
    if (unread.length) state.store.markRead(...W(), unread, "student").catch(() => {});
  }
  async function sendStudentMessage() {
    const ta = $("#studentReplyText");
    const t = ta.value.trim(); if (!t) return;
    const msg = AN.model.newMessage({ workshopId: state.workshop.id, seatId: state.seat.id, teacherUid: state.workshop.teacherUid, from: "student", subject: "Message de " + state.seat.displayName, text: t });
    ta.value = "";
    await state.store.sendMessage(...W(), msg).catch(e => toast(e.message, "bad"));
  }

  /* ---------- fiche-mémo ---------- */
  function printMemo(missions) {
    const blocks = missions.map(m => {
      const label = m.type === "custom" ? (m.custom?.title || "Mission personnalisée") : C.label(m.type);
      const pts = C.memos[m.type] || [];
      return `<section class="memo-block"><h2>${C.icon(m.type)} ${esc(label)}</h2><ul>${pts.map(p => `<li>${esc(p)}</li>`).join("")}</ul></section>`;
    }).join("");
    AN.util.printHTML(`<div class="memo-sheet"><header><h1>Ce que j'ai appris</h1><p>${esc(state.seat?.displayName || "")} — ${esc(state.workshop?.name || "Atelier numérique")} — ${new Date().toLocaleDateString("fr-FR")}</p></header>${blocks}<footer>Atelier numérique · Médiathèque — À garder près de l'ordinateur ✂</footer></div>`);
  }

  /* ---------- liaison de l'interface ---------- */
  function bind() {
    const doJoin = async () => {
      const msg = $("#studentJoinMsg"); msg.className = "msg"; msg.textContent = "";
      const wc = $("#joinWorkshopCode").value.replace(/\D/g, ""), sc = $("#joinSeatCode").value.replace(/\D/g, "");
      if (wc.length !== 6 || sc.length !== 4) { msg.className = "msg bad"; msg.textContent = "Vérifiez vos codes : le code de l'atelier a 6 chiffres, votre code participant en a 4."; return; }
      const btn = $("#joinStudentBtn"); btn.disabled = true; btn.textContent = "Connexion…";
      try { await join(wc, sc); } catch (e) { msg.className = "msg bad"; msg.textContent = e.message; }
      finally { btn.disabled = false; btn.textContent = "Continuer"; }
    };
    $("#joinStudentBtn").addEventListener("click", doJoin);
    ["#joinWorkshopCode", "#joinSeatCode"].forEach(s => $(s).addEventListener("keydown", e => { if (e.key === "Enter") doJoin(); }));
    $("#joinWorkshopCode").addEventListener("input", e => { e.target.value = e.target.value.replace(/\D/g, "").slice(0, 6); if (e.target.value.length === 6) $("#joinSeatCode").focus(); });
    $("#joinSeatCode").addEventListener("input", e => { e.target.value = e.target.value.replace(/\D/g, "").slice(0, 4); });

    const saveName = async () => {
      const name = $("#studentDisplayName").value.trim().replace(/\s+/g, " ").slice(0, 30);
      const msg = $("#studentNameMsg");
      if (!name) { msg.className = "msg bad"; msg.textContent = "Écrivez un prénom ou un pseudo."; return; }
      state.seat.displayName = name;
      try { await state.store.updateMySeat(...W(), { displayName: name, lastSeen: Date.now() }); }
      catch (e) { msg.className = "msg bad"; msg.textContent = e.message; return; }
      show("studentDashboard"); renderDashboard(); renderHelpButton();
    };
    $("#saveStudentNameBtn").addEventListener("click", saveName);
    $("#studentDisplayName").addEventListener("keydown", e => { if (e.key === "Enter") saveName(); });

    $("#studentLogoutBtn").addEventListener("click", leave);
    $("#studentMissions").addEventListener("click", e => { const r = e.target.closest("[data-retry-mission]"); if (r) return retryMission(r.dataset.retryMission, r.dataset.retryLevel); const b = e.target.closest("[data-open-mission]"); if (b) openMission(b.dataset.openMission); });
    $("#studentReview")?.addEventListener("click", reviewClick);
    $("#cycleBtn")?.addEventListener("click", () => AN.cycle.show({ name: state.seat?.displayName || "", group: state.workshop?.name || "", missions: state.missions, seat: state.seat, workshop: state.workshop }));
    $("#studentBilan")?.addEventListener("click", e => { const r = e.target.closest("[data-retry-mission]"); if (r) retryMission(r.dataset.retryMission, r.dataset.retryLevel); });
    $("#openMessagesBtn").addEventListener("click", () => openMessages(false));
    $("#backStudentDash").addEventListener("click", backToDashboard);
    $("#missionRestart").addEventListener("click", async () => { if (await AN.util.confirmBox({ title: "Recommencer la mission ?", text: "Vous repartirez de la première étape.", ok: "Recommencer" })) AN.missions.restart(); });
    $("#missionInbox").addEventListener("click", () => openMessages(true));
    $("#messagesBack").addEventListener("click", () => {
      if (state.returnToMission && state.currentMissionId) { show("missionScreen"); const m = state.missions.find(x => x.id === state.currentMissionId); if (m) AN.missions.open(m); }
      else backToDashboard();
    });
    $("#sendStudentReply").addEventListener("click", sendStudentMessage);
    $("#studentReplyText").addEventListener("keydown", e => { if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) sendStudentMessage(); });
    $("#helpBtn").addEventListener("click", toggleHelp);
    $("#printCarnetBtn").addEventListener("click", () => printMemo(state.missions.filter(succeeded)));
    document.addEventListener("visibilitychange", () => { if (!document.hidden && state.seat) state.store.updateMySeat(...W(), { lastSeen: Date.now() }).catch(() => {}); });
  }

  AN.student = { state, bind, toggleHelp, resume, reset, join, updateMission, addAchievement, sendSystemMessage, sendToTeacher, reportActivity, saveQuizHistory, backToDashboard, openMessages, printMemo, renderDashboard };
})(window.AN);
