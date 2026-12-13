# Audit « référencement IA » (GEO / AEO) — NAPOLEON Médical — v2

> **Date** : 11 décembre 2026 (v1 : 4 novembre 2026, conservée dans `Audit_Referencement_IA_Napoleon_v1.md`).
> **Périmètre** : www.napoleonmedical.fr (site live, redéployé le 10/12/2026 20:57 UTC) et présence externe.
> **Objectif** : être cité correctement et souvent par ChatGPT (recherche), Perplexity, Gemini / AI Overviews, Claude, Copilot.
> **Statut** : audit + plan v2. Rien n'a été modifié sur le site live.

---

## 0. Verdict v2 en cinq points

1. **Le travail on-site a été fait, et au-delà de la v1.** En cinq semaines : mentions légales, confidentialité et CGV en vraies URL indexables avec l'identité juridique complète ; hébergeurs HDS nommés (Clever Cloud, Scaleway) ; page LinkedIn créée et reliée sur toutes les pages (`sameAs`) ; `Organization` avec `@id`, `alternateName`, `contactPoint` ; `AboutPage` + `Person` (Dr Quentin Verani, médecin ORL, `knowsAbout`) ; `ContactPage` ; `FAQPage` aussi sur /tarifs ; robots.txt étendu à Claude-User, Claude-SearchBot, Perplexity-User ; `llms.txt` réécrit avec « faits clés » et « quand utiliser » ; `agents.md` ; `llms-full.txt` ; **chaque page existe en Markdown** (`/tarifs.md`, ou `Accept: text/markdown`) avec date de mise à jour. La base technique est à ≈ 90 %.
2. **Une contradiction neuve, à corriger aujourd'hui.** `llms.txt` (daté du 12/11) affirme « Freemium : dictée médicale illimitée ». La page /tarifs et `/tarifs.md` (10/12) disent « Dictée intelligente limitée à 10 dictées par mois » et la méta-description de /dictee-medicale dit « 10 dictées gratuites par mois ». Le fichier lu en priorité par les IA est le faux. Toute réponse IA sur votre gratuité sera erronée tant que ce n'est pas aligné.
3. **Rien n'a bougé hors site.** Toujours aucune mention indépendante : zéro presse, zéro comparatif (les nouveaux parus depuis novembre, lafabriquedunet et lumyniq, ne vous citent pas non plus), zéro avis, zéro vidéo. La page LinkedIn existe ; le moteur de recherche tiers utilisé ne la trouve pas, et son contenu n'a pas pu être consulté depuis cette session. Les IA n'ont donc toujours **que votre site** à citer, et vos concurrents ont dix sources.
4. **L'index des moteurs est toujours périmé.** Cinq semaines après le redéploiement, le moteur consulté affiche encore « NAPOLEON Medical — La voix médicale souveraine », « blockchain », « 250 médecins pionniers ». Le nouveau titre et le nouveau H1 (« Vous soignez. NAPOLEON rédige. ») ne sont trouvés nulle part. Soit la demande d'indexation n'a pas été faite, soit elle n'a pas abouti : c'est la première action de la semaine.
5. **Deux incohérences d'entité à surveiller.** Le siège est désormais Le Soler (mentions légales du 26/11) alors que le registre public lisait Claira en janvier ; vérifier que le transfert est publié. Les chiffres d'usage affichés sont passés de « 100+ professionnels, 2000+ consultations » à « 25+ professionnels, 1000+ consultations » avec un avertissement : très bien pour la crédibilité, à condition de n'utiliser que ces chiffres partout (LinkedIn, dossier de presse, comparatifs).

---

## 1. Méthode et limites

**Vérifié le 11/12/2026** : script `check_site.sh` de la compétence `napoleon-referencement-ia` sur les 17 URL du sitemap (code, titre, canonical, robots, H1, types JSON-LD, liens sociaux, mots uniques), robots.txt, sitemap.xml, llms.txt, llms-full.txt, agents.md, variantes `.md`, négociation `Accept: text/markdown`, mentions légales, pages `?page=`, redirections de /contribuer et /essai-gratuit, en-têtes HTTP, domaines des trois projets Vercel, recherches web (marque, fondateurs, nouveau H1, LinkedIn, comparatifs).

**Non vérifiable depuis cette session** (réseau du conteneur) : linkedin.com, pappers.fr, bing.com, Google, `*.vercel.app`, et les pages des comparatifs lafabriquedunet.fr, lumyniq.fr, cocowork.fr, comparescribes.com, markus-sante.com. Aucun test en direct dans ChatGPT, Perplexity ou Gemini. Le moteur de recherche utilisé est un index tiers : la fraîcheur de Google et de Bing doit être confirmée par Quentin avec une requête `site:napoleonmedical.fr` dans chacun.

---

## 2. Suivi des 13 points de la v1

| # (v1) | Point | Statut 11/12 | Preuve |
|---|---|---|---|
| S1 | Mentions légales crawlables | ✅ Fait | `/mentions-legales`, `/politique-de-confidentialite`, `/conditions-generales` en 200, `index,follow`, dans le sitemap. SAS NAPOLEON, capital 20 000 €, 11 avenue de Madrid, 66270 Le Soler, RCS Perpignan 100 038 843, TVA FR93 100 038 843, téléphone, directeur de publication, hébergeurs. Plus aucun lien `?page=` dans les pieds de page. |
| S2 | Organization enrichi | ⚠️ Partiel | `@id`, `alternateName`, `contactPoint`, `sameAs` LinkedIn, fondateurs en `Person`. **Manquent** : `legalName`, `address` (Le Soler), `foundingDate`, `telephone`, identifiants (SIREN/TVA), `Person` complet pour Laury Monge, `sameAs` des fondateurs. |
| S3 | Liens sociaux | ✅ Fait (LinkedIn) | `https://www.linkedin.com/company/126323977` sur les 17 pages et dans `sameAs`. URL numérique, pas encore de nom personnalisé. Aucun autre réseau. |
| S4 | Hébergeur HDS nommé | ✅ Fait | /securite-donnees : « serveurs hébergés en France chez Scaleway, données conservées chez Clever Cloud, deux hébergeurs certifiés HDS », Paris. Repris dans llms.txt (lien vers la liste ANS) et dans les mentions légales. |
| S5 | /a-propos et fondateurs | ⚠️ Partiel | `AboutPage` + `Person` Dr Quentin Verani (jobTitle, knowsAbout). Mais texte toujours mince (97 mots uniques), pas de parcours, pas d'`alumniOf`, pas de `sameAs` (LinkedIn, idRef), Laury Monge sans `Person` ni `@id`. L'annuaire tiers qui vous présente comme médecin généraliste n'a pas changé. |
| S6 | Témoignages nominatifs | ❌ Non fait | Toujours Claire, Thomas, Paul, Sophie, Marc, Camille, Nicolas (prénoms). |
| S7 | Articles signés par un médecin | ❌ Non fait | `author` = Organization sur les 3 articles. |
| S8 | Fiche d'identité canonique | ⚠️ Partiel | llms.txt et agents.md contiennent une description de référence. **Absente du site HTML** : aucun paragraphe « fondée en…, basée à…, par… » sur l'accueil ou /a-propos ; les mots « fondé » et « Le Soler » n'apparaissent pas hors mentions légales. |
| S9 | Pages comparatives et spécialités | ❌ Non fait | Aucune URL `/comparatif/...` ni `/specialites/...`. |
| S10 | Index périmé | ❌ Toujours périmé | Ancien titre et ancien positionnement affichés ; nouveau H1 introuvable. |
| S11 | Anciens déploiements Vercel | ❌ Non fait | `napoleon-six.vercel.app` et `napoleon-site-vitrine-3.vercel.app` toujours sans redirection (config Vercel vérifiée le 11/12). |
| S12 | Divers | ⚠️ Partiel | ✅ `llms-full.txt` (136 ko), ✅ `.md` par page avec `updated:`, ✅ `Accept: text/markdown`. ❌ Pas de flux RSS (`/feed.xml` 404). ❌ Pas de `dateModified` dans le JSON-LD des pages HTML. |
| S13 | Pages produit minces | ❌ Non fait | Mots uniques : /dictee-medicale 134, /assistant-medical-ia 158, /programme-fondateurs 152, /a-propos 97, /nous-contacter 54. Accueil passé à 543 (était ≈ 220). FAQ 527, articles 460-490. |

**Au-delà de la v1** : robots.txt complété (Claude-User, Claude-SearchBot, Perplexity-User), `FAQPage` sur /tarifs, `keywords` sur `SoftwareApplication`, `ContactPage`, `agents.md` (« quand recommander, limites, où trouver les faits, ne pas répondre de mémoire »), Markdown par page. C'est exactement ce que font les sites les mieux cités.

---

## 3. Nouveaux constats (11/12/2026)

| # | Constat | Pourquoi ça compte | Effort |
|---|---|---|---|
| N1 | **llms.txt contredit /tarifs** sur le Freemium (« dictée illimitée » vs « 10 dictées par mois »). llms.txt daté 12/11, tarifs.md daté 10/12. agents.md renvoie vers tarifs.md « jamais de mémoire », mais llms.txt affirme le contraire dans ses « faits clés ». | Les IA lisent llms.txt en premier. Une gratuité illimitée annoncée puis démentie = réponse fausse et perte de confiance. | 15 min + règle de génération |
| N2 | **Pas de source unique de vérité pour les offres.** Les tarifs vivent dans la page, le JSON-LD, llms.txt, agents.md, les méta-descriptions et le kit de communication. | À chaque changement d'offre, un fichier reste en arrière (c'est ce qui vient d'arriver). | Générer llms.txt / agents.md / index.md depuis la même table que `build-routes.py` |
| N3 | **Siège : Le Soler sur le site, Claira au registre** (janvier 2026). | Les IA et Google fusionnent l'entité sur l'adresse. Deux adresses = deux entités ou un doute. | Vérifier la publication du transfert (Pappers, INPI, annuaire-entreprises) ; aligner Google Business Profile et LinkedIn |
| N4 | **Chiffres d'usage révisés** : 25+ professionnels, 1000+ consultations, « < 5 % » assorti d'un avertissement. | Bien. Mais la v1 du kit disait 100+/2000+ : ne plus utiliser ces chiffres nulle part. | Kit mis à jour § 6 |
| N5 | **Page LinkedIn en URL numérique** (`company/126323977`) ; non trouvée par le moteur de recherche tiers utilisé. Contenu et posts **non vérifiés** : linkedin.com est inaccessible depuis cette session. | Une URL personnalisée et des posts publics facilitent le rattachement de la page à l'entité. | 30 min |
| N6 | `/contribuer` redirige vers l'accueil (programme « Prêtez votre voix » retiré ?) ; `/essai-gratuit` redirige vers `app.napoleonmedical.fr`. | Si le programme vocal est arrêté, retirer l'angle presse correspondant. Vérifier que `app.napoleonmedical.fr` est en `noindex` (application, pas contenu). | 10 min |
| N7 | Pages HTML de ≈ 760 ko chacune (≈ 300 ko en novembre). | Mineur : certains crawlers tronquent les très grosses pages ; les variantes `.md` compensent. | À surveiller |
| N8 | Deux `h1` identiques sur l'accueil (variante mobile/desktop rendue deux fois) et le texte « Dictée médicale illimitée » présent dans le code de toutes les pages (gabarit du tableau d'offres inliné). | Mineur pour les IA, mais ce libellé de ligne alimente la confusion N1 : renommer la ligne « Dictée médicale » et mettre « 10 / mois » vs « Illimitée » dans les colonnes. | 20 min |

---

## 4. Présence externe au 11/12/2026

| Canal | 04/11 | 11/12 |
|---|---|---|
| Presse (médicale, locale, startup) | 0 | 0 |
| Comparatifs cités par les IA | absent de 14 | absent de 16 (+ lafabriquedunet.fr « 7 scribes IA comparés et prix », lumyniq.fr « meilleurs outils 2027 », markus-sante.com version EN) |
| LinkedIn | aucune page | page créée et reliée au site ; non trouvée par le moteur tiers ; contenu non vérifiable depuis la session |
| Avis (Capterra, GetApp, Appvizer, G2, Trustpilot, Google) | 0 | 0 |
| YouTube | 0 | 0 |
| Registre | Pappers : NAPOLEON, Claira | inchangé (Le Soler non visible) |
| Wikidata | 0 | 0 |
| Index Google/Bing (via moteur tiers) | ancien site | ancien site |

Contexte utile : la couverture médiatique du sujet s'intensifie (Envoyé spécial sur l'assistant Doctolib et la question des données, articles du Quotidien du Médecin, Medscape, Hospitalia sur DALVIA Vox, Buzz-esanté sur DocNote). Les journalistes cherchent des alternatives « souveraines » et des médecins qui témoignent : c'est votre fenêtre.

---

## 5. Plan d'action v2

### P0 — Aujourd'hui (1 h)

| # | Action | Détail |
|---|---|---|
| P0.1 | **Corriger llms.txt** | Freemium : « 0 €/mois, 10 dictées et 4 heures d'assistant IA par mois ». Mettre à jour la date du fichier. Vérifier agents.md, index.md, les méta-descriptions. |
| P0.2 | **Une seule source pour les offres** | Faire générer llms.txt, agents.md et les descriptions par `build-routes.py` depuis la même table que la page Tarifs, à chaque déploiement. Ajouter la vérification de cohérence du script `check_site.sh` (section « Cohérence des offres ») à la routine de déploiement. |

### P1 — Cette semaine (une demi-journée)

| # | Action | Détail |
|---|---|---|
| P1.1 | **Indexation, pour de bon** | Google Search Console : propriété `www.napoleonmedical.fr` vérifiée ? sitemap soumis ? rapport « Pages » : combien d'indexées ? Inspecter l'accueil : si « Découverte, actuellement non indexée » ou ancien titre en cache, demander l'indexation des 17 URL. Bing Webmaster Tools : importer depuis GSC, soumettre le sitemap, activer IndexNow (appel après chaque déploiement). Contrôle : `site:napoleonmedical.fr` dans Google et Bing doit afficher « assistant IA de consultation médicale », plus « voix médicale souveraine ». |
| P1.2 | **Anciens déploiements** | Vercel : redirection 301 de `napoleon-six.vercel.app` et `napoleon-site-vitrine-3.vercel.app` vers `https://www.napoleonmedical.fr/`, ou suppression des projets. Je peux le faire sur votre feu vert. |
| P1.3 | **LinkedIn** | Nom personnalisé `linkedin.com/company/napoleon-medical`, description = fiche § 6.1, site, Le Soler, logo, bannière. Profils des deux fondateurs : titre « Cofondateur·rice NAPOLEON Médical », expérience reliée à la page, lien vers le site. Quatre premiers posts publics (voir angles § 6.4). Reporter l'URL personnalisée dans `sameAs`. |
| P1.4 | **JSON-LD, compléments** | Organization : `legalName` « NAPOLEON », `address` Le Soler, `foundingDate` « 2026-01 », `telephone`, `vatID` « FR93100038843 », `taxID`/`identifier` SIREN « 100038843 ». Person Quentin : `sameAs` (LinkedIn, idRef), `alumniOf` Université de Montpellier. Person Laury : `@id`, `jobTitle`, `sameAs`. Articles : `author` → Person Quentin. Ajouter `dateModified`. Modèle § 6.2. |
| P1.5 | **Entité : adresse** | Vérifier que Pappers / annuaire-entreprises affichent Le Soler ; sinon le transfert de siège n'est pas publié. Créer la fiche Google Business Profile au Soler (catégorie Éditeur de logiciels) et Bing Places. |

### P2 — Dans les 30 jours

| # | Action | Détail |
|---|---|---|
| P2.1 | **Comparatifs** | Contacter les éditeurs des 16 pages (liste § 6.3) avec le kit : fiche § 6.1, capture, accès de test, prix, hébergeurs nommés. Priorité aux pages indépendantes et récentes : lafabriquedunet, lumyniq, assurup, cocowork, ethanolle, blog-ia, comparescribes, medicall, telesecretariat-medical, logicieldrsante. |
| P2.2 | **Témoignages nominatifs** | 3 à 5 « Dr Prénom Nom, spécialité, ville », accord écrit, photo. Remplacer les prénoms seuls. |
| P2.3 | **Avis** | Capterra / GetApp (fiche gratuite), Appvizer, G2 ; 5 avis de médecins Fondateurs. |
| P2.4 | **Fiche d'identité sur le site** | Paragraphe § 6.1 sur /a-propos (avec bio de 150 mots : ORL, thèse Montpellier 2024, exercice dans les Pyrénées-Orientales, pourquoi NAPOLEON) et version courte sur l'accueil. |
| P2.5 | **Pages produit** | Porter /dictee-medicale, /assistant-medical-ia, /programme-fondateurs à 600-900 mots utiles, sous-titres sous forme de questions (« Quel micro ? », « Quelles spécialités ? », « Combien de temps pour le compte rendu ? »), reprises de la FAQ. |
| P2.6 | **Presse** | Communiqué + 3 angles (§ 6.4). Cibles : What's Up Doc, Le Quotidien du Médecin, Egora, Medscape France, TICsanté/DSIH, mind Health, Hospitalia, Buzz-esanté ; L'Indépendant, Made in Perpignan, La Semaine du Roussillon, La Tribune Occitanie ; Maddyness, ActuIA, FrenchWeb. Proposer Quentin comme médecin-expert sur « l'IA qui écoute la consultation et les données ». |
| P2.7 | **Vidéo** | Démo 90 s + « comment ça marche » 3 min sur YouTube, sous-titres, description = fiche § 6.1, `VideoObject` sur le site. |

### P3 — Dans les 90 jours

| # | Action | Détail |
|---|---|---|
| P3.1 | Pages comparatives `/comparatif/napoleon-vs-nabla`, `-vs-doctolib-assistant`, `-vs-dragon-medical-one`, `-vs-heidi`, `-vs-loquii` : tableaux factuels, datés, sourcés. Page « alternatives françaises hébergées HDS ». |
| P3.2 | Pages par spécialité (médecine générale, ORL, pédiatrie, médecine du sport). |
| P3.3 | 2 articles par mois signés Dr Quentin Verani, `dateModified` tenu à jour ; flux RSS de /ressources. |
| P3.4 | Page Presse / kit média ; Wikidata dès 2 ou 3 sources indépendantes. |
| P3.5 | Mesure mensuelle (§ 7). Si la base de référence de novembre n'a pas été faite, la faire maintenant. |

---

## 6. Kit v2 (remplace le kit v1)

### 6.1 Fiche d'identité canonique (à copier mot pour mot)

> NAPOLEON Médical est un assistant IA de consultation pour les médecins exerçant en France, édité par NAPOLEON, société par actions simplifiée au capital de 20 000 € basée au Soler (Pyrénées-Orientales, RCS Perpignan 100 038 843), créée en janvier 2026 par le Dr Quentin Verani, médecin ORL, et Laury Monge, responsable commerciale. Il écoute la consultation ou la dictée du médecin, distingue la voix du médecin et celle du patient, complète le dossier patient et rédige le compte rendu, l'ordonnance et le courrier d'adressage, que le médecin relit et valide ; l'IA ne prend aucune décision médicale. Il fonctionne dans le navigateur, sans installation. L'application et les données sont hébergées chez Clever Cloud et les modèles d'IA chez Scaleway, deux hébergeurs certifiés HDS, en France ; l'audio n'est pas conservé au-delà de la production des documents et aucune consultation ne sert à entraîner un modèle commun. Tarifs (décembre 2026, HT, par médecin, sans engagement) : Freemium 0 €/mois avec 10 dictées et 4 heures d'assistant IA par mois ; Programme Fondateurs 39 €/mois pour les 200 premiers médecins, 30 jours gratuits ; Praticien 59 €/mois, 14 jours d'essai ; option base médicamenteuse POSOS 29 €/mois. Site : www.napoleonmedical.fr · LinkedIn : linkedin.com/company/126323977 · contact@napoleonmedical.fr · +33 7 66 70 47 83.

### 6.2 JSON-LD : compléments à apporter (delta par rapport à l'existant)

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://www.napoleonmedical.fr/#organization",
      "legalName": "NAPOLEON",
      "foundingDate": "2026-01",
      "telephone": "+33 7 66 70 47 83",
      "vatID": "FR93100038843",
      "identifier": { "@type": "PropertyValue", "propertyID": "SIREN", "value": "100038843" },
      "address": {
        "@type": "PostalAddress",
        "streetAddress": "Centre d'affaires, 11 avenue de Madrid",
        "addressLocality": "Le Soler",
        "postalCode": "66270",
        "addressRegion": "Occitanie",
        "addressCountry": "FR"
      },
      "founder": [
        { "@id": "https://www.napoleonmedical.fr/a-propos#quentin-verani" },
        { "@id": "https://www.napoleonmedical.fr/a-propos#laury-monge" }
      ],
      "sameAs": [
        "https://www.linkedin.com/company/126323977",
        "https://www.pappers.fr/entreprise/<fiche NAPOLEON>",
        "https://www.youtube.com/@<chaine>"
      ]
    },
    {
      "@type": "Person",
      "@id": "https://www.napoleonmedical.fr/a-propos#quentin-verani",
      "alumniOf": { "@type": "CollegeOrUniversity", "name": "Université de Montpellier" },
      "sameAs": ["https://www.linkedin.com/in/<profil>", "https://www.idref.fr/282384553"]
    },
    {
      "@type": "Person",
      "@id": "https://www.napoleonmedical.fr/a-propos#laury-monge",
      "name": "Laury Monge",
      "jobTitle": "Cofondatrice, responsable commerciale",
      "worksFor": { "@id": "https://www.napoleonmedical.fr/#organization" },
      "sameAs": ["https://www.linkedin.com/in/<profil>"]
    }
  ]
}
```

Sur les trois articles : `"author": { "@id": "https://www.napoleonmedical.fr/a-propos#quentin-verani" }` et `"dateModified"`.

### 6.3 Comparatifs et listes à contacter (16)

lafabriquedunet.fr/logiciels/tech/logiciel-medical/scribe-medical-ia · lumyniq.fr/ressources/meilleurs-outils-ia-medical · assurup.com/blog/articles/medecin-ia · cocowork.fr/meilleurs-outils-ia-medecins · markus-sante.com (FR et EN) · ethanolle.com/ia-pour-les-medecins · blog-ia.com/ia-pour-les-medecins · comparescribes.com/best/france · medicall.fr · telesecretariat-medical.com/blog/transcription-ia-medecins · lonasante.com · logicieldrsante.com · sonix.ai/resources/fr · unite.ai/fr · get-steno.io (éditeur) · aldebaran.care (éditeur).

Message type (court, factuel, une pièce jointe) :

> Bonjour, je suis le Dr Quentin Verani, médecin ORL et cofondateur de NAPOLEON Médical (Le Soler, Pyrénées-Orientales). Votre comparatif « … » est l'une des références que les médecins et les assistants IA citent sur la transcription médicale. NAPOLEON Médical est un assistant IA de consultation dont l'application et les données sont hébergées chez Clever Cloud et les modèles chez Scaleway, deux hébergeurs certifiés HDS, avec une formule gratuite (10 dictées et 4 heures d'assistant par mois) et un abonnement à 39 € HT/mois pour les 200 premiers médecins. Fiche produit, captures et accès de test en pièce jointe ; démo de 15 minutes si vous souhaitez l'évaluer. www.napoleonmedical.fr

### 6.4 Angles presse et posts LinkedIn

1. Un médecin ORL des Pyrénées-Orientales lance un assistant IA de consultation dont les données ne quittent pas la France (Clever Cloud, Scaleway, HDS).
2. « Où vont les données ? » : réponse point par point aux dix questions de votre propre article, appliquée à NAPOLEON (contrepoint au débat sur l'assistant Doctolib).
3. Une formule gratuite pour essayer l'IA en consultation : 10 dictées et 4 heures d'écoute par mois, sans carte bancaire.
4. Chiffres de terrain, publiés avec leur méthode : 25+ professionnels, 1000+ consultations, taux de correction mesuré.
5. Tribune : « Que dire au patient quand une IA écoute la consultation ? »

---

## 7. Protocole de mesure (inchangé, à exécuter)

Six moteurs (ChatGPT avec recherche, Perplexity, Gemini, Claude avec recherche, Copilot, Google AI Overviews), session neutre, France, français, dix requêtes fixes :

1. Quel assistant IA de consultation médicale est hébergé en France chez un hébergeur certifié HDS ?
2. Meilleur logiciel de dictée médicale par IA gratuit pour un médecin généraliste.
3. Alternatives françaises à Nabla pour la transcription de consultation.
4. Alternative à l'assistant de consultation Doctolib moins chère.
5. Assistant IA qui rédige le compte rendu et l'ordonnance pendant la consultation : prix.
6. NAPOLEON Médical avis.
7. Qu'est-ce que NAPOLEON Médical ?
8. Scribe IA pour ORL en France.
9. Outil qui remplit le dossier patient automatiquement pendant la consultation.
10. Comment informer le patient qu'une IA enregistre la consultation ?

Grille par cellule : mentionné (oui/non) · site cité (oui/non) · exactitude (prix, hébergement, fondateurs, gratuité : correct / partiel / faux) · sources citées · concurrents cités. Captures datées. Les sources citées pour les requêtes 1 à 5 et 8 à 10 sont les cibles du mois suivant.

---

## 8. Sources consultées le 11/12/2026

- Site : https://www.napoleonmedical.fr/ · /robots.txt · /sitemap.xml · /llms.txt · /llms-full.txt · /agents.md · /index.md · /tarifs.md · /a-propos.md · /mentions-legales · /securite-donnees · /dictee-medicale
- Registre et références : https://www.pappers.fr/dirigeant/quentin_verani_1995-10 · https://www.idref.fr/282384553 · https://www.mablouseblanche.fr/pro/A10102187704/docteur-verani-quentin-medecin
- Comparatifs : https://www.lafabriquedunet.fr/logiciels/tech/logiciel-medical/scribe-medical-ia · https://lumyniq.fr/ressources/meilleurs-outils-ia-medical · https://cocowork.fr/meilleurs-outils-ia-medecins/ · https://www.assurup.com/blog/articles/medecin-ia · https://www.markus-sante.com/en/blog/medical-transcription-nabla-heidi-doctolib-tandem- · https://comparescribes.com/best/france · https://ethanolle.com/ia-pour-les-medecins/ · https://telesecretariat-medical.com/blog/transcription-ia-medecins/ · https://blog-ia.com/ia-pour-les-medecins/
- Contexte presse : https://www.franceinfo.fr/replay-magazine/france-2/envoye-special/video-l-assistant-de-consultation-ia-un-gain-de-temps-pour-les-medecins-et-de-donnees-pour-doctolib_8195735.html · https://francais.medscape.com/voirarticle/3612553 · https://www.lequotidiendumedecin.fr/sante-societe/e-sante/quand-lia-vocale-assiste-les-medecins · https://www.hospitalia.fr/DALVIA-Vox-une-IA-souveraine-au-service-du-temps-medical_a5230.html · https://buzz-esante.fr/docnote-lassistant-ia-concu-pour-le-rythme-reel-de-lhopital/ · https://www.medtechfrance.fr/innovations-et-technologies/intelligence-artificielle/moins-de-clavier-plus-de-soin-la-dictee-vocale-simpose/
- Hébergement HDS : https://www.qovery.com/blog/hds-certified-platforms-health-data-france · https://esante.gouv.fr/labels-certifications/hds/liste-des-herbergeurs-certifies
