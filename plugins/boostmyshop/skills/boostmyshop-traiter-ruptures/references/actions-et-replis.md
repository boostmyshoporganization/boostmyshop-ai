# Ruptures, stock et inventaire : décision et repli

Avant toute action, suivre [le déroulé commun](parcours-actions.md#deroule-commun) et la ligne de l’action ; aucune exécution promise avant l’aperçu.
Une enquête historique seule n’engage aucune écriture.

## Acheter ou relancer

Lire couverture et arrivages attendus avant le plan ; `myf_min` pour le reliquat, `myf_max` si le stock idéal est demandé.
Un besoin couvert en retard se relance, sans rachat automatique. Quantités PO en colis et unités/colis ;
prix HT par colis et par unité lus, devises séparées. MOQ null/absent = non renseigné, pas zéro ni absence d’association.
Appeler `myf_prepare_purchase_order` pour le geste construit approprié ; aucun succès depuis le seul plan.
Écran de repli : Purchasing > Purchase orders > Create New Purchase Order ou [PO] > action pertinente.
Expected ne prouve pas Notify ; Notify n’est pas une action construite du pack : écran [PO] > Notify. Tâches et tags suivent leurs parcours, selon la réponse actuelle du préparateur.

## Transfert

Lire les transferts ouverts et les stocks ; un achat attendu dans un autre dépôt n’est pas un stock transférable.
Pour en-tête, ajout de lignes, recommandations unique/multiple, annulation ou réception d’un transfert existant,
appeler `myf_prepare_stock_transfer` pour l’action construite adaptée ; seule la réponse actuelle du serveur décide de la suite.
Une quantité ou une recommandation non renvoyée reste non lue.
Ne pas présenter un en-tête vide comme une solution complète au manque. Une réception porte sur les unités arrivées,
avec les deux stocks relus. Refus : raison serveur puis Inventory > Stock transfers / Stock transfer recommendations > Details.

## Correction physique et inventaire

La consultation des inventaires est disponible sur un compte ordinaire. Si votre compte autorise la création et le scan, suivre
le parcours de l’action demandée. La validation se fait dans myF. Pour modifier un emplacement, suivre le parcours correspondant.
Écran de repli de l’inventaire : Inventory > Stock takes > [inventaire]. Emplacement, envoi au résultat incertain : contrôle dans
Products > [produit] > Stock settings, aucun rejeu ni nouvel aperçu pour rejouer.
Corriger une quantité, valider un inventaire ou appliquer l’assistant stock (Stock helper) : [à faire dans myF](parcours-actions.md#a-faire-dans-myf).
Niveaux : moteur ou héritages non lus bloquent la confirmation. Fiche produit : seuls les champs montrés dans l’aperçu changent.

## Kits, alias et réservation : écran seulement

| Demande | Écran et limite |
|---|---|
| Composition de kit | Inventory > Kits > Import File ; aucun appel de fiche produit pour modifier les composants |
| Recalcul de kit | Inventory > Kits ; lire components et stock des composants, ne pas promettre un recalcul |
| Alias maître/lien | Products > [produit maître] > Aliases ; geste manuel dans myF, aucun lien créé |
| Réaffecter la réservation | Products > [produit] > Orders to ship > Stock Allocation ; vérifier la quantité affichée |

Pour les kits et alias, suivre le chemin manuel indiqué. Si le sous-écran manque, donner le parent Inventory / Products
et préciser ce qu’il faut vérifier.

## Replis

En cas de refus, suivre [les quatre replis](ecritures.md#replis) avec l’écran du geste.
