# Format : chaque fiche = (chapitre, n, total, titre, accroche, groupes, (titre_encadré, texte_encadré))
# groupe = (étiquette, style, cartes) ; style "icon" = pictogramme, "num" = étapes numérotées
# carte = (pictogramme, titre, phrase en gras « ça veut dire », [lignes])
CHAPTERS = {
 "souris-clavier": "Souris et clavier", "email": "E-mail", "navigateurs": "Navigateurs et recherche",
 "comptes": "Comptes et mots de passe", "fichiers": "Fichiers et dossiers", "wifi": "Wi-Fi et réseaux",
 "peripheriques": "Périphériques", "franceconnect": "FranceConnect", "clavinator": "Clavinator",
}
FICHES = [
# ================= SOURIS ET CLAVIER =================
("souris-clavier", 1, 3, "La souris : les bons gestes",
 "Quatre gestes pour bien commencer. Si vous vous trompez, rien ne se casse.",
 [("L'essentiel", "icon", [
   ("mouse", "Les deux boutons", "Le bouton gauche sert à agir.", ["Il ouvre, valide, choisit.", "Le bouton droit sert à demander.", "Il ouvre un menu avec d'autres choix. Rien n'est lancé."]),
   ("wheel", "La molette", "La molette fait défiler la page.", ["Vers vous : la page descend.", "Vers l'écran : la page remonte."]),
   ("hand", "Bien tenir la souris", "La main reste détendue, sans serrer.", ["Index sur le bouton gauche, majeur sur le bouton droit.", "Au bord du tapis ? Soulevez la souris et reposez-la plus loin."]),
  ]),
  ("Pour cliquer, pas à pas", "num", [
   ("click", "Visez d'abord", "Placez la flèche sur ce que vous voulez.", ["Regardez l'écran : la flèche doit être sur l'objet."]),
   ("click", "Cliquez ensuite", "Un clic = une pression rapide, sans bouger.", ["Si la souris bouge pendant le clic, le clic peut rater."]),
   ("hand", "Refermez un menu", "Un menu ouvert ? Appuyez sur Échap.", ["Ou cliquez à côté du menu : il se referme."]),
  ])],
 ("Se tromper n'est pas grave", "Un clic raté ne casse rien. On peut toujours annuler (Ctrl + Z) et recommencer."),
),
("souris-clavier", 3, 3, "Le clavier : les touches utiles",
 "Quelques touches font presque tout. Lisez la consigne en entier avant de taper.",
 [("L'essentiel", "icon", [
   ("keyboard", "Les majuscules", "Maj + une lettre donne une majuscule.", ["Verr. Maj allume les majuscules pour plusieurs lettres. Une seconde pression les éteint."]),
   ("at", "L'arobase @", "Alt Gr + à 0 tape le @ de l'adresse e-mail.", ["Sans @, une adresse ne marche pas."]),
   ("text", "Les accents", "é = touche 2 · è = touche 7 · à = touche 0 · ç = touche 9.", ["Le circonflexe : appuyez sur ^ (rien ne s'affiche), puis la lettre : ê."]),
  ]),
  ("Corriger, pas à pas", "num", [
   ("undo", "Effacer à gauche", "⌫ efface la lettre juste avant le curseur.", ["Le curseur est le trait qui clignote."]),
   ("undo", "Effacer à droite", "Suppr efface la lettre juste après le curseur.", []),
   ("eye", "Relire avant d'envoyer", "On relit majuscules, accents, espaces et ponctuation.", ["Entrée valide, ou va à la ligne."]),
  ])],
 ("Lire avant d'agir", "Une consigne se lit jusqu'au bout. Les mots « sauf », « ne… pas » changent la réponse."),
),

# ================= E-MAIL =================
("email", 1, 5, "Découvrir sa messagerie",
 "Un e-mail, c'est comme une lettre, mais il arrive en quelques secondes.",
 [("L'essentiel", "icon", [
   ("at", "Lire une adresse", "marie.dupont@gmail.com se lit ainsi.", ["L'identifiant (marie.dupont), puis @ (« chez »), puis le fournisseur (gmail), puis l'extension (.com).", "Pas d'espace, pas d'accent, une seule @."]),
   ("inbox", "Les dossiers de la boîte", "Chaque dossier a un rôle précis.", ["<b>Réception</b> : les messages reçus.", "<b>Envoyés</b> : une copie de ce que j'ai envoyé.", "<b>Brouillons</b> : les messages commencés.", "<b>Corbeille</b> : les messages supprimés."]),
   ("warning", "Les Indésirables", "Les messages suspects vont ici tout seuls.", ["Un message attendu n'arrive pas ? Regardez là d'abord."]),
  ]),
  ("Pour écrire", "num", [
   ("send", "Cliquez sur « Nouveau message »", "C'est le bouton qui ouvre une page vide.", []),
   ("mail", "Tapez l'adresse, puis l'objet", "L'objet est le titre, en quelques mots.", []),
   ("check", "Envoyez", "Une fois envoyé, le message part. Il ne revient pas.", ["Relisez avant."]),
  ])],
 ("Un message attendu n'arrive pas ?", "Regardez d'abord dans les Indésirables."),
),
("email", 2, 5, "Écrire et répondre",
 "Un message poli et clair, relu avant d'envoyer.",
 [("L'essentiel", "icon", [
   ("mail", "À, Cc, Cci", "Ce sont les destinataires.", ["<b>À</b> : la personne qui doit agir.", "<b>Cc</b> : une copie que tout le monde voit.", "<b>Cci</b> : une copie cachée, les autres ne la voient pas."]),
   ("text", "Un bon message", "Un message poli se reconnaît tout de suite.", ["Commencez par « Bonjour ».", "Finissez par « Cordialement » et votre nom.", "Pas de MAJUSCULES : cela ressemble à un cri."]),
   ("reply", "Répondre ou transférer", "Répondre parle à une personne. Transférer envoie à quelqu'un d'autre.", ["<b>Répondre à tous</b> : à toutes les personnes du message. Réfléchissez avant."]),
  ]),
  ("Pas à pas : répondre", "num", [
   ("reply", "Ouvrez le message", "Cliquez sur « Répondre ».", []),
   ("text", "Écrivez votre réponse", "Au-dessus du message reçu.", []),
   ("check", "Relisez, puis envoyez", "Le message part à la personne.", []),
  ])],
 ("Pas d'objet, pas de MAJUSCULES", "C'est la première chose qu'on remarque : à éviter."),
),
("email", 3, 5, "Les pièces jointes",
 "Une pièce jointe est un fichier attaché au message. Il faut vérifier avant d'ouvrir.",
 [("L'essentiel", "icon", [
   ("paperclip", "Joindre un fichier", "Le trombone 📎 ajoute un fichier au message.", ["Avant d'envoyer, vérifiez que le 📎 est bien là : l'oubli est l'erreur la plus fréquente."]),
   ("download", "Télécharger un fichier reçu", "Il arrive dans le dossier Téléchargements.", ["Repérez-le dans Ce PC › Téléchargements."]),
   ("file", "Le nom du fichier", "Un bon nom dit de quoi il s'agit.", ["Exemple : facture_edf_2026-09.pdf"]),
  ]),
  ("Document ou danger ?", "icon", [
   ("file", "Des documents, sans danger", "Un .pdf, un .jpg ou un .docx est un document.", ["Une photo, un texte, une facture."]),
   ("warning", "Un programme : prudence", "Un .exe ou un .zip reçu d'un inconnu peut être un programme.", ["Ne l'ouvrez pas."]),
   ("alert", "Le piège de l'extension", "On voit « facture.pdf » mais le vrai nom est « facture.pdf.exe ».", ["Seule la dernière extension compte : .exe, c'est un programme."]),
  ])],
 ("Un inconnu envoie un programme ?", "Ne l'ouvrez jamais. Demandez à la personne par un autre moyen."),
),
("email", 4, 5, "Les arnaques : comprendre",
 "Recevoir un faux message ne veut pas dire que vous avez fait une erreur. Tout le monde en reçoit.",
 [("L'essentiel", "icon", [
   ("fish", "L'hameçonnage", "Un faux message envoyé à des milliers de personnes.", ["Ce n'est pas vous qui êtes visé.", "Le but : vous faire cliquer, payer, ou donner un code."]),
   ("alert", "Ce qui est dangereux", "Lire un message ne fait rien. Cliquer et donner, si.", ["Sans danger : lire, supprimer, mettre aux indésirables.", "Dangereux : cliquer sur le lien, donner un code, payer."]),
   ("shield", "Un vrai organisme ne demande jamais", "Ni votre mot de passe, ni le code reçu par SMS.", ["Ni le numéro de carte (ni les 3 chiffres au dos), ni un paiement pour « débloquer » quelque chose."]),
  ]),
  ("Les 5 questions à se poser", "num", [
   ("mail", "Qui m'écrit vraiment ?", "Regardez l'adresse, pas seulement le nom affiché.", []),
   ("eye", "Est-ce que je l'attendais ?", "Si non, méfiance.", []),
   ("alert", "Me met-on la pression ?", "« Urgent », « dernière chance », « compte bloqué » : c'est un signal.", []),
   ("key", "Que me demande-t-on ?", "Un code, une carte, un mot de passe, un paiement : non.", []),
   ("search", "Où mène le lien ?", "Posez la souris dessus sans cliquer, et lisez l'adresse.", []),
  ])],
 ("Si une seule réponse vous inquiète", "Ne cliquez pas. Vérifiez par vous-même, en tapant l'adresse du site."),
),
("email", 5, 5, "Les arnaques : vérifier et réagir",
 "Où mène le lien ? Vrai ou arnaque ? Et si j'ai déjà cliqué ?",
 [("L'essentiel", "icon", [
   ("globe", "Lire le vrai nom d'un site", "Le vrai nom est juste avant le premier « / ».", ["Le début peut être un déguisement : « impots.gouv.fr.arnaque.com » est un faux."]),
   ("lock", "Le cadenas ne suffit pas", "Le cadenas veut dire « connexion chiffrée », pas « site honnête ».", ["Les escrocs aussi ont des cadenas."]),
   ("shield", "Dans le doute", "Trois gestes : ne pas cliquer, vérifier, signaler.", ["Signalez sur signal-spam.fr. Un SMS suspect : transférez-le au 33700."]),
  ]),
  ("Et si j'ai cliqué ?", "num", [
   ("x", "Rien rempli", "Fermez la page.", []),
   ("key", "Mot de passe donné", "Changez-le tout de suite, sur le vrai site.", []),
   ("phone", "Carte ou code SMS donnés", "Appelez votre banque, au numéro au dos de la carte.", []),
   ("alert", "Argent perdu", "Prévenez la banque et portez plainte.", []),
  ])],
 ("Aide gratuite", "cybermalveillance.gouv.fr · signal-spam.fr · 33700 pour un SMS."),
),

# ================= NAVIGATEURS =================
("navigateurs", 1, 3, "Le navigateur, ma porte d'entrée",
 "Le navigateur est la porte. Le moteur de recherche est le bibliothécaire. Le site est le livre.",
 [("L'essentiel", "icon", [
   ("globe", "Qui est qui ?", "Le navigateur ouvre Internet.", ["Chrome, Edge, Firefox, Safari.", "Le moteur de recherche trouve les sites : Google, Bing, Qwant."]),
   ("click", "Les boutons utiles", "← et → : page précédente ou suivante.", ["⟳ : actualiser quand la page bloque.", "+ : nouvel onglet. ✕ : fermer un onglet."]),
   ("keyboard", "Taper une adresse", "L'adresse se tape dans la barre tout en haut.", ["Cliquez dans la barre, tapez, puis Entrée.", "Pas d'espace, pas d'accent."]),
  ]),
  ("Onglets et favoris", "num", [
   ("folder", "Un onglet", "Une page ouverte. On en garde plusieurs à la fois.", []),
   ("search", "Un favori", "Un marque-page pour revenir plus tard.", ["Le signe ☆ en haut à droite."]),
  ])],
 ("Google n'est pas Internet", "Google est un moyen d'accéder à Internet, comme une porte. Chrome est un navigateur, pas Google."),
),
("navigateurs", 2, 3, "Bien chercher sur Internet",
 "Des mots-clés courts. Le bon résultat est presque toujours sur la première page.",
 [("L'essentiel", "icon", [
   ("search", "Des mots-clés", "Ne tapez pas une phrase entière.", ["Quoi (horaires), où (la ville), quand (dimanche)."]),
   ("warning", "Sponsorisé", "C'est une publicité, pas forcément la bonne réponse.", ["Lisez le nom du site avant le titre."]),
   ("globe", "Le site officiel", "Pour une démarche, le site officiel est en .gouv.fr.", ["Le plus sûr : passer par service-public.fr."]),
  ]),
  ("Je ne trouve pas ?", "num", [
   ("search", "Changez les mots", "Essayez un autre mot, ou ajoutez la ville.", []),
   ("eye", "Regardez la page 2", "Le bon site peut être juste après.", []),
   ("question", "Demandez de l'aide", "À la médiathèque, à France Services.", []),
  ])],
 ("Une annonce en haut n'est pas le bon site", "Pour une démarche officielle, cherchez le .gouv.fr."),
),
("navigateurs", 3, 3, "Naviguer sans crainte",
 "Savoir lire le vrai nom d'un site, repérer un faux, et ne pas paniquer.",
 [("L'essentiel", "icon", [
   ("globe", "Le vrai nom du site", "Il est juste avant le premier « / ».", ["impots.gouv.fr/mon-espace : vrai.", "remboursement-dossier.com/connexion : faux."]),
   ("lock", "Le cadenas", "Il dit « connexion chiffrée », pas « site honnête ».", ["« Non sécurisé » : je ne tape rien de personnel."]),
   ("alert", "Fausse alerte virus", "Une page qui crie « Votre ordinateur est bloqué ».", ["C'est une page web qui fait peur. Elle ne touche pas à votre ordinateur."]),
  ]),
  ("Que faire, pas à pas ?", "num", [
   ("x", "Fermez l'onglet", "Avec la croix ✕. Échap peut suffire.", []),
   ("phone", "N'appelez pas le numéro affiché", "Une vraie entreprise ne demande pas cela.", []),
   ("check", "Si vous avez payé", "Appelez votre banque.", []),
  ])],
 ("Microsoft, Apple, la banque ne demandent jamais", "d'appeler un numéro affiché sur une page Internet."),
),

# ================= COMPTES =================
("comptes", 1, 3, "Mon compte, c'est ma clé",
 "L'identifiant est comme une adresse. Le mot de passe est comme une clé.",
 [("L'essentiel", "icon", [
   ("user", "L'identifiant", "Il dit quel compte c'est.", ["Souvent, c'est mon adresse e-mail."]),
   ("key", "Le mot de passe", "C'est la clé. Il reste secret.", ["Je ne le donne à personne, même à un « conseiller »."]),
   ("eye", "Voir ce que je tape", "Le petit œil 👁 affiche ce que je tape.", ["Attention à Verr. Maj : « Lilas » et « LILAS » ne sont pas pareils."]),
  ]),
  ("Créer un compte, pas à pas", "num", [
   ("user", "Remplissez le formulaire", "Les cases avec * sont obligatoires.", []),
   ("key", "Choisissez un mot de passe", "Et retapez-le pour être sûr.", []),
   ("mail", "Cliquez sur le lien de confirmation", "Il arrive par e-mail, parfois dans les Indésirables.", []),
  ])],
 ("Ordinateur partagé ?", "Toujours me déconnecter en partant. Ne jamais cocher « Se souvenir de moi »."),
),
("comptes", 2, 3, "Un mot de passe solide",
 "Plus il est long, plus il est solide. Une phrase de passe est facile à retenir.",
 [("L'essentiel", "icon", [
   ("alert", "Comment les pirates devinent", "Ils testent les mots courants et les infos personnelles.", ["Les mots courants : 123456, azerty, soleil.", "Vos infos : prénom d'un proche, date de naissance."]),
   ("key", "La phrase de passe", "Plusieurs mots qui font une image.", ["Trois tomates dansent sous la pluie ! : longue, facile à retenir."]),
   ("shield", "Un mot de passe par site", "Si un site se fait voler ses mots de passe, les autres restent sûrs.", []),
  ]),
  ("Le coffre-fort du navigateur", "num", [
   ("lock", "Il invente et garde", "Le navigateur (ou le compte Google, Apple) retient les mots de passe.", []),
   ("key", "Il ne reste qu'une clé", "Celle de ce compte. Elle doit être une phrase de passe.", []),
   ("check", "Il remplit pour vous", "Vous n'avez plus à tout retenir.", []),
  ])],
 ("Une phrase de passe longue vaut mieux", "qu'un mot compliqué et court."),
),
("comptes", 3, 3, "Codes, oublis et pirates",
 "La double sécurité : le mot de passe, puis le code reçu par SMS.",
 [("L'essentiel", "icon", [
   ("key", "Ce que je sais", "Le mot de passe.", ["C'est la première clé."]),
   ("phone", "Ce que j'ai", "Le code reçu par SMS, sur mon téléphone.", ["Même si quelqu'un vole le mot de passe, il n'a pas le téléphone."]),
   ("warning", "Le code ne se donne jamais", "Ni à un conseiller, ni à un technicien, ni à une banque.", ["Je le tape moi-même, sur le site."]),
  ]),
  ("FranceConnect, pas à pas", "num", [
   ("globe", "Cliquez sur « S'identifier avec FranceConnect »", "Le bouton est sur le site public.", []),
   ("user", "Choisissez un compte que j'ai déjà", "Par exemple impots.gouv.fr ou ameli.", []),
   ("shield", "Vérifiez le nom du site", "Il doit s'appeler franceconnect.gouv.fr.", []),
  ])],
 ("Oubli ou piratage", "Mot de passe oublié : le lien « Mot de passe oublié ? ». Piratage : changez-le sur le vrai site."),
),

# ================= FICHIERS =================
("fichiers", 1, 3, "Mon armoire numérique",
 "Les fichiers sont des feuilles. Les dossiers sont des chemises. Ce PC est l'armoire.",
 [("L'essentiel", "icon", [
   ("folder", "L'armoire : Ce PC", "C'est là que sont rangés mes fichiers.", ["Ouvrez l'Explorateur : l'icône 📁 jaune en bas."]),
   ("folder", "Les grands tiroirs", "Téléchargements, Documents, Images.", ["Téléchargements : ce qui vient d'Internet.", "Documents : mes papiers."]),
   ("file", "L'extension", "La fin du nom dit la famille du fichier.", [".pdf : un document · .jpg : une image · .exe : un programme."]),
  ]),
  ("Ouvrir un fichier, pas à pas", "num", [
   ("click", "Double-cliquez", "Le fichier s'ouvre.", []),
   ("back", "Revenez en arrière", "La flèche ← en haut à gauche.", []),
  ])],
 ("Seule la dernière extension compte", "facture.pdf.exe est un programme déguisé."),
),
("fichiers", 2, 3, "Nommer et ranger",
 "Un bon nom, quelques dossiers simples, et la Corbeille pour se rattraper.",
 [("L'essentiel", "icon", [
   ("text", "Un bon nom", "Il dit ce que c'est, de qui, et la date.", ["À éviter : document (3).pdf.", "Mieux : facture_edf_2026-09.pdf."]),
   ("folder", "Quelques dossiers suffisent", "Santé, Impôts, Maison, Banque, Photos.", ["Créer : clic droit › Nouveau › Dossier."]),
   ("trash", "La Corbeille", "Supprimer ne détruit pas tout de suite.", ["Le fichier part dans la Corbeille, on peut le restaurer."]),
  ]),
  ("Renommer, pas à pas", "num", [
   ("click", "Cliquez sur le fichier", "Une fois, il est sélectionné.", []),
   ("keyboard", "Appuyez sur F2", "Le nom devient modifiable.", []),
   ("check", "Tapez le nouveau nom, puis Entrée", "Gardez la fin (.pdf).", []),
  ])],
 ("Vider la Corbeille est définitif", "Regardez avant de la vider."),
),
("fichiers", 3, 3, "Retrouver et envoyer",
 "Retrouver le dernier téléchargement, chercher un vieux fichier, le joindre à une démarche.",
 [("L'essentiel", "icon", [
   ("download", "Le dernier téléchargement", "Dans Téléchargements, le plus récent est en haut.", ["Triez par « Modifié le »."]),
   ("search", "La loupe", "Tapez un seul mot : « ordonnance », « impot ».", ["Sous chaque résultat, vous voyez où il est rangé."]),
   ("paperclip", "Joindre à une démarche", "Cliquez sur « Parcourir » ou « Choisir un fichier ».", ["Vérifiez le bon document (recto !), le format et la taille."]),
  ]),
  ("Pas de panique", "num", [
   ("shield", "Une fenêtre inattendue ?", "« Voulez-vous autoriser cette application ? » : répondez Non.", []),
   ("trash", "Un fichier disparu ?", "Regardez dans la Corbeille.", []),
  ])],
 ("Un programme qu'on n'attendait pas", "répondez Non, et demandez de l'aide."),
),

# ================= WI-FI =================
("wifi", 1, 3, "Internet arrive chez moi",
 "La box, le Wi-Fi, la 4G : trois façons d'avoir Internet.",
 [("L'essentiel", "icon", [
   ("box", "La box", "Elle reçoit Internet à la maison, par la ligne.", ["Fibre ou ADSL : c'est la ligne qui arrive chez vous."]),
   ("wifi", "Le Wi-Fi", "Ce sont les ondes autour de la box. Gratuit, sans limite.", ["Utilisez-le à la maison pour les vidéos."]),
   ("phone", "La 4G / 5G", "Elle vient de l'antenne du quartier, partout dehors.", ["Elle consomme le forfait."]),
  ]),
  ("Me connecter à la box", "num", [
   ("wifi", "Choisissez le nom de MA box", "Les autres noms sont ceux des voisins.", []),
   ("key", "Tapez la clé Wi-Fi", "Elle est sur l'étiquette de la box. Majuscules comprises.", []),
   ("check", "C'est connecté", "L'icône Wi-Fi est pleine.", []),
  ])],
 ("Wi-Fi à la maison, forfait dehors", "À la maison, je regarde les vidéos en Wi-Fi : le forfait reste intact."),
),
("wifi", 2, 3, "Dehors… et en panne",
 "Le Wi-Fi public, les faux réseaux, et la méthode quand Internet ne marche plus.",
 [("L'essentiel", "icon", [
   ("wifi", "Le Wi-Fi public", "Pratique, gratuit. Choisissez le nom affiché.", ["N'importe qui peut créer un réseau au nom attirant."]),
   ("alert", "Un Wi-Fi ne demande jamais", "Ni mot de passe de messagerie, ni carte bancaire.", ["Pour la banque : utilisez la 4G ou la maison."]),
   ("warning", "Pas d'Internet ?", "Un signe sur l'icône dit souvent où est le problème.", ["✈ : mode avion, à couper. Globe barré : le Wi-Fi est coupé."]),
  ]),
  ("Quand Internet ne marche plus", "num", [
   ("check", "Vérifiez le Wi-Fi", "Il est activé, et je suis sur le réseau de MA box ?", []),
   ("box", "Redémarrez la box", "Débranchez 10 secondes, rebranchez, attendez 2 à 5 minutes.", []),
   ("phone", "Appelez l'opérateur", "Le numéro est sur la facture.", []),
  ])],
 ("Un numéro affiché dans une fenêtre surprise", "n'est jamais le bon numéro."),
),
("wifi", 3, 3, "Arnaques et solutions de secours",
 "Les faux appels « box », et le partage de connexion du téléphone.",
 [("L'essentiel", "icon", [
   ("alert", "Les faux appels « box »", "« Votre box sera coupée sous 24 h » : c'est une arnaque.", ["Je raccroche, et je n'installe rien."]),
   ("shield", "Un SMS suspect", "Transférez-le gratuitement au 33700, puis supprimez-le.", []),
   ("warning", "Un faux technicien", "Il demande d'installer une application : je ne l'installe pas.", []),
  ]),
  ("Partager la connexion du téléphone", "num", [
   ("phone", "Réglages › Partage de connexion", "Le téléphone crée un Wi-Fi de secours.", []),
   ("wifi", "Sur l'ordinateur", "Menu Wi-Fi › le nom du téléphone › son mot de passe.", []),
   ("check", "Coupez le partage à la fin", "Ça consomme le forfait.", []),
  ])],
 ("Personne ne prend la main sur mon ordinateur", "après un appel imprévu : je raccroche."),
),

# ================= PÉRIPHÉRIQUES =================
("peripheriques", 1, 2, "Copier, coller, imprimer",
 "Ce qu'on branche à l'ordinateur, et comment imprimer juste ce qu'il faut.",
 [("L'essentiel", "icon", [
   ("copy", "Copier, coller, annuler", "Ctrl + C copie. Ctrl + V colle. Ctrl + Z annule.", ["Un numéro ou un IBAN : copiez-collez au lieu de recopier."]),
   ("printer", "La fenêtre d'impression", "Ctrl + P ouvre la fenêtre.", ["Pages : « 1-2 » pour imprimer une partie.", "Noir et blanc : moins cher."]),
   ("usb", "La clé USB", "Elle range des fichiers et les reprend ailleurs.", ["Mes fichiers restent aussi sur l'ordinateur."]),
  ]),
  ("L'imprimante ne sort rien", "num", [
   ("printer", "Regardez l'écran de l'imprimante", "Bac vide ? Bourrage ?", []),
   ("usb", "Vérifiez le câble", "« Hors connexion » : allumez-la.", []),
   ("x", "Annulez la file", "Un document bloqué empêche les autres. Annulez-le, relancez.", []),
  ])],
 ("Ne cliquez pas dix fois sur Imprimer", "Sinon, dix exemplaires sortiront."),
),
("peripheriques", 2, 2, "Clé USB, écran et raccourcis",
 "Copier sur une clé, mieux voir l'écran, et les raccourcis à retenir.",
 [("L'essentiel", "icon", [
   ("usb", "La clé USB", "Elle apparaît dans Ce PC, sous « Clé USB ».", ["Avant de la retirer : clic droit › Éjecter."]),
   ("zoom", "Agrandir l'écran", "Ctrl + + agrandit, Ctrl + - réduit.", ["Ctrl + 0 revient à la taille normale."]),
   ("keyboard", "Les raccourcis", "Ctrl + C / V : copier / coller. Ctrl + Z : annuler.", ["Ctrl + P : imprimer. Alt Gr + à 0 : @."]),
  ]),
  ("Une clé trouvée par terre ?", "num", [
   ("usb", "Ne la branchez pas", "Elle peut contenir un programme dangereux.", []),
   ("user", "Rapportez-la à l'accueil", "Quelqu'un la reconnaîtra.", []),
  ])],
 ("Éjectez la clé avant de la retirer", "pour que les fichiers ne soient pas abîmés."),
),

# ================= FRANCECONNECT =================
("franceconnect", 1, 3, "Une seule clé pour l'État",
 "Un compte que j'ai déjà, pour accéder à tous les sites publics.",
 [("L'essentiel", "icon", [
   ("key", "FranceConnect, c'est quoi ?", "Un service de l'État, gratuit.", ["Pas de « compte FranceConnect » à créer."]),
   ("click", "Reconnaître le bouton", "Le bouton : « S'identifier avec FranceConnect ».", ["Après le clic, le site doit être franceconnect.gouv.fr."]),
   ("user", "Quel compte choisir ?", "Un compte que j'ai déjà.", ["Impots : impots.gouv.fr. Retraite ou santé : ameli."]),
  ]),
  ("FranceConnect+", "icon", [
   ("shield", "Version renforcée", "Pour les démarches sensibles.", ["Elle demande L'Identité Numérique La Poste ou France Identité."]),
  ])],
 ("Le vrai bouton est bleu", "avec le nom « FranceConnect »."),
),
("franceconnect", 3, 3, "FranceConnect+ et les pièges",
 "Valider sur son téléphone, seulement si c'est bien moi.",
 [("L'essentiel", "icon", [
   ("shield", "L'identité renforcée", "Une application qui vérifie qui je suis.", ["Demandée pour Mon Compte Formation ou MaPrimeRénov'."]),
   ("phone", "Valider sur le téléphone", "Je lis le nom du service.", ["C'est moi : je valide et je tape mon code.", "Je n'ai rien demandé : je refuse."]),
   ("alert", "Les faux FranceConnect", "Ils demandent un numéro de sécurité sociale ou un lien.", ["Personne de FranceConnect ne m'appelle."]),
  ]),
  ("Le bon réflexe", "num", [
   ("globe", "Ne passez jamais par un lien reçu", "Tapez vous-même franceconnect.gouv.fr.", []),
   ("key", "Un e-mail « connecté » que je n'ai pas fait", "Changez le mot de passe du compte.", []),
  ])],
 ("Je ne valide jamais une demande que je n'ai pas faite.", ""),
),

# ================= CLAVINATOR =================
("clavinator", 1, 2, "Les emails : les bases",
 "Un email est un message écrit, envoyé par Internet. Il arrive en quelques secondes.",
 [("L'essentiel", "icon", [
   ("mail", "C'est quoi un email ?", "Une lettre écrite, envoyée par Internet.", ["On peut y joindre une photo ou un document."]),
   ("list", "Les parties d'un email", "Six zones, toujours les mêmes.", ["<b>De</b> : vous. <b>À</b> : la personne qui reçoit.", "<b>Objet</b> : le titre. <b>Message</b> : le texte.", "<b>Signature</b> et <b>Pièce jointe</b>."]),
   ("folder", "Les cinq dossiers", "Chaque dossier a un rôle.", ["Réception, Envoyés, Brouillons, Indésirables, Corbeille."]),
  ]),
  ("Les règles d'or", "num", [
   ("at", "Une adresse a un @ et un point", "marie@exemple.fr", []),
   ("text", "L'objet est court et clair", "Quelques mots suffisent.", []),
   ("check", "Un email poli", "Commence par « Bonjour » et finit par « Cordialement ».", []),
   ("eye", "On se relit avant d'envoyer", "Pour corriger les fautes de frappe.", []),
  ])],
 ("Un email poli commence par « Bonjour »", "et se termine par « Cordialement »."),
),
("clavinator", 2, 2, "Échauffement clavier",
 "Lettres, majuscules, accents, arobase, Entrée, curseur, adresses et une dictée courte.",
 [("L'essentiel", "icon", [
   ("keyboard", "Lettres et majuscules", "Tapez a, l, p, m, d. Puis Maj + lettre pour une majuscule.", []),
   ("at", "L'arobase @", "Alt Gr + à 0 tape le @ de l'adresse.", ["Sans @, pas d'adresse."]),
   ("text", "Les accents", "é = touche 2 · è = touche 7 · ç = touche 9.", []),
  ]),
  ("Pour s'entraîner", "num", [
   ("check", "La touche Entrée", "Elle valide, ou va à la ligne.", []),
   ("search", "Le curseur", "Placez-le juste après « bonjour », « merci ».", []),
   ("text", "La dictée", "Tapez la phrase en entier, sans rien sauter.", []),
  ])],
 ("Alt Gr + à 0 donne @", "é = touche 2 · è = touche 7 · ç = touche 9."),
),
]
