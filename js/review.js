/* =========================================================
   RÉVISION EXPRESS (≈ 3 minutes) — récupération espacée (dossier : P13, P14)
   4 questions sans indice sur UNE compétence à réviser, avec explication après chaque réponse.
   Questions puisées dans les jeux en direct (déjà relus) et les banques de quiz.
   Résultat rangé dans seat.quizHistory["rev_<compétence>"] (champ autorisé pour le participant).
   Une révision montre qu'on se souvient de la règle ; elle ne fait pas monter le stade
   « sait faire » (qui demande une mission réussie), mais elle planifie le prochain rappel.
   ========================================================= */
(function (AN) {
  "use strict";
  const N = 4;
  // jeux en direct (manches à choix) et thèmes des banques de quiz, rangés par compétence
  const SOURCES = {
    souris: { games: ["sc_g_agir", "sc_g_vf", "per_geste"], banks: ["mouse_nav"] },
    clavier: { games: ["per_raccourci"], banks: ["keyboard"] },
    lire: { games: ["sc_g_agir"], banks: [] },
    dossiers: { games: ["fic_ou", "fic_tiroir", "fic_famille", "fic_nom"], banks: ["files"] },
    enregistrer: { games: ["fic_piege"], banks: ["download"] },
    retrouver: { games: ["fic_corbeille", "fic_que_faire"], banks: ["files"] },
    mail: { games: ["quel_dossier", "quel_bouton", "que_faire"], banks: [] },
    pj: { games: ["document_danger", "bon_fichier", "fic_envoi"], banks: ["missing_piece"] },
    recherche: { games: ["nav_qui", "nav_bouton", "nav_recherche", "nav_annonce"], banks: [] },
    fiable: { games: ["officiel_piege", "vrai_arnaque", "nav_piege", "nav_alerte", "nav_que_faire"], banks: ["security", "sms", "payment"] },
    compte: { games: ["acc_deconnecte", "acc_montrer"], banks: [] },
    mdp: { games: ["acc_solide", "acc_qui", "acc_code", "acc_conseiller", "acc_que_faire"], banks: ["password"] },
    fc: { games: ["fc_vf", "fc_adresse", "fc_quel_compte", "fc_portes", "fc_ou", "fc_valider", "fc_que_faire"], banks: [] },
    demarche: { games: [], banks: ["appointment", "form", "missing_piece"] },
    wifi: { games: ["wifi_ou4g", "wifi_icones", "wifi_public_ok", "wifi_diag", "wifi_que_faire"], banks: [] },
    imprimer: { games: ["per_quel", "per_reglage", "per_diag", "per_que_faire"], banks: [] }
  };
  const txt = c => (c == null ? "" : typeof c === "string" ? c : c.label ?? c.text ?? c.html ?? "");
  const shuffle = a => { const b = a.slice(); for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; } return b; };

  function pool(skillId) {
    const src = SOURCES[skillId]; if (!src) return [];
    const out = [];
    src.games.forEach(gid => {
      const g = AN.games?.get?.(gid); if (!g) return;
      let rounds = []; try { rounds = typeof g.rounds === "function" ? g.rounds() : (g.rounds || []); } catch (e) { rounds = []; }
      rounds.filter(r => r.kind === "choice" && Array.isArray(r.choices) && r.ok != null).forEach(r =>
        out.push({ q: r.prompt, choices: r.choices.map(txt), ok: r.ok, why: r.why || "", src: gid }));
    });
    src.banks.forEach(th => {
      const b = AN.quizBanks?.[th]; if (!b) return;
      [...(b.beginner || []), ...(b.intermediate || [])].forEach(x => out.push({ q: x.q, choices: x.choices, ok: x.ok, why: x.explain || "", src: th }));
    });
    return out;
  }
  function pick(skillId, n = N) {
    const all = shuffle(pool(skillId));
    // varier les sources : au plus 2 questions d'un même jeu
    const seen = {}, res = [];
    for (const q of all) { if ((seen[q.src] || 0) >= 2) continue; seen[q.src] = (seen[q.src] || 0) + 1; res.push(q); if (res.length >= n) break; }
    return res;
  }
  /** Compétence à réviser aujourd'hui : parmi celles dont le rappel est dû, celle dont la mémoire estimée
      (loi de puissance, FSRS) est la plus basse — on va chercher ce qui s'efface en premier.
      Sinon, une compétence « à risque » d'ici une semaine (prévenir l'oubli avant le prochain atelier). */
  function todaySkill(profile) {
    const ok = p => SOURCES[p.sk.id] && pool(p.sk.id).length >= N;
    const r = p => (p.mem ? p.mem.rNow : 1);
    const due = profile.filter(p => p.due && ok(p)).sort((a, b) => r(a) - r(b) || a.next - b.next);
    if (due[0]) return due[0];
    const risk = profile.filter(p => p.atRisk && ok(p)).sort((a, b) => a.mem.r7 - b.mem.r7);
    return risk[0] || null;
  }
  const reviewsOf = (seat, skillId) => {
    const r = seat?.quizHistory?.["rev_" + skillId];
    return r?.hist || (r ? [r] : []);
  };

  AN.review = { SOURCES, pool, pick, todaySkill, reviewsOf, N };
})(window.AN);
