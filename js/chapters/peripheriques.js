/* =========================================================
   Chapitre « Périphériques » : 2 séances de 30 minutes.
   Copier-coller, imprimer, dépanner, clé USB, écran.
   (La souris et le clavier ont leur propre chapitre, le premier.)
   6 niveaux, le dernier sur le vrai ordinateur.
   ========================================================= */
(function (AN) {
  "use strict";
  const kbd = k => `<kbd>${k}</kbd>`;
  const flip = (front, back, ok) => `<button type="button" class="l-flip ${ok === true ? "is-ok" : ok === false ? "is-ko" : ""}" data-flip><span class="l-front">${front}</span><span class="l-back">${back}</span></button>`;

  /* ---------- diapositives « en direct » ---------- */
  const mountPrint = el => {
    const h = el.querySelector(".pp-live"); if (!h || !AN.per) return null;
    const d = AN.per.printDialog(h, { doc: { title: "Attestation", pages: 3, pageHTML: n => `<div class="logo"></div><b>Attestation</b><span>page ${n}</span><div class="bar"></div><div class="bar" style="width:70%"></div>` } });
    return () => d.destroy();
  };

  /* =================== SÉANCE 1 =================== */
  const s1 = () => [
    { title: "Les périphériques, c'est quoi ? 🔌", html: `
      <p class="l-lead">Tout ce qu'on <b>branche</b> autour de l'ordinateur pour lui parler… ou pour qu'il nous réponde.</p>
      ${AN.sch.flow([
        { icon: "keyboard", label: "J'envoie des infos", sub: "la souris · le clavier · le micro · la webcam · le scanner", color: "blue" },
        { icon: "laptop", label: "L'ordinateur", sub: "il reçoit, il travaille… et il répond", color: "gray" },
        { icon: "printer", label: "Il me répond", sub: "l'écran · l'imprimante · le casque, les haut-parleurs", color: "green" }
      ], { reveal: true, numbers: false })}
      ${AN.sch.note("usb", "purple", "<b>Et la clé USB ?</b> Les deux : on y range des fichiers, et on les reprend. Les prises USB sont souvent devant l'ordinateur.", 4)}` },

    { title: "Copier, coller… et annuler 📋", html: `
      <div class="l-grid3">
        <div class="l-card big" data-reveal="1"><h3>${kbd("Ctrl")} + ${kbd("C")}</h3><p><b>Copier</b> ce qui est sélectionné.</p></div>
        <div class="l-card big" data-reveal="2"><h3>${kbd("Ctrl")} + ${kbd("V")}</h3><p><b>Coller</b> là où clignote le curseur.</p></div>
        <div class="l-safe" data-reveal="3"><h3>${kbd("Ctrl")} + ${kbd("Z")}</h3><p><b>Annuler</b> la dernière action. Le bouton magique !</p></div>
      </div>
      <div class="l-callout" data-reveal="4">🎯 Un numéro de dossier, une adresse e-mail, un IBAN : on les <b>copie-colle</b> au lieu de le recopier. Zéro faute ! (Le clic droit propose aussi Copier et Coller.)</div>` }
  ];

  /* =================== SÉANCE 2 =================== */
  const s2 = () => [
    { title: "La fenêtre d'impression 🖨️", theme: "dense", mount: mountPrint, html: `
      <div style="display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:16px;align-items:start">
        <div class="pp-live"></div>
        <ol class="mm-notes">
          <li><i class="pin">1</i><div><b>${kbd("Ctrl")} + ${kbd("P")}</b><small>ouvre cette fenêtre, presque partout.</small></div></li>
          <li><i class="pin">2</i><div><b>Destination</b><small>quelle imprimante ? (ou « Enregistrer au format PDF »)</small></div></li>
          <li><i class="pin">3</i><div><b>Pages</b><small>Toutes, ou Personnalisées : « 1 », « 1-2 »…</small></div></li>
          <li class="ok"><i class="pin ok">4</i><div><b>Couleur, copies</b><small>Noir et blanc pour un document : moins cher.</small></div></li>
        </ol></div>` },

    { title: "« Imprimer » sans papier : le PDF 💾", html: `
      ${AN.sch.flow([
        { icon: "calendar", label: "Une confirmation à garder", sub: "rendez-vous, billet de train, reçu de paiement… pas besoin de papier", color: "blue" },
        { icon: "printer", label: "« Imprimer » en PDF", sub: `${kbd("Ctrl")} + ${kbd("P")} › Destination : <b>Enregistrer au format PDF</b> › Enregistrer`, color: "purple" },
        { icon: "pdf", label: "Le fichier PDF", sub: "il arrive dans <b>Téléchargements</b>", color: "red" }
      ], { reveal: true })}
      ${AN.sch.take("Ce PDF peut ensuite être envoyé par e-mail, ou imprimé plus tard (à la médiathèque, par exemple).", 4)}` },

    { title: "L'imprimante n'imprime pas 🛠️", theme: "dense", html: `
      ${AN.sch.flow([
        { icon: "printer", label: "Je lis l'écran de l'imprimante", sub: "« Bac vide », « Bourrage papier »… elle dit ce qui ne va pas", color: "blue" },
        { icon: "monitor", label: "Je regarde la file d'attente", sub: "« Hors connexion » = éteinte ou débranchée. « Erreur » = document bloqué : je l'<b>annule</b>, puis je relance", color: "purple" }
      ], { reveal: true })}
      <div class="l-flips" data-reveal="3">
        ${flip("Plus de papier", "▤ J'en remets dans le bac", true)}${flip("Hors connexion", "⏻ Je l'allume, je vérifie le câble", true)}${flip("Bourrage", "🔧 J'ouvre le capot, je retire la feuille doucement", true)}
      </div>
      ${AN.sch.note("stop", "red", "<b>Le piège</b> : recliquer 10 fois sur « Imprimer ». Une fois réparée, l'imprimante sortira… 10 exemplaires !", 4)}` }
  ];

  /* =================== SÉANCE 3 =================== */
  const s3 = () => [
    { title: "La clé USB 💾", html: `
      ${AN.sch.flow([
        { icon: "usb", label: "Je la branche", sub: "elle apparaît dans l'Explorateur, sous « Ce PC » (Clé USB E:)", color: "purple" },
        { icon: "copy", label: "Je COPIE mes fichiers", sub: "Copier, puis Coller dans la clé : le fichier reste aussi sur l'ordinateur", color: "blue" },
        { icon: "upload", label: "J'éjecte, puis je la retire", sub: "clic droit sur la clé › Éjecter. Sinon, le fichier peut être abîmé", color: "green" }
      ], { reveal: true })}
      ${AN.sch.note("virus", "red", "<b>Une clé trouvée par terre ?</b> Je ne la branche <b>jamais</b> : elle peut contenir un virus. Je la rapporte à l'accueil.", 4)}` },

    { title: "Mieux voir l'écran 🔍", html: `
      ${AN.sch.versus(
        { title: "Sur une page Internet", icon: "browser", color: "blue", tone: "info", items: [`${kbd("Ctrl")} + ${kbd("+")} : agrandir`, `${kbd("Ctrl")} + ${kbd("-")} : réduire`, `${kbd("Ctrl")} + ${kbd("0")} : revenir à 100 %`, "Ou : Ctrl + la molette de la souris"] },
        { title: "Pour tout l'ordinateur", icon: "magnifier", color: "green", tone: "info", items: ["Paramètres › Système › <b>Affichage</b> : taille du texte, luminosité, éclairage nocturne.", `La <b>Loupe</b> : ${kbd("⊞")} + ${kbd("+")} (et ${kbd("⊞")} + ${kbd("Échap")} pour la fermer).`] })}` },

    { title: "Mon aide-mémoire des raccourcis ✨", html: `
      <div class="l-grid3">
        ${[[`${kbd("Ctrl")} + ${kbd("C")} / ${kbd("V")}`, "copier / coller"], [`${kbd("Ctrl")} + ${kbd("Z")}`, "annuler"], [`${kbd("Ctrl")} + ${kbd("A")}`, "tout sélectionner"], [`${kbd("Ctrl")} + ${kbd("P")}`, "imprimer"], [`${kbd("Ctrl")} + ${kbd("+")} / ${kbd("0")}`, "zoom / 100 %"], [`${kbd("Alt Gr")} + ${kbd("à 0")}`, "l'arobase @"]].map(([k, t], i) => `<div class="l-card" data-reveal="${i < 3 ? 1 : 2}" style="text-align:center"><h3>${k}</h3><small>${t}</small></div>`).join("")}
      </div>
      <div class="l-callout" data-reveal="3">🖨️ Ces raccourcis sont aussi dans vos <b>fiches-mémo</b>, à imprimer à la fin de chaque niveau.</div>` }
  ];

  /* =================== ASSEMBLAGE =================== */
  const cover = (n, title, goals) => ({ theme: "cover", title: `<small class="l-seance">Séance ${n} / 2</small>${title}`, html: `<div class="l-goals">${goals.map(g => `<div data-reveal>${g}</div>`).join("")}</div>` });
  const game = (id, title) => ({ title: `🎮 ${title}`, game: id });
  const end = (levels, demoType, extra = "") => ({ theme: "cover", title: "À vous ! 💻", html: `
      <p class="l-lead">Dans <b>« Mes missions »</b>, faites ${levels}. Chacun à son rythme : je passe vous voir.</p>${extra}
      <div class="l-actions">
        ${demoType ? `<button type="button" class="l-btn" data-lesson-act="demo" data-type="${demoType}">👥 Faire le premier ensemble</button>` : ""}
        <button type="button" class="l-btn alt" data-lesson-act="assign">🚀 Donner le chapitre au groupe</button>
      </div>` });
  const pick = (arr, start) => { const s = arr.find(x => x.title && x.title.startsWith(start)); if (!s) console.warn("Diapositive introuvable :", start); return s; };

  const lessons = () => {
    const A = s1(), B = s2(), C = s3();
    return [
      { id: "s1", title: "Séance 1 : copier-coller et imprimer", icon: "🖨️", badge: "Séance 1 · Copier-coller et imprimer", slides: () => [
        cover(1, "Copier-coller et imprimer", ["🔌 Les périphériques", "📋 Copier, coller, annuler", "🖨️ La fenêtre d'impression", "🛠️ Quand ça n'imprime pas"]),
        pick(A, "Les périphériques"), game("per_quel", "Quel périphérique ?"),
        pick(A, "Copier"),
        pick(B, "La fenêtre"), game("per_reglage", "Quel réglage ?"), game("per_ordre_impr", "Imprimer, dans l'ordre"),
        pick(B, "« Imprimer »"), pick(B, "L'imprimante"), game("per_diag", "Que dit l'imprimante ?"),
        end("les <b>niveaux 1, 2 et 3</b> : le copier-coller, imprimer juste ce qu'il faut, et dépanner l'imprimante", "per_imprimer")] },
      { id: "s2", title: "Séance 2 : clé USB et écran", icon: "💾", badge: "Séance 2 · Clé USB et écran", slides: () => [
        cover(2, "Clé USB, écran et raccourcis", ["💾 La clé USB", "🔍 Mieux voir l'écran", "✨ Les raccourcis à retenir"]),
        pick(C, "La clé USB"), game("per_usb_vf", "Clé USB : vrai ou faux ?"),
        pick(C, "Mieux voir"), pick(C, "Mon aide-mémoire"), game("per_raccourci", "Quel raccourci ?"), game("per_que_faire", "Que faites-vous ?"),
        end("les <b>niveaux 4, 5 et 6</b> : la clé USB, le zoom et le confort… puis la <b>mission réelle</b> sur l'ordinateur de la médiathèque", "per_usb",
          `<div class="l-callout">🖥️ Le niveau 6 se fait sur le <b>vrai ordinateur</b> : on cherche les prises USB, on appuie sur Ctrl + P… et on clique sur <b>Annuler</b>.</div>`)] }
    ];
  };

  AN.chapters.register({
    id: "peripheriques", title: "Périphériques", icon: "🖨️", color: "#8a4fbf",
    summary: "2 séances de 30 minutes : le copier-coller, l'impression et ses pannes, la clé USB et le confort de l'écran… jusqu'à une mission sur le vrai ordinateur.",
    duration: "2 séances", parcours: "p_peripheriques", demo: "per_copier",
    demos: [{ type: "per_imprimer", label: "Imprimer ensemble (niveau 2)" }, { type: "per_usb", label: "La clé USB (niveau 4)" }, { type: "per_ecran", label: "Le zoom (niveau 5)" }],
    get lessons() { return lessons(); }
  });
})(window.AN);
