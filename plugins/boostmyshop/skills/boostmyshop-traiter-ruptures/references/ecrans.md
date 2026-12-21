# Où agir dans Boostmyshop

Chemins par métier, libellés anglais entre parenthèses. Mots du marchand : [glossaire.md](glossaire.md).
Pour un chemin non vérifié à l'écran, indiquer le niveau de menu connu et préciser ce qu'il reste à vérifier.
Un bouton visible ne prouve ni le droit d'agir ni la disponibilité de l'action via votre assistant IA.
Une preuve nouvelle dans l’écran actuel prime ces réserves ; ne copier aucun contenu de ligne client.

## Point du jour

| Besoin | Chemin français (anglais) | Preuve / réserve |
|---|---|---|
| Tâches personnelles ou équipe | Rapports > Mes organisateurs / Tous les organisateurs (Reports > My organizers / All organizers) | grilles vues ; formulaires et actions non explorés. |

## Traiter les ruptures

| Besoin | Chemin français (anglais) | Preuve / réserve |
|---|---|---|
| Commandes qui attendent du stock | Sales > Order preparation > Partial / Backorder | grilles vues ; Backorder n'a pas de sélection ni d'action de masse. |
| Lire stock ou composants du produit | Produits > [produit] (Products > [product]) | liste vue, fiche partielle ; formulaire stock et onglets non rendus. |
| Réaffecter une réservation | Fiche produit > Commandes à expédier > Affectation de stock (Orders to ship > Stock Allocation) | Depuis Products, vérifier le chemin dans la fiche du produit. |
| Besoins et couverture | Achats > Réapprovisionnement (Purchasing > Replenishment) | grille vue ; Qty for backorders, Qty for lowstock et Qty to receive séparés. |
| Achats déjà attendus | Achats > Produits attendus (Purchasing > Expected products) | grille vue ; Related PO, Estimated time of arrival ; pas de preuve d'une réception. |
| Transfert existant ou recommandé | Inventaire > Transferts / Recommandations de transfert (Inventory > Stock transfers / Stock transfer recommendations) | grilles vues ; détails et formulaires partiels ou non explorés. |
| Recevoir un transfert | Inventory > Stock transfers > [transfert] > Apply | Apply non vérifié à l'écran. Le transfert créé et la réception de stock sont deux étapes distinctes. |
| Seuils ou ajustement de stock | Products > [produit] ; Inventory > Stock helper | Formulaires et chemin vers New Stock Movement non vérifiés à l'écran. |

### Stock passé

- Dans **Stock movements**, chercher le niveau après mouvement sous l’icône de direction, dans la colonne
  sans titre à côté de Qty. Pour un transfert, la valeur est null. Vérifier la fiabilité du solde rapporté
  avant de l’utiliser pour établir un stock exact.
  Lire [la conduite du stock passé](regles-de-lecture.md#stock-passe).
- **Historique du stock du dépôt** : grille de sauvegardes liée au dépôt, ligne du jour puis Download.
  Le nom exact de l’onglet et la navigation complète restent non observés ; ne pas inventer un bouton.
  Demander le fichier utile ou une lecture exposée.

## Passer les commandes fournisseurs

| Geste | Chemin français (anglais) | Preuve / réserve |
|---|---|---|
| Créer un brouillon | Achats > Commandes fournisseurs > Nouvelle commande (Purchasing > Purchase orders > Create new purchase order) | en-tête vu ; formulaire non rendu. |
| Conditions d'achat et colisage | Achats > Association produit/fournisseur (Purchasing > Product / Supplier association) | grille vue ; Buying price, Last buying price, MOQ, Pack qty, Primary supplier distincts. |
| Fournisseurs | Achats > Fournisseurs (Purchasing > Suppliers) | liste vue ; fiche et conditions détaillées non explorées. |
| Lignes et ETA | Purchasing > Purchase orders > [PO] | Lire l'ETA en en-tête. Onglets General / Products / Add Products / Receptions / History non vérifiés à l'écran. |
| Notifier le fournisseur | Purchasing > Purchase orders > [PO] > Notify | bouton vu sans activation ; envoi externe (classe 3). Aucun bouton Send attesté. |
| Réceptionner | Purchasing > Purchase orders > [PO] > Receive ; Purchasing > Receptions | bouton et grille vus, formulaire de réception non exploré. |

## Autres lectures et actions hors vague

| Besoin | Chemin français (anglais) | Preuve / réserve |
|---|---|---|
| Entrepôts, mouvements et inventaires | Inventory > Warehouses, Stock movements, Stock take et Barcode inventory | listes vues. Vérifier à l'écran le formulaire Stock take > New stock take, puis Scan Products et Apply > Validate. Barcode inventory affichait Add Stock : ce n'est pas le comptage d'un document Stock take. |
