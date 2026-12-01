/* =========================================================
   Chapitre « Comptes et mots de passe » : 3 séances de 30 minutes.
   Cours court projeté, jeux en direct, puis les exercices (8 niveaux).
   ========================================================= */
(function (AN) {
  "use strict";
  const flip = (front, back, ok) => `<button type="button" class="l-flip ${ok === true ? "is-ok" : ok === false ? "is-ko" : ""}" data-flip><span class="l-front">${front}</span><span class="l-back">${back}</span></button>`;
  const key = ms => `<div class="l-meta">${ms.map(([i, t, s, eq], k) => `<div data-reveal="${k + 1}"><span>${i}</span><b>${t}</b><small>${s}</small>${eq ? `<span class="eq">${eq}</span>` : ""}</div>`).join("")}</div>`;

  /* illustration : maison (compte) avec clé */
  const SVG_HOUSE = `<svg viewBox="0 0 260 180" class="l-svg" aria-hidden="true">
    <rect x="50" y="80" width="140" height="90" rx="4" fill="#fff" stroke="#7050bf" stroke-width="4"/>
    <path d="M40 84 L120 30 L200 84" fill="none" stroke="#7050bf" stroke-width="5" stroke-linejoin="round"/>
    <rect x="104" y="112" width="32" height="58" rx="3" fill="#c9b6ef"/><circle cx="128" cy="142" r="3" fill="#7050bf"/>
    <rect x="150" y="104" width="26" height="26" rx="3" fill="#dfe9f7" stroke="#7050bf" stroke-width="2"/>
    <text x="120" y="66" text-anchor="middle" font-size="13" font-weight="800" fill="#7050bf">mon compte</text>
    <g><circle cx="214" cy="150" r="13" fill="none" stroke="#e0a100" stroke-width="5"/><rect x="214" y="146" width="34" height="8" fill="#e0a100"/><rect x="242" y="146" width="5" height="14" fill="#e0a100"/><rect x="234" y="146" width="5" height="11" fill="#e0a100"/></g></svg>`;

  /* =================== SÉANCE 1 =================== */
  const s1 = () => [
    { title: "Un compte, c'est comme une maison 🏠", html: `
      ${AN.sch.flow([
        { icon: "house", label: "Mon compte", sub: "comme une <b>maison</b>, avec mes affaires dedans", color: "blue" },
        { icon: "envelope", label: "L'identifiant", sub: "c'est l'<b>adresse</b> : il dit QUELLE maison. Souvent, mon adresse e-mail.<br>👉 <b>On peut le donner</b>", color: "green" },
        { icon: "key", label: "Le mot de passe", sub: "c'est la <b>clé</b> : il prouve que la maison est bien à moi.<br>👉 <b>Il reste secret</b>", color: "red" }
      ], { reveal: true, numbers: false })}
      ${AN.sch.take("Je donne mon identifiant comme une adresse. Je garde mon mot de passe comme une clé : à personne !", 4)}` },

    { title: "Créer un compte, pas à pas", theme: "dense", html: `
      ${AN.sch.flow([
        { icon: "document", label: "Je remplis le formulaire", sub: "nom, prénom, e-mail. Les cases avec une étoile * sont obligatoires", color: "blue" },
        { icon: "password", label: "Je choisis un mot de passe", sub: "et je le retape (pour éviter une faute de frappe). Le 👁 affiche ce que je tape", color: "purple" },
        { icon: "check", label: "J'accepte les conditions", sub: "je laisse décochée la case « publicité » si je n'en veux pas", color: "green" },
        { icon: "envelope", label: "Je clique le lien de l'e-mail", sub: "l'e-mail de confirmation… parfois dans les Indésirables !", color: "orange" }
      ], { reveal: true })}` },

    { title: "Je me connecte, je me déconnecte", html: `
      ${AN.sch.versus(
        { title: "Ordinateur partagé", icon: "group", color: "orange", tone: "ko", items: ["Médiathèque, chez un ami, à l'hôtel : <b>toujours se déconnecter</b> en partant.", "Ne <b>jamais</b> cocher « Se souvenir de moi »."] },
        { title: "Mon ordinateur, mon téléphone", icon: "house", color: "green", tone: "ok", items: ["Protégé par un code : je peux rester connecté(e). C'est fait pour ça."] }, { r1: 2, r2: 3 })}
      ${AN.sch.note("eye", "blue", "<b>Le petit œil 👁</b> affiche ce que je tape : pratique pour corriger. Attention à <kbd>Verr. Maj</kbd> : « Lilas » et « LILAS », ce n'est pas pareil !", 1)}` }
  ];

  /* =================== SÉANCE 2 =================== */
  const s2 = () => [
    { title: "Comment les pirates devinent un mot de passe", theme: "dense", html: `
      ${AN.sch.cards([
        { icon: "data", label: "Les fuites", sub: "Un site se fait voler ses mots de passe : les pirates les essaient ailleurs.<br>👉 <b>Un mot de passe différent par site.</b>", color: "red" },
        { icon: "password", label: "Les plus courants", sub: "Un logiciel essaie d'abord 123456, azerty, soleil, motdepasse…<br>👉 En quelques secondes.", color: "orange" },
        { icon: "eye", label: "Mes infos", sub: "Il fouille ce que je publie : prénom d'un proche, animal, date de naissance, ville.<br>👉 Puis il teste les combinaisons.", color: "purple" }
      ], { reveal: true, numbers: true, size: 96 })}
      ${AN.sch.take("« Rex1952 » tombe instantanément. Mais le pirate cherche une proie facile : si le mot de passe résiste, il passe à quelqu'un d'autre.", 4)}` },

    { title: "La parade : la phrase de passe 🛡️", html: `
      <p class="l-lead">Oubliez le mot compliqué impossible à retenir. La force, c'est la <b>longueur</b> : plusieurs mots qui font une image.</p>
      <div class="l-flips">
        ${flip("<code>Minou2014</code>", "🔓 Trouvé <b>instantanément</b><br>(un animal + une année)", false)}
        ${flip("<code>P@ssw0rd!</code>", "🔓 Trouvé tout de suite<br>(un mot connu déguisé)", false)}
        ${flip("<code>Trois tomates dansent sous la pluie !</code>", "🔒 Des <b>siècles</b> !<br>Longue, et facile à retenir", true)}
      </div>
      <div class="l-callout" data-reveal>🧠 Pour la retenir : <b>imaginez la scène</b> dans votre tête. Et choisissez des mots sans rapport avec votre vraie vie.</div>` },

    { title: "Le coffre-fort à mots de passe 🔐", html: `
      <p class="l-lead">Un mot de passe différent par site… impossible à retenir ? C'est le travail du <b>coffre-fort</b> !</p>
      ${AN.sch.flow([
        { icon: "idea", label: "Il invente", sub: "des mots de passe très solides, au hasard", color: "yellow" },
        { icon: "lock", label: "Il enregistre", sub: "dans mon compte Google ou Apple : je les retrouve sur tous mes appareils", color: "blue" },
        { icon: "check", label: "Il remplit", sub: "tout seul, à la connexion suivante : je ne tape plus rien", color: "green" }
      ], { reveal: true })}
      ${AN.sch.take("Une seule clé à retenir : celle du compte Google ou Apple. Elle doit être très solide : une phrase de passe !", 4)}` }
  ];

  /* =================== SÉANCE 3 =================== */
  const s3 = () => [
    { title: "La double sécurité : le code par SMS 📱", html: `
      ${AN.sch.flow([
        { icon: "password", label: "1re clé : le mot de passe", sub: "ce que je <b>sais</b>", color: "blue" },
        { icon: "sms", label: "2e clé : le code par SMS", sub: "ce que j'<b>ai</b> : mon téléphone", color: "purple" },
        { icon: "lock", label: "Le compte s'ouvre", sub: "un pirate qui a volé le mot de passe n'a pas mon téléphone : il est <b>bloqué</b>", color: "green" }
      ], { reveal: true, links: ["+", "="] })}
      ${AN.sch.note("stop", "red", "<b>Le code par SMS ne se donne JAMAIS.</b> Je le tape moi-même, sur le site. Aucun conseiller, technicien ou banque ne me le demandera par téléphone.", 4)}
      ${AN.sch.take("Quand un site propose cette double sécurité : je dis <b>oui</b> !", 5)}` },

    { title: "FranceConnect : une seule clé pour l'État 🇫🇷", html: `
      ${AN.sch.hub({
        alt: "Schéma FranceConnect",
        center: { icon: "shield", label: "FranceConnect", sub: "le passage sécurisé de l'État", color: "blue", r: 2 },
        around: [
          { icon: "building", label: "Ma mairie", color: "blue", r: 1 },
          { icon: "tax", label: "Les impôts", color: "orange", r: 1 },
          { icon: "idcard", label: "L'ANTS", color: "pink", r: 1 },
          { icon: "family", label: "La CAF", color: "teal", r: 1 },
          { icon: "health", label: "L'Assurance Maladie", color: "red", r: 1 }
        ],
        side: { title: "un compte que j'ai DÉJÀ", r: 3, items: [{ icon: "key", label: "impots", color: "orange" }, { icon: "health", label: "ameli", color: "green" }, { icon: "phone", label: "La Poste", color: "yellow" }] },
        bottom: { icon: "user", label: "Moi", sub: "« S'identifier avec FranceConnect »", color: "red", r: 3 }
      })}
      ${AN.sch.take("Une seule clé pour de nombreux services publics. Avant de cliquer, je vérifie le vrai nom du site.", 4)}` },

    { title: "Le faux conseiller ☎️", html: `
      <div class="l-grid2 l-mid">
        <div class="l-alert-mini" data-reveal="1"><b>📞 « Service fraude de votre banque »</b><p>« Un paiement suspect de 849 € est en cours. Lisez-moi vite le code reçu par SMS pour l'annuler ! »</p></div>
        <ul class="l-list" data-reveal="2"><li>⏰ Il crée l'<b>urgence</b> pour vous empêcher de réfléchir.</li><li>📱 Il demande le <b>code reçu par SMS</b> : en le donnant, vous validez vous-même le vol.</li><li>🧐 Il connaît votre nom, votre adresse ? Ces infos se volent : <b>ça ne prouve rien</b>.</li></ul>
      </div>
      <div class="l-callout" data-reveal="3">✅ Le réflexe : <b>je raccroche</b>, et si j'ai un doute, <b>j'appelle le numéro au dos de ma carte</b>. La vraie banque me dira ce qu'il en est.</div>` },

    { title: "Oubli et piratage : pas de panique 🆘", html: `
      ${AN.sch.versus(
        { title: "Mot de passe oublié", icon: "key", color: "blue", tone: "info", items: ["Sous « Se connecter », je clique sur <b>« Mot de passe oublié ? »</b>.", "Un e-mail arrive avec un lien (valable peu de temps) pour en choisir un nouveau.", "Je ne devine pas au hasard : le compte pourrait se bloquer."] },
        { title: "Compte piraté ?", icon: "pirate", color: "red", tone: "ko", items: ["Signes : messages bizarres envoyés en mon nom, connexion inconnue, mot de passe qui ne marche plus.", "Je change le mot de passe (en allant <b>moi-même</b> sur le site), je préviens mes contacts, j'active le code par SMS."] })}
      ${AN.sch.take("Aucune honte, et de l'aide gratuite : <b>cybermalveillance.gouv.fr</b>… et votre médiateur numérique !", 3)}` }
  ];

  /* =================== ASSEMBLAGE =================== */
  const cover = (n, title, goals) => ({ theme: "cover", title: `<small class="l-seance">Séance ${n} / 3</small>${title}`, html: `<div class="l-goals">${goals.map(g => `<div data-reveal>${g}</div>`).join("")}</div>` });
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
      { id: "s1", title: "Séance 1 : mon compte, c'est ma clé", icon: "🔑", badge: "Séance 1 · Mon compte", slides: () => [
        cover(1, "Mon compte, c'est ma clé", ["🏠 Identifiant et mot de passe", "🆕 Créer un compte", "👁 Vérifier ce que je tape", "🚪 Se déconnecter"]),
        pick(A, "Un compte"),
        game("acc_montrer", "Je le donne ou je le garde ?"),
        pick(A, "Créer un compte"),
        game("acc_inscription", "Remets l'inscription dans l'ordre"),
        pick(A, "Je me connecte"),
        game("acc_deconnecte", "Je me déconnecte ou pas ?"),
        end("les <b>niveaux 1 et 2</b> : se connecter, créer un compte", "acc_login")] },
      { id: "s2", title: "Séance 2 : un mot de passe solide", icon: "💪", badge: "Séance 2 · Un mot de passe solide", slides: () => [
        cover(2, "Un mot de passe solide", ["🕵️ Comment font les pirates", "🛡️ La phrase de passe", "🔐 Le coffre-fort", "✅ Les bonnes habitudes"]),
        pick(B, "Comment les pirates"),
        game("acc_solide", "Solide ou fragile ?"),
        pick(B, "La parade"),
        game("acc_fabrique", "Fabrique ta phrase de passe"),
        game("acc_qui", "Qui peut me demander mon mot de passe ?"),
        pick(B, "Le coffre-fort"),
        end("les <b>niveaux 3, 4 et 5</b> : le simulateur du pirate, la phrase de passe, le coffre-fort", "acc_pirate",
          `<div class="l-callout">🕵️ « Faire le premier ensemble » lance le <b>simulateur du pirate</b> : on voit, en vrai, un mot de passe faible tomber en quelques secondes… et une phrase de passe résister.</div>`)] },
      { id: "s3", title: "Séance 3 : codes, oublis et pirates", icon: "📱", badge: "Séance 3 · Codes et sécurité", slides: () => [
        cover(3, "Le code par SMS, les oublis, les pirates", ["📱 La double sécurité", "🇫🇷 FranceConnect", "☎️ Le faux conseiller", "🆘 Oubli et piratage"]),
        pick(C, "La double sécurité"),
        game("acc_code", "Je donne le code, ou pas ?"),
        pick(C, "FranceConnect"), pick(C, "Le faux conseiller"),
        game("acc_conseiller", "Vrai ou faux conseiller ?"),
        pick(C, "Oubli et piratage"),
        game("acc_que_faire", "Que faites-vous ?"),
        end("les <b>niveaux 6, 7 et 8</b> : le code par SMS, le mot de passe oublié… puis la <b>mission réelle</b> sur un vrai site !", "acc_sms",
          `<div class="l-callout">🌍 Le niveau 8 se fait sur le <b>vrai Internet</b> : on observe une vraie page de connexion (FranceConnect, « mot de passe oublié »), <b>sans jamais se connecter</b>.</div>`)] }
    ];
  };

  AN.chapters.register({
    id: "comptes", title: "Comptes et mots de passe", icon: "🔑", color: "#7050bf",
    summary: "3 séances de 30 minutes : un cours court, des jeux en direct, puis les exercices… jusqu'à une mission sur le vrai Internet.",
    duration: "3 séances", parcours: "p_comptes", demo: "acc_login",
    demos: [{ type: "acc_login", label: "Niveau 1 ensemble" }, { type: "acc_pirate", label: "Le simulateur du pirate" }, { type: "acc_sms", label: "Le code par SMS ensemble" }],
    get lessons() { return lessons(); }
  });

  /* Rangé juste après « Navigateurs », avant les chapitres à venir. */
  (function () {
    const all = AN.chapters.all, i = all.findIndex(c => c.id === "comptes"), j = all.findIndex(c => c.soon);
    if (j >= 0 && i > j) all.splice(j, 0, all.splice(i, 1)[0]);
  })();
})(window.AN);
