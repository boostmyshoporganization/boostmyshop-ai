---
name: boostmyshop-organiser-preparation
description: >-
  Organise la préparation et les vagues avec le serveur MCP Boostmyshop : charge par onglet
  et entrepôt, commandes prêtes, urgences, regroupements par article ou transporteur, picking par bac,
  affectation, ajustement, retrait et clôture de vague. Répond à « organise la prépa », « combien par onglet »,
  « quelles vagues lancer », « lots de vingt », « reste à prélever », « les vagues automatiques ont tourné ? »,
  « plan today's picking », « create batches » et aux demandes de listes de prélèvement. Distingue règles
  automatiques, Batch helper et création de masse.
  Pas pour une commande nommée introuvable ou bloquée (boostmyshop-diagnostiquer-commande), les produits
  manquants et besoins de réappro (boostmyshop-traiter-ruptures), un bilan global du matin
  (boostmyshop-point-du-jour), une synchro de canal (boostmyshop-reparer-synchro), ni une traduction seule.
metadata:
  version: "1.1.2"
---

# Organiser la préparation et les vagues

But : donner la charge vérifiée, proposer des vagues adaptées et réaliser les engagements approuvés.
Votre assistant IA lit et prépare les aperçus sans demander d'autorisation. Chaque écriture attend un nouveau « oui » qui cite la référence de l’aperçu.

Relayer tout aperçu en [trois lignes au plus](references/ecritures.md#apercu-trois-lignes) ; la réponse du préparateur fait foi, aucune exécution promise.

## Avant de commencer

- Utiliser l'entrepôt demandé ; sinon nommer ceux effectivement lus. Une sélection ambiguë doit être précisée.
- Si le mode de préparation manque, lire `myf_get_account_overview` ; ne jamais activer le mode vagues à sa place.
- Pour une demande ciblée, aller directement à l'étape utile. Aucun changement de contexte pour une lecture.
- Chiffres myF lus tels quels, en unités, avec heure et fuseau. Répéter « au moins N » ou « lus N sur M »
  sur chaque chiffre partiel ; ce qui n'est pas lu ne vaut pas zéro. Aucun total reconstitué entre onglets.
- La réponse actuelle du préparateur décide de la disponibilité d’une action construite ; consulter les [actions et replis](references/actions-et-replis.md).

Avant toute action, suivre les [parcours par action](references/parcours-actions.md), puis l’[autorité du préparateur](references/outils.md#autorite-preparateur) et les
[règles après confirmation](references/ecritures.md#recu-apres-envoi) : incident annoncé d’abord, aucun rejeu.

## Étape 1 : lire la charge par onglet

`myf_get_warehouse_workload` (`warehouse`, `group_by: carrier` ou `store` selon la demande).
- Lire séparément En stock (In Stock), Partielles (Partial), Épuisées (Backorder), Bloquées (On hold),
  le poste En cours (In progress), les vagues nouvelles et actives et les informations non lues.
- Dire : entrepôt, heure, chaque onglet et sa limite de lecture. Un onglet n'est pas un statut commercial.
- En stock : tout le reste est réservé dans cet entrepôt ; Partielles : une partie seulement ; Épuisées :
  rien de réservé ; Bloquées dépend du mapping du compte. Ne pas dire « tout est expédiable » en les additionnant.
- Les lignes déjà expédiées encore sur le poste ne sont pas du travail restant.

## Étape 2 : repérer les commandes à préparer d'abord

`myf_find_orders_at_risk` (`warehouse`, `horizon: today` ; `cutoff`, `sla_days` seulement si connus).
- Lire les références, réservations, dates et hypothèses de risque. Dire la coupure et le délai utilisés ;
  une arrivée fournisseur prévue n'est pas une promesse de départ ni de livraison.
- Commandes prêtes à grouper : étape 3. Produits manquants : `boostmyshop-traiter-ruptures`.
- Pour Bloquées : `myf_read_orders` (`view: search`, `preparation_queue: onhold`, `warehouse`) puis
  `view: detail`, `reference` pour une commande précise ; pas de filtre En stock inventé dans cet outil.
- Marquer les urgences si demandé : `myf_prepare_order` (`action: tag_add`, `ids` ou `references`, `tag`) → aperçu,
  nouveau oui citant la référence de l’aperçu et confirmation de la classe renvoyée. Dans `myf_read_orders` (`view: search`, `references` exactes), lire `tags_untrusted`. Si le champ manque, dire « tags non relus » et donner Sales > Orders > [commande] > Tags.

## Étape 3 : planifier les vagues et choisir le mode

`myf_plan_picking_waves` (`warehouse`, `strategy`, filtres `carriers`, `channels`, `older_than_hours` utiles).
- Lire propositions, références, quantités et couverture de la file. Dire « propositions calculées », rien de créé.
- Même article : `single_sku_by_sku` ; une unité par article : `single_unit_by_sku` ; transporteur : `by_carrier`.
  Pour vingt commandes par vague, `max_orders_per_wave: 20`. Garder au plus 50 commandes par vague proposée.
- `myf_get_automation_rules` (`kind: waves`) lit horaires et derniers passages ; conditions non exposées = non lues.

| Mode | Ce qu'il fait | Suite |
|---|---|---|
| Règles + tâche `AUTOMATIC_BATCH` | exécution planifiée, heures UTC des règles et site de l'intégration | lire le planning ; ne pas l'activer |
| Assistant de vague (Batch helper) | exécute maintenant les règles actives sur l'entrepôt, même tâche arrêtée | Sales > Order preparation > Batch helper > [règle], puis relire les vagues (étape 4) |
| Action de masse | sélection dans En stock **ou Partielles**, sans règle | création ou ajout dans myF, étape 4 |

Le bouton du Batch helper n'active pas la tâche et ne consulte pas le filtre horaire des règles.
Il crée réellement ; cinq règles ne signifient pas cinq vagues. Détails et niveaux de preuve : [modes](references/vagues-et-modes.md).

## Étape 4 : créer les vagues ou ajouter les commandes dans myF

[Créer une vague](references/parcours-actions.md#prepare-wave-create) ou [y ajouter des commandes](references/parcours-actions.md#prepare-wave-add-orders) est à faire dans myF.
- Donner le plan prêt à appliquer (dépôt, références, unités, exclusions, mode), puis l’écran. Vérifier le dépôt courant. Après le geste, relire la vague et les références
  restant à expédier. Vérifier la liste complète sur l’écran de la vague, ou dire « appartenance non relue ».
- Pour exécuter une règle existante, indiquer Sales > Order preparation > Batch helper > [règle], puis relire les vagues avec `myf_find_waves` après le geste manuel.
  Ne pas activer AUTOMATIC_BATCH ni modifier son planning. Accord et relecture distincts du planificateur local.
- Pour un résultat incertain, relire la vague et les commandes exposées. Pour les autres appartenances, contrôler Sales > Order preparation > [vague] ou les signaler non relues. Éviter une seconde création.

## Étape 5 : ajuster la vague ou suivre le picking

`myf_find_waves` (`wave` = numéro lu, `warehouse`) : identité et champs actuels.
- Appeler `myf_prepare_wave` pour `adjust`, `remove_orders` ou `confirm_picking` selon le besoin ;
  champs modifiés seulement, préparations appartenant à la vague et constat de picking si concerné.
- L’aperçu décrit effets, exclusions et réversibilité ; `priority` low/medium/high, `picking_method`
  default/batch/cluster/barcoded_tote/per_order.
- Pour la liste de prélèvement, indiquer Sales > Order preparation > Active batches > [vague] > Print picking list.
  Relire le statut avec `myf_find_waves`. Vérifier le PDF à l’écran ou dans le fichier fourni, sinon dire « document non lu ».
- Mission : `myf_prepare_picking_mission` pour le `scan` d’une mission identifiée ; scan additif et physique.
  Poste : `myf_prepare_preparation` pour retirer, prélever ou corriger une préparation et gérer son bac, distinct du chariot de vague.
- **[À faire dans myF](references/parcours-actions.md#a-faire-dans-myf)** : créer une mission, ajouter une commande au poste, changer l’opérateur, le dépôt courant ou l’emplacement de packing.
- Pour chaque appel, lire la réponse actuelle : refus → raison serveur puis écran des [parcours](references/parcours-actions.md) ;
  jeton admissible → aperçu, nouveau oui citant sa référence, confirmation de sa classe puis relecture du même objet et du stock si physique.

## Étape 6 : clôture et purge

Appeler `myf_prepare_wave` (`action: close` ou `delete`, `ids`) pour la vague identifiée et le geste demandé.
Refus/indisponibilité : raison serveur puis [vague] > Close / Delete. Sinon montrer les préparations affectées,
attendre le nouveau oui citant la référence de l’aperçu et confirmer la classe renvoyée. Relire le statut de la vague et vérifier les retraits attestés dans le
reçu ou dans Sales > Order preparation > [vague]. Sinon, dire « commandes sorties non relues ».
Pour la purge, indiquer Sales > Order preparation > In progress > Flush shipped orders. Si le serveur a refusé,
relayer son motif. Après le geste manuel, contrôler les lignes purgées dans In progress. Sinon, dire « lignes purgées non relues ».
Ship all, emballage et étiquettes : écran myF seulement, sans préparateur ni aperçu promis.

## Validations et refus

Un oui par engagement, jamais par ligne ; traiter un aperçu à la fois.
Suivre [l’accord d’écriture](references/ecritures.md#accord-ecriture) et recopier `preview_ref`, `confirmation_token` et `action_summary`. Jeton à usage unique, 10 minutes, plan local 15 minutes.
Lire objets, quantités, conséquences et réversibilité ; relayer seulement les trois lignes utiles. Toute divergence exige nouvel aperçu et nouveau oui.
Connexion en lecture seule, droit myF manquant, action désactivée, rien à changer : expliquer la raison et donner
le plan et son écran selon les [replis](references/actions-et-replis.md). Résultat inconnu : relire, aucun nouvel essai.

Écart outil/écran non expliqué ou besoin non couvert : après la réponse, suivre « Signaler » dans `boostmyshop-guide` ; une seule proposition par sujet.

## Réponse attendue

« À [heure, fuseau], [entrepôt] : En stock [N], Partielles [N], Épuisées [N], Bloquées [N]. »
Puis tableau : priorité | commandes/références | vague proposée ou numéro lu | motif | suite.
Exemple de forme, à remplir avec les seules lectures : « Je propose [groupe] par transporteur ; rien n'est créé.
Le plan retient [références] pour [entrepôt]. Créez la vague dans Expédier > Préparation de commande > Créer une nouvelle vague ; je relirai ensuite son contenu. »
Si le serveur refuse : donner séparément sa raison et l’écran myF, sans demander de validation.
Finir par actions vérifiées / à approuver / à faire dans myF et les données non lues. Masquer les noms d'outils.

## Ce qu'il ne faut pas faire

- Estimer En stock depuis un statut : les files suivent réservations et mapping, qui peuvent varier.
- Appeler `all` « Toutes les vagues » : l'écran All batches ne montre que les terminées ; l'outil lit tous statuts.
- Dire « prélevé à X % » : Progress mesure la part expédiée, pas le prélèvement.
- Rejouer une création sans id : des commandes peuvent déjà être ajoutées et une seconde vague serait créée.
- Utiliser une purge pour expédier : elle retire du poste, parfois des emballées selon réglage, sans expédition.

En cas d'écart écran/chiffre, lire les [pièges](references/pieges-preparation.md).
