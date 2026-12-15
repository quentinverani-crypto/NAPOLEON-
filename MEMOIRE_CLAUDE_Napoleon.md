# MÉMOIRE CLAUDE — NAPOLEON Médical (bloc-notes inter-sessions)

> **Rôle** : mémoire synthétique du projet et des conversations, chargée automatiquement à chaque session via `CLAUDE.md`. À lire avant chaque réponse. À mettre à jour à chaque échange qui valide une décision ou apporte un fait nouveau. Ne contient que des faits vérifiés ou des décisions prises avec Quentin.
> **Dernière mise à jour** : 2026-12-11 (session 2 : audit référencement IA v2).

## 1. Le projet (faits établis)

- **Produit** : NAPOLEON Médical, assistant IA de consultation pour médecins en France. Deux usages : dictée médicale (retranscription, correction, structuration) et assistant de consultation (écoute, distinction médecin/patient, remplissage du dossier patient, rédaction compte rendu + ordonnance + courrier d'adressage). Le médecin relit et valide ; l'IA ne décide rien. Navigateur, sans installation. Pas encore d'intégration aux logiciels métier (export texte/CSV/PDF). Option POSOS (+29 €/mois).
- **Société** : NAPOLEON, SAS, **capital 20 000 €**, siège **Centre d'affaires, 11 avenue de Madrid, 66270 Le Soler** (mentions légales du 26/11/2026 ; Pappers lisait encore Claira, capital 1 000 €, en janvier 2026 → transfert à vérifier), **RCS Perpignan 100 038 843**, TVA FR93 100 038 843, immatriculée 21/01/2026, président Quentin Verani. « NAPOLEON Médical » est une marque de NAPOLEON. Fondateurs : **Dr Quentin Verani** (médecin ORL, thèse Montpellier 2024) et **Laury Monge** (responsable commerciale).
- **Offre (13/12/2026, HT, par médecin, sans engagement)** : Freemium 0 €/mois (**20 dictées/mois + assistant IA 8 h/mois**, 30 j d'essai complet, sans dossier patient ni modèles ; llms.txt et tarifs.md alignés le 13/12) · Programme Fondateurs 39 €/mois (200 premiers, 30 jours gratuits, tarif conservé) · Praticien 59 €/mois (14 j d'essai) · option POSOS 29 €/mois (« à venir »).
- **Preuves affichées (déc. 2026)** : **25+ professionnels, 1000+ consultations**, < 5 % de corrections « à titre indicatif » (en nov. : 100+/2000+) ; 7 témoignages (prénoms seuls).
- **Sécurité** : application et données chez **Clever Cloud**, modèles d'IA chez **Scaleway** (Paris), deux hébergeurs certifiés HDS ; RGPD ; audio non conservé ; aucun entraînement sur les consultations. Programme « Prêtez votre voix » : `/contribuer` redirige désormais vers l'accueil (statut à confirmer).
- **Contact** : contact@napoleonmedical.fr · +33 7 66 70 47 83 (public dans les mentions légales) · LinkedIn entreprise : https://www.linkedin.com/company/126323977 (13/12 : URL personnalisée passée à **https://www.linkedin.com/company/napoleonmedical** selon Quentin, non vérifiable depuis la session ; reste à remplacer l'URL numérique dans le sameAs et le pied de page du site ; slogan : « Quand l'intelligence artificielle rétablit le contact humain pour améliorer le soin. ») · application : app.napoleonmedical.fr.
- **Site live** : https://www.napoleonmedical.fr — projet Vercel `napoleon_medical_site_vitrine` (team `team_HopPgFqIDoIlnEoZUVkI73dx`). Export statique « Claude Design » + `js/router.js` + `scripts/build-routes.py` (une page HTML par route, 17 URL dans le sitemap, variantes `.md` par page, `llms.txt`, `llms-full.txt`, `agents.md`). **Ce code n'est pas dans ce dépôt GitHub.** Apex → 301 www. Anciens projets Vercel : `napoleon` (napoleon-six.vercel.app) et `napoleon-site-vitrine-3` (toujours sans redirection au 11/12/2026).
- **Ce dépôt** (`quentinverani-crypto/napoleon-`) : Next.js 16 / React 19 / Tailwind 4 / GSAP, ancienne landing « La voix médicale souveraine » + `/vitrine` (positionnement blockchain, 250 pionniers) : **obsolète par rapport au site live**. Docs internes : Business_Plan, Etude_De_Marche, mission_vision_valeurs (cibles initiales radiologie/ORL, pilote 66).
- **Marché / concurrents cités par les IA** : Nabla, Doctolib Assistant (64–79 € TTC/mois), Heidi (gratuit, australien), Loquii (Equasens, crédits), Scribe Médical (OVH HDS), Dragon Medical One, Maiia/Cegedim, Calmedica, Tandem, Praxy, Meditext, DALVIA Vox, DocNote, Weda, easy-care, toubib.app.

## 2. Préférences de travail de Quentin

- Réponses en **français**. Mesures simples, rapides, efficaces ; vérifier ce qui est « spontanément mis de côté » (presse, LinkedIn, annuaires).
- Tenir ce bloc-notes à jour à chaque message validé ; le consulter avant chaque réponse.
- Avant de créer un agent : vérifier les compétences existantes ; transformer tout nouvel agent en compétence (`.claude/skills/...`) et l'alimenter avec les conversations utiles.
- Les skills `napoleon-reco-passes-directes` indiquent que les agents en parallèle ont déjà posé des problèmes de quota (429) : privilégier le travail direct quand Quentin le demande.

## 3. Compétences disponibles

- **Projet** (`.claude/skills/`) : `napoleon-referencement-ia` (créée le 2026-11-04, enrichie le 2026-12-11 : audit GEO, script de vérification avec contrôle de cohérence des offres, prompts de test, kit) · `gsap-*` · `ui-ux-pro-max`.
- **Compte Claude** : `napoleon-items-recommandation`, `napoleon-reco-passes-directes` (corpus de dictée ASR, hors référencement).
- **Plugin `seo-aeo-geo-ultimate`** : `ai-search-research`, `seo-geo`, `seo-aeo`, `ai-visibility-monitor`, `seo-authority`, `seo-schema`, `seo-local`, `seo-audit`, `seo-action-plan`… (protocoles formels, hash-pinés : à utiliser pour un audit reproductible).

## 4. Historique des sessions

### 2026-12-11 — Audit référencement IA v2 (« tu peux me refaire l'audit ? »)
- **Constats** : 3 points v1 faits (mentions légales en vraies URL avec identité complète, LinkedIn relié partout, hébergeurs nommés), 4 partiels (Organization enrichi sans adresse/legalName/foundingDate, AboutPage+Person Quentin sans sameAs, llms.txt/agents.md mais pas de fiche d'identité dans le HTML, llms-full + .md mais pas de RSS), 6 non faits (témoignages, auteur des articles, pages comparatives/spécialités, index périmé, anciens déploiements Vercel, pages produit minces). Au-delà de la v1 : robots étendu, FAQPage sur /tarifs, agents.md, Markdown par page avec `Accept: text/markdown`.
- **Nouveau et urgent** : `llms.txt` (12/11) dit « Freemium : dictée illimitée » alors que /tarifs (10/12) dit 10 dictées/mois → contradiction lue par les IA. Siège Le Soler vs Claira au registre. KPI révisés 25+/1000+.
- **Présence externe** : toujours zéro (presse, comparatifs dont 2 nouveaux : lafabriquedunet, lumyniq ; avis ; vidéo). Page LinkedIn non trouvée par le moteur tiers ; posts non vérifiables (linkedin.com bloqué) — correction faite le 13/12 après question de Quentin. Index Google/Bing (via moteur tiers) toujours sur l'ancien site.
- **Livrables** : `Audit_Referencement_IA_Napoleon_v2.md` (suivi des 13 points, 8 constats nouveaux, plan P0–P3, kit v2 avec fiche d'identité corrigée), mémoire et compétence mises à jour, script `check_site.sh` enrichi d'une vérification de cohérence des offres.

### 2026-11-04 — Audit référencement IA v1 (ChatGPT / Perplexity / Gemini / Claude / Copilot)
- **Demande** : visiter le site et donner des mesures rapides pour être le mieux cité par les IA, sans oublier presse, LinkedIn, etc.
- **Constats clés** : base technique du site très bonne (robots IA autorisés, sitemap 15 URL, llms.txt, JSON-LD Organization/WebSite/SoftwareApplication/FAQPage 28 Q-R/Article ×3, pages statiques propres). **Zéro mention externe** (presse, comparatifs, LinkedIn, annuaires, avis). Index Google/Bing périmé (ancien site). Entité peu vérifiable : mentions légales en `?page=` non crawlables, pas de `sameAs`/réseaux sociaux, hébergeur HDS non nommé, /a-propos mince, témoignages prénoms seuls, incohérence « médecin ORL » (site) vs « médecin généraliste » (annuaire tiers).
- **Livrables** : `Audit_Referencement_IA_Napoleon_v1.md` (verdict, état des lieux, plan A/B/C, checklist, kit : fiche d'identité, JSON-LD, message aux comparatifs, angles presse, protocole de mesure 10 prompts × 6 moteurs) ; compétence `.claude/skills/napoleon-referencement-ia` ; ce bloc-notes + inclusion dans `CLAUDE.md`.
- **Limites** : proxy de session bloquant linkedin.com, pappers.fr, bing, duckduckgo, api.gouv, *.vercel.app, comparescribes.com, markus-sante.com ; aucun test direct dans les moteurs IA.

## 5. Décisions validées avec Quentin

- 13/12 : Quentin valide la signature des articles par le Dr Quentin Verani.
- 15/12 : les présentations courtes de l'entreprise ne nomment pas les fondateurs (les dirigeants apparaissent déjà à côté). Version 2 phrases validée : « NAPOLEON Médical est un assistant IA de consultation conçu pour les médecins exerçant en France. Il écoute la consultation et rédige compte rendu, ordonnance et courrier, que le médecin relit et valide, avec des données hébergées en France chez des hébergeurs certifiés HDS. »
- Aucune décision explicite en conversation avant le 13/12, mais les actions A3, A4 (partiel), A5 (partiel), A6, A7 de la v1 ont été implémentées sur le site entre le 04/11 et le 10/12/2026 : le plan v1 fait référence.

## 6. À faire / en attente

- **P0 (Quentin ou Claude)** : corriger `llms.txt` (Freemium = 10 dictées + 4 h/mois) et faire générer llms.txt/agents.md/descriptions depuis la même table que /tarifs.
- **P1** : indexation GSC + Bing + IndexNow (vérifier `site:` dans Google et Bing) ; redirections Vercel des anciens déploiements (Claude peut le faire sur feu vert) ; LinkedIn nom personnalisé + profils fondateurs ; JSON-LD compléments (adresse Le Soler, legalName, foundingDate, telephone, SIREN/TVA, Person Laury, sameAs, author des articles) ; vérifier publication du transfert de siège.
- **P2/P3** : comparatifs (16 cibles), témoignages nominatifs, avis, fiche d'identité sur le site, pages produit enrichies, presse, vidéo, pages comparatives/spécialités, mesure mensuelle (base de référence à faire).
- **13/12 (capture de Quentin)** : Google Search Console est configurée ; l'accueil est « sur Google », « La page est indexée ». Reste à vérifier la date de la dernière exploration (« Afficher la page explorée ») et à demander l'indexation si elle date d'avant le redéploiement ; Bing Webmaster Tools non confirmé.
- **Vérif 13/12 (déploiement 20:49 UTC)** : ✅ sameAs Organization = linkedin.com/company/napoleonmedical + Pappers ; ✅ legalName, adresse Le Soler, foundingDate, téléphone, TVA, SIREN ; ✅ Person Quentin sameAs (LinkedIn perso + idRef), Person Laury avec @id ; ✅ liens LinkedIn des fondateurs sur /a-propos ; ✅ llms.txt aligné sur /tarifs (20 dictées, 8 h). ⚠️ Le lien LinkedIn du pied de page est visible pour les humains (Quentin le confirme) mais n'est plus dans le HTML statique : il est désormais injecté par JavaScript (js/app/5a39d9942a5e.js), donc invisible pour les robots IA qui n'exécutent pas le JS. Recommandé : le remettre en dur dans le HTML généré. ❌ Articles toujours signés par l'Organization ; Quentin a validé le 13/12 la signature « Dr Quentin Verani » (à faire dans la source du site, hors dépôt : byline visible, author JSON-LD, .md). Fiche d'identité canonique à mettre à jour avec 20 dictées / 8 h.
- Questions ouvertes pour Quentin : le programme « Prêtez votre voix » est-il arrêté ? La base de mesure (10 prompts × 6 moteurs) a-t-elle été faite en novembre ? Bing Webmaster Tools est-il configuré ?
