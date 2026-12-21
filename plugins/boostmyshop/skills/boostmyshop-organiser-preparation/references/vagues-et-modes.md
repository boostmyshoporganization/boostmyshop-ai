# Vagues, modes et bacs

Suivre les [parcours par action](parcours-actions.md) avant tout geste : appeler le préparateur sans effet
pour une action construite, puis suivre sa réponse actuelle. Créer ou compléter une vague se fait dans myF.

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

- Vérifier l’entrepôt avant de [créer la vague dans myF](parcours-actions.md#prepare-wave-create).
  La création native utilise le contexte courant de préparation et un changement de dépôt y persiste.
- Les défauts natifs sont une vague nouvelle, type `all`, libellé horodaté,
  priorité 2, responsable de vague non affecté, méthode globale ou valeur par défaut.
  Ce sont des défauts, pas des valeurs lues sur le compte.
- Les préparations reçoivent l'utilisateur authentifié, qui peut différer de
  l'opérateur choisi sur le banc. Aucune imprimante n'est passée à cette création.
- La création native ne prend pas de nom personnalisé ni de tri.
  Relire la vague, puis suivre le [parcours d’ajustement](parcours-actions.md#prepare-wave-adjust) si elle doit être renommée.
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
Pour créer la vague dans myF, donner les références exactes, l’entrepôt et le mode du plan valide.
Un plan absent, expiré ou ambigu exige de le refaire.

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

Garder au plus 50 commandes par vague proposée, lignes entièrement affichées. Réduire un groupe trop large et montrer
la sélection retenue ; ne pas le découper silencieusement en vagues successives.

## Responsable, opérateur, chariot et bac

- `myf_prepare_wave` (`action: adjust`, `operator`) change le responsable de vague.
  Il ne choisit pas l'opérateur courant du banc.
- Choisir [l’opérateur](parcours-actions.md#prepare-preparation-set-operator) ou [le dépôt](parcours-actions.md#prepare-preparation-set-warehouse)
  courant se fait dans myF. Ne pas changer ce contexte pour rendre une lecture possible.
- Les vagues sont partagées ; le banc standard dépend de l'opérateur courant.
  Deux personnes peuvent travailler sur une vague sans se remplacer comme opérateur.
- Pour organiser le picking par bac : lire mode de préparation, méthode et réglages
  de l'entrepôt avant un changement. Méthodes proposées dans les filtres :
  - Default method -, Batch picking, Cluster picking, Barcoded tote picking.
  Le préparateur attend `picking_method`: default/batch/cluster/barcoded_tote/per_order ;
  `priority`: low/medium/high. Aucun ancien code numérique à envoyer.
- Un chariot de vague n'est ni un bac associé à une préparation ni un emplacement
  de rayon. L'affectation du chariot (`assign_cart` / `remove_cart`) se fait
  dans Web mobile > préparation > vague > chariot ; suivre l’écran affiché.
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

Vérifier dans myF les chemins fins du détail de vague, du Batch helper, de l'éditeur de règles,
de Schedule, du banc et des réglages.
Ne jamais dire « j'ai vérifié vos réglages » à partir de ces seules références.
