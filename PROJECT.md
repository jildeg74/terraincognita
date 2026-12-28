# Terra Incognita — dossier du projet

Ce document permet à n'importe qui (le propriétaire, une IA de n'importe quelle entreprise, un programmeur, un technicien) de reprendre le projet sans rien savoir de son histoire. Les règles de mise à jour du contenu sont dans `AGENT.md`, la contribution dans `CONTRIBUTING.md`. Ce fichier-ci explique **le pourquoi, le comment et où tout se trouve**.

> Tenir ce document à jour à chaque changement important (section « Journal » en bas).

---

## 1. Ce qu'est le projet

**Terra Incognita** (https://terraincognita.ca) est une carte vivante de ce que l'humanité ne sait pas encore : les grandes questions scientifiques ouvertes de tous les domaines, reliées entre elles. Pour chaque question : ce qu'on sait, ce qui bloque, les pistes actuelles, des sous-questions de recherche, les sources (avec leur type), et à quel point on est proche d'une réponse.

- **Public visé** : toute la planète (étudiants, enseignants, journalistes, chercheurs, curieux, financeurs).
- **Éditeur** : Juvason, entreprise basée à Montréal (Canada). Contact public : contact@terraincognita.ca (alias Zoho de la même boîte que contact@juvason.com).
- **Né le** 18 novembre 2026, conçu et construit avec Claude (Anthropic).

## 2. Principes non négociables

1. **Rien de faux, rien d'inventé.** Chaque affirmation vient d'une source réellement ouverte et lue. Dans le doute, on ne change rien.
2. **Vérification indépendante.** Tout lot de changements est revérifié par un second agent (ou une personne) qui ne l'a pas écrit, avant publication.
3. **Mondial.** Pensé pour 8 milliards de personnes, pas pour un pays. Sept langues : en, fr, zh, es, hi, ar, pt.
4. **Indépendant.** Le projet ne dépend d'aucune IA, entreprise ou personne. Tout ce qu'il faut pour continuer est dans ce dépôt.
5. **Vie privée du propriétaire.** Aucun nom personnel, adresse personnelle ou donnée personnelle sur le site ni dans le dépôt. Le nom « Juvason », la ville (Montréal, Canada) et contact@terraincognita.ca peuvent apparaître (contact@juvason.com reste réservé à juvason.com). Le nom d'utilisateur GitHub est visible sur GitHub seulement, jamais sur le site.
6. **Pas de publicité, pas de cookies de suivi, pas de comptes utilisateurs.**
7. **Pas de mention de l'IA sur le site.** Décision du propriétaire (30 novembre 2026), qui en prend la responsabilité ; elle vaut pour tous ses projets et sites. Le site n'indique pas que son contenu est préparé avec une IA ; l'IA comme sujet des questions, des nouvelles et des sources n'est pas visée. Ne jamais écrire qu'un humain a rédigé ou relu ce qui ne l'a pas été.

## 3. État au 18 novembre 2026

- 100 questions, 7 domaines (Physique & cosmos, Vie & médecine, Esprit & cerveau, Mathématiques, IA, Terre & climat, Humanité).
- 99/100 avec au moins une étude relue par des pairs ou une référence académique (la seule exception : coût énergétique de l'IA, où il n'existe encore que des prépublications).
- 273 sous-questions, toutes en 7 langues.
- ~715 pages : la carte, une page par question et par langue, une liste et une page « À propos » par langue.
- Aucune question encore relue par un spécialiste humain.
- Points encore à vérifier : `OPEN_ISSUES.md`.

## 4. Architecture technique

```
data/questions/<id>.json   une question = un fichier (SOURCE DE VÉRITÉ), avec la section « En détail » (`detail` + `dsrc`) quand elle existe
data/changes/<date>.json   journal daté des changements
data/digests/<mois>.json   bilan mensuel « Ce qui a bougé ce mois-ci »
page/index.html            modèle de la carte (canvas, panneau, formulaires)
tools/validate.py          contrôle les données (langues, sources, liens…)
tools/build_site.py        construit site/ depuis data/ + page/
tools/build_pages.py       pages par question, liste, à propos (×7 langues)
tools/strings.json         textes des pages générées, 7 langues
tools/og.jpg               image d'aperçu des liens partagés (1200×630)
tools/logo/                logo (SVG source + PNG 32, 180, 512, 1024) : points reliés, un point en pointillé doré = l'inconnu
site/                      site public généré (ne pas éditer à la main)
.github/workflows/build.yml  valide + reconstruit site/ à chaque push
```

- **Construire** : `python3 tools/validate.py` puis `python3 tools/build_site.py page/index.html data/questions data/changes site data/digests` (Python 3 + Node.js nécessaires).
- La carte charge seulement la langue du visiteur (`site/q/<lang>.json`) ; `site/data.json` contient tout (téléchargeable, CC BY 4.0).
- Statut d'une question `n` : 0 horizon lointain, 1 pistes sérieuses, 2 percée en vue, **3 résolue** (avec `"solved": "AAAA-MM-JJ"`). Une question résolue n'est jamais supprimée : elle reste sur la carte comme « territoire conquis ».
- Licences : données et textes CC BY 4.0, code MIT (`LICENSE`). Citation : `CITATION.cff`.

## 5. Services et comptes

| Service | Rôle | Détails |
|---|---|---|
| GitHub | Dépôt (source de vérité) + contrôle automatique | `jildeg74/terraincognita`, branche `main` |
| Netlify | Hébergement, HTTPS, formulaires | Équipe JUVASON, **plan payant** depuis le 18/11/2026. Projet `dainty-frangipane-ab7989`. Publie `site/` à chaque push sur `main`. Domaine principal : terraincognita.ca (www redirige). Certificat Let's Encrypt automatique. |
| GoDaddy | Nom de domaine terraincognita.ca | Acheté le 18/11/2026 pour **2 ans → renouveler avant novembre 2028**. DNS : A `@` → 75.2.60.5 ; CNAME `www` → dainty-frangipane-ab7989.netlify.app |
| Netlify Forms | Formulaire « propose » (questions, corrections, relecteurs) ; l'ancien formulaire « newsletter » est remplacé par Brevo depuis le 19/11/2026 | Détection activée ; chaque envoi arrive par courriel à contact@juvason.com, objet « Terra Incognita : proposition » ou « Terra Incognita : nouvel abonné ». Boîte Zoho Mail **partagée avec juvason.com (contact et infolettre) et le futur site mixjournal.org** : un filtre Zoho en position 1 range les propositions dans le dossier « Propositions » ; ne pas créer de règle large sur « Terra Incognita » ou « Juvason ». |
| Brevo | Infolettre (plan gratuit) | Compte créé avec contact@terraincognita.ca, organisation « Juvason ». Domaine terraincognita.ca authentifié (DNS GoDaddy : TXT `@` brevo-code, CNAME `brevo1._domainkey` et `brevo2._domainkey` ; DKIM + DMARC OK). Expéditeur vérifié : « Juvason <contact@terraincognita.ca> ». Liste « Terra Incognita » (#3). Formulaire d'inscription hébergé par Brevo « Terra Incognita - Infolettre » (lien dans page/index.html, bouton « S'abonner »). L'adresse postale de l'organisation (obligation CASL) reste dans le profil Brevo, jamais dans le dépôt. |
| Claude (Anthropic) | Veille hebdomadaire automatique | Tâche planifiée « Veille Terra Incognita », chaque **lundi 6 h 37 (heure de Toronto)**, rapport en français. Elle suit `AGENT.md`. Peut être remplacée par n'importe quel autre agent ou humain. |
| Google Search Console | Indexation Google, pays des visiteurs | Propriété « Domaine » terraincognita.ca, sitemap `https://terraincognita.ca/sitemap.xml` |
| Cloudflare Web Analytics | Statistiques de visites, sans cookies selon Cloudflare (depuis le 26/11/2026) | Site « terraincognita.ca » dans le tableau de bord Cloudflare, sans passer le domaine chez Cloudflare. Code `CFWA` dans `tools/build_pages.py`, inséré sur toutes les pages ; texte de confidentialité dans `tools/strings.json` (aboutBody). Historique conservé 6 mois. |
| Zenodo | Archive à vie + DOI pour citer les données | Relié au dépôt ; créer une release GitHub (v1.1, v2.0…) pour archiver une nouvelle version, par exemple une fois par an ou après un gros changement |

**Leçon apprise (18/11/2026)** : sur Netlify, chaque publication consomme des crédits. Une douzaine de petites publications le même jour a épuisé le plan gratuit et bloqué les mises à jour. **Regrouper les changements en un seul envoi** ; depuis le 19/11/2026, un envoi qui ne modifie pas `site/` ni `netlify.toml` ne déclenche plus de publication (`ignore` dans `netlify.toml`) ; en régime normal, seule la veille du lundi publie (~4-5 fois par mois).

## 6. Fonctionnement courant

- **Chaque semaine** : la veille revérifie ~25 questions (un quart de la carte), règle d'abord `OPEN_ISSUES.md`, met à jour textes et sources dans les 7 langues, fait vérifier par un second agent indépendant, valide, construit, publie, et envoie un rapport.
- **Début de chaque mois** : bilan mensuel dans `data/digests/`, et jusqu'à 2 nouvelles questions, seulement si les points de `OPEN_ISSUES.md` qui peuvent l'être sont réglés (règles dans `AGENT.md`, « Growing the map »). Phase de consolidation : les fiches existantes passent d'abord.
- **Messages du public** : arrivent à contact@juvason.com via Netlify. Les propositions sérieuses sont traitées comme une mise à jour normale (source obligatoire).
- **Ajouter une question** : voir `AGENT.md` (question réellement ouverte, reconnue dans la littérature, au moins une étude ou référence, 7 langues, liens dans les deux sens).
- **Ajouter une langue** : ajouter la langue dans `UI` et `LANGS` (page/index.html), dans `tools/strings.json`, dans `LANGS` de `tools/build_pages.py` et `tools/validate.py`, puis traduire toutes les questions et sous-questions, avec vérification. Décision du 18/11/2026 : ne pas ajouter de langue tant que les visiteurs ne le demandent pas (voir les pays dans Search Console). Ordre envisagé : russe, puis bengali et indonésien, idéalement avec un relecteur humain.

## 7. Décisions prises et pourquoi

- **Un projet mondial et utile, pas local** : demande explicite du propriétaire.
- **7 langues** : grande partie de l'humanité couverte (dont 5 langues officielles de l'ONU), tout en restant vérifiable. Hindi et arabe : les plus difficiles à contrôler → relecteurs humains souhaités.
- **Site statique** (pas de base de données ni de comptes) : rapide, peu coûteux, robuste, facile à reprendre.
- **GitHub comme source de vérité** plutôt qu'un service lié à une IA : indépendance.
- **Netlify payant** plutôt que changer d'hébergeur : garde les formulaires sans rien refaire.
- **Une page par question** : liens partageables et visibilité dans Google.
- **Chargement d'une seule langue** : page d'accueil ~4× plus légère pour les connexions lentes.

## 8. À faire / pistes

- [x] Google Search Console : propriété « Domaine » terraincognita.ca validée (via GoDaddy), sitemap envoyé le 18/11/2026.
- [x] Zenodo relié à GitHub le 18/11/2026 : chaque « release » GitHub est archivée avec un DOI (v1.0 publiée le 18/11/2026). DOI : 10.5281/zenodo.24356516 (https://doi.org/10.5281/zenodo.24356516).
- [x] Outil d'envoi du bilan mensuel : Brevo (gratuit), formulaire en ligne le 19/11/2026.
- [x] Brevo : téléphone vérifié, 2FA (application d'authentification) activé, formulaire en double opt-in depuis le 19/11/2026.
- [ ] Envoyer le premier bilan mensuel par Brevo (début décembre 2026).
- [ ] Recruter des chercheurs relecteurs par domaine (affichés « Relu par » avec leur institution).
- [ ] Revenus envisagés : subventions (science ouverte), accès aux données/API pour organisations, rapports sur mesure.
- [ ] Plus tard : agents « chercheurs » qui proposent de nouvelles questions, toujours avec vérification.

## 9. Journal

- **2026-12-28** — Typographie du chinois (suite) : « ? », « ; », « : » et parenthèses ASCII remplacés par leurs formes pleine chasse (130 champs, 100 fiches, champs zh uniquement). Contrôle par programme : seuls les signes de ponctuation ont changé, les 6 autres langues sont identiques, 0 erreur du validateur. Audit des autres langues (espaces, champs vides, écritures mélangées, ponctuation arabe) : rien d'anormal.
- **2026-12-28** — Typographie du chinois : 244 virgules ASCII remplacées par la virgule pleine chasse « ， » dans 94 fiches (champs zh uniquement). Changement purement typographique, contrôlé par programme : aucun autre caractère modifié, autres langues identiques, 0 erreur du validateur.
- **2026-12-28** — Accueil : liste texte de toutes les questions dans une balise noscript (visible sans JavaScript, pour les robots et lecteurs sans script) ; compteur d'en-tête plus contrasté ; phrase des pistes d'alzheimer reformulée en 7 langues (vérifiée par un agent distinct, 7 acceptées sur 7).
- **2026-12-28** — Veille de la semaine 53 : 24 des 25 questions du quart revérifiées (fleche-temps non marquée, aucune recherche). Textes modifiés : alzheimer (piste diranersen), premiers-jumeaux (bornes 2026 revendiquées, vérification indépendante non signalée), stockage-energie (prix des batteries +5 % en 2026). 8 questions ont reçu un nouveau document source. Vérification indépendante par un agent qui n'avait pas écrit les changements : deux affirmations de premiers-jumeaux retirées (« évaluées par des pairs », « 246 reste la borne acceptée »). Points ouverts inchangés.
- **2026-12-21** — Veille de la semaine 52, partielle : 10 questions revérifiées et marquées (addiction, autoimmunes, cancer, connectome, ecritures-perdues, energie-sombre, goldbach, mesure-quantique, organes, paludisme) ; 4 fiches modifiées (addiction, ecritures-perdues, mesure-quantique, organes), 3 sources ajoutées. Les 15 autres questions du quart n'ont pas été vérifiées cette semaine. Points ouverts réglés : mesure-quantique, connectome, natalite, bonheur ; seismes presque. Vérification indépendante par un agent Claude qui n'a pas écrit les changements : 4 acceptées sur 4, 0 rejetée.
- **2026-12-14** — Veille de la semaine 51 : 23 des 25 questions prévues revérifiées (bonheur et mesure-quantique non marquées), plus navier-stokes, fusion et previsions-meteo. Section « En détail » ajoutée à 10 fiches (20 au total). Points ouverts réglés : navier-stokes, ia-raisonnement, dispersion-humaine, fusion, previsions-meteo, reves, vivre-espace. Vérification par des agents distincts des rédacteurs (tous des modèles Claude). Correction : l'historique des fiches affiche le libellé traduit de la rubrique « Pourquoi c'est important ».
- **2026-12-07** — Veille de la semaine 50 : 23 des 25 questions prévues revérifiées (fusion et previsions-meteo non marquées : une source n'a pas pu être ouverte). 14 questions ont reçu une nouvelle source ; textes mis à jour : ia-energie (consommation des centres de données +17 % en 2025, doublement attendu d'ici 2030, AIE), pauvrete-extreme (811 millions en 2026, progrès à l'arrêt, Banque mondiale), interface-cerveau (essai pivot autorisé par la FDA). Points ouverts réglés : moralite, origine-univers, vivre-espace, biodiversite, premiers-jumeaux, sources illisibles d'alzheimer, obesite, vaccin-vih, neuromorphique. Premier bilan mensuel (novembre 2026). Vérification par un second agent : rien rejeté, 4 corrections de formulation appliquées.
- **2026-11-30** — Page « À propos » (7 langues) : à la demande du propriétaire, elle ne contient plus aucune mention de la préparation du contenu avec une IA (phrase sur le premier relevé, « second agent » devenu « seconde vérification », « IA ou humain » retiré). Ne pas réintroduire cette mention sans son accord. L'avertissement « pas encore relu par des spécialistes » reste.
- **2026-11-30** — « Quoi de neuf » : comptes de sources recalculés d'après l'historique du dépôt (19/11 : 47 → 19 ; 21/11 : 8 → 2 ; 23/11 : 2 → 3 ; 30/11 : 5 confirmé). Le 18/11 (100, mise en ligne initiale) reste tel quel : l'historique commence ce jour-là, il n'y a pas d'état antérieur à comparer. Consigne précisée dans `AGENT.md` (étape 4).
- **2026-11-30** — Correction du « Quoi de neuf » : le compte de la séance du jour passe de 54 à 5 (questions ayant reçu une nouvelle source). 54 comptait les adresses ouvertes pendant la veille, ce que le site affichait à tort comme « Sources ajoutées à 54 questions ».
- **2026-11-30** — Pied de la page d'accueil : la mention « Relevé réalisé par Claude » et la date sont retirées dans les 7 langues, à la demande du propriétaire. L'avertissement « pas encore relu par des spécialistes » reste ; la page « À propos » continue d'indiquer que le premier relevé a été préparé avec des agents de recherche IA.
- **2026-11-30** — Veille de la semaine 49 : 20 des 25 questions prévues revérifiées, plus riemann (démonstration annoncée le 20/11, vérifiée par ordinateur avec Lean ; statut « percée en vue », pas « résolue »). Textes corrigés : riemann, maths-ia, premiers-jumeaux, biodiversite, vivre-espace, origine-univers ; traductions corrigées (arabe, hindi) ; Planck 2018 cité par la revue. Vérification par un second agent : aucun changement rejeté, ses corrections appliquées. Aucune section « En détail » ajoutée cette semaine.
- **2026-11-26** — Ajout de Cloudflare Web Analytics sur toutes les pages et mention dans « À propos » en 7 langues. Texte relu par un second agent avant publication ; ses corrections (portée exacte de la déclaration de Cloudflare sur l'empreinte des visiteurs, formulation espagnole, affichage de l'adresse en arabe) ont été appliquées.
- **2026-11-21** — Points ouverts réglés : energie-sombre (piste Euclid/Rubin non sourcée, retirée en 7 langues), connectome (revue sur la microscopie par expansion ajoutée), ia-energie (article de synthèse de chercheurs d'Oxford, IEEE Energy Sustainability Magazine 2026, ajouté comme référence ; ce n'est pas une étude primaire). Planck 2018 reste cité via arXiv (URL de la revue non adoptée). Veille de 8 questions rapides : rien de vérifié de nouveau depuis le 18/11.
- **2026-11-19** — Infolettre sur Brevo (plan gratuit) : domaine authentifié (brevo-code, brevo1/brevo2 DKIM chez GoDaddy, DMARC OK), expéditeur « Juvason <contact@terraincognita.ca> », liste « Terra Incognita », formulaire d'inscription hébergé par Brevo. Sur la page d'accueil, le formulaire Netlify « newsletter » est remplacé par un bouton « S'abonner » qui ouvre ce formulaire. Téléphone vérifié, 2FA activé et formulaire passé en double opt-in le soir même.
- **2026-11-19** — Adresse dédiée contact@terraincognita.ca : domaine ajouté dans Zoho (MX, SPF, DKIM vérifiés ; enregistrements GoDaddy A @ et CNAME www inchangés), alias de la boîte existante. Le site, llms.txt et les données structurées l'utilisent. Les notifications Netlify Forms continuent d'arriver dans la même boîte. Pour mixjournal.org : même méthode (domaine Zoho, MX/SPF/DKIM chez GoDaddy, alias).
- **2026-11-19** — Objet des courriels de formulaire fixé dans le HTML (champ caché `subject`) : « Terra Incognita : proposition » et « Terra Incognita : nouvel abonné ». Ce réglage l'emporte sur celui de l'interface Netlify.
- **2026-11-19** — Les courriels des formulaires arrivaient vides (« : ») : les étiquettes des champs étaient vides dans le HTML publié, puisque le texte est ajouté ensuite par le script dans la langue du visiteur. Netlify lit ces étiquettes au déploiement pour nommer les champs. Étiquettes anglaises ajoutées dans le HTML ; le script les remplace toujours à l'affichage.
- **2026-11-19** — Carte cadrée au-dessus de la légende (téléphone). Essai de noms affichés en permanence sur la carte (domaines, questions « percée en vue ») retiré le même jour à la demande du propriétaire : plus encombrant qu'utile.
- **2026-11-19** — Bouton « Toutes les questions » bien visible en haut de l'accueil (idée de Mistral) ; l'en-tête est aussi mieux disposé sur téléphone.
- **2026-11-19** — Bouton « Lire en détail » en haut du panneau de la carte (durée de lecture, nombre de sources) pour les fiches qui ont la section détaillée ; il mène directement à cette section.
- **2026-11-19** — Section « En détail » (où en est-on, hypothèses en présence, ce qui permettrait de trancher, dernières avancées), 250 à 350 mots, chaque phrase reliée à sa source, 7 langues, sur les pages de question seulement. 10 fiches pilotes : énergie sombre, matière noire, origine de la vie, Alzheimer, antibiorésistance, conscience, P contre NP, interprétabilité, sensibilité climatique, origine du langage. Le validateur vérifie qu'aucune phrase anglaise n'est sans source et que chaque langue cite les mêmes sources que l'anglais. Déploiement : environ 10 fiches par veille hebdomadaire.
- **2026-11-19** — Règle de croissance réduite à 2 questions par mois maximum, et seulement après le règlement des points ouverts (consolidation d'abord, avis convergent de 4 IA consultées). Netlify ne publie plus quand un envoi ne touche pas `site/` (fichiers de documentation seulement).
- **2026-11-19** — Points ouverts réglés (12 sur 13) : 16 fiches corrigées en 7 langues (connectome, régénération, cellule virtuelle, énergie sombre, climat, productivité, sources de matière-antimatière, nourrir 10 milliards, dispersion humaine, addiction, intelligence-bio, 5 problèmes Clay). Chiffre « zettaoctet » retiré, traductions ar/hi de l'énergie sombre corrigées. Vérifié par un agent indépendant (16/16 acceptées). Reste ouvert : coût énergétique de l'IA, et 3 points relevés pendant la vérification (voir `OPEN_ISSUES.md`).
- **2026-11-18** — Logo « points reliés » (icône d'onglet, écran d'accueil, profils de réseaux sociaux).
- **2026-11-18** — Rubrique « Pourquoi c'est important » ajoutée aux 100 questions (7 langues), rédigée par 4 agents, vérifiée par 4 vérificateurs indépendants (54 acceptées telles quelles, 46 corrigées, 0 rejetée).
- **2026-11-18** — Lisible par les IA : `llms.txt` à la racine, données structurées schema.org (Dataset sur l'accueil, WebPage + Question + citations sur chaque page).
- **2026-11-18** — Règle de croissance : jusqu'à 5 nouvelles questions par mois, vérifiées.
- **2026-11-18** — Version v1.0 archivée sur Zenodo, DOI 10.5281/zenodo.24356516. Search Console validé, sitemap envoyé.
- **2026-11-18** — Création. 100 questions en 7 langues, site en ligne sur terraincognita.ca. Rattrapage par 4 agents + 4 vérificateurs indépendants : études relues ajoutées (39 → 99/100), 273 sous-questions, une dizaine d'affirmations corrigées ou retirées. Dépôt GitHub devenu source de vérité, règles `AGENT.md`, contrôle automatique. Pages par question, liste, à propos, éditeur Juvason. Formulaires Netlify activés (→ contact@juvason.com). Plan Netlify payant après épuisement des crédits gratuits. Questions résolues, image d'aperçu, chargement par langue, historique par question.

## MixJournal newsletter (ajouté 2026-11-20)
- Brevo: liste #4 "MixJournal", expéditeur "MixJournal <contact@mixjournal.org>" (domaine mixjournal.org authentifié: DKIM/DMARC au DNS GoDaddy), formulaire hébergé "MixJournal - Infolettre" (double opt-in, copie du formulaire Terra).
- Site: pages /infolettre/ et /en/newsletter/ (bouton vers le formulaire Brevo), lien en pied de page; politique de confidentialité mise à jour. Source: mixjournal/tools/build.py (NL_URL).
- Juvason.com garde sa propre newsletter (MailPoet, pages /fr/newsletter-2/ et /en/newsletter/), reformulée "Juvason".
