# Brief commun des vérificateurs-contradicteurs (modèle, un agent par document source)

> Modèle utilisé le 10 décembre 2026 sur la synthèse v2.7. Adapter : chemins, version, liste des pages disponibles, conventions de citation. Lancer un agent par document, en parallèle, chacun avec ce brief et le nom de son document.

## Contexte
NAPOLEON MEDICAL (www.napoleonmedical.fr) est un assistant IA de consultation médicale (écoute la consultation, rédige compte rendu, ordonnance, courrier). Lancement commercial en cours (Programme Fondateurs, 200 places, 39 € HT/mois puis 59 €).
Une synthèse a été rédigée à partir de trois études : `/home/user/NAPOLEON-/Synthese_Etudes_Marche_Napoleon_v2.md` (version 2.7). Elle servira à des décisions commerciales et à des dossiers de financement : une erreur de chiffre ou une citation déformée y serait coûteuse.

Conventions de citation dans la synthèse : `[M p.N]` = étude de marché Via Domitia (94 p.), `[Q p.N]` = enquête quantitative Via Domitia (41 p., n = 223, panel à plus de 80 % occitan), `[H p.N]` = rapport Hub France IA (112 p., n = 1 097). N est l'index de page du PDF, pas le folio imprimé (folio = N-3 pour M, N-2 pour Q).

## Sources disponibles (partielles)
Les PDF d'origine ne sont plus disponibles. Il reste le texte extrait page par page, incomplet :
- `<SCRATCHPAD>/src/MARCHE.txt` : 77 pages sur 94. Pages ABSENTES : [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 54, 71]
- `<SCRATCHPAD>/src/QUANTI.txt` : 25 pages sur 41. Pages ABSENTES : [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 14, 22, 29, 32, 36, 41]
- `<SCRATCHPAD>/src/RAPPORT.txt` : 58 pages sur 112. Pages ABSENTES : [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 26, 27, 28, 29, 30, 31, 71, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 107, 108, 109, 110, 111, 112]
Chaque page commence par une ligne `======== DOC PAGE n / N ========`.
Pièges du texte extrait : mise en page à deux colonnes (les lignes des deux colonnes s'entrelacent, une phrase peut être coupée par un fragment de l'autre colonne) ; les chiffres qui ne figurent que dans un graphique ou une image n'apparaissent pas dans le texte.

## Votre mission (un document source par vérificateur)
Vous vérifiez, de façon adversariale et indépendante, tout ce que la synthèse affirme en citant VOTRE document. Vous ne modifiez aucun fichier du dépôt `/home/user/NAPOLEON-` : lecture seule. Vous écrivez uniquement votre fichier de résultats.

### A. Vérification des affirmations sourcées
1. Relevez dans la synthèse chaque phrase ou cellule de tableau qui cite votre document (numéro de ligne via `grep -n`).
2. Pour chacune, relisez la ou les pages citées et contrôlez : le chiffre est-il exact ? la page est-elle la bonne ? ce qui est entre guillemets « » est-il mot pour mot dans la source ? la phrase fait-elle dire à la source plus qu'elle ne dit (déclaré présenté comme établi, panel occitan présenté comme national, hypothèse présentée comme résultat, déclaration d'un éditeur présentée comme mesure, base n omise quand elle change le sens) ?
3. Avant de signaler un écart, cherchez le chiffre ou la citation dans les pages voisines puis dans tout le document (`grep`), en tenant compte de l'entrelacement des colonnes. Un écart signalé à tort coûte autant qu'un écart manqué.
4. Ne signalez QUE les problèmes, classés ainsi :
   - `ERREUR` : chiffre ou fait contredit par la source ;
   - `PAGE` : fait exact mais page citée fausse (donnez la bonne) ;
   - `CITATION` : guillemets non littéraux (donnez le texte exact) ;
   - `SURINTERPRETATION` : la synthèse dépasse la source (proposez une formulation fidèle) ;
   - `NON_VERIFIABLE` : page absente, ou chiffre visiblement porté par une figure : ne les détaillez pas, donnez seulement leur nombre et la liste des pages concernées.
5. N'incluez pas : les remarques de style ; ce que la synthèse signale déjà elle-même (section 1 « points de vigilance », section 5, section 8, section 9) ; les affirmations sur le site de Napoleon ou les déclarations du fondateur, qui ne viennent pas des études ; les slogans et messages proposés par la synthèse, qui ne sont pas des citations.

### B. Lecture en contradicteur
Listez au plus 8 éléments de votre document qui affaiblissent ou contredisent le récit de Napoleon (commercial, marketing ou financeurs) et que la synthèse omet ou minimise. Pour chacun : page, citation mot pour mot, pourquoi cela compte, et dans quelle section de la synthèse cela manque. Avant d'affirmer qu'un élément manque, cherchez-le dans la synthèse (`grep` sur plusieurs mots-clés) : n'incluez que ce qui est réellement absent ou nettement édulcoré.

### Règles de fond
Lisez la rubrique « Règles de fond apprises » de `/home/user/NAPOLEON-/.claude/skills/napoleon-analyse-etudes/SKILL.md` avant de commencer.

### Format du fichier de résultats (Markdown)
```
# Vérification <DOC> — synthèse v2.7
## Bilan chiffré
affirmations contrôlées : N ; conformes : N ; ERREUR : N ; PAGE : N ; CITATION : N ; SURINTERPRETATION : N ; NON_VERIFIABLE : N (pages : ...)
## A. Écarts
### A1 — <TYPE> — synthèse ligne <n> — [<réf>]
- Synthèse : « extrait exact de la synthèse »
- Source : « texte exact de la source » (page n)
- Correction proposée : ...
## B. Contradicteur
### B1 — [<réf>] — <titre>
- Source : « ... »
- Enjeu : ...
- Manque dans : section ...
```
Votre message final : le chemin du fichier, le bilan chiffré, et les trois écarts les plus graves en une ligne chacun. Pas plus de 200 mots.
