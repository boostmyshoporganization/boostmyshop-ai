# Où agir dans Boostmyshop

Chemins par métier, libellés anglais entre parenthèses. Mots du marchand : [glossaire.md](glossaire.md).
Pour un chemin non vérifié à l'écran, indiquer le niveau de menu connu et préciser ce qu'il reste à vérifier.
Un bouton visible ne prouve ni le droit d'agir ni la disponibilité de l'action via votre assistant IA.
Une preuve nouvelle dans l’écran actuel prime ces réserves ; ne copier aucun contenu de ligne client.

## Traiter les ruptures

| Besoin | Chemin français (anglais) | Preuve / réserve |
|---|---|---|
| Besoins et couverture | Achats > Réapprovisionnement (Purchasing > Replenishment) | grille vue ; Qty for backorders, Qty for lowstock et Qty to receive séparés. |

## Passer les commandes fournisseurs

| Geste | Chemin français (anglais) | Preuve / réserve |
|---|---|---|
| Créer un brouillon | Achats > Commandes fournisseurs > Nouvelle commande (Purchasing > Purchase orders > Create new purchase order) | en-tête vu ; formulaire non rendu. |
| Conditions d'achat et colisage | Achats > Association produit/fournisseur (Purchasing > Product / Supplier association) | grille vue ; Buying price, Last buying price, MOQ, Pack qty, Primary supplier distincts. |
| Fournisseurs | Achats > Fournisseurs (Purchasing > Suppliers) | liste vue ; fiche et conditions détaillées non explorées. |
| Lignes et ETA | Purchasing > Purchase orders > [PO] | Lire l'ETA en en-tête. Onglets General / Products / Add Products / Receptions / History non vérifiés à l'écran. |
| Notifier le fournisseur | Purchasing > Purchase orders > [PO] > Notify | bouton vu sans activation ; envoi externe (classe 3). Aucun bouton Send attesté. |
| Réceptionner | Purchasing > Purchase orders > [PO] > Receive ; Purchasing > Receptions | bouton et grille vus, formulaire de réception non exploré. |
| Clôturer | Purchasing > Purchase orders > Bulk actions > Change status to complete | Action non vérifiée à l'écran. La réception se fait dans [PO] > Receive. |
| Réception libre | Réceptions libres (Free receptions) | Chemin UI exact non exploré ; ne pas confondre la grille Receptions avec un formulaire de réception libre. |
| Règles automatiques | Purchasing > Automatic purchase order ; Replenishment > PO Wizard | General vu ; Wizard non ouvert, exécution non explorée. |

## Autres lectures et actions hors vague

| Besoin | Chemin français (anglais) | Preuve / réserve |
|---|---|---|
| Entrepôts, mouvements et inventaires | Inventory > Warehouses, Stock movements, Stock take et Barcode inventory | listes vues. Vérifier à l'écran le formulaire Stock take > New stock take, puis Scan Products et Apply > Validate. Barcode inventory affichait Add Stock : ce n'est pas le comptage d'un document Stock take. |
| Retour fournisseur | Purchasing > Supplier return | grille vue ; retour fournisseur distinct du RMA client. |
