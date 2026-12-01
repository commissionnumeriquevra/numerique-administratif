/* =========================================================
   Moteur des missions
   Chaque mission s'enregistre avec :
     AN.missions.register("type", { steps: n, theme: "quiz", render(ctx) { ... } })
   ctx fournit tout ce qu'il faut : étape, aide par niveau,
   messages automatiques, réussites, écran final + quiz + fiche-mémo.
   Les clics sont délégués : <button data-act="nom"> -> ctx.act("nom", fn)
   ========================================================= */
(function (AN) {
  "use strict";
  const { $, esc } = AN.util;
  const registry = {};
  let current = null; // { ctx, def }

  function register(type, def) { registry[type] = def; }

  const box = () => $("#missionContent");

  // Délégation d'événements unique par zone de mission (élève ou projection formateur)
  function installDelegation(el) {
    if (!el || el.dataset.delegated) return;
    el.dataset.delegated = "1";
    const route = (attr, store) => e => {
      const cur = el.__an;
      if (!cur) return;
      const t = e.target.closest(`[${attr}]`);
      if (!t || !el.contains(t)) return;
      const fn = cur.ctx[store][t.getAttribute(attr)];
      if (fn) fn(t, e);
    };
    el.addEventListener("click", route("data-act", "_acts"));
    el.addEventListener("dblclick", route("data-dbl", "_dbls"));
    el.addEventListener("change", route("data-change", "_changes"));
    el.addEventListener("input", route("data-input", "_inputs"));
    el.addEventListener("keydown", e => {
      // Entrée sur un élément non-bouton marqué data-act / data-dbl (ex : fichier dans l'explorateur)
      const cur = el.__an;
      if (e.key !== "Enter" || !cur) return;
      const t = e.target.closest("[data-dbl],[data-act]");
      if (!t || t.tagName === "BUTTON" || t.tagName === "INPUT" || t.tagName === "TEXTAREA") return;
      e.preventDefault();
      const name = t.getAttribute("data-dbl") || t.getAttribute("data-act");
      const fn = (t.hasAttribute("data-dbl") ? cur.ctx._dbls : cur.ctx._acts)[name];
      if (fn) fn(t, e);
    });
  }

  /** API « factice » pour jouer une mission en projection : rien n'est enregistré. */
  function demoApi(onBack) {
    const noop = async () => {};
    return {
      state: { seat: { displayName: "le groupe", quizHistory: {} }, messages: [] },
      reportActivity() {}, updateMission: noop, sendSystemMessage: noop, sendToTeacher: noop, addAchievement: noop, saveQuizHistory: noop,
      printMemo: m => AN.student.printMemo(m), backToDashboard: onBack || (() => {}), openMessages() { AN.util.toast("En projection, la messagerie n'est pas disponible.", "info"); }
    };
  }

  function makeCtx(mission, def, opts = {}) {
    const S = opts.api || AN.student;
    const demo = !!opts.demo;
    const ctx = {
      m: mission,
      def,
      demo,
      api: S,
      level: mission.level || "beginner",
      name: S.state.seat?.displayName || "Participant",
      box: opts.box || box(),
      local: {},
      _acts: {}, _dbls: {}, _changes: {}, _inputs: {}, _cleanups: [],
      // Observables de l'essai (jamais le temps ni la vitesse) : aide demandée, corrections, blocages.
      _obs: { help: 0, hints: 0, hintMax: 0, corr: 0, spin: 0, run: 0, lastFix: "", lastAt: 0, spinAt: 0 },
      attemptMeta() {
        const o = ctx._obs;
        // « Avec aide » = indice demandé ou formateur appelé pendant l'essai (aide réellement utilisée).
        // Lieu : « atelier » si l'essai a lieu pendant une séance démarrée par le formateur, sinon « maison ».
        // Rien n'est noté si le formateur n'a jamais utilisé le bouton « Démarrer l'atelier ».
        const ses = AN.student?.state?.workshop?.session;
        const now = Date.now();
        const where = ses ? (now >= ses.start && now < ses.end ? "atelier" : "maison") : null;
        return { where, lvl: ctx.level, aided: o.hints > 0 || o.help > 0, hints: o.hints, hintMax: o.hintMax, help: o.help, corr: o.corr, spin: o.spin, v: 2 };
      },

      act(name, fn) { ctx._acts[name] = fn; },
      dbl(name, fn) { ctx._dbls[name] = fn; },
      change(name, fn) { ctx._changes[name] = fn; },
      input(name, fn) { ctx._inputs[name] = fn; },
      onCleanup(fn) { ctx._cleanups.push(fn); },

      byLevel(o) { return o[ctx.level] ?? o.beginner; },
      isBeginner() { return ctx.level === "beginner"; },

      progress(step, total = def.steps || 3) {
        const label = step >= total ? "Terminé ✅" : `Partie ${step + 1} sur ${total}`;
        if (total <= 1 && step < total) return "";
        return `<div class="mp-wrap"><span class="mp-label">${label}</span><div class="mission-progress" role="progressbar" aria-valuemin="0" aria-valuemax="${total}" aria-valuenow="${step}" aria-label="Étape ${Math.min(step + 1, total)} sur ${total}">${Array.from({ length: total }, (_, i) => `<i class="${i < step ? "done" : i === step ? "current" : ""}"></i>`).join("")}</div></div>`;
      },
      /** Indices à la demande (3 niveaux, dossier P8) : 1. relire l'étape · 2. l'astuce de l'exercice · 3. le formateur.
          L'astuce n'est proposée qu'aux niveaux listés (par défaut Débutant) ; aux autres niveaux : indices 1 et 3. */
      help(text, levels = ["beginner"]) {
        const tip = levels.includes(ctx.level) ? text : "";
        return `<div class="hint-box" data-hint-box><template data-hint-tip>${tip}</template>
          <button type="button" class="hint-btn" data-hint-next>💡 Besoin d'un indice ?</button><div class="hint-out" aria-live="polite"></div></div>`;
      },
      header(eyebrow, title, step) {
        return `<div class="mx-head"><div class="mx-title"><p class="eyebrow">${esc(eyebrow)}</p><h1>${esc(title)}</h1></div>${step != null ? ctx.progress(step) : ""}</div>`;
      },

      html(markup) {
        ctx._acts = {}; ctx._dbls = {}; ctx._changes = {}; ctx._inputs = {};
        ctx.box.innerHTML = markup;
        AN.a11y?.decorate(ctx.box);
      },
      render() { def.render(ctx); },
      async go(step) {
        ctx.m.step = step;
        if (ctx.m.status !== "done") ctx.m.status = "in_progress";
        // Une mission déjà réussie reste « terminée » pour le formateur pendant un nouvel essai.
        const patch = ctx.m.completedAt ? { step } : { step, status: ctx.m.status };
        if (!ctx.m.startedAt) { ctx.m.startedAt = Date.now(); patch.startedAt = ctx.m.startedAt; }
        S.reportActivity(ctx.m, step, def.steps || 3);
        await S.updateMission(ctx.m.id, patch).catch(e => console.warn(e));
        def.render(ctx);
      },
      async autoMessage(subject, text) { await S.sendSystemMessage(subject, text).catch(e => console.warn(e)); },
      async achievement(key, label) { await S.addAchievement(key, label).catch(e => console.warn(e)); },

      /** Marque la mission terminée et affiche l'écran final (bravo + quiz + fiche-mémo). */
      async complete({ key, label, text, theme }) {
        if (key) await ctx.achievement(key, label);
        const total = def.steps || 3;
        ctx.m.step = total; ctx.m.status = "done"; ctx.m.completedAt = Date.now();
        S.reportActivity(ctx.m, total, total);
        await S.updateMission(ctx.m.id, { step: total, status: "done", completedAt: ctx.m.completedAt }).catch(e => console.warn(e));
        ctx.finalScreen({ text, theme: theme === null ? null : (theme || def.theme) });
      },
      /** Note sur 20 : enregistrée comme score de la mission (visible formateur et analytics).
          On garde aussi le meilleur score, le nombre d'essais, l'historique et les points manqués. */
      async saveGrade(points, max, items) {
        const score = max ? Math.round((20 * points) / max) : 20;
        const missed = (items || []).filter(i => !i.ok).slice(0, 8).map(i => ({ key: String(i.key || i.label || "").slice(0, 40), label: String(i.label || "").replace(/<[^>]+>/g, "").slice(0, 140), why: String(i.why || "").replace(/<[^>]+>/g, "").slice(0, 200) }));
        // erreurs récurrentes : chaque essai garde les CLÉS des critères manqués ; les libellés sont rangés une fois (score.ml)
        const meta = { ...ctx.attemptMeta(), miss: missed.map(i => i.key) };
        ctx.m.score = mergeScore(ctx.m.score, score, 20, { graded: true, missed, meta });
        const ml = { ...(ctx.m.score.ml || {}) };
        missed.forEach(i => { ml[i.key] = { label: i.label, why: i.why }; });
        ctx.m.score.ml = ml;
        ctx._graded = true;
        await S.updateMission(ctx.m.id, { score: ctx.m.score }).catch(() => {});
        return score;
      },
      finalScreen({ text, theme, questions }) {
        const total = def.steps || 3;
        ctx.html(`
          <p class="eyebrow">${demo ? "Exercice collectif terminé" : "Mission terminée"}</p>
          <h1>Bravo ${esc(ctx.name)} 🎉</h1>
          ${ctx.progress(total, total)}
          <div class="alert good" data-speak>${text || "Vous avez terminé cette mission."}</div>
          ${demo ? "" : scoreSummary(ctx.m.score)}
          ${!demo && ctx.m.score?.history?.length && ctx.m.score.history[ctx.m.score.history.length - 1].conf == null && ctx.m.score.history[ctx.m.score.history.length - 1].at > Date.now() - 600000 ? `<div class="conf-ask" data-speak><strong>Une dernière petite question, pour vous :</strong> pourriez-vous refaire cela seul(e), chez vous ?
            <div class="conf-btns"><button type="button" class="secondary" data-act="conf" data-v="0">🌱 Pas encore</button><button type="button" class="secondary" data-act="conf" data-v="1">📄 Avec un mémo</button><button type="button" class="secondary" data-act="conf" data-v="2">💪 Oui, seul(e)</button></div>
            <small class="muted">Il n'y a pas de mauvaise réponse : cela aide le formateur à vous accompagner.</small></div>` : ""}
          <section class="quiz" id="missionQuiz" aria-live="polite"></section>
          <div class="final-actions">
            ${demo ? "" : `<button type="button" class="secondary" data-act="retry">↺ Recommencer pour améliorer mon score</button>`}
            ${demo ? "" : `<button type="button" class="secondary" data-act="memo">🖨 Imprimer ma fiche-mémo</button>`}
            <button type="button" class="primary" data-act="back">${demo ? "Terminer la projection" : "Retour à mon espace →"}</button>
          </div>`);
        ctx.act("memo", () => S.printMemo([ctx.m]));
        ctx.act("retry", () => restart());
        ctx.act("conf", t => {
          const v = +t.dataset.v, sc = ctx.m.score; if (!sc?.history?.length) return;
          sc.history[sc.history.length - 1].conf = v;
          S.updateMission(ctx.m.id, { score: sc }).catch(() => {});
          const box = ctx.box.querySelector(".conf-ask");
          if (box) box.innerHTML = `<strong>Merci !</strong> ${["Pas de souci : on la refera ensemble, à votre rythme.", "Bonne idée : imprimez votre fiche-mémo ci-dessous.", "Super ! Un petit rappel dans quelques jours confirmera que c'est bien retenu."][v]}`;
        });
        ctx.act("back", () => S.backToDashboard());
        const qs = questions || (ctx.m.type === "custom" ? ctx.m.custom?.questions : null);
        if (theme || (qs && qs.length)) {
          AN.quiz.mount(ctx.box.querySelector("#missionQuiz"), {
            theme, level: ctx.level, questions: qs || undefined,
            history: S.state.seat?.quizHistory || {},
            onHistory: h => S.saveQuizHistory(h),
            onDone: (score, total) => {
              if (total) {
                // Mission notée : le quiz de fin est rangé à part. Sinon, le quiz est le score de la mission.
                ctx.m.score = (ctx._graded || ctx.m.score?.graded)
                  ? { ...ctx.m.score, quiz: { s: score, t: total } }
                  : mergeScore(ctx.m.score, score, total, { graded: false, missed: [], meta: ctx.attemptMeta() });
                S.updateMission(ctx.m.id, { score: ctx.m.score }).catch(() => {});
              }
            }
          });
        } else {
          ctx.box.querySelector("#missionQuiz")?.remove();
        }
      }
    };
    return ctx;
  }

  /* ---------- scores : meilleur score, essais, historique ---------- */
  const pct = (s, t) => (t ? s / t : 0);
  function mergeScore(prev, score, total, { graded, missed, meta }) {
    const p = prev || {};
    const bestPrev = p.best || (p.total ? { s: p.score, t: p.total } : null);
    const best = !bestPrev || pct(score, total) >= pct(bestPrev.s, bestPrev.t) ? { s: score, t: total } : bestPrev;
    const history = [...(p.history || (p.total ? [{ s: p.score, t: p.total, at: p.at || 0 }] : [])), { s: score, t: total, at: Date.now(), ...(meta || {}) }].slice(-10);
    // score/total = le MEILLEUR score (c'est ce que voit le formateur) ; last = le dernier essai.
    const keepMissed = best.s === score && best.t === total ? (missed || []) : (p.missed || []);
    return { ...p, score: best.s, total: best.t, last: { s: score, t: total }, graded: !!graded || !!p.graded, best, attempts: history.length, history, missed: keepMissed, lastMissed: missed || [], at: Date.now() };
  }
  function scoreSummary(sc) {
    if (!sc?.total) return "";
    const best = sc.best || { s: sc.score, t: sc.total };
    const n = sc.attempts || 1;
    const hist = (sc.history || []).length > 1 ? sc.history.map(h => `${h.s}`).join(" → ") : "";
    return `<div class="score-summary"><div class="score-big ${AN.scoreTone(best.s, best.t)}"><b>${best.s}</b><span>/${best.t}</span></div>
      <div><strong>${n > 1 ? "Votre meilleur score" : "Votre score"}</strong><br><span class="muted">${n} essai${n > 1 ? "s" : ""}${hist ? ` : ${hist}` : ""}${n > 1 && sc.last && sc.last.s !== best.s ? ` · dernier essai ${sc.last.s}/${sc.last.t}` : ""}</span>
      ${best.s < best.t ? `<br><small>Vous pouvez recommencer pour améliorer votre score : seul le meilleur compte.</small>` : `<br><small>Score parfait ! 🌟</small>`}</div></div>`;
  }
  AN.scoreTone = (s, t) => { const r = pct(s, t); return r >= 0.7 ? "good" : r >= 0.5 ? "mid" : "low"; };
  AN.mergeScore = mergeScore;

  /* ---------- indices à la demande ---------- */
  function showHint(ctx, box) {
    const o = ctx._obs;
    const tip = box.querySelector("[data-hint-tip]")?.innerHTML.trim() || "";
    const out = box.querySelector(".hint-out"), btn = box.querySelector("[data-hint-next]");
    const shown = +(box.dataset.shown || 0);
    const steps = ["read", ...(tip ? ["tip"] : []), "call"];
    const kind = steps[shown]; if (!kind) return;
    box.dataset.shown = shown + 1;
    o.hints++; o.hintMax = Math.max(o.hintMax, kind === "read" ? 1 : kind === "tip" ? 2 : 3);
    if (kind === "read") {
      const cur = ctx.box.querySelector(".mk-tasks li.current .mk-l") || ctx.box.querySelector(".mk-tasks li.current");
      const step = cur?.textContent.replace("👉 À vous", "").replace(/^\d+\s*/, "").trim().replace(/[.!]$/, "");
      const c = ctx.box.querySelector(".consigne");
      c?.classList.add("flash"); setTimeout(() => c?.classList.remove("flash"), 1800);
      out.insertAdjacentHTML("beforeend", `<div class="hint-item h1"><b>Indice 1 :</b> relisez ${step ? `l'étape en cours : « ${esc(step)} »` : "la consigne, éclairée en haut"}. Quel est le mot important ? Cherchez-le à l'écran.</div>`);
    } else if (kind === "tip") {
      out.insertAdjacentHTML("beforeend", `<div class="hint-item h2" data-speak><b>Indice 2 :</b> ${tip}</div>`);
    } else {
      const canCall = !!AN.student?.state?.seat && !ctx.demo;
      out.insertAdjacentHTML("beforeend", `<div class="hint-item h3"><b>Toujours bloqué(e) ?</b> C'est normal, et ce n'est pas grave. ${canCall ? `Le formateur peut venir vous montrer. <button type="button" class="secondary small" data-hint-call>✋ Appeler le formateur</button>` : "Demandez au formateur de vous montrer."}</div>`);
    }
    const left = steps.length - (shown + 1);
    if (btn) { if (left > 0) btn.textContent = "💡 Un autre indice"; else btn.remove(); }
  }
  function bindHints(ctx) {
    const on = e => {
      const nx = e.target.closest("[data-hint-next]");
      if (nx) { const box = nx.closest("[data-hint-box]"); if (box) showHint(ctx, box); return; }
      if (e.target.closest("[data-hint-call]")) { if (!AN.student.state.seat?.help?.requested) AN.student.toggleHelp?.(); e.target.closest("[data-hint-call]").disabled = true; }
    };
    ctx.box.addEventListener("click", on);
    ctx.onCleanup(() => ctx.box.removeEventListener("click", on));
  }

  /* ---------- patinage improductif (dossier : P20, indicateur 4) ----------
     3 messages de correction de suite, sans réussite entre-temps : on propose de l'aide, en douceur.
     On compte les messages affichés par l'exercice (rappels bienveillants, alertes) : aucune mesure de temps. */
  const FIX = ".alert.bad, .sc-kind, .sms-verdict.bad", OK = ".alert.good";
  function watchStruggle(ctx) {
    if (typeof MutationObserver === "undefined") return;
    const o = ctx._obs;
    const obs = new MutationObserver(list => {
      for (const r of list) for (const n of r.addedNodes) {
        if (n.nodeType !== 1 || n.closest?.(".spin-help, .conf-ask, .score-summary")) continue;
        const fix = n.matches(FIX) ? n : n.querySelector?.(FIX);
        const ok = n.matches(OK) ? n : n.querySelector?.(OK);
        if (ok && !fix) { o.run = 0; continue; }
        if (!fix) continue;
        const txt = fix.textContent.trim().slice(0, 80), now = Date.now();
        if (txt === o.lastFix && now - o.lastAt < 400) continue; // même message ré-affiché par un simple rafraîchissement
        o.lastFix = txt; o.lastAt = now; o.corr++; o.run++;
        if (o.run >= 3 && now - o.spinAt > 120000) { o.spin++; o.spinAt = now; o.run = 0; offerHelp(ctx); }
      }
    });
    obs.observe(ctx.box, { childList: true, subtree: true });
    ctx.onCleanup(() => obs.disconnect());
  }
  function offerHelp(ctx) {
    ctx.box.querySelector(".spin-help")?.remove();
    const d = document.createElement("div");
    d.className = "spin-help"; d.setAttribute("role", "status");
    d.innerHTML = `<strong>🤝 Cette étape demande souvent un second regard.</strong> C'est normal, et ce n'est pas grave.
      <div class="spin-btns"><button type="button" class="primary" data-spin="call">✋ Appeler le formateur</button><button type="button" class="secondary" data-spin="tip">💡 Voir un indice</button><button type="button" class="ghost-btn" data-spin="close">Je continue seul(e)</button></div>`;
    const head = ctx.box.querySelector(".mx-head");
    head ? head.after(d) : ctx.box.prepend(d);
    d.addEventListener("click", e => {
      const b = e.target.closest("[data-spin]"); if (!b) return;
      if (b.dataset.spin === "call") { if (!AN.student.state.seat?.help?.requested) AN.student.toggleHelp?.(); }
      if (b.dataset.spin === "tip") {
        const box = ctx.box.querySelector("[data-hint-box]");
        if (box) { showHint(ctx, box); box.scrollIntoView({ behavior: "smooth", block: "center" }); }
        else { const c = ctx.box.querySelector(".consigne"); c?.scrollIntoView({ behavior: "smooth", block: "center" }); c?.classList.add("flash"); setTimeout(() => c?.classList.remove("flash"), 1600); }
      }
      d.remove();
    });
  }

  function open(mission) {
    close();
    const el = box();
    installDelegation(el);
    const def = registry[mission.type];
    if (!def) {
      el.innerHTML = `<div class="alert bad">Cette mission n'est pas disponible dans cette version.</div>`;
      return;
    }
    if (AN.gate?.locked(mission, AN.student?.state?.workshop)) {
      box().innerHTML = `<div class="alert info"><strong>🔒 Cette mission sera ouverte pendant l'atelier.</strong><br>Votre formateur la débloquera en séance. Ensuite, vous pourrez la refaire à la maison autant de fois que vous voulez.</div>
        <button type="button" class="secondary" onclick="AN.student.backToDashboard()">← Mes missions</button>`;
      return;
    }
    const ctx = makeCtx({ ...mission }, def);
    current = { ctx, def };
    el.__an = current;
    // ouverte pendant l'atelier : on note le début tout de suite, pour qu'elle reste ouverte à la maison
    if (mission.locked && !mission.startedAt) {
      ctx.m.startedAt = Date.now();
      Promise.resolve(AN.student.updateMission?.(ctx.m.id, { startedAt: ctx.m.startedAt })).catch(e => console.warn(e));
    }
    watchStruggle(ctx);
    bindHints(ctx);
    AN.student.reportActivity(ctx.m, ctx.m.step || 0, def.steps || 3);
    if (mission.status === "done") ctx.finalScreen({ text: "Vous avez déjà réussi cette mission. Vous pouvez la recommencer pour améliorer votre score, ou imprimer votre fiche-mémo.", theme: def.theme });
    else def.render(ctx);
  }

  function close() {
    if (current) current.ctx._cleanups.forEach(fn => { try { fn(); } catch (e) {} });
    if (current?.ctx.box) current.ctx.box.__an = null;
    current = null;
  }

  /** Joue une mission dans un conteneur quelconque, sans rien enregistrer (projection collective). */
  function openDemo(type, el, { level = "beginner", onBack } = {}) {
    installDelegation(el);
    const def = registry[type];
    if (!def) { el.innerHTML = `<div class="alert bad">Exercice indisponible.</div>`; return () => {}; }
    const ctx = makeCtx({ id: "demo_" + type, type, level, step: 0, status: "assigned" }, def, { box: el, demo: true, api: demoApi(onBack) });
    el.__an = { ctx, def };
    bindHints(ctx);
    def.render(ctx);
    return () => { ctx._cleanups.forEach(fn => { try { fn(); } catch (e) {} }); el.__an = null; };
  }

  /** Relance la mission depuis le début (bouton « Recommencer »). */
  function restart({ level } = {}) {
    if (!current) return;
    // « Refaire sans les astuces » : niveau plus exigeant pour cet essai seulement (rien n'est modifié côté formateur).
    const m = { ...current.ctx.m, step: 0, status: "in_progress", ...(level ? { level } : {}) };
    AN.student.updateMission(m.id, m.completedAt ? { step: 0 } : { step: 0, status: "in_progress" }).catch(() => {});
    open(m);
  }

  AN.missions = { register, open, openDemo, close, restart, has: t => !!registry[t], get: t => registry[t], get current() { return current; } };
})(window.AN);
