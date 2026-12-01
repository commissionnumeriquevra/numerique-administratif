/* =========================================================
   Chapitre « Navigateurs et recherche » : 3 séances de 30 minutes.
   Chaque séance : un cours court projeté, des jeux en direct sur les PC,
   puis les exercices (7 niveaux, le dernier sur le vrai Internet).
   ========================================================= */
(function (AN) {
  "use strict";
  const N = () => AN.navKit, BR = () => AN.browser;
  const pin = (g, ok) => `<i class="pin ${ok ? "ok" : ""}" data-reveal="${g}">${g}</i>`;
  const hl = (g, html, ok) => `<span class="hl ${ok ? "ok" : ""}" data-reveal="${g}">${html}</span>`;
  const notes = items => `<ol class="mm-notes">${items.map(([g, t, x, ok]) => `<li data-reveal="${g}" class="${ok ? "ok" : ""}"><i class="pin ${ok ? "ok" : ""}">${g}</i><div><b>${t}</b>${x ? `<small>${x}</small>` : ""}</div></li>`).join("")}</ol>`;
  const url = parts => `<div class="l-url">${parts.map(([t, cls, lab]) => `<span class="u ${cls}"><b>${t}</b>${lab ? `<small>${lab}</small>` : ""}</span>`).join("")}</div>`;
  const flip = (front, back, ok) => `<button type="button" class="l-flip ${ok === true ? "is-ok" : ok === false ? "is-ko" : ""}" data-flip><span class="l-front">${front}</span><span class="l-back">${back}</span></button>`;
  const page = (u, extra = {}) => { const p = N().WORLD[BR().normalize(u)]; return typeof p.html === "function" ? p.html({ url: u, q: "", reloads: 0, flags: {}, ...extra }) : p.html; };

  /** Un navigateur dessiné (rien n'est cliquable). P = repères numérotés : { tabs, nav, reload, addr, star, favs, page } */
  function bmock({ tabs = [["🔎", "Cherchetout"]], url: u, secure = true, body = "", status, favs, P = {}, addrHTML, lockHTML }) {
    return `<div class="bk bk-static" aria-hidden="true">
      <div class="bk-tabs">${tabs.map(([i, t], k) => `<div class="bk-tab ${k === 0 ? "on" : ""}"><span class="bk-tab-main"><span>${i}</span><span class="bk-tab-t">${t}</span></span><span class="bk-tab-x">✕</span></div>`).join("")}<span class="bk-tab-new">＋</span>${P.tabs || ""}</div>
      <div class="bk-bar"><span class="bk-nav">←</span><span class="bk-nav">→</span>${P.nav || ""}<span class="bk-nav">⟳</span>${P.reload || ""}<span class="bk-nav">🏠</span>
        <div class="bk-addr ${secure ? "" : "insecure"}"><span class="bk-lock">${lockHTML || (secure ? "🔒" : "⚠️ <span>Non sécurisé</span>")}</span><span class="bk-addr-view">${addrHTML || BR().prettyUrl(u, secure)}</span>${P.addr || ""}<span class="bk-star">☆</span>${P.star || ""}</div></div>
      ${favs ? `<div class="bk-favs">${favs.map(f => `<span>${f}</span>`).join("")}${P.favs || ""}</div>` : ""}
      <div class="bk-view">${P.page ? `<div style="position:absolute;right:10px;top:8px;z-index:2">${P.page}</div>` : ""}${body}</div>
      ${status !== undefined ? `<div class="bk-status">${status || "&nbsp;"}</div>` : ""}</div>`;
  }
  /** Un résultat de recherche dessiné ; d = décorations { spon, site, title } (repères, surlignages). */
  function rcard(u, d = {}) {
    const e = N().INDEX.find(x => x.url === u);
    return `<div class="ct-res ${e.sponsored ? "ad" : ""}">${e.sponsored ? `<div class="ct-spon">${d.spon || "Sponsorisé"}</div>` : ""}
      <div class="ct-site"><span class="ct-fav">${e.icon || "🌐"}</span><span><b>${d.site || e.site || BR().realName(e.url)}</b><small>https://${BR().normalize(e.url).replace(/\//g, " › ")}</small></span></div>
      <span class="ct-title">${d.title || e.title}</span><p>${e.desc}</p></div>`;
  }
  const resultsMock = (q, cards, P = {}) => `<div class="ct-top">${BR().LOGO}<div class="ct-form"><input value="${q}" readonly tabindex="-1">${P.q || ""}</div></div><div class="ct-results">${cards.join("")}</div>`;

  /* ---------- illustrations ---------- */
  const SVG_LIB = `<svg viewBox="0 0 360 170" class="l-svg tall" aria-hidden="true">
      <rect x="10" y="30" width="70" height="130" rx="6" fill="#b07a4a" stroke="#7a5230" stroke-width="4"/><circle cx="66" cy="98" r="5" fill="#ffd76a"/>
      <text x="45" y="22" text-anchor="middle" font-size="13" font-weight="700" fill="#7050bf">la porte</text>
      <circle cx="170" cy="70" r="20" fill="#7050bf"/><rect x="142" y="94" width="56" height="62" rx="14" fill="#5b3fa6"/>
      <text x="170" y="22" text-anchor="middle" font-size="13" font-weight="700" fill="#7050bf">le bibliothécaire</text>
      <g>${[0, 1, 2, 3, 4].map(i => `<rect x="${250 + i * 20}" y="${60 - (i % 2) * 8}" width="16" height="${80 + (i % 2) * 8}" rx="3" fill="${["#d95f56", "#3979b7", "#2f9d68", "#e0a100", "#7050bf"][i]}"/>`).join("")}</g>
      <rect x="244" y="140" width="106" height="8" fill="#7a5230"/>
      <text x="297" y="22" text-anchor="middle" font-size="13" font-weight="700" fill="#7050bf">les livres</text></svg>`;

  /* =========================================================
     SÉANCE 1 — Le navigateur, ma porte d'entrée sur Internet
     ========================================================= */
  const s1Slides = () => [
    { title: "Internet, c'est une immense bibliothèque 📚", html: `
      <div class="l-meta">
        <div data-reveal="1"><span>🚪</span><b>La porte d'entrée</b><small>pour entrer dans la bibliothèque</small><span class="eq">= le NAVIGATEUR</span></div>
        <div data-reveal="2"><span>🙋</span><b>Le bibliothécaire</b><small>à qui on demande « je cherche… »</small><span class="eq">= le MOTEUR DE RECHERCHE</span></div>
        <div data-reveal="3"><span>📕</span><b>Les livres</b><small>ce qu'on vient lire</small><span class="eq">= les SITES</span></div>
      </div>
      <div class="l-callout" data-reveal="4">🧭 J'ouvre la <b>porte</b> (le navigateur), je demande au <b>bibliothécaire</b> (le moteur), il m'indique le bon <b>livre</b> (le site).</div>` },

    { title: "Qui est qui ?", theme: "dense", html: `
      ${AN.sch.flow([
        { icon: "browser", label: "Le navigateur", sub: "le programme qu'on ouvre pour aller sur Internet : <b>Chrome · Edge · Firefox · Safari</b>. Une icône ronde, sur le bureau ou en bas de l'écran.", color: "blue" },
        { icon: "search", label: "Le moteur de recherche", sub: "un site qui cherche les autres sites pour moi : <b>Google · Bing · Qwant · Ecosia</b>. À l'atelier : « Cherchetout ».", color: "orange" },
        { icon: "document", label: "Les sites", sub: "les pages qu'on vient lire, avec leur adresse : <b>service-public.fr · ameli.fr</b> · le site de ma mairie", color: "green" }
      ], { reveal: true, numbers: false, links: ["j'y tape ma question", "il me montre"] })}
      ${AN.sch.take("Google n'est pas Internet, et Chrome n'est pas Google ! Chrome est la <b>porte</b>, Google est le <b>bibliothécaire</b>.", 4)}` },

    { title: "Les boutons du navigateur", theme: "dense", html: `
      ${bmock({ tabs: [["📚", "Médiathèque de Valbourg"], ["🏛️", "Mairie de Valbourg"]], url: N().MED, favs: ["🏛️ Mairie", "🌦️ Météo"], body: `<div class="ws" style="--c:#7050bf"><header class="ws-head"><span class="ws-logo">📚 Médiathèque de Valbourg</span><nav class="ws-nav"><a class="on">Accueil</a><a>Horaires</a><a>Agenda</a><a>Liens utiles</a></nav></header><main class="ws-main"><h2>Bienvenue à la médiathèque !</h2><p>Livres, films, musique, ateliers numériques : tout est gratuit.</p></main></div>`,
        P: { tabs: pin(1), nav: pin(2), reload: pin(3), addr: pin(4), star: pin(5), favs: pin(6) } })}
      ${notes([[1, "Les onglets", "Plusieurs sites ouverts, comme des intercalaires. ＋ pour en ouvrir un, ✕ pour en fermer un."], [2, "← et →", "Page précédente, page suivante."], [3, "⟳ Actualiser", "Recharger la page : quand elle bloque ou n'est pas à jour."], [4, "La barre d'adresse", "Elle dit où je suis… et c'est là que je tape une adresse."], [5, "☆ L'étoile", "Garder ce site dans mes favoris."], [6, "La barre de favoris", "Mes sites préférés, en un clic."]])}` },

    { title: "Taper une adresse", html: `
      ${url([["www.", "dim", "souvent au début"], ["mairie-valbourg", "ok", "le nom du site"], [".fr", "ok", "l'extension"], ["/horaires", "dim", "la page"]])}
      <div class="l-grid2">
        <div class="l-card" data-reveal="1"><h3>⌨️ Comment faire</h3><p>1. Je clique <b>dans la barre d'adresse</b>, tout en haut.</p><p>2. Je tape l'adresse.</p><p>3. J'appuie sur <kbd>Entrée</kbd>.</p></div>
        <div class="l-card" data-reveal="2"><h3>✍️ Les règles</h3><p>❌ jamais d'espace · ❌ jamais d'accent</p><p>➖ le tiret : touche <kbd>6</kbd> · le point : <kbd>Maj</kbd> + <kbd>; .</kbd></p><p>🔤 en minuscules</p></div>
      </div>
      <div class="l-callout" data-reveal="3">🦖 Une seule lettre fausse, et le site est <b>introuvable</b>. Pas de panique : on vérifie lettre par lettre.</div>` },

    { title: "Adresse… ou recherche ?", html: `
      <p class="l-lead">La barre d'adresse sait faire les deux ! Cliquez sur chaque carte pour voir ce qui se passe.</p>
      <div class="l-flips">
        ${flip("<code>www.ameli.fr</code>", "➡️ Va <b>directement</b> sur le site", true)}
        ${flip("<code>horaires piscine valbourg</code>", "🔎 Lance une <b>recherche</b>", true)}
        ${flip("<code>ameli</code>", "🔎 Lance une <b>recherche</b> (pas de point = pas une adresse)", true)}
        ${flip("<code>www.ameli fr</code>", "🔎 Une recherche… à cause de l'<b>espace</b>", false)}
      </div>
      <p class="l-note" data-reveal>Une adresse = des mots collés avec des points. Des mots séparés par des espaces = une recherche.</p>` },

    { title: "Onglets et favoris", html: `
      ${AN.sch.versus(
        { title: "Les onglets", icon: "copy", color: "blue", tone: "info", items: ["Comme les <b>intercalaires</b> d'un classeur : plusieurs sites ouverts, je passe de l'un à l'autre en cliquant dessus.", "<b>＋</b> ou <kbd>Ctrl</kbd> + <kbd>T</kbd> : un nouvel onglet.", "<b>✕</b> sur l'onglet : je ferme cet onglet <b>seulement</b>."] },
        { title: "Les favoris", icon: "star", color: "yellow", tone: "info", items: ["Comme un <b>marque-page</b> : je retrouve un site sans retaper son adresse.", "<b>☆</b> au bout de la barre d'adresse : j'ajoute le site.", "Il apparaît dans la barre de favoris, juste en dessous."] })}
      ${AN.sch.take("Avant de cliquer sur une croix ✕, je lis le nom de l'onglet. La croix tout en haut à droite ferme <b>tout</b> le navigateur.", 3)}` }
  ];

  /* =========================================================
     SÉANCE 2 — Bien chercher sur Internet
     ========================================================= */
  const s2Slides = () => [
    { title: "Parler au moteur de recherche : des mots-clés 🔑", theme: "dense", html: `
      ${AN.sch.versus(
        { title: "Trop long", icon: "question", color: "orange", tone: "info", items: ["« Bonjour, je voudrais savoir à quelle heure ouvre la piscine de Valbourg le dimanche s'il vous plaît »", "Ça marche souvent… mais les mots inutiles brouillent la recherche."] },
        { title: "Des mots-clés", icon: "search", color: "green", tone: "ok", items: ["<code>horaires piscine Valbourg dimanche</code>"] })}
      ${AN.sch.cards([
        { icon: "question", label: "QUOI ?", sub: "horaires, recette, pharmacie…", color: "purple" },
        { icon: "house", label: "OÙ ?", sub: "la ville, le quartier", color: "red" },
        { icon: "calendar", label: "QUAND ?", sub: "dimanche, 2026… (si utile)", color: "blue" }
      ], { size: 70 }).replace('class="sch-cards n3"', 'class="sch-cards n3 small" data-reveal="3"')}
      ${AN.sch.take("Accents, majuscules, petites fautes : pas grave dans une recherche. (Mais pas dans une adresse !)", 4)}` },

    { title: "Lire une page de résultats", theme: "dense", html: `
      ${bmock({ url: "www.cherchetout.fr/recherche?q=pharmacie garde valbourg", body: resultsMock("pharmacie garde valbourg", [rcard("www.pharma-promo-valbourg.com", { spon: hl(2, "Sponsorisé") + pin(2) }), rcard(N().MAIRIE + "/pharmacies-de-garde", { site: hl(3, "mairie-valbourg.fr", true) + pin(3, true), title: hl(4, "Pharmacies de garde à Valbourg - Mairie", true) + pin(4, true) })], { q: pin(1) }) })}
      ${notes([[1, "Ma recherche", "Je peux la corriger ici et relancer."], [2, "« Sponsorisé » = une publicité", "Une entreprise a payé pour être en haut. Ce n'est pas forcément la bonne réponse."], [3, "Le nom du site, AVANT le titre", "Je le lis en premier : ici, le site de la mairie.", true], [4, "Le titre bleu : on clique dessus", "Et la petite phrase en dessous résume la page."]])}` },

    { title: "« Sponsorisé » : attention aux intermédiaires payants 💶", html: `
      ${AN.sch.versus(
        { title: "L'annonce, en haut", icon: "euro", color: "red", tone: "ko", items: ["<code>passeport-express-valbourg.com</code> · « Votre passeport en 5 minutes »", "<b>49 €</b> de « frais de service »", "Ce site remplit le même formulaire que vous… et vous le fait payer."] },
        { title: "Le site officiel, plus bas", icon: "building", color: "green", tone: "ok", items: ["<code>ants.gouv.fr</code> : la même pré-demande", "<b>Gratuite</b>", "Le site de l'État, en <b>.gouv.fr</b>"] })}
      ${AN.sch.take("Pour une démarche : le site <b>officiel</b>. Dans le doute, je passe par <b>service-public.fr</b>, qui donne toujours le bon lien.", 3)}` },

    { title: "Les sites officiels à connaître 🇫🇷", html: `
      ${AN.sch.cards([
        { icon: "building", label: "service-public.fr", sub: "toutes les démarches expliquées, et les bons liens", color: "blue" },
        { icon: "idcard", label: "ants.gouv.fr", sub: "carte d'identité, passeport, permis, carte grise", color: "pink" },
        { icon: "tax", label: "impots.gouv.fr", sub: "les impôts", color: "orange" },
        { icon: "health", label: "ameli.fr", sub: "l'Assurance Maladie", color: "green" },
        { icon: "family", label: "caf.fr", sub: "allocations familiales, aides au logement", color: "teal" },
        { icon: "person", label: "info-retraite.fr", sub: "toutes les retraites", color: "purple" }
      ], { reveal: true, size: 76 })}
      ${AN.sch.take("La fin <b>.gouv.fr</b> est réservée à l'État… mais ameli.fr ou caf.fr ne l'ont pas : d'où cette liste, ou service-public.fr.", 7)}` },

    { title: "Je ne trouve pas ? 🤔", html: `
      ${AN.sch.flow([
        { icon: "search", label: "Je change mes mots-clés", sub: "moins de mots, ou plus simples : « carte grise » plutôt que « certificat d'immatriculation »", color: "blue" },
        { icon: "house", label: "J'ajoute la ville", sub: "pour la mairie, la pharmacie : sinon, toute la France", color: "red" },
        { icon: "refresh", label: "Je reformule", sub: "les bons résultats sont presque toujours sur la 1re page", color: "purple" },
        { icon: "hand", label: "Je demande", sub: "à la médiathèque, au médiateur numérique, à France Services", color: "yellow" }
      ], { reveal: true })}` }
  ];

  /* =========================================================
     SÉANCE 3 — Naviguer sans crainte
     ========================================================= */
  const FAKE_BODY = `<div class="ws" style="--c:#000091"><header class="ws-head"><span class="ws-logo">${hl(3, "🇫🇷 RÉPUBLIQUE FRANÇOISE · Impot")}${pin(3)}</span></header>
      <main class="ws-main"><h2>Remboursement d'impôt</h2><p>${hl(4, "Vous ête éligible a un remboursement")}${pin(4)} de 312,50 €.</p><p>${hl(5, "⏳ Votre dossier expire dans <b class='ws-timer'>14:59</b> minutes !")}${pin(5)}</p>
      ${hl(6, `<div class="ws-form"><span>Numéro de carte bancaire</span><span>Cryptogramme (3 chiffres au dos)</span></div>`)}${pin(6)}</main></div>`;
  const s3Slides = () => [
    { title: "Où suis-je ? Le vrai nom du site 🔍", theme: "dense", html: `
      <p class="l-lead">Le vrai nom d'un site est <b>juste avant le premier « / »</b>. Ce qui est écrit devant ce nom peut être un déguisement.</p>
      ${url([["https://", "dim"], ["www.", "dim"], ["impots.gouv.fr", "ok", "le vrai nom ✅"], ["/mon-espace", "dim", "la page"]])}
      <div data-reveal="1">${url([["https://", "dim"], ["impots.gouv.fr.", "mask", "un déguisement"], ["remboursement-dossier.com", "ko", "le vrai nom ❌"], ["/connexion", "dim"]])}</div>
      <div data-reveal="2">${url([["https://", "dim"], ["www.", "dim"], ["impots-gouv.fr", "ko", "un tiret à la place du point ❌"]])}</div>
      <div class="l-callout" data-reveal="3">👓 Dans la barre d'adresse, le navigateur écrit le vrai nom <b>plus foncé</b>, le reste en gris. C'est ce nom que je lis !</div>` },

    { title: "Le cadenas 🔒 : ce qu'il dit… et ce qu'il ne dit pas", html: `
      ${AN.sch.versus(
        { title: "🔒 Cadenas = enveloppe fermée", icon: "envelope", color: "green", tone: "ok", items: ["Ce que je tape voyage <b>sous enveloppe fermée</b> : personne ne peut le lire en chemin."] },
        { title: "« Non sécurisé » = carte postale", icon: "document", color: "orange", tone: "ko", items: ["Ce que je tape est <b>lisible en chemin</b>.", "Je peux lire la page, mais je ne tape rien de personnel."] })}
      ${AN.sch.note("pirate", "red", "<b>Le cadenas ne dit PAS que le site est honnête.</b> Les escrocs aussi ont des cadenas : l'enveloppe fermée part… directement chez l'escroc.", 3)}
      ${AN.sch.take("Je lis toujours le <b>vrai nom du site</b>.", 4)}` },

    { title: "Un faux site : les indices 🕵️", theme: "dense", html: `
      <div class="l-grid2 l-mid" style="grid-template-columns:1.6fr 1fr"><div>${bmock({ url: "www.impots-gouv-remboursement.com/dossier", secure: false, body: FAKE_BODY, tabs: [["🇫🇷", "Impots - Remboursement"]],
        addrHTML: hl(1, BR().prettyUrl("www.impots-gouv-remboursement.com/dossier", false)), lockHTML: hl(2, "⚠️ <span>Non sécurisé</span>"), P: { addr: pin(1) } })}</div>
      <div>${notes([[1, "Le vrai nom : impots-gouv-remboursement.com", "Le site officiel : impots.gouv.fr"], [2, "« Non sécurisé »", "Un site officiel n'affiche jamais ça."], [3, "Un faux logo", "« République Françoise » !"], [4, "Des fautes", "« Vous ête éligible a »"], [5, "Un compte à rebours", "Pour vous presser."], [6, "On demande la carte bancaire", "Pour un remboursement ? Jamais."]])}</div></div>` },

    { title: "La fausse alerte virus 🚨", theme: "dense", html: `
      <div class="l-grid2 l-mid">
        <div class="l-alert-mini" data-reveal="1"><p>⚠ <b>ALERTE ! VOTRE ORDINATEUR EST BLOQUÉ</b></p><p>Virus détecté. Vos comptes bancaires sont en danger. N'éteignez pas l'ordinateur.</p><p>📞 <b>Appelez le support : 09 00 00 00 00</b></p><small>🔊 + une sirène, tout l'écran pris…</small></div>
        <div class="l-safe" data-reveal="2"><h3>🫶 Votre ordinateur n'a RIEN</h3><p>C'est une simple <b>page web</b>, faite pour faire peur. Au bout du fil : un escroc qui veut prendre la main sur l'ordinateur ou faire payer un faux dépannage.</p></div>
      </div>
      <ol class="l-gestures">
        <li data-reveal="3"><span>⌨️</span><div><b>1. La touche Échap</b><small>La touche tout en haut à gauche du clavier : elle fait sortir du plein écran.</small></div></li>
        <li data-reveal="3"><span>✕</span><div><b>2. Je ferme l'onglet</b><small>Avec sa petite croix ✕, sans cliquer dans la page.</small></div></li>
        <li data-reveal="4"><span>⏻</span><div><b>3. Ça bloque encore ? Je ferme le navigateur, ou j'éteins</b><small>Appui long sur le bouton marche. Au redémarrage, tout a disparu.</small></div></li>
      </ol>` },

    { title: "Vraie ou fausse alerte ?", html: `
      <div class="l-grid2">
        <div class="l-safe" data-reveal="1"><h3>✅ Une vraie alerte</h3><div class="l-toast-win"><b>🛡️ Sécurité Windows</b>Menace bloquée. Aucune action n'est requise.</div><ul><li>une petite fenêtre, dans un coin de l'écran</li><li><b>jamais</b> de numéro à appeler</li><li>jamais d'urgence ni de paiement</li></ul></div>
        <div class="l-risk" data-reveal="2"><h3>🚩 Une fausse alerte</h3><ul><li>dans le <b>navigateur</b>, souvent en plein écran</li><li>un <b>numéro à appeler</b></li><li>sirène, compte à rebours, « n'éteignez pas »</li><li>« téléchargez cet antivirus »</li></ul></div>
      </div>
      <div class="l-callout" data-reveal="3">☎️ Microsoft, Apple, votre banque ou la police ne vous demandent <b>jamais</b> de les appeler depuis une page Internet.</div>` },

    { title: "J'ai appelé… que faire ? 🆘", html: `
      ${AN.sch.flow([
        { icon: "call", label: "Je raccroche", sub: "même si la personne est polie, insistante, ou se dit de Microsoft", color: "red" },
        { icon: "plug", label: "On a pris la main ? J'éteins", sub: "ou je débranche Internet, puis je le fais vérifier", color: "orange" },
        { icon: "card", label: "J'ai payé ? J'appelle ma banque", sub: "le numéro est au dos de la carte. Vite !", color: "blue" },
        { icon: "key", label: "Je change mes mots de passe", sub: "depuis un autre appareil", color: "green" }
      ], { reveal: true })}
      ${AN.sch.take("Aucune honte : ce sont des professionnels. Aide gratuite : <b>cybermalveillance.gouv.fr</b>… et votre médiateur numérique !", 5)}` },

    { title: "Cookies et fenêtres pièges 🍪", html: `
      ${AN.sch.versus(
        { title: "Les cookies", icon: "cookie", color: "yellow", tone: "info", items: ["De petits fichiers qui permettent au site de <b>se souvenir</b> de moi (réglages, visites, publicité).", "J'ai le droit de cliquer sur <b>« Tout refuser »</b> : le site marche pareil.", "Accepter n'est pas dangereux : c'est surtout de la publicité ciblée."] },
        { title: "« Vous avez gagné ! »", icon: "gift", color: "red", tone: "ko", items: ["Personne ne gagne un smartphone en visitant un site : c'est un piège pour récupérer mes coordonnées.", "Je ferme avec la <b>petite croix ✕</b>, sans cliquer sur le gros bouton.", "Jamais de téléchargement proposé par une fenêtre surgissante."] })}` }
  ];

  /* =========================================================
     LES 3 SÉANCES
     ========================================================= */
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
    const A = s1Slides(), B = s2Slides(), C = s3Slides();
    return [
      { id: "s1", title: "Séance 1 : le navigateur, ma porte d'entrée", icon: "🚪", badge: "Séance 1 · Le navigateur", slides: () => [
        cover(1, "Le navigateur, ma porte d'entrée sur Internet", ["🚪 Navigateur, moteur, site : qui est qui ?", "🧭 Les boutons du navigateur", "⌨️ Taper une adresse", "🗂️ Onglets et favoris"]),
        { title: "Internet, c'est une immense bibliothèque", theme: "dense", html: `<div class="l-center" style="max-height:210px">${SVG_LIB.replace('class="l-svg tall"', 'class="l-svg" style="max-height:210px;width:auto"')}</div>${pick(A, "Internet").html}` },
        pick(A, "Qui est qui"),
        game("nav_qui", "Navigateur, moteur ou site ?"),
        pick(A, "Les boutons du navigateur"),
        game("nav_bouton", "Le bon bouton"),
        pick(A, "Taper une adresse"), pick(A, "Adresse… ou recherche"),
        game("nav_dictee", "Dictée d'adresses web"),
        pick(A, "Onglets et favoris"),
        end("les <b>niveaux 1 et 2</b> : ouvrir un site, les boutons et les onglets", "nav_open")] },
      { id: "s2", title: "Séance 2 : bien chercher sur Internet", icon: "🔎", badge: "Séance 2 · Bien chercher", slides: () => [
        cover(2, "Bien chercher sur Internet", ["🔑 Les mots-clés", "📄 Lire une page de résultats", "📢 Repérer les annonces", "🇫🇷 Trouver le site officiel"]),
        pick(B, "Parler au moteur"),
        game("nav_recherche", "La meilleure recherche"),
        pick(B, "Lire une page de résultats"), pick(B, "« Sponsorisé »"),
        game("nav_annonce", "Annonce ou vrai résultat ?"),
        pick(B, "Les sites officiels"),
        game("nav_officiel", "Trouvez le site officiel"),
        pick(B, "Je ne trouve pas"),
        end("les <b>niveaux 3 et 4</b> : faire une recherche, choisir le bon résultat", "nav_search")] },
      { id: "s3", title: "Séance 3 : naviguer sans crainte", icon: "🛡️", badge: "Séance 3 · Naviguer sans crainte", slides: () => [
        cover(3, "Naviguer sans crainte", ["🔍 Lire le vrai nom d'un site", "🔒 Ce que dit le cadenas", "🕵️ Repérer un faux site", "🚨 Les fausses alertes virus", "🍪 Cookies et fenêtres pièges"]),
        pick(C, "Où suis-je"), pick(C, "Le cadenas"),
        game("nav_piege", "Officiel ou piège ?"),
        pick(C, "Un faux site"),
        game("nav_faux_site", "Trouvez les indices"),
        pick(C, "La fausse alerte virus"), pick(C, "Vraie ou fausse alerte"),
        game("nav_alerte", "Vraie ou fausse alerte ?"),
        pick(C, "J'ai appelé"), pick(C, "Cookies et fenêtres pièges"),
        game("nav_que_faire", "Que faites-vous ?"),
        end("les <b>niveaux 5, 6 et 7</b> : faux sites, fausses alertes… puis la <b>mission réelle</b> sur le vrai Internet !", "nav_fakesite",
          `<div class="l-callout">🌍 Le niveau 7 se fait sur le <b>vrai navigateur</b> : chacun choisit une mission, cherche, puis m'envoie sa réponse.</div>`)] }
    ];
  };

  AN.navLessonKit = { bmock, resultsMock, rcard, page, pin, hl };

  AN.chapters.register({
    id: "navigateurs", title: "Navigateurs et recherche", icon: "🧭", color: "#2f9d68",
    summary: "3 séances de 30 minutes : un cours court, des jeux en direct, puis les exercices… jusqu'à une mission sur le vrai Internet.",
    duration: "3 séances", parcours: "p_nav", demo: "nav_open",
    demos: [{ type: "nav_open", label: "Niveau 1 ensemble" }, { type: "nav_results", label: "Niveau 4 ensemble (annonces)" }, { type: "nav_alert", label: "Niveau 6 ensemble (fausse alerte)" }],
    get lessons() { return lessons(); }
  });
})(window.AN);
/* Le chapitre se range juste après « E-mail », avant les chapitres à venir. */
(function (AN) {
  const all = AN.chapters.all, i = all.findIndex(c => c.id === "navigateurs"), j = all.findIndex(c => c.soon);
  if (j >= 0 && i > j) all.splice(j, 0, all.splice(i, 1)[0]);
})(window.AN);
