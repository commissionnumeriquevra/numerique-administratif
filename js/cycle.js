/* =========================================================
   BILAN DE FIN DE CYCLE — une page à lire (participant et formateur)
   Ce que je sais faire · ce que je fais avec un peu d'aide · ce qu'il me reste à travailler
   · mes progrès · comment continuer. Fondé sur AN.learning (stades, règles de décision).
   ========================================================= */
(function (AN) {
  "use strict";
  const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const on20 = (s, t) => (t ? Math.round((20 * s) / t) : 0);

  function html({ name, group, missions, seat, workshop = {}, forTeacher = false }) {
    const L = AN.learning;
    const prof = L.profileFor(missions, seat, workshop);
    const started = prof.filter(p => p.att.length || p.stage >= 3);
    const master = started.filter(p => p.stage >= 6);
    const alone = started.filter(p => p.stage === 4 || p.stage === 5);
    const aided = started.filter(p => p.stage === 3);
    const todo = started.filter(p => p.stage === 0);
    // à découvrir : d'abord les compétences dont les bases sont en place (graphe des prérequis)
    const readyIds = new Set(L.readyNext(missions, seat, workshop).map(sk => sk.id));
    const notYet = L.SKILLS.filter(sk => !started.some(p => p.sk.id === sk.id)).sort((a, b) => readyIds.has(b.id) - readyIds.has(a.id));
    const you = forTeacher ? "" : "Je ";
    const sec = (icon, title, lead, items) => items.length ? `<section class="cy-sec"><h2>${icon} ${title}</h2>${lead ? `<p class="cy-lead">${lead}</p>` : ""}<ul class="cy-list">${items.join("")}</ul></section>` : "";
    const li = (p, extra = "") => `<li><span class="cy-ic">${p.sk.icon}</span><span><b>${esc(p.sk.label)}</b><br><small>${esc(forTeacher ? L.STAGES[p.stage].short : L.STAGES[p.stage].me)}</small>${extra}</span></li>`;

    // conseils pour la suite : une ligne par compétence à travailler (règles du dossier)
    const advice = [...todo, ...aided, ...alone].map(p => ({ p, d: L.decide(p) })).filter(x => x.d && x.d.kind !== "real").slice(0, 5);
    const missedOf = p => p.missed.slice(0, 2).map(i => `<li>${esc(i.label)}${i.why ? ` — <i>${esc(i.why)}</i>` : ""}</li>`).join("");
    const ups = missions.map(m => { const h = m.score?.history || []; return h.length >= 2 && h[h.length - 1].s / h[h.length - 1].t > h[0].s / h[0].t ? m : null; }).filter(Boolean).slice(0, 3);
    const label = m => (m.type === "custom" ? (m.custom?.title || "Mission") : AN.catalog.label(m.type));

    const intro = started.length
      ? (forTeacher
        ? `<b>${started.length}</b> compétence${started.length > 1 ? "s" : ""} travaillée${started.length > 1 ? "s" : ""} · <b>${master.length + alone.length}</b> réussie${master.length + alone.length > 1 ? "s" : ""} sans aide${master.length ? ` (dont <b>${master.length}</b> retenue${master.length > 1 ? "s" : ""} à 7 jours)` : ""} · <b>${aided.length}</b> avec aide · <b>${todo.length}</b> à retravailler.`
        : `J'ai travaillé sur <b>${started.length} compétence${started.length > 1 ? "s" : ""}</b>. ${master.length + alone.length ? `J'en réussis <b>${master.length + alone.length}</b> seul(e)${master.length ? `, dont <b>${master.length}</b> bien retenue${master.length > 1 ? "s" : ""} dans le temps` : ""}.` : "Je réussis encore avec de l'aide : c'est le début normal."}`)
      : `Pas encore de mission terminée : ce bilan se remplira au fil des ateliers.`;

    return `<div class="cy-page">
      <header class="cy-head"><p class="cy-kicker">Bilan de fin de cycle · ${esc(new Date().toLocaleDateString("fr-FR", { day: "numeric", month: "long", year: "numeric" }))}</p>
        <h1>${forTeacher ? esc(name) : `Bravo ${esc(name)} !`}</h1><p>${esc(group || "")}</p><p class="cy-intro">${intro}</p></header>
      ${sec("🌟", forTeacher ? "Acquis" : "Ce que je maîtrise", "Réussi seul(e), et encore réussi plus d'une semaine après : c'est acquis.", master.map(p => li(p)))}
      ${sec("💪", forTeacher ? "Réussi sans aide" : "Ce que je sais faire seul(e)", "Réussi sans indice. Le refaire dans quelques jours permettra de bien le retenir.", alone.map(p => li(p)))}
      ${sec("🤝", forTeacher ? "Réussi avec aide" : "Ce que je fais avec un peu d'aide", "Réussi avec un indice ou le formateur. Prochaine étape : essayer sans indice.", aided.map(p => li(p)))}
      ${sec("🎯", forTeacher ? "À retravailler" : "Ce qu'il me reste à travailler", "Pas encore réussi : c'est normal, on y retourne tranquillement.", todo.map(p => li(p, p.missed.length ? `<ul class="cy-miss">${missedOf(p)}</ul>` : "")))}
      ${advice.length ? `<section class="cy-sec cy-next"><h2>➡️ ${forTeacher ? "Pistes pour la suite" : "Mes prochains pas"}</h2><ol class="cy-steps">${advice.map(x => `<li><b>${x.p.sk.icon} ${esc(x.p.sk.label)}</b><br>${esc(forTeacher ? x.d.pro : x.d.me)}${!forTeacher && x.p.missed.length && x.d.kind !== "repeat" && x.d.kind !== "recall" ? `<ul class="cy-miss">${missedOf(x.p)}</ul>` : ""}</li>`).join("")}</ol></section>` : ""}
      ${ups.length ? sec("📈", forTeacher ? "Progrès" : "Mes progrès", "", ups.map(m => { const h = m.score.history; return `<li><span class="cy-ic">📈</span><span><b>${esc(label(m))}</b><br><small>de ${on20(h[0].s, h[0].t)} à ${on20(h[h.length - 1].s, h[h.length - 1].t)}/20</small></span></li>`; })) : ""}
      ${notYet.length ? `<section class="cy-sec"><h2>🧭 ${forTeacher ? "Compétences pas encore abordées" : "À découvrir ensuite"}</h2>${readyIds.size ? `<p class="cy-lead">${forTeacher ? "En vert : les bases sont en place (prérequis travaillés)." : "En vert : vous avez déjà les bases pour vous lancer."}</p>` : ""}<p class="cy-tags">${notYet.slice(0, 8).map(sk => `<span class="${readyIds.has(sk.id) ? "ready" : ""}">${readyIds.has(sk.id) ? "✅ " : ""}${sk.icon} ${esc(sk.label)}</span>`).join("")}</p></section>` : ""}
      ${forTeacher ? "" : `<section class="cy-sec cy-tips"><h2>🏠 Pour continuer à la maison</h2><ul>
        <li><b>Un peu, mais souvent</b> : 10 minutes deux ou trois fois par semaine valent mieux qu'une longue séance.</li>
        <li><b>De mémoire d'abord</b> : refaites une mission sans indice, puis demandez un indice 💡 seulement si vous bloquez.</li>
        <li><b>La révision express</b> en haut de « Mon espace » vous dit quoi revoir, et quand.</li>
        <li><b>Une question ?</b> Notez-la : on la regardera ensemble au prochain atelier.</li></ul></section>`}
    </div>`;
  }

  function show(opts) {
    close();
    const d = document.createElement("div");
    d.className = "cy-overlay"; d.setAttribute("role", "dialog"); d.setAttribute("aria-modal", "true"); d.setAttribute("aria-label", "Bilan de fin de cycle");
    d.innerHTML = `<div class="cy-bar"><button type="button" class="secondary" data-cy-close>✕ Fermer</button></div>${html(opts)}`;
    d.addEventListener("click", e => { if (e.target.closest("[data-cy-close]")) close(); });
    document.addEventListener("keydown", onKey);
    document.body.appendChild(d);
    d.querySelector("[data-cy-close]").focus();
  }
  function onKey(e) { if (e.key === "Escape") close(); }
  function close() { document.querySelector(".cy-overlay")?.remove(); document.removeEventListener("keydown", onKey); }

  AN.cycle = { html, show, close };
})(window.AN);
