/* =========================================================
   SUIVI DES COMPÉTENCES — règles transparentes, sans « boîte noire »
   Fondé sur le dossier « Pédagogie scientifique en initiation informatique » :
   - grille d'observation en stades (section 6) : on ne confond jamais une
     réussite guidée et ponctuelle avec une compétence acquise ;
   - règles de décision « répéter / simplifier / complexifier » (section 9) ;
   - rappels espacés à intervalles qui s'allongent (P14, P15) ;
   - patinage improductif et recours à l'aide (P20, indicateurs 4 et 5) ;
   - calibration confiance / réussite (indicateur 7).
   Le temps passé et la vitesse ne sont JAMAIS utilisés (indicateurs trompeurs).
   Le médiateur garde la décision finale : l'outil propose, il ne décide pas.
   ========================================================= */
(function (AN) {
  "use strict";
  const DAY = 86400000;

  /* ---------- compétences (les 13 du dossier, + Wi-Fi et imprimante) ----------
     ref : repère CRCN/Pix tel qu'indiqué dans le dossier (vide si le dossier n'en donne pas). */
  const SKILLS = [
    { id: "souris", icon: "🖱️", label: "Utiliser la souris (clic, double-clic, glisser-déposer)", me: "utiliser la souris", ref: "5.2",
      missions: ["sc_bulles", "sc_menu", "sc_double", "sc_menage", "per_souris", "mouse_nav", "cm_trois_clics"] },
    { id: "clavier", icon: "⌨️", label: "Utiliser le clavier (majuscules, accents, @, corrections)", me: "utiliser le clavier", ref: "5.2 / 3.1",
      missions: ["sc_lettres", "sc_accents", "sc_curseur", "sc_real", "per_clavier", "keyboard_skills", "fill_form", "cm_dictees", "cv_accents", "cv_corrections", "cv_dictees"] },
    { id: "lire", icon: "👀", label: "Lire une consigne avant d'agir", me: "lire une consigne avant d'agir", ref: "",
      missions: ["cm_pieges", "cv_lire"] },
    { id: "dossiers", icon: "🗂️", label: "Se repérer dans les dossiers, ranger et nommer", me: "ranger mes fichiers dans des dossiers", ref: "1.2",
      missions: ["fic_explore", "fic_ext", "fic_rename", "fic_folders", "cm_arbre", "cm_extensions"] },
    { id: "enregistrer", icon: "💾", label: "Télécharger, enregistrer, copier (clé USB)", me: "télécharger et enregistrer un document", ref: "1.2",
      missions: ["download_doc", "per_copier", "per_usb"] },
    { id: "retrouver", icon: "🔎", label: "Retrouver un document (et la Corbeille)", me: "retrouver un document", ref: "1.2",
      missions: ["find_file", "fic_find", "fic_trash", "cm_corbeille", "fic_real"] },
    { id: "mail", icon: "✉️", label: "Lire, écrire et envoyer un e-mail", me: "écrire et envoyer un e-mail", ref: "2.1",
      missions: ["mail_read", "mail_address", "mail_reply", "mail_compose", "mail_challenge"] },
    { id: "pj", icon: "📎", label: "Joindre un document", me: "joindre un document", ref: "2.1 / 1.2",
      missions: ["mail_attach", "fic_send", "missing_piece"] },
    { id: "recherche", icon: "🧭", label: "Naviguer et faire une recherche sur Internet", me: "faire une recherche sur Internet", ref: "1.1",
      missions: ["nav_open", "nav_buttons", "nav_search", "nav_results", "nav_real"] },
    { id: "fiable", icon: "🛡️", label: "Reconnaître un site fiable et les arnaques", me: "reconnaître les arnaques", ref: "1.1 / 4.1",
      missions: ["nav_fakesite", "nav_alert", "mail_fraud", "suspicious_mail", "sms_scam", "wifi_scams", "fc_arnaques", "secure_payment", "acc_sms"] },
    { id: "compte", icon: "🔑", label: "Se connecter à un compte (et se déconnecter)", me: "me connecter à un compte", ref: "4.1 / 4.2",
      missions: ["acc_login", "acc_signup", "acc_real"] },
    { id: "mdp", icon: "🔐", label: "Gérer ses mots de passe", me: "gérer mes mots de passe", ref: "4.1",
      missions: ["acc_pirate", "acc_phrase", "acc_vault", "acc_reset", "password_reset"] },
    { id: "fc", icon: "🇫🇷", label: "Utiliser FranceConnect", me: "utiliser FranceConnect", ref: "2.4 / 4.2",
      missions: ["fc_reconnaitre", "fc_choisir", "fc_connexion", "fc_deconnexion", "fc_problemes", "fc_plus", "fc_real"] },
    { id: "demarche", icon: "🏛️", label: "Réaliser une démarche en ligne", me: "faire une démarche en ligne", ref: "2.4 / 1.2 / 4.2",
      missions: ["appointment"] },
    { id: "wifi", icon: "📶", label: "Se connecter à Internet (Wi-Fi, 4G, dépannage)", me: "me connecter à Internet", ref: "",
      missions: ["wifi_icons", "wifi_box", "wifi_phone", "wifi_public", "wifi_panne", "wifi_share", "wifi_real"] },
    { id: "imprimer", icon: "🖨️", label: "Imprimer et régler l'écran", me: "imprimer un document", ref: "",
      missions: ["per_imprimer", "per_panne", "per_ecran", "per_real"] }
  ];
  const BY_MISSION = {};
  SKILLS.forEach(s => s.missions.forEach(t => { BY_MISSION[t] = s.id; }));
  const skill = id => SKILLS.find(s => s.id === id);
  const skillOfType = type => BY_MISSION[type] || null;

  /* ---------- stades (grille d'observation, section 6 du dossier) ----------
     1–2 (découverte, compréhension) ne se mesurent pas ici : jamais comptés comme acquis.
     8 (autonomie réelle) n'est JAMAIS déduit par l'application : seul le médiateur le valide. */
  const STAGES = {
    0: { short: "Essayé, pas encore réussi", me: "Pas encore réussi : on y retourne", tone: "none" },
    3: { short: "Réussi avec aide", me: "Je l'ai fait avec de l'aide", tone: "aided" },
    4: { short: "Réussi sans aide", me: "Je l'ai fait seul(e)", tone: "auto" },
    5: { short: "Réussi plusieurs fois sans aide", me: "Je l'ai refait seul(e)", tone: "auto" },
    6: { short: "Retenu dans le temps (≥ 7 jours)", me: "Je m'en souviens après une semaine", tone: "solid" },
    7: { short: "Réutilisé dans une autre situation", me: "Je sais le refaire ailleurs", tone: "solid" },
    8: { short: "Autonomie réelle (validée par le médiateur)", me: "Je le fais dans la vraie vie", tone: "real" }
  };
  const MASTERY = 0.7; // seuil de maîtrise (mastery learning, ≥ 70 %)

  /* ---------- lecture des essais enregistrés dans mission.score.history ---------- */
  function attemptsOf(m) {
    const sc = m.score; if (!sc?.total) return [];
    const h = sc.history?.length ? sc.history : [{ s: sc.score, t: sc.total, at: sc.at || m.completedAt || 0 }];
    return h.map(x => ({
      type: m.type, missionId: m.id,
      at: x.at || m.completedAt || 0,
      ok: x.t ? x.s / x.t >= MASTERY : false,
      pct: x.t ? x.s / x.t : 0,
      // « avec aide » : indice demandé ou formateur appelé (essais récents) ; essais anciens : niveau Débutant (astuce alors toujours affichée)
      aided: x.aided != null ? !!x.aided : (x.lvl || m.level || "beginner") === "beginner",
      where: x.where || null,
      help: x.help || 0, hints: x.hints || 0, hintMax: x.hintMax || 0, spin: x.spin || 0, corr: x.corr || 0, conf: x.conf ?? null, lvl: x.lvl || m.level || "beginner"
    }));
  }

  /* ---------- état d'une compétence pour un participant ---------- */
  function skillState(sk, missions, validations = {}, now = Date.now(), quizHistory = null, opts = {}) {
    const K = AN.knowledge;
    const ms = missions.filter(m => skillOfType(m.type) === sk.id);
    const att = ms.flatMap(attemptsOf).sort((a, b) => a.at - b.at);
    const succ = att.filter(a => a.ok);
    const auto = succ.filter(a => !a.aided);
    let stage = ms.length ? 0 : null;
    if (succ.length) stage = 3;
    if (auto.length) stage = 4;
    if (auto.length >= 2) stage = 5;
    // retenu : réussite sans aide au moins 7 jours après une réussite précédente
    const retained = auto.some(a => succ.some(b => b !== a && a.at - b.at >= 7 * DAY));
    if (auto.length && retained) stage = 6;
    // transfert proche : réussite sans aide sur au moins 2 missions différentes de la compétence
    const autoTypes = new Set(auto.map(a => a.type));
    if (autoTypes.size >= 2 && (stage >= 5 || retained)) stage = 7;
    if (validations[sk.id]) stage = 8;

    const last = att[att.length - 1] || null;
    const lastSucc = succ[succ.length - 1] || null;
    const spin = att.reduce((n, a) => n + a.spin, 0);
    const help = att.reduce((n, a) => n + a.help, 0);
    // points qui coincent : critères manqués lors des derniers essais, regroupés
    const missedCount = {};
    ms.forEach(m => {
      const seen = new Set();
      [...(m.score?.lastMissed || []), ...(m.score?.missed || [])].forEach(i => { if (i?.label && !seen.has(i.label)) { seen.add(i.label); (missedCount[i.label] ||= { label: i.label, why: i.why, n: 0 }).n++; } });
    });
    const missed = Object.values(missedCount).sort((a, b) => b.n - a.n).slice(0, 4);

    // MAÎTRISE ESTIMÉE (BKT à crédit partiel) : « a-t-elle appris le geste ? »
    const km = K ? K.bkt(att, sk.id) : { p: null, n: 0, trace: [] };
    // MÉMOIRE (FSRS, loi de puissance) : « s'en souvient-elle aujourd'hui ? »
    // Rappels comptés à partir de la 1re réussite (échouer avant d'avoir appris n'est pas oublier) ;
    // les missions ET les révisions express sont des rappels.
    const rv = quizHistory?.["rev_" + sk.id]?.hist || [];
    const lastRev = rv[rv.length - 1] || null;
    let next = null, mem = null;
    if (lastSucc && stage < 8 && K) {
      const from = succ[0].at;
      const events = [
        ...att.filter(a => a.at >= from).map(a => ({ at: a.at, g: K.grade(a) })),
        ...rv.filter(r => r.at >= from && r.t).map(r => ({ at: r.at, g: r.s / r.t >= 0.75 ? 3 : 1 }))
      ].sort((a, b) => a.at - b.at);
      // gestes fins (souris, clavier) : rappels plus rapprochés au début (Cepeda et al. : sur les habiletés
      // motrices, des intervalles trop longs réduisent le bénéfice de l'espacement)
      mem = K.memory(events, now, opts.retention || 0.9, K.MOTOR.has(sk.id) && stage < 6 ? 14 : 60);
      next = mem?.next || null;
    }
    const reviewWeak = !!(lastRev && lastSucc && lastRev.at > (last?.at || 0) && lastRev.t && lastRev.s / lastRev.t < 0.75);
    // calibration confiance / réussite (dernier essai renseigné)
    const confA = [...att].reverse().find(a => a.conf != null);
    let calib = null;
    if (confA) {
      if (confA.ok && !confA.aided && confA.conf === 0) calib = "under";      // réussit seul mais ne s'en sent pas capable
      else if ((!confA.ok || confA.aided) && confA.conf === 2) calib = "over"; // se dit autonome, réussite encore fragile
    }
    const doneTypes = new Set(ms.map(m => m.type));
    const siblings = sk.missions.filter(t => !doneTypes.has(t) && AN.catalog?.missions?.[t] && (!AN.missions?.has || AN.missions.has(t)));
    const recurring = K ? K.recurring(ms) : [];
    const hp = K ? K.helpPattern(att) : {};
    const skipped = !!(opts.skip?.[sk.id] && opts.skip[sk.id] > now);
    return { sk, ms, att, stage, last, lastSucc, autoN: auto.length, succN: succ.length, spin, help, missed, next, due: !!(next && next <= now), calib, siblings, reviews: rv, lastRev, reviewWeak,
      pL: km.p, km, mem, atRisk: !!(mem && !(next <= now) && mem.r7 < 0.8), recurring, hp, skipped, now };
  }

  function profile(missions, validations = {}, now = Date.now(), quizHistory = null, opts = {}) {
    const all = SKILLS.map(sk => skillState(sk, missions, validations, now, quizHistory, opts));
    const K = AN.knowledge, by = {};
    all.forEach(s => { by[s.sk.id] = s; });
    all.forEach(s => {
      // prérequis fragile = DÉJÀ pratiqué et maîtrise estimée sous 0,6 (sans réussite seule ni validation).
      // Un prérequis jamais pratiqué n'est pas « fragile » : l'absence de données ne prouve rien.
      s.prereqs = (K?.PREREQ[s.sk.id] || []).map(id => by[id]);
      s.weakPrereqs = s.prereqs.filter(q => q.stage !== 8 && q.pL != null && q.pL < K.LEARNING && !(q.stage >= 4));
      // compétence « prête » (frange externe) : jamais travaillée, tous ses prérequis en cours d'acquisition ou acquis
      s.ready = !s.att.length && s.prereqs.every(q => q.stage === 8 || (q.pL != null && q.pL >= K.LEARNING) || q.stage >= 4);
    });
    profile.all = all;
    return all.filter(s => s.stage != null);
  }
  /** Raccourci : profil d'un participant avec les réglages du groupe (rythme des rappels) et du médiateur (suggestions écartées). */
  function profileFor(missions, seat = {}, workshop = {}, now = Date.now()) {
    return profile(missions, seat?.validated || {}, now, seat?.quizHistory, { retention: workshop?.retention || 0.9, skip: seat?.lgSkip || {} });
  }
  /** Compétences prêtes à découvrir (tous les prérequis en place), pour « À découvrir ensuite ». */
  function readyNext(missions, seat = {}, workshop = {}) {
    profileFor(missions, seat, workshop);
    return (profile.all || []).filter(s => s.ready).map(s => s.sk);
  }

  /* ---------- règles de décision (section 9 : répéter / simplifier / complexifier) ----------
     Renvoie une action pour une compétence, avec deux formulations : participant et médiateur. */
  function decide(st) {
    if (!st.last || st.skipped) return null; // pas d'essai, ou suggestion écartée par le médiateur
    const K = AN.knowledge;
    const open = st.ms.filter(m => AN.gate.opened(m)); // jamais une mission encore verrouillée
    const lastM = open.find(m => m.id === st.last?.missionId) || open[0] || null;
    const L = st.last, pL = st.pL, rec = st.recurring?.[0] || null, hp = st.hp || {};
    const est = pL != null ? `maîtrise estimée ≈ ${Math.round(pL * 100)} % (${K.certainty(st.att.length)})` : "";
    const focus = rec ? ` Le point qui revient le plus : « ${rec.label} ».` : "";
    const focusPro = rec ? ` Erreur récurrente (${rec.n} essais) : « ${rec.label} ».` : "";
    // mission la plus utile à refaire : celle où l'erreur récurrente / le plus bas score apparaît
    const worst = () => open.slice().sort((a, b) => pctOf(a) - pctOf(b))[0] || lastM;
    // pour un rappel : la mission réussie le moins récemment (on va chercher ce qui s'efface)
    const oldest = () => open.filter(m => m.completedAt).sort((a, b) => lastAt(a) - lastAt(b))[0] || lastM;
    const lvlDown = m => "beginner";
    const lvlUp = m => (m?.level === "beginner" || !m?.level ? "intermediate" : m.level);
    const mk = (kind, m, me, pro, extra = {}) => ({ kind, missionId: m?.id, type: m?.type, level: extra.level || m?.level || "beginner", me, pro, why: extra.why || [], ...extra });

    // PATINAGE : la même compétence ratée encore et encore → arrêter la boucle (Beck & Gong)
    if (hp.spinning) {
      const q = st.weakPrereqs?.[0];
      return mk(q ? "prereq" : "simplify", q ? firstOpen(q) : worst(),
        q ? `On fait une pause sur « ${st.sk.me} » : on va d'abord revoir « ${q.sk.me} », ce sera plus facile ensuite.`
          : `On fait une pause sur cette mission : on la reprendra ensemble, pas à pas, avec le formateur.`,
        `Patinage : ${st.att.length} essais sans réussite. Arrêter la boucle d'échecs : démonstration guidée à côté de la personne${q ? `, puis revoir le prérequis « ${q.sk.label} »` : ""}.${focusPro}`,
        { level: "beginner", why: [`${st.att.length} essais, aucun réussi`, ...(q ? [`prérequis peu solide : ${q.sk.label}`] : [])], prereq: q?.sk.id });
    }
    // PRÉREQUIS : en difficulté ET un prérequis fragile → remonter d'un cran (graphe d'expert, à confirmer par le médiateur)
    const struggling = L.spin > 0 || L.pct < 0.5 || (st.stage === 0 && st.att.length >= 2);
    if (struggling && st.weakPrereqs?.length) {
      const q = st.weakPrereqs[0], qm = firstOpen(q);
      return mk("prereq", qm,
        qm ? `Avant de refaire « ${shortName(lastM)} », revoyons « ${shortName(qm)} » : c'est une base qui aide beaucoup.`
           : `Votre formateur vous proposera d'abord un exercice sur « ${q.sk.me} » : c'est une base qui aide beaucoup.`,
        `Prérequis à consolider : « ${q.sk.label} » (${q.pL == null ? "jamais pratiqué" : `maîtrise estimée ≈ ${Math.round(q.pL * 100)} %`}) avant de reprendre « ${st.sk.label} ».${qm ? "" : " Attribuer une mission de cette compétence."}${focusPro}`,
        { level: "beginner", why: [L.pct < 0.5 ? `dernier essai ${Math.round(L.pct * 20)}/20` : "pas encore réussi", `prérequis fragile : ${q.sk.label}`], prereq: q.sk.id, assignType: qm ? null : q.sk.missions.find(t => AN.catalog?.missions?.[t]) });
    }
    // SIMPLIFIER : blocage ou réussite très faible
    if (L.spin > 0 || L.pct < 0.5) {
      const m = worst();
      return mk("simplify", m,
        `Refaites « ${shortName(m)} », tranquillement.${focus} ${hp.avoid ? "Dès que vous hésitez, cliquez sur 💡 Indice : c'est fait pour ça." : "N'hésitez pas à demander un indice 💡, ou à appeler le formateur : c'est fait pour ça."}`,
        `Simplifier : ${L.spin ? "blocage répété (3 corrections de suite) sur le dernier essai" : `réussite faible (${Math.round(L.pct * 20)}/20)`}. Revoir la démonstration, refaire au niveau Débutant à ses côtés.${hp.avoid ? " N'utilise pas les indices malgré les échecs (évitement de l'aide) : les lui montrer." : ""}${focusPro}`,
        { level: lvlDown(m), why: [L.spin ? "blocage répété" : `dernier essai ${Math.round(L.pct * 20)}/20`, ...(hp.avoid ? ["échecs sans indice"] : []), ...(rec ? [`erreur récurrente ×${rec.n}`] : [])] });
    }
    // RÉVISION RATÉE : la règle s'efface → refaire la mission (récupération)
    if (st.reviewWeak) {
      const m = oldest();
      return mk("simplify", m,
        `La révision a montré que « ${shortName(m)} » est un peu loin. Refaites la mission : ça revient vite.`,
        `Révision express ratée (${st.lastRev.s}/${st.lastRev.t}) : la compétence s'efface. Refaire la mission, éventuellement à ses côtés.`,
        { why: [`révision ${st.lastRev.s}/${st.lastRev.t}`] });
    }
    // PRESQUE : entre 10 et 13/20
    if (st.stage === 0) {
      const m = worst();
      return mk("simplify", m,
        `Vous y êtes presque sur « ${shortName(m)} » (${Math.round(L.pct * 20)}/20). Refaites-la en regardant bien les points manqués : c'est souvent un détail.${focus}`,
        `Presque : ${Math.round(L.pct * 20)}/20, sous le seuil de maîtrise (14/20). Refaire en revoyant les points manqués.${focusPro}`,
        { why: [`${Math.round(L.pct * 20)}/20`, ...(rec ? [`erreur récurrente ×${rec.n}`] : [])] });
    }
    // RETIRER L'AIDE (estompage) : réussi, mais seulement avec aide
    if (st.stage === 3) {
      const m = lastM;
      return mk("fade", m,
        `Vous avez réussi « ${shortName(m)} » avec de l'aide. Prochaine étape : la refaire en essayant sans indice.${hp.lean ? " Essayez d'abord seul(e), et n'ouvrez que le premier indice si vous bloquez." : ""}`,
        `Retirer l'aide : réussite seulement avec indices ou appel au formateur (${est}).${hp.lean ? " Les 2 dernières réussites se sont appuyées sur l'astuce : estompage progressif." : ""} Proposer de la refaire sans indice, ou au niveau Intermédiaire (astuce non proposée).`,
        { level: m?.level || "beginner", why: ["réussi avec aide seulement", est, ...(hp.lean ? ["s'appuie sur l'astuce"] : [])].filter(Boolean) });
    }
    // RÉPÉTER : une seule réussite sans aide (réussite ponctuelle)
    if (st.stage === 4) {
      const m = lastM;
      return mk("repeat", m,
        `Bravo, réussi seul(e) ! Pour que ça reste, refaites-la une fois${st.next ? ` vers le ${dateFR(st.next)}` : " dans quelques jours"}.`,
        `Répéter : 1 réussite sans aide, c'est encore une réussite ponctuelle (${est}). Une 2e réussite sans aide, puis un rappel à 7 jours, confirmeront l'acquis.`,
        { level: lvlUp(m), why: ["1 seule réussite sans aide", est].filter(Boolean) });
    }
    // VÉRIFIER DANS LE TEMPS : réussi plusieurs fois, pas encore à distance
    if (st.stage === 5) {
      const m = oldest();
      const when = st.due ? "C'est le bon moment" : st.next ? `Vers le ${dateFR(st.next)}, ce sera le bon moment` : "Dans une semaine, ce sera le bon moment";
      return mk("recall", m,
        `Vous l'avez réussi plusieurs fois. ${when} pour la refaire de mémoire, sans indice : c'est ce qui la fait durer.`,
        `Vérifier la rétention : rappel sans aide à au moins 7 jours.${st.mem ? ` Mémoire estimée aujourd'hui ≈ ${Math.round(st.mem.rNow * 100)} %, dans 7 j ≈ ${Math.round(st.mem.r7 * 100)} %.` : ""}`,
        { why: ["réussi plusieurs fois", ...(st.mem ? [`mémoire dans 7 j ≈ ${Math.round(st.mem.r7 * 100)} %`] : [])] });
    }
    // AUTRE SITUATION (transfert proche) : retenu dans le temps
    if (st.stage === 6) {
      const t = st.siblings[0];
      return { kind: "transfer", type: t || null, level: "intermediate",
        me: t ? `C'est bien retenu ! Pour aller plus loin, essayez une situation différente : « ${AN.catalog.missions[t].short} ».` : `C'est bien retenu ! Vous pouvez essayer sur un vrai site, avec le formateur.`,
        pro: t ? `Complexifier : retenu à 7 jours. Proposer une situation différente (transfert proche) : ${AN.catalog.label(t)}.` : `Complexifier : retenu à 7 jours. Accompagner une démarche réelle.`,
        why: ["réussi seul(e), et encore après 7 jours"] };
    }
    if (st.stage === 7) return { kind: "real", type: null,
      me: `Vous savez le refaire dans plusieurs situations. Prochaine étape : le faire pour de vrai, avec le formateur.`,
      pro: `Proposer une démarche réelle accompagnée, puis valider l'« autonomie réelle » si elle est observée.`,
      why: ["réussi seul(e) dans 2 situations différentes"] };
    return null;
  }
  const pctOf = m => { const h = m.score?.history || []; const x = h[h.length - 1]; return x?.t ? x.s / x.t : m.score?.total ? m.score.score / m.score.total : 1; };
  const lastAt = m => { const h = m.score?.history || []; return h.length ? h[h.length - 1].at : (m.completedAt || 0); };
  const dateFR = t => new Date(t).toLocaleDateString("fr-FR", { day: "numeric", month: "long" });
  // première mission « ouverte » d'une compétence prérequise (déjà attribuée au participant)
  const firstOpen = q => (q?.ms || []).filter(m => AN.gate.opened(m)).sort((a, b) => pctOf(a) - pctOf(b))[0] || null;
  const shortName = m => (m ? (m.type === "custom" ? (m.custom?.title || "Mission") : (AN.catalog.missions[m.type]?.short || AN.catalog.label(m.type))) : "cette mission");

  /* ---------- vue d'ensemble d'un participant (formateur) ----------
     Repère transparent (pas un classement), sur les 6 derniers essais notés et les compétences :
     difficulté · à accompagner · progresse bien · très à l'aise · pas assez de données.
     Jamais le temps passé ni la vitesse. */
  function overview(missions, seat = {}, now = Date.now(), workshop = {}) {
    const prof = profileFor(missions, seat, workshop, now);
    const att = prof.flatMap(p => p.att.map(a => ({ ...a, sk: p.sk }))).sort((a, b) => a.at - b.at);
    const recent = att.slice(-6);
    const rate = xs => (xs.length ? xs.reduce((n, a) => n + a.pct, 0) / xs.length : null);
    const half = Math.floor(att.length / 2);
    const trend = att.length >= 4 ? Math.round(((rate(att.slice(half)) - rate(att.slice(0, half))) * 20)) : null; // en points sur 20
    const m = {
      assigned: missions.length,
      done: missions.filter(x => x.status === "done" || x.completedAt).length,
      attempts: att.length,
      recentRate: rate(recent),                                        // réussite au 1er essai, derniers essais (0–1)
      autoShare: recent.length ? recent.filter(a => a.ok && !a.aided).length / recent.length : null,
      hintsPer: recent.length ? recent.reduce((n, a) => n + (a.hints || 0), 0) / recent.length : null,
      helpCalls: att.reduce((n, a) => n + (a.help || 0), 0),
      spins: recent.filter(a => a.spin > 0).length,
      acquired: prof.filter(p => p.stage >= 4).length,
      retained: prof.filter(p => p.stage >= 6).length,
      started: prof.filter(p => p.att.length).length,
      due: prof.filter(p => p.due).length,
      weakReviews: prof.filter(p => p.reviewWeak).length,
      trend, last: att.length ? att[att.length - 1].at : null,
      home: att.filter(a => a.where === "maison").length,                 // essais faits à la maison
      homeAuto: att.filter(a => a.where === "maison" && a.ok && !a.aided).length,
      // compétences réussies seul(e) à la maison alors qu'en atelier elles demandaient encore de l'aide
      homeGrow: prof.filter(p => p.att.some(a => a.where === "atelier" && a.aided) && p.att.some(a => a.where === "maison" && a.ok && !a.aided)).map(p => p.sk)
    };
    const why = [];
    let status;
    if (m.attempts < 2) { status = "new"; why.push(m.attempts ? "1 seul essai noté pour l'instant" : "aucune mission notée pour l'instant"); }
    else {
      const simplify = prof.filter(p => ["prereq", "simplify"].includes(decide(p)?.kind)).length;
      if (m.recentRate < 0.5) why.push(`réussite moyenne ${Math.round(m.recentRate * 20)}/20 sur les derniers essais`);
      if (m.spins) why.push(`${m.spins} blocage(s) répété(s) sur les derniers essais`);
      if (simplify >= 2) why.push(`${simplify} compétences à simplifier`);
      if (m.weakReviews) why.push(`${m.weakReviews} révision(s) express ratée(s)`);
      const hard = (m.recentRate < 0.5 ? 1 : 0) + (m.spins >= 2 ? 1 : 0) + (simplify >= 2 ? 1 : 0);
      if (hard >= 1 && (m.recentRate < 0.5 || m.spins >= 2)) status = "hard";
      else if (m.recentRate >= 0.85 && m.autoShare >= 0.6 && (m.retained >= 1 || m.acquired >= 3) && !m.spins) {
        status = "great"; why.length = 0;
        why.push(`${Math.round(m.recentRate * 20)}/20 en moyenne`, `${Math.round(m.autoShare * 100)} % des derniers essais réussis sans aide`, `${m.acquired} compétence(s) réussie(s) seul(e), dont ${m.retained} retenue(s)`);
      } else if (m.recentRate >= 0.7 && m.autoShare >= 0.3 && !m.spins && !m.weakReviews) {
        status = "good"; why.length = 0;
        why.push(`${Math.round(m.recentRate * 20)}/20 en moyenne`, `${m.acquired} compétence(s) réussie(s) seul(e)`);
        if (m.autoShare < 0.6) why.push("encore souvent avec indice ou appel");
      } else {
        status = "support";
        if (!why.length) {
          if (m.autoShare != null && m.autoShare < 0.3) why.push("réussit surtout avec aide (indices, formateur)");
          if (m.recentRate < 0.7) why.push(`réussite moyenne ${Math.round(m.recentRate * 20)}/20`);
          const over = prof.find(p => p.calib === "over"); if (over) why.push(`se dit autonome sur « ${over.sk.label} », réussite fragile`);
        }
      }
    }
    if (m.trend != null && Math.abs(m.trend) >= 2) why.push(m.trend > 0 ? `en progrès (+${m.trend}/20)` : `en baisse (${m.trend}/20)`);
    return { prof, att, m, status, why };
  }
  // étiquettes des suggestions (formateur)
  const KIND = { prereq: "Revoir un prérequis", simplify: "Simplifier", fade: "Retirer l'aide", repeat: "Répéter", recall: "Rappel de mémoire", transfer: "Autre situation", real: "Démarche réelle" };
  const STATUS = {
    hard: { label: "En difficulté", icon: "🔴", hint: "À reprendre à côté de vous" },
    support: { label: "À accompagner", icon: "🟠", hint: "Réussit avec aide : retirer l'aide pas à pas" },
    good: { label: "Progresse bien", icon: "🟢", hint: "Continuer, vérifier dans le temps" },
    great: { label: "Très à l'aise", icon: "🌟", hint: "Proposer d'autres situations, une vraie démarche" },
    new: { label: "Pas encore assez de données", icon: "⚪", hint: "Attendre 2 missions notées" }
  };

  /* Verrou « à découvrir en atelier » : une mission verrouillée s'ouvre toute seule PENDANT un atelier démarré
     par le formateur. Une fois commencée en atelier (startedAt), elle reste ouverte à la maison. */
  const sessionOn = w => !!(w?.session && Date.now() >= w.session.start && Date.now() < w.session.end);
  /* Suivi commun du groupe : le formateur ouvre un niveau « pour le groupe » (workshop.levels[clé] = date).
     Pendant l'atelier, seuls les niveaux ouverts pour le groupe se débloquent : tout le monde fait la même chose,
     et celui qui était absent retrouve les niveaux manqués « à rattraper ». Sans workshop.levels (anciens groupes),
     l'ancien fonctionnement reste : tout s'ouvre pendant l'atelier. */
  const keyOf = m => (m.type === "custom" ? "c:" + (m.custom?.templateId || m.custom?.title || m.id) : "m:" + m.type);
  const groupMode = w => !!(w && w.levels);
  const groupOpen = (m, w) => !groupMode(w) || !!w.levels[keyOf(m)];
  AN.gate = {
    sessionOn, keyOf, groupMode, groupOpen,
    opened: m => !m.locked || m.status === "done" || !!m.completedAt || !!m.startedAt,
    locked: (m, w) => !AN.gate.opened(m) && !(sessionOn(w) && groupOpen(m, w)),
    /** Le niveau « du jour » d'une liste : le dernier ouvert pour le groupe. */
    today: (ms, w) => groupMode(w) ? ms.filter(m => w.levels[keyOf(m)]).sort((a, b) => w.levels[keyOf(b)] - w.levels[keyOf(a)] || (b.order || 0) - (a.order || 0))[0] || null : null
  };
  AN.learning = { SKILLS, STAGES, MASTERY, skill, skillOfType, attemptsOf, skillState, profile, profileFor, readyNext, decide, overview, STATUS, DAY, KIND };
})(window.AN);
