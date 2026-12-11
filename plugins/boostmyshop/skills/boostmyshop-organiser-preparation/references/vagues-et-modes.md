# Vagues, modes et bacs

Suivre les [parcours par action](parcours-actions.md) avant tout geste : appeler le préparateur sans effet
pour une action construite, puis suivre sa réponse actuelle.

Lire pour choisir une création, expliquer l'automatisme ou modifier la méthode de picking.

## Trois modes de création, trois déclencheurs

| Mode | Sélection et contexte | Déclenchement et effets |
|---|---|---|
| Automatique planifié | Règles de vague automatique actives, par priorité croissante, pour les entrepôts du site de l'intégration système. | Le flux `AUTOMATIC_BATCH` suit son planning et les heures UTC des règles. Les préparations sont au nom de l'utilisateur système. |
| Assistant de vague (Batch helper) | Mêmes règles actives, conditions et seuils pour l'entrepôt choisi. | Execute ou Execute all rules crée des vagues immédiatement, indépendamment de l'activation du flux et du filtre horaire des règles. Les préparations sont au nom de l'utilisateur connecté. |
| Action de masse | sélection explicite, contexte persistant de l'utilisateur, aucune règle | Create a new batch ou Add to existing batch depuis **In Stock ou Partial** ; réservations et appartenance à vérifier |

Une règle définit conditions et découpage ; une vague est le regroupement produit.
Les règles peuvent être actives tandis que la tâche est arrêtée. Le bouton du
Batch helper peut alors créer des vagues. Le nombre de règles ne donne pas le
nombre de vagues : seuil de commandes disponibles et plafond par vague diffèrent.
Une règle sans action de création ne produit pas nécessairement de vague.

Le Run now de `AUTOMATIC_BATCH` est encore un autre déclencheur : il contourne la
planification du feed, mais garde le filtre horaire des règles. Votre assistant IA
ne le lance pas. Ne pas le remplacer par une relance de flux.

`myf_get_automation_rules` (`kind: waves`) et `myf_get_warehouse_workload` lisent
ce qu'ils exposent de la planification et des passages. Ils ne prouvent pas la
prise actuelle de chaque règle si ses conditions sont non lues.

Pour exécuter une règle existante, indiquer Sales > Order preparation > Batch helper > [règle].
Après le geste manuel, relire les vagues et leurs références restant à expédier avec `myf_find_waves`. Pour la liste complète, contrôler Sales > Order preparation > [vague]. Sinon, dire « liste complète non relue ».

## Création native par action de masse

- Le préparateur reçoit l'entrepôt explicitement ; la mutation native utilise le
  contexte courant de préparation de l'utilisateur. Son changement persiste et doit
  être annoncé dans l'aperçu. Un contexte modifié entre aperçu et confirmation exige
  un nouvel aperçu et un nouveau oui.
- Les défauts natifs sont une vague nouvelle, type `all`, libellé horodaté,
  priorité 2, responsable de vague non affecté, méthode globale ou valeur par défaut.
  Ce sont des défauts, pas des valeurs lues sur le compte.
- Les préparations reçoivent l'utilisateur authentifié, qui peut différer de
  l'opérateur choisi sur le banc. Aucune imprimante n'est passée à cette création.
- La route native n'accepte ni nom personnalisé ni tri. Le schéma du préparateur
  expose `label`, mais ne pas promettre que la création native l'a appliqué :
  relire puis préparer `myf_prepare_wave` (`action: adjust`) pour renommer si nécessaire.
- Une commande déjà en préparation ou sans quantité réservée peut être ignorée.
  Le retour ne donne aucun id de vague. Ne pas prendre la dernière vague par date
  comme preuve : confronter numéro, entrepôt et appartenances de toute la sélection.
- Pour une commande Partial, montrer ce qui est réservé et ce qui reste ; un ajout
  possible ne vaut pas autorisation de packing partiel ni expédition complète.
- Une vague existante doit appartenir au même entrepôt. Si son libellé n'a été trouvé
  que dans une page partielle, demander son numéro avant l'action.

## Plan local de votre assistant IA

`myf_plan_picking_waves` travaille sur En stock ; ce n'est ni le Batch helper de
myF ni une règle. Le plan expire après 15 minutes. Lire sa couverture de file.
Pour créer : `plan_token` + `wave_ref` d’un plan valide OU `references` exactes + `warehouse`.
Le serveur résout les références du plan ; elles ne sont pas obligatoires en plus du jeton.
Un plan absent, expiré ou ambigu exige de le refaire ou de donner le relais myF.

| Stratégie | Usage |
|---|---|
| `auto` | groupes calculés selon les lignes disponibles |
| `single_unit_by_sku` | une unité, même article |
| `single_sku_by_sku` | même article, quantités quelconques |
| `single_unit_mixed` | une unité, articles mélangés |
| `multi_line` | commandes à plusieurs lignes |
| `by_carrier` / `by_channel` | mode de livraison / canal |
| `by_zone` | préfixe d'emplacement ; ne pas inventer de zone en stockage chaotique |
| `by_size` | taille de commande |

La taille d'une proposition ne lève pas la limite d'écriture : 50 commandes
retenues, lignes et effets entièrement affichés. Réduire un groupe trop large et montrer
la sélection retenue ; ne pas le découper silencieusement en engagements successifs.

## Responsable, opérateur, chariot et bac

- `myf_prepare_wave` (`action: adjust`, `operator`) change le responsable de vague.
  Il ne choisit pas l'opérateur courant du banc.
- `myf_prepare_preparation` (`action: set_operator`, `operator`) et
  `action: set_warehouse`, `warehouse` changent ce contexte : aperçu, nouveau oui citant sa référence et confirmation de la classe renvoyée.
  Ne pas les lancer pour rendre une lecture possible.
- Les vagues sont partagées ; le banc standard dépend de l'opérateur courant.
  Deux personnes peuvent travailler sur une vague sans se remplacer comme opérateur.
- Pour organiser le picking par bac : lire mode de préparation, méthode et réglages
  de l'entrepôt avant un changement. Méthodes proposées dans les filtres :
  - Default method -, Batch picking, Cluster picking, Barcoded tote picking.
  Le préparateur attend `picking_method`: default/batch/cluster/barcoded_tote/per_order ;
  `priority`: low/medium/high. Aucun ancien code numérique à envoyer.
- Un chariot de vague n'est ni un bac associé à une préparation ni un emplacement
  de rayon. L'affectation du chariot (`assign_cart` / `remove_cart`) est reportée.
  Écran : Web mobile > préparation > vague > chariot ; sous-écran à vérifier.
- Un bac de préparation identifié utilise `myf_prepare_preparation`
  (`action: assign_bin`, `ids` = préparations lues, `bin`), ou `action: remove_bin`.
  Ces actions exigent leur propre aperçu, un nouveau oui citant sa référence et une relecture. Ne pas substituer
  un numéro de chariot à un identifiant de bac.

## États, documents et clôture

`myf_find_waves` : `new` = nouvelles, `active` = actives, `complete` = terminées,
`all` = tous statuts. L'écran All batches ne montre que les terminées.
Progress est la part expédiée. Les quantités non prélevées ne se déduisent pas du
reste à expédier ; confirmer le picking d'une vague ne prouve pas chaque ligne prélevée.

Pour produire la liste de prélèvement, indiquer Sales > Order preparation > Active batches > [vague] >
Print picking list. Après le geste manuel, relire le statut de la vague avec `myf_find_waves`.
Vérifier le PDF à l’écran myF ou à partir du fichier fourni par l’utilisateur. Si le document reste inaccessible,
indiquer « document non lu ». Vérifier séparément l’impression physique et les étiquettes. En stockage chaotique,
vérifier si une mission manque.

La clôture retire les préparations autres que picked/shipped, **dont packed**,
puis recalcule ; elle ne force pas toujours complete. Une autre interface myF
peut différer : ne pas transposer ses effets. Suppression : refus possible pour
une vague en cours ou des préparations expédiées ; laisser myF décider. Aucun de
ces gestes ne vaut annulation de facture, expédition ou étiquette transporteur.

## Écrans à vérifier

Les chemins fins du détail de vague, du Batch helper, de l'éditeur de règles,
de Schedule, du banc et des réglages restent à vérifier dans myF.
Ne jamais dire « j'ai vérifié vos réglages » à partir de ces seules références.
