# Où agir dans Boostmyshop

Chemins par métier, libellés anglais entre parenthèses. Mots du marchand : [glossaire.md](glossaire.md).
Si un libellé diffère à l'écran, indiquer le niveau de menu connu et préciser le réglage à vérifier.
Préparation de commandes et Manifest se trouvent sous Expédier (Shipping) ou Ventes (Sales) selon l’affichage de myF.
Un bouton visible ne prouve ni le droit d'agir ni la disponibilité de l'action via votre assistant IA.
L’écran actuel prime ces indications ; ne copier aucun contenu de ligne client.

## Point du jour

| Besoin | Chemin français (anglais) | À vérifier dans l’écran |
|---|---|---|
| État des intégrations | Intégrations (Integrations) | Ouvrir la fiche pour les horaires et la liste complète des flux. |
| Charge de préparation | Ventes > Préparation de commandes (Sales > Order preparation) | Onglets de file et de vagues séparés, selon le mode de préparation. |
| Arrivages et retards | Achats > Commandes fournisseurs (Purchasing > Purchase orders) | Filtrer par ETA, Warehouse et Status. |
| Tâches personnelles ou équipe | Rapports > Mes organisateurs / Tous les organisateurs (Reports > My organizers / All organizers) | Ouvrir la tâche pour vérifier ses champs. |
| Accueil global | Accueil (Dashboard) | Vérifier les compteurs et le périmètre affichés. |

## Organiser la préparation

| Geste | Chemin français (anglais) | À vérifier dans l’écran |
|---|---|---|
| Lire prêtes, partielles, ruptures, bloquées | Ventes > Préparation de commandes > En stock / Partielles / Épuisées / Bloquées (Sales > Order preparation > In Stock / Partial / Backorder / On hold) | Quatre grilles distinctes du filtre Status. |
| Créer ou compléter une vague | Même écran > En stock ou Partielles > Actions de masse > Créer une vague / Ajouter à une vague (In Stock or Partial > Bulk actions > Create a new batch / Add to existing batch) | À faire dans myF. Vérifier dépôt courant et sélection. Le plan de l’assistant ne lit qu’En stock. |
| Lever une attente | Même écran > Bloquées > Unhold | À faire dans myF, une fois la cause levée. |
| Suivre, imprimer, clôturer une vague | Même écran > Nouvelles / Actives / Toutes les vagues (New batches / Active batches / All batches) > View, Print ou Close | Lire les avertissements avant Close. All batches liste les vagues terminées. Le filtre outil all a son propre périmètre. |
| Ajuster ou retirer une commande de vague | Même écran > [vague] > View | Vérifier la commande visée avant Save ou Remove. |
| Assistant et règles | Même écran > Assistant de vague (Batch helper) | Vérifier règle et dépôt : Execute et Execute all rules créent les vagues. Edit rules modifie les règles. |
| Préparer sans vagues, purger le poste | Même écran > En cours (In progress) | L'onglet dépend du mode de préparation. Vérifier Prepare et Flush shipped orders à l'écran. |
| Emballer | Même écran > Emballage (Packing / Pack) | Vérifier Commit packing et les options d'emballage à l'écran. |
| Missions, bacs, impression automatique | Inventaire > Missions de collecte (Picking missions) ; AutoPrint | Mission à créer dans myF. Vérifier le chemin des bacs et de l’impression automatique. |
| Réglages de préparation | Configuration > Préparation (Configuration > Order preparation) | Vérifier les onglets, les compteurs masqués et les règles horaires. |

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
| Clôturer | Purchasing > Purchase orders > Bulk actions > Change status to complete | Vérifier le reliquat abandonné. La réception se fait dans [PO] > Receive. |
| Réception libre | Achats > Réceptions libres (Purchasing > Free receptions) | Entrée en stock à faire dans myF : [réception] > Scan Products > Save. Distinct de la grille Receptions. |
| Règles automatiques | Purchasing > Automatic purchase order ; Replenishment > PO Wizard | Vérifier la règle dans General ; suivre les options affichées par PO Wizard. |

## Diagnostiquer une commande

| Besoin | Chemin français (anglais) | À vérifier dans l’écran |
|---|---|---|
| Statut, lignes, dépôt | Ventes > Commandes > [commande] > Vue d'ensemble (Sales > Orders > [order] > Overview) | Lignes dans ITEMS. Les boutons dépendent du statut. |
| Hold, Unhold, annulation, clôture | Sales > Orders > Bulk actions ; détail > Overview | Hold, Unhold et Cancel : à faire dans myF. Force to complete clôture sans prouver une expédition. |
| Adresse, transport | Détail > Overview > Shipping Address / Billing Address / Shipping | Vérifier adresse, méthode et point relais. Le transport se change dans myF. |
| Réimporter | Détail > Overview > Reimport | À faire dans myF. La commande est remplacée : vérifier factures et expéditions avant. |
| Documents, historique, nouvelle expédition ou facture | Détail > Documents / History / New Shipment / New Invoice | Facture et expédition : à faire dans myF, effet externe. Vérifier lignes et montants. |
| Suivi et confirmation au canal | Ventes > Expéditions (Sales > Shipments) | Lire séparément Delivery status, Trackings et Confirmed to sales channel ; un rafraîchissement du suivi n'est pas un renvoi au canal. |
| Retour lié à une commande | Détail > RMA ; Ventes > Retours clients (Sales > Customer returns) | À faire dans myF : Create RMA from order, puis Receive RMA. Vérifier les quantités. |

## Réparer une synchro

| Besoin | Chemin français (anglais) | À vérifier dans l’écran |
|---|---|---|
| Activation et contexte | Intégrations > [intégration] > General (Integrations > [integration] > General) | Vérifier les formulaires dans l'écran actuel, selon le connecteur. |
| Exécution, planification, erreurs | Integrations > [intégration] > Feeds / Feed History / Items in error | Vérifier flux, heure et erreur. Pour Sync error logs ou Feed execution logs, vérifier l'accès dans myF. |
| Relancer un flux | Integrations > Action ; fiche > Feeds | Vérifier les codes des flux proposés pour l'intégration. |
| Mappings transport, paiement, statut | Integrations > [intégration] | Vérifier le réglage affiché. Un mapping local ne relance pas le flux. |
| Commandes non importées, éléments ignorés | Intégrations > Commandes non importées (Integrations > Orders not imported) ; Items ignored | Vérifier la raison affichée. Réessayer ou ignorer se fait dans myF. |

## Autres lectures et actions hors vague

| Besoin | Chemin français (anglais) | À vérifier dans l’écran |
|---|---|---|
| Entrepôts, mouvements et inventaires | Inventory > Warehouses, Stock movements, Stock take et Barcode inventory | Vérifier à l'écran le formulaire Stock take > New stock take, puis Scan Products et Apply > Validate. Barcode inventory affiche Add Stock : ce n'est pas le comptage d'un document Stock take. |
| Retour fournisseur | Purchasing > Supplier return | À faire dans myF. Vérifier fournisseur et unités ; distinct du RMA client. |
| Étiquettes et manifestes | Sales > Shipping labels / Sales > Manifest | Sales > Shipping labels ouvre Carrier accounts ; Sales > Manifest affiche EDI Status. Vérifier les réglages du transporteur et Automatic manifests. |
