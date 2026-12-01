/* =========================================================
   Chapitre « FranceConnect » : 3 séances de 30 minutes.
   Le dernier chapitre du programme : on réutilise tout ce qui a
   été appris (adresse, mot de passe, code, arnaques) pour entrer
   sur les sites de l'État.
   ========================================================= */
(function (AN) {
  "use strict";
  const flip = (front, back, ok) => `<button type="button" class="l-flip ${ok === true ? "is-ok" : ok === false ? "is-ko" : ""}" data-flip><span class="l-front">${front}</span><span class="l-back">${back}</span></button>`;
  const K = () => AN.fcKit;
  const fcButton = plus => `<span class="fc-btn ${plus ? "plus" : ""}" style="cursor:default"><span class="fc-logo">FC</span><span>S'identifier avec<br><b>FranceConnect${plus ? "+" : ""}</b></span></span>`;
  const door = (ic, t) => `<div class="fc-door"><span>${ic}</span>${t}</div>`;

  /* =================== SÉANCE 1 =================== */
  const s1 = () => [
    { title: "FranceConnect : comment ça marche ? 🔑", theme: "schema", html: `
      ${AN.sch.hub({
        alt: "Schéma FranceConnect",
        center: { icon: "shield", label: "FranceConnect", sub: "le passage sécurisé de l'État", color: "blue", r: 2 },
        around: [
          { icon: "building", label: "Ma mairie", color: "blue", r: 1 },
          { icon: "tax", label: "Les impôts", color: "orange", r: 1 },
          { icon: "idcard", label: "L'ANTS", sub: "carte grise, permis", color: "pink", r: 1 },
          { icon: "family", label: "La CAF", color: "teal", r: 1 },
          { icon: "health", label: "L'Assurance Maladie", color: "red", r: 1 }
        ],
        side: { title: "un compte que j'ai DÉJÀ", r: 3, items: [{ icon: "key", label: "impots", color: "orange" }, { icon: "health", label: "ameli", color: "green" }, { icon: "phone", label: "La Poste", color: "yellow" }] },
        bottom: { icon: "user", label: "Moi", sub: "je clique sur le bouton bleu", color: "red", r: 3 }
      })}
      ${AN.sch.take("Un seul compte que j'ai déjà ouvre de nombreux sites publics. Pas de « compte FranceConnect » à créer.", 4)}` },

    { title: "Le bouton FranceConnect 🔵", html: `
      <div class="l-center fc-btn-big" data-reveal="1">${fcButton(false)} ${fcButton(true)}</div>
        ${AN.sch.flow([
          { icon: "browser", label: "Sur le site de ma démarche", sub: "mairie, CAF, ANTS…", color: "blue" },
          { icon: "eye", label: "Je clique sur le bouton bleu", sub: "« S'identifier avec FranceConnect »", color: "purple" },
          { icon: "lock", label: "Je vérifie l'adresse", sub: "franceconnect.gouv.fr", color: "green" }
        ], { reveal: true, h: 300, alt: "Où trouver le bouton FranceConnect" })}
      ${AN.sch.take("Le bouton bleu est sur le site de la démarche. Après le clic, l'adresse doit être <b>franceconnect.gouv.fr</b>.", 4)}` },

    { title: "Quel compte choisir ?", theme: "dense", html: `
      ${AN.sch.cards([
        { icon: "tax", label: "impots.gouv.fr", sub: "le compte des impôts", color: "orange" },
        { icon: "health", label: "ameli", sub: "l'Assurance Maladie", color: "green" },
        { icon: "house", label: "MSA", sub: "la sécurité sociale agricole", color: "teal" },
        { icon: "phone", label: "L'Identité Numérique La Poste", sub: "une appli sur le téléphone", color: "yellow" },
        { icon: "idcard", label: "France Identité", sub: "l'appli + la carte d'identité", color: "blue" }
      ], { size: 84, r: 1 }).replace('class="sch-cards n5"', 'class="sch-cards n5" data-reveal="1"')}
      ${AN.sch.versus(
        { title: "J'ai déjà un de ces comptes", icon: "check", items: ["Je déclare mes impôts en ligne ? Je choisis <b>impots.gouv.fr</b>.", "J'ai un compte ameli ? Je choisis <b>ameli</b>."] },
        { title: "Je n'en ai aucun", icon: "question", tone: "info", items: ["J'en crée un d'abord (ameli, impots…).", "Il doit être à mon nom, avec mon <b>état civil exact</b>."] }, { r1: 2, r2: 3 })}
      ${AN.sch.take("Je choisis le compte que j'ai <b>déjà</b>. La liste peut changer : pas de panique.", 4)}` }
  ];

  /* =================== SÉANCE 2 =================== */
  const s2 = () => [
    { title: "Se connecter, en 5 étapes", theme: "dense", html: `
      ${AN.sch.flow([
        { icon: "browser", label: "Le bouton FranceConnect", sub: "sur le site de ma démarche", color: "blue" },
        { icon: "key", label: "Je choisis mon compte", sub: "sur franceconnect.gouv.fr", color: "orange" },
        { icon: "password", label: "Mes identifiants", sub: "sur le site de ce compte, jamais ailleurs", color: "purple" },
        { icon: "eye", label: "Je vérifie mes infos", sub: "nom, prénoms, naissance… puis « Continuer »", color: "teal" },
        { icon: "check", label: "Retour sur le site", sub: "je suis connecté(e)", color: "green" }
      ], { reveal: true, h: 380, alt: "Se connecter avec FranceConnect en 5 étapes" })}
      ${AN.sch.take("Juste après, FranceConnect m'envoie un e-mail « Vous vous êtes connecté(e) à… » : c'est <b>normal</b>.", 6)}` },

    { title: "Deux portes à fermer 🚪🚪", html: `
      ${AN.sch.flow([
        { icon: "browser", label: "1. Je quitte le site", sub: "« Se déconnecter »", color: "blue" },
        { icon: "shield", label: "2. Je quitte FranceConnect", sub: "« Voulez-vous aussi vous déconnecter ? » → Oui", color: "red" },
        { icon: "cross", label: "3. Je ferme l'onglet", sub: "et le navigateur", color: "gray" }
      ], { reveal: true, numbers: false, h: 330, alt: "Se déconnecter : deux portes à fermer" })}
      ${AN.sch.versus(
        { title: "Ordinateur partagé", icon: "group", color: "orange", tone: "info", items: ["Médiathèque, hôtel, chez un ami : je ferme <b>les deux portes</b>."] },
        { title: "Mon ordinateur, chez moi", icon: "house", color: "green", tone: "ok", items: ["Rester connecté à FranceConnect n'est pas grave."] }, { r1: 4, r2: 5 })}` },

    { title: "Ça bloque ? 🛠️", html: `
      <div class="l-flips">
        ${flip("🔑 J'ai oublié mon mot de passe", "Je le récupère sur la page du <b>compte choisi</b> (impots, ameli…) : « Mot de passe oublié ? »", true)}
        ${flip("⚠️ « Identité non reconnue »", "Mon compte n'a pas mon <b>état civil exact</b> : je choisis un autre compte, et je fais corriger le premier.", true)}
        ${flip("🔒 « FranceConnect+ » demandé", "Il faut <b>L'Identité Numérique La Poste</b> ou <b>France Identité</b>.", true)}
      </div>
      <p class="l-note" data-reveal>FranceConnect ne connaît pas mes mots de passe : chaque compte garde le sien.</p>` }
  ];

  /* =================== SÉANCE 3 =================== */
  const s3 = () => [
    { title: "FranceConnect+ : l'identité renforcée 🪪", html: `
      ${AN.sch.cards([
        { icon: "phone", label: "L'Identité Numérique La Poste", sub: "Une appli sur le téléphone. Identité vérifiée une fois (au bureau de poste). Pour se connecter : je <b>valide sur le téléphone</b> avec mon code.", color: "yellow" },
        { icon: "idcard", label: "France Identité", sub: "L'appli de l'État, avec la <b>carte d'identité au format carte bancaire</b> : le téléphone lit sa puce.", color: "blue" }
      ], { reveal: true, size: 110 })}
      ${AN.sch.take("FranceConnect+ est demandé pour les démarches <b>sensibles</b> : seuls ces comptes renforcés sont acceptés.", 3)}` },

    { title: "Valider sur le téléphone : seulement si c'est moi 📱", html: `
      <div class="l-grid2 l-mid">
        <div class="fc-notif" data-reveal="1" style="max-width:320px;margin:0 auto"><b>📮 L'Identité Numérique · maintenant</b><div><b>Service des impôts</b> souhaite vérifier votre identité.</div><div>Est-ce bien vous ?</div><div class="row"><button type="button" class="no">Refuser</button><button type="button" class="yes">C'est moi, valider</button></div></div>
        <div><div class="l-safe" data-reveal="2"><h3>✅ Je viens de cliquer sur FranceConnect+</h3><p>Le nom du service correspond : je valide, et je tape mon code.</p></div>
          <div class="l-never" data-reveal="3" style="margin-top:10px"><h3>🚫 Je n'ai rien demandé</h3><p>Je <b>refuse</b>. Quelqu'un essaie peut-être d'utiliser mon identité.</p></div></div>
      </div>` },

    { title: "Les faux FranceConnect 🎣", theme: "dense", html: `
      <div class="l-grid3">
        <div class="l-alert-mini" data-reveal="1"><b>📞 « Agent FranceConnect »</b><p>« Je finalise votre inscription. Votre numéro de sécurité sociale ? »</p></div>
        <div class="l-alert-mini" data-reveal="2"><b>📧 « Compte suspendu sous 24 h »</b><p>« Confirmez vos informations : franceconnect-verification.com »</p></div>
        <div class="l-alert-mini" data-reveal="3"><b>💬 « Remboursement en attente »</b><p>« Connectez-vous via FranceConnect : ameli-rembourse.info »</p></div>
      </div>
      <ul class="l-list" data-reveal="4"><li>☎️ Personne de FranceConnect ne m'appelle : je <b>raccroche</b>.</li><li>🔗 Je ne passe <b>jamais par un lien</b> reçu : je vais moi-même sur le site, et je clique sur le bouton.</li><li>🌐 Le vrai nom : <b>franceconnect.gouv.fr</b>.</li><li>📧 Un e-mail « vous vous êtes connecté(e) » alors que je n'ai rien fait ? Je change le mot de passe du compte utilisé.</li></ul>` },

    { title: "Bravo : le tour est fait ! 🎓", theme: "cover", html: `
      <p class="l-lead">E-mail, navigateur, mots de passe, fichiers, Wi-Fi, périphériques… et maintenant FranceConnect : vous avez toutes les clés pour vos démarches en ligne.</p>
      <div class="l-goals"><div data-reveal>🧭 Je vérifie le vrai nom des sites</div><div data-reveal>🔑 Je garde mes mots de passe et mes codes pour moi</div><div data-reveal>🚩 Je repère les arnaques</div><div data-reveal>🫶 Et si je doute : je demande !</div></div>` }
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
      { id: "s1", title: "Séance 1 : une seule clé pour l'État", icon: "🔑", badge: "Séance 1 · Une seule clé", slides: () => [
        cover(1, "Une seule clé pour l'État", ["🔑 FranceConnect, c'est quoi ?", "🔵 Reconnaître le bouton", "🌐 Vérifier franceconnect.gouv.fr", "👤 Quel compte choisir ?"]),
        pick(A, "FranceConnect : comment"), game("fc_vf", "FranceConnect : vrai ou faux ?"),
        pick(A, "Le bouton"), game("fc_adresse", "La vraie adresse"),
        pick(A, "Quel compte"), game("fc_quel_compte", "Quel compte pour qui ?"),
        end("les <b>niveaux 1 et 2</b> : reconnaître FranceConnect, choisir son compte", "fc_reconnaitre")] },
      { id: "s2", title: "Séance 2 : se connecter pas à pas", icon: "🚪", badge: "Séance 2 · Pas à pas", slides: () => [
        cover(2, "Se connecter pas à pas", ["🧭 Le parcours en 5 étapes", "👀 Les informations transmises", "🚪 Se déconnecter", "🛠️ Quand ça bloque"]),
        pick(B, "Se connecter, en 5"), game("fc_ordre", "Remets les étapes dans l'ordre"),
        pick(B, "Deux portes"), game("fc_portes", "Je me déconnecte de FranceConnect ?"),
        pick(B, "Ça bloque"), game("fc_ou", "Où est la solution ?"),
        end("les <b>niveaux 3, 4 et 5</b> : se connecter, se déconnecter, et réagir quand ça bloque", "fc_connexion")] },
      { id: "s3", title: "Séance 3 : FranceConnect+ et les pièges", icon: "🛡️", badge: "Séance 3 · FranceConnect+ et pièges", slides: () => [
        cover(3, "FranceConnect+ et les pièges", ["🪪 L'identité renforcée", "📱 Valider sur le téléphone", "🎣 Les faux FranceConnect"]),
        pick(C, "FranceConnect+"), pick(C, "Valider"), game("fc_valider", "Je valide ou je refuse ?"),
        pick(C, "Les faux"), game("fc_buzz", "Arnaque ou pas ? Buzzez !"), game("fc_que_faire", "Que faites-vous ?"),
        end("les <b>niveaux 6, 7 et 8</b> : FranceConnect+, les faux FranceConnect… puis la <b>mission réelle</b> sur un vrai site public", "fc_plus",
          `<div class="l-callout">🌍 Le niveau 8 se fait sur le <b>vrai Internet</b> : on trouve le bouton FranceConnect d'un vrai site, on regarde… et on <b>ne se connecte pas</b>.</div>`),
        pick(C, "Bravo")] }
    ];
  };

  AN.chapters.register({
    id: "franceconnect", title: "FranceConnect", icon: "🇫🇷", color: "#000091",
    summary: "Le chapitre final : 3 séances pour se connecter aux sites de l'État avec un compte qu'on a déjà, FranceConnect+, et les pièges à éviter… jusqu'à une mission sur un vrai site public.",
    duration: "3 séances", parcours: "p_franceconnect", demo: "fc_connexion",
    demos: [{ type: "fc_connexion", label: "Se connecter ensemble (niveau 3)" }, { type: "fc_plus", label: "FranceConnect+ (niveau 6)" }, { type: "fc_arnaques", label: "Les faux FranceConnect (niveau 7)" }],
    get lessons() { return lessons(); }
  });
})(window.AN);
