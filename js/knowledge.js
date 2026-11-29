/* =========================================================
   MODÈLES D'APPRENTISSAGE — calculs locaux, gratuits, explicables
   Source : dossier « Modèles mathématiques et statistiques pour l'apprentissage
   adaptatif dans l'initiation au numérique » (2e dossier), en complément du 1er.

   Ce que l'on calcule, et à quel point c'est établi :
   1. MAÎTRISE ESTIMÉE — Bayesian Knowledge Tracing (Corbett & Anderson, 1995), modèle
      validé ; version « crédit partiel » (Wang & Heffernan, 2013) pour qu'une réussite
      aidée ne compte pas comme une réussite seule. Paramètres FIXÉS et bornés (aucune
      estimation sur nos petits effectifs : risques de non-identifiabilité et de
      dégénérescence décrits par le dossier). Valeurs = l'exemple chiffré du dossier.
   2. MÉMOIRE — loi de puissance de l'oubli (validée : Rubin & Wenzel ; Wixted) et
      planification FSRS-4.5 (Ye et al.) avec ses poids par défaut. FSRS a été calibré sur
      des cartes mémoire, pas sur des gestes informatiques : PISTE PROMETTEUSE, pas une
      certitude. Les rappels restent des propositions.
   3. PRÉREQUIS — graphe dessiné par le médiateur (DAG, esprit POKS). Le dossier précise
      qu'un parcours imposé dans un ordre fixe ne permet pas de valider ces liens par les
      données : c'est un avis d'expert, modifiable, pas une mesure.
   4. ERREURS RÉCURRENTES — un même critère manqué lors de plusieurs essais (esprit CBM :
      une règle non respectée, un message qui explique la tâche, jamais la personne).
   5. RECOURS À L'AIDE — patinage (wheel-spinning, Beck & Gong), évitement de l'aide,
      dépendance aux indices (Aleven et al.). Seuils = choix d'ingénierie, adaptés à nos
      petits volumes d'essais.
   Jamais utilisés : le temps passé, la vitesse, un classement des personnes,
   un « profil » psychologique ou un style d'apprentissage.
   ========================================================= */
(function (AN) {
  "use strict";
  const DAY = 86400000;
  const clamp = (x, a, b) => Math.min(b, Math.max(a, x));

  /* ---------- 1. BKT à crédit partiel ---------- */
  // Exemple chiffré du dossier (« joindre une pièce jointe ») : L0 0,15 · T 0,25 · S 0,10 · G 0,10 (interface simulée, peu de hasard).
  const BKT = { L0: 0.15, T: 0.25, G: 0.10, S: 0.10 };
  // Gestes fins (souris, clavier) : étourderie relevée à 0,20 pour qu'un faux clic ne fasse pas croire
  // à une incompréhension (adaptation ergonomique proposée par le dossier pour les seniors).
  const MOTOR = new Set(["souris", "clavier"]);
  const MASTERED = 0.95, LEARNING = 0.6;

  // crédit d'un essai : 1 seul(e) · 0,6 avec indice · 0,2 avec le formateur · 0 non réussi
  // (barème « illustratif » du dossier ; c'est un choix, pas une mesure).
  function credit(a) {
    if (!a.ok) return 0;
    if (a.help > 0) return 0.2;
    if (a.hints > 0) return 0.6;
    if (a.aided) return 0.6; // essais anciens : niveau Débutant, astuce toujours affichée
    return 1;
  }
  function bkt(att, skillId) {
    const S = MOTOR.has(skillId) ? 0.20 : BKT.S, G = BKT.G, T = BKT.T;
    let p = BKT.L0;
    const trace = [];
    att.forEach(a => {
      const c = credit(a);
      const pOk = (p * (1 - S)) / (p * (1 - S) + (1 - p) * G);
      const pKo = (p * S) / (p * S + (1 - p) * (1 - G));
      const post = c * pOk + (1 - c) * pKo;
      p = post + (1 - post) * T;
      trace.push(+p.toFixed(3));
    });
    return { p: att.length ? p : null, n: att.length, trace };
  }

  /* ---------- 2. Mémoire : FSRS-4.5 (poids par défaut) ---------- */
  const W = [0.4872, 1.4003, 3.7145, 13.8206, 5.1618, 1.2298, 0.8975, 0.031, 1.6474, 0.1367, 1.0461, 2.1072, 0.0793, 0.3246, 1.587, 0.2272, 2.8755];
  const DECAY = -0.5, F = 19 / 81; // R(S, S) = 0,90
  const R = (t, S) => Math.pow(1 + (F * t) / S, DECAY);
  const intervalFor = (S, r) => (S / F) * (Math.pow(r, 1 / DECAY) - 1);
  const D0 = g => clamp(W[4] - (g - 3) * W[5], 1, 10);
  // note d'un rappel : 1 raté · 2 réussi avec aide · 3 réussi seul(e) · 4 parfait, seul(e) et sûr(e) de soi
  function grade(a) {
    if (!a.ok) return 1;
    if (a.aided) return 2;
    if (a.pct >= 0.95 && a.conf === 2) return 4;
    return 3;
  }
  /** events : [{at, g}] triés. Seul le PREMIER essai de chaque jour compte comme rappel
      (refaire dans la foulée aide à corriger, pas à retenir : le surapprentissage s'efface en
      quelques semaines, Driskell et al.). */
  function memory(events, now, retention = 0.9, maxDays = 60) {
    const days = new Set(), ev = [];
    events.forEach(e => { const d = Math.floor(e.at / DAY); if (!days.has(d)) { days.add(d); ev.push(e); } });
    if (!ev.length) return null;
    let S = null, D = null, lastAt = null;
    ev.forEach(e => {
      if (S == null) { S = W[e.g - 1]; D = D0(e.g); lastAt = e.at; return; }
      const t = Math.max(0, (e.at - lastAt) / DAY), r = R(t, S);
      if (e.g === 1) S = Math.min(S, W[11] * Math.pow(D, -W[12]) * (Math.pow(S + 1, W[13]) - 1) * Math.exp(W[14] * (1 - r)));
      else S = S * (1 + Math.exp(W[8]) * (11 - D) * Math.pow(S, -W[9]) * (Math.exp(W[10] * (1 - r)) - 1) * (e.g === 2 ? W[15] : 1) * (e.g === 4 ? W[16] : 1));
      D = clamp(W[7] * D0(4) + (1 - W[7]) * (D - W[6] * (e.g - 3)), 1, 10);
      lastAt = e.at;
    });
    const ivl = clamp(Math.round(intervalFor(S, retention)), 1, maxDays);
    const tNow = (now - lastAt) / DAY;
    return {
      S: +S.toFixed(2), D: +D.toFixed(2), lastAt,
      next: lastAt + ivl * DAY, ivl,
      rNow: +R(tNow, S).toFixed(3),
      r7: +R(tNow + 7, S).toFixed(3) // risque d'oubli d'ici une semaine (≈ prochain atelier)
    };
  }

  /* ---------- 3. Prérequis (avis d'expert, modifiable) ---------- */
  const PREREQ = {
    souris: [], lire: [], wifi: [],
    clavier: ["souris"],
    dossiers: ["souris"],
    retrouver: ["dossiers"],
    enregistrer: ["dossiers", "recherche"],
    imprimer: ["dossiers"],
    mail: ["clavier"],
    pj: ["mail", "dossiers"],
    recherche: ["clavier"],
    fiable: ["recherche", "lire"],
    compte: ["clavier", "recherche"],
    mdp: ["compte"],
    fc: ["compte", "fiable"],
    demarche: ["fc", "pj", "enregistrer"]
  };

  /* ---------- 4. Erreurs récurrentes ---------- */
  // Chaque essai garde les clés des critères manqués (h.miss) ; libellés dans score.ml.
  function recurring(ms) {
    const count = {};
    ms.forEach(m => {
      const lab = m.score?.ml || {};
      (m.score?.history || []).forEach(h => (h.miss || []).forEach(k => {
        const L = lab[k]; if (!L) return;
        const key = L.label; // même critère, même libellé, même si deux missions le contrôlent
        (count[key] ||= { label: L.label, why: L.why, n: 0, last: 0 }).n++;
        count[key].last = Math.max(count[key].last, h.at || 0);
      }));
    });
    return Object.values(count).filter(x => x.n >= 2).sort((a, b) => b.n - a.n || b.last - a.last);
  }

  /* ---------- 5. Recours à l'aide et patinage ---------- */
  function helpPattern(att) {
    const v2 = att.filter(a => a.hints != null && a.lvl); // essais où les indices sont mesurés
    const last2 = att.slice(-2);
    const succ = att.filter(a => a.ok);
    // patinage : 4 essais ou plus sur la compétence, toujours pas réussis (seuil adapté à nos petits volumes)
    const spinning = att.length >= 4 && !succ.length;
    // évitement de l'aide : 2 derniers essais ratés, sans indice ni appel
    const avoid = last2.length === 2 && last2.every(a => !a.ok && !a.hints && !a.help && a.hintMax != null);
    // dépendance aux indices : les 2 dernières réussites, toutes deux avec l'astuce (indice niveau 2+)
    const lastOk2 = succ.slice(-2);
    const lean = lastOk2.length === 2 && lastOk2.every(a => (a.hintMax || 0) >= 2 || a.help > 0);
    return { spinning, avoid, lean, measured: v2.length };
  }

  /* ---------- confiance dans l'estimation ---------- */
  const certainty = n => (n >= 5 ? "assez fiable" : n >= 3 ? "à confirmer" : "peu de données");

  AN.knowledge = { BKT, MASTERED, LEARNING, MOTOR, credit, bkt, W, R, intervalFor, grade, memory, PREREQ, recurring, helpPattern, certainty, DAY };
})(window.AN);
