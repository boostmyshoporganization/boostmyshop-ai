---
name: boostmyshop-traiter-ruptures
description: >-
  Traite les ruptures et reliquats avec le serveur MCP Boostmyshop : qui attend quoi,
  couverture par achat attendu ou stock ailleurs, manque en unités, relance ou transfert. Couvre aussi
  une enquête d’écart physique, la correction de fiche produit, les seuils et emplacements, le Stock helper,
  l’inventaire complet/partiel et le transfert interne. Répond à « ruptures », « backorders », « produits manquants »,
  « qu’est-ce qui bloque mes commandes », « qui attend ce produit », « stock négatif »,
  « scanne l’inventaire », « out of stock », « who is waiting for this SKU ».
  Prépare les actions construites, puis suit la réponse serveur et donne le repli en cas de refus ;
  un contrat construit ne garantit pas son exécution. Pas pour une seule commande client nommée
  (boostmyshop-diagnostiquer-commande), une revue achats sans manque à expliquer
  (boostmyshop-passer-commandes-fournisseurs), un stock publié faux sur un canal (boostmyshop-reparer-synchro)
  ou une traduction seule.
metadata:
  version: "1.1.2"
---

# Traiter les ruptures et les reliquats

But : expliquer quelles commandes attendent quel stock, leur couverture et la suite utile : achat, transfert ou relance.
Votre assistant IA lit et prépare les aperçus sans autorisation. Chaque écriture exige ensuite un nouveau « oui » qui cite la référence de l’aperçu.

La réponse du préparateur fait foi sur ce qui est possible ; aucune exécution promise avant l'aperçu.
Relayer tout aperçu en [trois lignes au plus](references/ecritures.md#apercu-trois-lignes).

## Avant de commencer

- Nommer l'entrepôt demandé ou ceux effectivement lus, avec heure et fuseau. Ne pas fusionner les besoins des dépôts.
- Si la demande vise seulement une PO déjà choisie, passer à `boostmyshop-passer-commandes-fournisseurs` ;
  dans le traitement d'une rupture, garder les étapes d'achat ou de relance justifiées par sa couverture.
- Stock passé : lire [la conduite du stock passé](references/regles-de-lecture.md#stock-passe), puis enquêter sur produit/dépôt/mesure/instant/fuseau.
  Une enquête historique seule ne déclenche ni plan d'achat ni correction de stock.
- Pour un besoin disparu, des seuils ou un produit seul, commencer par `myf_read_products` (`view: detail`,
  `product`, `warehouse`, `sections: [stock, waiting_orders, incoming, suppliers]`), puis le plan de l'étape 3.
  Pour un kit, ajouter `components` et identifier le composant ; ne pas déduire sa rupture d'un stock parent.
- Une simple liste de produits sans stock : `myf_read_products` (`view: search`, `stock_status: out_of_stock`).
- Quantités en unités ; sur les achats, colis et unités par colis séparés. Chaque montant porte sa devise et HT/TTC.
  Répéter « au moins N » ou « lus N sur M » sur le chiffre ; non lu n'est ni zéro ni non couvert.

Avant toute action, suivre les [parcours par action](references/parcours-actions.md), puis [l'autorité du préparateur](references/outils.md#autorite-preparateur) et les
[règles après confirmation](references/ecritures.md#recu-apres-envoi) : incident annoncé d’abord, aucun rejeu.

## Étape 1 : mesurer qui attend quoi

`myf_analyze_backorders` (`view: both`, `warehouse` ; `sku` ou `supplier` si nommé ; partielles incluses).
- Lire par entrepôt les commandes Épuisées (Backorder) et Partielles (Partial), les produits bloquants,
  le manque en unités et les couvertures effectivement vérifiées. Dire chaque onglet séparément.
- Épuisées et Partielles ne sont pas des statuts ni l'onglet Bloquées (On hold). Une commande multi-entrepôts
  peut figurer dans plusieurs files ; ne pas additionner ces comptes comme des commandes distinctes.
- Dire ce qui manque à la lecture ; une couverture « non vérifiée » reste non vérifiée, sans décision d'achat.

## Étape 2 : classer chaque produit bloquant

| Couverture lue | Suite proposée | Contrôle utile |
|---|---|---|
| non couvert | achat, étape 3 | aucun arrivage attendu couvrant le besoin lu |
| partiellement couvert | complément seulement, étape 3 | quantité restante lue, jamais soustraite à la main |
| couvert en retard | relance, étape 5 | ne pas acheter une seconde fois par défaut |
| couvert à temps | informer et surveiller | date annoncée complète, prévue et non promise |
| stock ou achat dans un autre dépôt | transfert à étudier, étape 4 | achat attendu ailleurs ≠ stock déjà transférable |
| stock présent, non réservé | enquête de réservation | physique, disponible, réservations et commandes en attente |

`myf_read_products` (`view: detail`, `sections: [stock, incoming, waiting_orders]`) complète un cas ambigu.
Si le stock est réservé ailleurs, le réaffecter est à faire dans myF : Produits > [produit] > À expédier > Allocation du stock (Products > [product] > Orders to ship > Stock Allocation).
Pour une commande pending, lire `myf_read_orders` (`view: detail`, `reference`) :
elle n'est pas encore libérée pour la préparation, ce qui ne signifie pas forcément impayée.

Stock passé : `myf_find_stock_movements` peut lire `stock_after` enregistré (0 conservé, null pour transfert).
Mouvements ou collègues refusés : journal/liste non lus, ni vides ni à zéro ; Inventory > Stock movements ou écran des collègues, sans conclusion.
Une ancre n'est utilisable que si tous les changements jusqu'à l'instant demandé sont prouvés. Sinon, exiger
stock courant et journal complet au même point cohérent prouvé ; sans ces preuves, « stock passé exact non calculable
avec les données lues ». « Au moins » ne porte que sur un nombre non négatif réellement lu, jamais un net signé partiel.
La sauvegarde du dépôt donne une somme du journal à une date ; voie et limites dans la conduite du stock passé.

## Étape 3 : préparer le plan d’achat du manque

`myf_plan_replenishment` (`scope: skus`, `skus`, `warehouse`, `quantity: myf_min`) cible les reliquats non couverts.
Pour les sous-seuils sans sélection : `scope: needs` ; `myf_max` seulement si le stock idéal est demandé.

- Lire `view: suppliers` sur le même périmètre pour le franco du fournisseur.
- Appeler `myf_read_suppliers` (`view: detail`, `sku`) pour lire le MOQ, le colisage et le prix unitaire HT avec sa devise.
- Lire `view: lines` du plan pour les quantités et colis proposés. Si une condition manque à la lecture, dire « non lu ».
  Si le franco est insuffisant, proposer de garder le besoin ou de revoir le plan avec l’acheteur.

Appeler `myf_prepare_purchase_order` (`action: create_draft`, `plan_token`, `supplier` si nécessaire) par fournisseur/dépôt.
Refus/indisponibilité : raison serveur puis Purchasing > Purchase orders > Create New Purchase Order.
Avec jeton admissible : aperçu des colis/unités, montant HT/devise → nouveau oui citant la référence de l’aperçu → confirmation de la classe renvoyée puis détail PO ; aucun achat attendu déduit.

## Étape 4 : préparer le transfert ou la correction locale

`myf_find_stock_transfers` (`view: pending_to_warehouse`, `to_warehouse`) : vérifier une couverture déjà ouverte.
- Avec `myf_prepare_stock_transfer` (`from_recommendation` ou `from_recommendations`), traiter une seule recommandation par aperçu.
  Si la paire de dépôts donne plusieurs résultats, identifier la recommandation voulue et renseigner `recommendation_ids` avec un seul ID lu.
  Fournir `lines` uniquement pour choisir explicitement les lignes recommandées et leurs quantités en unités.
- Pour `add_lines`, fournir `ids` avec un seul transfert, `skus` et `mode` parmi `backorder`, `low_stock` ou `total`.
- Pour `receive`, fournir `ids` et `lines` avec les unités arrivées, dans la limite de 50 lignes par appel.
  Pour `create`, fournir `reference`, `from_warehouse` et `to_warehouse`. Pour `cancel`, fournir les `ids` lus.
- Pour la fiche ou les seuils, appeler le préparateur construit indiqué dans les
  [parcours stock](references/parcours-actions.md). Emplacement ainsi que création et scan d’inventaire (sur les comptes où l’inventaire est activé) suivent ce même cas général.
- **[À faire dans myF](references/parcours-actions.md#a-faire-dans-myf)** : corriger une quantité en stock, valider un inventaire ou appliquer une proposition de l’assistant stock. Donner l’écart, le motif et l’écran.
- La réponse serveur décide : refus/indisponibilité → raison renvoyée puis écran du parcours ; jeton admissible →
  aperçu, nouveau oui citant sa référence et confirmation de sa classe puis objet et stocks affectés relus. Aucun transfert reçu déduit de l’en-tête.
- Population/écarts, unités, sources et effets nécessaires doivent être résolus dans l’aperçu.
  Envoi au résultat incertain : contrôle dans myF, aucun rejeu. Composition/recalcul de kit : écran seulement.

## Étape 5 : relancer, marquer et informer

`myf_read_purchase_orders` (`view: search`, `late_only: true`, `sku`, `warehouse`) puis `view: detail` sur la PO lue.
- Lire date et reliquat réels. Préparer `myf_prepare_note` (`action: create`, `object_type: purchase_order`,
  `object_ref`, `title`, `comments`, `assignee` identifié, `due_date` locale, `note_priority: high`).
  Vérifier d'abord les tâches ouvertes avec `myf_find_notes` pour éviter le doublon. Après le nouveau oui citant la référence de l’aperçu, confirmer la classe renvoyée puis relire la tâche.
- Rédiger la relance copiable ; une tâche créée ne notifie pas l'acheteur par e-mail. Aucun message client n'est envoyé.
- Tags : `myf_prepare_order` (`action: tag_add`, `ids` ou `references`, `tag`) : aperçu, nouveau oui citant sa référence et confirmation de la classe renvoyée. Relire `tags_untrusted` avec `myf_read_orders` (`view: search`, `references` exactes). Si le champ manque, dire « tags non relus ».
  Toute création de tag absent doit être explicitement acceptée et montrée (`create_tag_if_missing`).
  Refus : plan et écran Sales > Orders > commande > Tags ; ne jamais prétendre l’ajout effectué.
- Expected : appeler `myf_prepare_purchase_order` (`action: expected`, `ids`), puis suivre la réponse et la classe renvoyée (effets externes, classe dynamique).
  Refus : raison serveur puis [PO] > Status. Notify n’est pas une action construite du pack : [PO] > Notify ; statut ≠ envoi.

## Validations et refus

Un oui par engagement : brouillon, transfert et sa réception, tags ou tâche. Lire références, dépôt, colis et unités, montant HT/devise,
effets, exclusions et réversibilité ; relayer seulement les trois lignes utiles. Aucune conversion manuelle.
Avec aperçu et jeton admissible, confirmer la classe renvoyée : `myf_confirm_class_1`, `myf_confirm_class_2`
ou `myf_confirm_class_3` après le nouveau oui qui cite la référence. En classe 3, il vient de l’utilisateur habilité. Suivre [l’accord d’écriture](references/ecritures.md#accord-ecriture) et recopier `preview_ref`, `confirmation_token` et `action_summary` exacts.
Plan local : 15 minutes ; jeton : 10 minutes, usage unique. Si données changées, refaire aperçu et oui.
Sans jeton : expliquer lecture seule, droit myF manquant, action désactivée ou rien à changer, puis fournir plan et écran
selon les [replis](references/actions-et-replis.md). Après résultat inconnu/partiel, relire sans rejouer la mutation.

Écart outil/écran non expliqué ou besoin non couvert : après la réponse, suivre « Signaler » dans `boostmyshop-guide` ; une seule proposition par sujet.

## Réponse attendue

« À [heure, fuseau], [entrepôts lus] : Épuisées [N], Partielles [N] ; [produits non couverts effectivement lus]. »
Puis tableau : SKU | commandes en attente | manque en unités | couverture et date prévue | suite.
Exemple de forme : « [SKU] : [manque lu] unités, [couverture lue]. Je propose [engagement].
L'aperçu retient [colis], [unités], [montant et devise HT]. Répondez « Oui [référence de l’aperçu] ». »
Si le serveur refuse : donner séparément sa raison et l’écran de repli, sans demander de validation.
Finir par ce qui est vérifié, à approuver, à faire dans myF et non lu, avec raison. Ne pas montrer les noms d'outils.

## Ce qu'il ne faut pas faire

- Présenter un brouillon comme un achat attendu, ou un transfert créé comme reçu : ces états sont distincts.
- Racheter automatiquement une couverture en retard : l'achat initial peut toujours arriver et créer du surstock.
- Inventer une date d'expédition depuis l'ETA fournisseur : réception et réservation restent à faire.
- Déduire « aucun manque » d'un produit absent des besoins : seuils à zéro, filtres ou appro peuvent le masquer.
- Convertir colis/unités ou mélanger devises et HT/TTC : cela change les quantités et montants approuvés.
- Prétendre réserver du stock ou envoyer un message après une note : ces effets ne découlent pas de sa création.

Si l'écran et le besoin divergent, lire les [pièges ruptures](references/pieges-ruptures.md).
