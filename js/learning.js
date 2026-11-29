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
  function skillState(sk, missions, validations = {}, now = Date.now(), quizHistory = null) {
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

    // rappel espacé : intervalle qui s'allonge avec la solidité (premier rappel rapproché : J+3)
    let next = null;
    const stageGap = stage >= 7 ? 30 : stage === 6 ? 14 : stage === 5 ? 7 : 3;
    if (lastSucc && stage < 8) {
      const weak = last && (!last.ok || last.aided);
      next = (last?.at || lastSucc.at) + (weak ? 3 : stageGap) * DAY;
    }
    // révisions express : elles replanifient le rappel (réussie → intervalle du stade ; ratée → 3 jours)
    const rv = quizHistory?.["rev_" + sk.id]?.hist || [];
    const lastRev = rv[rv.length - 1] || null;
    let reviewWeak = false;
    if (lastRev && lastSucc && stage < 8 && lastRev.at > (last?.at || 0)) {
      const ok = lastRev.t ? lastRev.s / lastRev.t >= 0.75 : false;
      reviewWeak = !ok;
      next = lastRev.at + (ok ? stageGap : 3) * DAY;
    }
    // calibration confiance / réussite (dernier essai renseigné)
    const confA = [...att].reverse().find(a => a.conf != null);
    let calib = null;
    if (confA) {
      if (confA.ok && !confA.aided && confA.conf === 0) calib = "under";      // réussit seul mais ne s'en sent pas capable
      else if ((!confA.ok || confA.aided) && confA.conf === 2) calib = "over"; // se dit autonome, réussite encore fragile
    }
    const doneTypes = new Set(ms.map(m => m.type));
    const siblings = sk.missions.filter(t => !doneTypes.has(t) && AN.catalog?.missions?.[t] && (!AN.missions?.has || AN.missions.has(t)));
    return { sk, ms, att, stage, last, lastSucc, autoN: auto.length, succN: succ.length, spin, help, missed, next, due: !!(next && next <= now), calib, siblings, reviews: rv, lastRev, reviewWeak };
  }

  function profile(missions, validations = {}, now = Date.now(), quizHistory = null) {
    return SKILLS.map(sk => skillState(sk, missions, validations, now, quizHistory)).filter(s => s.stage != null);
  }

  /* ---------- règles de décision (section 9 : répéter / simplifier / complexifier) ----------
     Renvoie une action pour une compétence, avec deux formulations : participant et médiateur. */
  function decide(st) {
    const best = st.ms.slice().sort((a, b) => (b.completedAt || 0) - (a.completedAt || 0))[0];
    const lastM = st.ms.find(m => m.id === st.last?.missionId) || best;
    if (!st.last) return null;
    const L = st.last;
    // SIMPLIFIER : patinage ou réussite très faible
    if (L.spin > 0 || L.pct < 0.5) return {
      kind: "simplify", missionId: lastM?.id, type: lastM?.type,
      me: `Refaites « ${shortName(lastM)} », tranquillement. N'hésitez pas à demander un indice 💡, ou à appeler le formateur : c'est fait pour ça.`,
      pro: `Simplifier : ${L.spin ? "blocage répété (3 corrections de suite) sur le dernier essai" : `réussite faible (${Math.round(L.pct * 20)}/20)`}. Revoir la démonstration de la leçon, refaire au niveau Débutant à ses côtés.`
    };
    // RÉVISION RATÉE : la règle n'est plus bien en tête → refaire la mission
    if (st.reviewWeak) return {
      kind: "simplify", missionId: lastM?.id, type: lastM?.type,
      me: `La révision a montré que « ${shortName(lastM)} » est un peu loin. Refaites la mission : ça revient vite.`,
      pro: `Révision express ratée (${st.lastRev.s}/${st.lastRev.t}) : la compétence s'efface. Refaire la mission, éventuellement à ses côtés.`
    };
    // PRESQUE : entre 10 et 13/20, sous le seuil de maîtrise
    if (st.stage === 0) return {
      kind: "simplify", missionId: lastM?.id, type: lastM?.type,
      me: `Vous y êtes presque sur « ${shortName(lastM)} » (${Math.round(L.pct * 20)}/20). Refaites-la en regardant bien les points manqués : c'est souvent un détail.`,
      pro: `Presque : ${Math.round(L.pct * 20)}/20, sous le seuil de maîtrise (14/20). Refaire en revoyant les points manqués.`
    };
    // RETIRER L'AIDE (fading) : réussi, mais seulement avec aide
    if (st.stage === 3) return {
      kind: "fade", missionId: lastM?.id, type: lastM?.type,
      me: `Vous avez réussi « ${shortName(lastM)} » avec de l'aide. Prochaine étape : la refaire en essayant sans indice.`,
      pro: `Retirer l'aide : réussite seulement avec indices ou appel au formateur. Proposer de la refaire sans indice, ou au niveau Intermédiaire (astuce de l'exercice non proposée).`
    };
    // RÉPÉTER : une seule réussite sans aide
    if (st.stage === 4) return {
      kind: "repeat", missionId: lastM?.id, type: lastM?.type,
      me: `Bravo, réussi seul(e) ! Pour que ça reste, refaites-la une fois dans quelques jours.`,
      pro: `Répéter : 1 réussite sans aide. Une 2e réussite sans aide, puis un rappel à 7 jours, confirmeront l'acquis.`
    };
    // VÉRIFIER DANS LE TEMPS : réussi plusieurs fois, pas encore à distance
    if (st.stage === 5) return {
      kind: "recall", missionId: lastM?.id, type: lastM?.type,
      me: `Vous l'avez réussi plusieurs fois. Dans une semaine, un petit rappel de mémoire montrera que c'est bien retenu.`,
      pro: `Vérifier la rétention : rappel sans aide à J+7 (critère central du dossier, Soderstrom et Bjork).`
    };
    // COMPLEXIFIER / TRANSFÉRER : retenu dans le temps → autre situation
    if (st.stage === 6) {
      const t = st.siblings[0];
      return {
        kind: "transfer", type: t || null,
        me: t ? `C'est bien retenu ! Pour aller plus loin, essayez une situation différente : « ${AN.catalog.missions[t].short} ».` : `C'est bien retenu ! Vous pouvez essayer sur un vrai site, avec le formateur.`,
        pro: t ? `Complexifier : retenu à 7 jours. Proposer une situation différente (transfert proche) : ${AN.catalog.label(t)}.` : `Complexifier : retenu à 7 jours. Accompagner une démarche réelle.`
      };
    }
    if (st.stage === 7) return {
      kind: "real", type: null,
      me: `Vous savez le refaire dans plusieurs situations. Prochaine étape : le faire pour de vrai, avec le formateur.`,
      pro: `Proposer une démarche réelle accompagnée, puis valider l'« autonomie réelle » si elle est observée.`
    };
    return null;
  }
  const shortName = m => (m ? (m.type === "custom" ? (m.custom?.title || "Mission") : (AN.catalog.missions[m.type]?.short || AN.catalog.label(m.type))) : "cette mission");

  /* ---------- vue d'ensemble d'un participant (formateur) ----------
     Classement transparent, sur les 6 derniers essais notés et les compétences :
     difficulté · à accompagner · progresse bien · très à l'aise · pas assez de données.
     Jamais le temps passé ni la vitesse. */
  function overview(missions, seat = {}, now = Date.now()) {
    const prof = profile(missions, seat.validated || {}, now, seat.quizHistory);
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
      const simplify = prof.filter(p => decide(p)?.kind === "simplify").length;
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
  const STATUS = {
    hard: { label: "En difficulté", icon: "🔴", hint: "À reprendre à côté de vous" },
    support: { label: "À accompagner", icon: "🟠", hint: "Réussit avec aide : retirer l'aide pas à pas" },
    good: { label: "Progresse bien", icon: "🟢", hint: "Continuer, vérifier dans le temps" },
    great: { label: "Très à l'aise", icon: "🌟", hint: "Proposer d'autres situations, une vraie démarche" },
    new: { label: "Pas encore assez de données", icon: "⚪", hint: "Attendre 2 missions notées" }
  };

  AN.learning = { SKILLS, STAGES, MASTERY, skill, skillOfType, attemptsOf, skillState, profile, decide, overview, STATUS, DAY };
})(window.AN);
