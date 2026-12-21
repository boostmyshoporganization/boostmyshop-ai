# Où agir dans Boostmyshop

Chemins par métier, libellés anglais entre parenthèses. Mots du marchand : [glossaire.md](glossaire.md).
Si un libellé diffère à l'écran, indiquer le niveau de menu connu et préciser le réglage à vérifier.
Préparation de commandes et Manifest se trouvent sous Expédier (Shipping) ou Ventes (Sales) selon l’affichage de myF.
Un bouton visible ne prouve ni le droit d'agir ni la disponibilité de l'action via votre assistant IA.
L’écran actuel prime ces indications ; ne copier aucun contenu de ligne client.

## Point du jour

| Besoin | Chemin français (anglais) | À vérifier dans l’écran |
|---|---|---|
| Tâches personnelles ou équipe | Rapports > Mes organisateurs / Tous les organisateurs (Reports > My organizers / All organizers) | Ouvrir la tâche pour vérifier ses champs. |

## Traiter les ruptures

| Besoin | Chemin français (anglais) | À vérifier dans l’écran |
|---|---|---|
| Commandes qui attendent du stock | Sales > Order preparation > Partial / Backorder | Deux grilles ; Backorder n'a pas de sélection ni d'action de masse. |
| Lire stock ou composants du produit | Produits > [produit] (Products > [product]) | Ouvrir l’onglet voulu ; s’il manque, le préciser. |
| Réaffecter une réservation | Fiche produit > Commandes à expédier > Affectation de stock (Orders to ship > Stock Allocation) | Depuis Products, vérifier le chemin dans la fiche du produit. |
| Besoins et couverture | Achats > Réapprovisionnement (Purchasing > Replenishment) | Lire séparément Qty for backorders, Qty for lowstock et Qty to receive. |
| Achats déjà attendus | Achats > Produits attendus (Purchasing > Expected products) | Lire Related PO et Estimated time of arrival ; pas de preuve d'une réception. |
| Transfert existant ou recommandé | Inventaire > Transferts / Recommandations de transfert (Inventory > Stock transfers / Stock transfer recommendations) | Vérifier lignes, quantités et statut dans le détail. |
| Recevoir un transfert | Inventory > Stock transfers > [transfert] > Apply | Vérifier les quantités arrivées. Le transfert créé et la réception de stock sont deux étapes distinctes. |
| Seuils ou ajustement de stock | Products > [produit] ; Inventory > Stock helper | Seuils : Stock settings. Ajustement à faire dans myF : Inventory > Stock movements > Create new stock movement. |

### Stock passé

- Dans **Stock movements**, chercher le niveau après mouvement sous l’icône de direction, dans la colonne
  sans titre à côté de Qty. Pour un transfert, la valeur est null. Vérifier la fiabilité du solde rapporté
  avant de l’utiliser pour établir un stock exact.
  Lire [la conduite du stock passé](regles-de-lecture.md#stock-passe).
- **Historique du stock du dépôt** : grille de sauvegardes liée au dépôt, ligne du jour puis Download.
  Suivre le libellé affiché dans la fiche du dépôt ; si la grille n’apparaît pas, le dire.
  Demander le fichier utile ou une lecture exposée.

## Passer les commandes fournisseurs

| Geste | Chemin français (anglais) | À vérifier dans l’écran |
|---|---|---|
| Créer un brouillon | Achats > Commandes fournisseurs > Nouvelle commande (Purchasing > Purchase orders > Create new purchase order) | Vérifier fournisseur, dépôt, devise et lignes. |
| Conditions d'achat et colisage | Achats > Association produit/fournisseur (Purchasing > Product / Supplier association) | Lire séparément Buying price, Last buying price, MOQ, Pack qty et Primary supplier. |
| Fournisseurs | Achats > Fournisseurs (Purchasing > Suppliers) | Conditions détaillées dans la fiche. |
| Lignes et ETA | Purchasing > Purchase orders > [PO] | ETA en en-tête. Détail : General, Products, Add Products, Receptions, History. |
| Notifier le fournisseur | Purchasing > Purchase orders > [PO] > Notify | À faire dans myF. Envoi externe : vérifier le destinataire. Aucun bouton Send. |
| Réceptionner | Purchasing > Purchase orders > [PO] > Receive ; Purchasing > Receptions | À faire dans myF. Vérifier colis, unités et défectueux, puis relire Receptions. |

## Autres lectures et actions hors vague

| Besoin | Chemin français (anglais) | À vérifier dans l’écran |
|---|---|---|
| Entrepôts, mouvements et inventaires | Inventory > Warehouses, Stock movements, Stock take et Barcode inventory | Vérifier à l'écran le formulaire Stock take > New stock take, puis Scan Products et Apply > Validate. Barcode inventory affiche Add Stock : ce n'est pas le comptage d'un document Stock take. |
