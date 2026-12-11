# Ruptures, stock et inventaire : décision et repli

Les [parcours par action](parcours-actions.md) décrivent les 14 gestes stock/produit/inventaire/transfert ;
la réponse actuelle du préparateur décide de la disponibilité. Une enquête historique seule n’engage aucune écriture.

## Acheter ou relancer

Lire couverture et arrivages attendus avant le plan ; `myf_min` pour le reliquat, `myf_max` si le stock idéal est demandé.
Un besoin couvert en retard se relance, sans rachat automatique. Quantités PO en colis et unités/colis ;
prix HT par colis et par unité lus, devises séparées. MOQ null/absent = non renseigné, pas zéro ni absence d’association.
Appeler `myf_prepare_purchase_order` pour le geste construit approprié, sans promettre l’exécution.
Refus/indisponibilité : raison serveur puis Purchasing > Purchase orders > Create New Purchase Order ou [PO] > action pertinente.
Avec aperçu et jeton admissible : nouveau oui citant la référence de l’aperçu, confirmation de sa classe et relecture ; aucun succès depuis le seul plan.
Expected ne prouve pas Notify ; Notify n’est pas une action construite du pack : écran [PO] > Notify. Tâches et tags suivent leurs parcours, selon la réponse actuelle du préparateur.

## Transfert

Lire les transferts ouverts et les stocks ; un achat attendu dans un autre dépôt n’est pas un stock transférable.
Pour en-tête, ajout de lignes, recommandations unique/multiple, annulation ou réception d’un transfert existant,
appeler `myf_prepare_stock_transfer` pour l’action construite adaptée ; seule la réponse actuelle du serveur décide de la suite.
Une quantité ou une recommandation non renvoyée reste non lue.
Ne pas présenter un en-tête vide comme une solution complète au manque. Une réception porte sur les unités arrivées,
avec les deux stocks relus. Refus : raison serveur puis Inventory > Stock transfers / Stock transfer recommendations > Details.

## Correction physique et inventaire

L’inventaire (création, scan et validation) suit le cas général : appeler `myf_prepare_stock_take` sans effet ;
la réponse du serveur fait foi. Refus : raison renvoyée puis Inventory > Stock takes > [inventaire].
Confirmation seulement si un jeton admissible est renvoyé, après un nouveau « oui » citant la référence de l’aperçu.
L’emplacement suit le même cas général. Envoi au résultat incertain : contrôle dans
Products > [produit] > Stock settings, aucun rejeu ni nouvel aperçu pour rejouer.
Ajustement, niveaux et Stock helper : préparer sans effet permet de lire le refus actuel ; moteur ou héritages
non lus bloquent la confirmation. Fiche produit : seuls les champs montrés dans l’aperçu changent.
Suivre [les parcours](parcours-actions.md) et [les trois lignes](ecritures.md#apercu-trois-lignes).

## Kits, alias et réservation : écran seulement

| Demande non construite/reportée | Écran et limite |
|---|---|
| Composition de kit | Inventory > Kits > Import File ; aucun appel de fiche produit pour modifier les composants |
| Recalcul de kit | Inventory > Kits ; lire components et stock des composants, ne pas promettre un recalcul |
| Alias maître/lien | Products > [produit maître] > Aliases ; candidat non construit, aucun lien créé |
| Réaffecter la réservation | Products > [produit] > Orders to ship > Stock Allocation ; sous-écran à vérifier dans myF |

Pour les kits et alias, suivre le chemin manuel indiqué. Si le sous-écran manque, donner le parent Inventory / Products
et préciser ce qu’il faut vérifier.

## Accord et reçu

Après un aperçu et un jeton admissible : lire les faits et relayer l’aperçu en trois lignes au plus. Suivre [l’accord d’écriture](ecritures.md#accord-ecriture). Attendre le nouveau oui citant la référence de l’aperçu, transmettre la référence citée, le jeton et le résumé exacts à la classe renvoyée, puis lire le reçu et l’état métier. Jeton : 10 minutes, usage unique ; expiration avant envoi → nouvel aperçu et oui.
Si l’utilisateur refuse, arrêter sans confirmation. Après incident d’envoi : pas de nouvel aperçu pour rejouer.
Refus/perte annoncés d’abord ; effet prouvé = fait en partie, refus sans effet prouvé = échec,
perte ou relecture impossible = inconnu, à vérifier dans myF. Un effet relu n’efface jamais l’incident.

## Replis

- Lecture seule : plan et écran ; mode actions lors d’une reconnexion seulement si souhaitée.
- Droit myF refusé : nommer le droit renvoyé, plan/écran, utilisateur habilité ou administrateur myF ; aucune reconnexion remède.
- Action désactivée : plan/écran et administrateur du compte ; aucun changement de classe ou de connexion.
- Rien à changer : montrer la valeur lue puis arrêter, aucun doublon.
- Donnée critique non lue : nommer le manque ; lectures admises ou écran, aucun chiffre/identifiant inventé.
- Refus/indisponibilité du préparateur : raison effectivement renvoyée par le serveur, puis écran de sa ligne ;
  ne pas substituer une cause supposée à la réponse actuelle, ni contourner le refus.
- Après envoi : séparer vérifié/incertain/non tenté, contrôle dans myF et aucun rejeu ; ne pas dire « rien modifié » sans preuve.

Règles complètes : [écritures et reçu après envoi](ecritures.md#recu-apres-envoi). Le chemin renvoyé par le serveur prime un ancien libellé.
