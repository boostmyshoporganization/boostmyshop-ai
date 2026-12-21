# Où agir dans Boostmyshop

Chemins par métier, libellés anglais entre parenthèses. Mots du marchand : [glossaire.md](glossaire.md).
Pour un chemin non vérifié à l'écran, indiquer le niveau de menu connu et préciser ce qu'il reste à vérifier.
Un bouton visible ne prouve ni le droit d'agir ni la disponibilité de l'action via votre assistant IA.
Une preuve nouvelle dans l’écran actuel prime ces réserves ; ne copier aucun contenu de ligne client.

## Point du jour

| Besoin | Chemin français (anglais) | Preuve / réserve |
|---|---|---|
| État des intégrations | Intégrations (Integrations) | grille vue ; horaires et liste complète des flux non explorés. |
| Charge de préparation | Ventes > Préparation de commandes (Sales > Order preparation) | onglets de file et de vagues vus ; mode conditionnel. |
| Arrivages et retards | Achats > Commandes fournisseurs (Purchasing > Purchase orders) | grille vue, filtres ETA, Warehouse et Status. |
| Tâches personnelles ou équipe | Rapports > Mes organisateurs / Tous les organisateurs (Reports > My organizers / All organizers) | grilles vues ; formulaires et actions non explorés. |
| Accueil global | Accueil (Dashboard) | Compteurs et réglages actuels non vérifiés à l'écran. |

## Organiser la préparation

| Geste | Chemin français (anglais) | Preuve / réserve |
|---|---|---|
| Lire prêtes, partielles, ruptures, bloquées | Ventes > Préparation de commandes > En stock / Partielles / Épuisées / Bloquées (Sales > Order preparation > In Stock / Partial / Backorder / On hold) | quatre grilles vues, distinctes du filtre Status. |
| Créer ou compléter une vague | Même écran > En stock ou Partielles > Actions de masse > Créer une vague / Ajouter à une vague (In Stock or Partial > Bulk actions > Create a new batch / Add to existing batch) | libellés vus ; formulaire non exploré. Cela ne prouve pas que le planificateur IA accepte les partielles. |
| Lever une attente | Même écran > Bloquées > Unhold | seule action de masse observée sur On hold. |
| Suivre, imprimer, clôturer une vague | Même écran > Nouvelles / Actives / Toutes les vagues (New batches / Active batches / All batches) > View, Print ou Close | Détail et avertissements non vérifiés à l'écran. All batches liste les vagues terminées. Le filtre outil all a son propre périmètre. |
| Ajuster ou retirer une commande de vague | Même écran > [vague] > View | Détail de la vague et boutons Save / Remove non vérifiés à l'écran. |
| Assistant et règles | Même écran > Assistant de vague (Batch helper) | Panneau et options Execute / Execute all rules / Edit rules non vérifiés à l'écran. |
| Préparer sans vagues, purger le poste | Même écran > En cours (In progress) | L'onglet dépend du mode de préparation. Vérifier Prepare et Flush shipped orders à l'écran. |
| Emballer | Même écran > Emballage (Packing / Pack) | Vérifier Commit packing et les options d'emballage à l'écran. |
| Missions, bacs, impression automatique | Missions de picking (Picking missions), AutoPrint | Chemin UI exact non exploré ; ne pas inventer un sous-menu. Parent vérifié : Sales > Order preparation. |
| Réglages de préparation | Configuration > Préparation (Configuration > Order preparation) | Chemin non vérifié à l'écran. Vérifier les onglets, les compteurs masqués et les règles horaires. |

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
| Clôturer | Purchasing > Purchase orders > Bulk actions > Change status to complete | Action non vérifiée à l'écran. La réception se fait dans [PO] > Receive. |
| Réception libre | Réceptions libres (Free receptions) | Chemin UI exact non exploré ; ne pas confondre la grille Receptions avec un formulaire de réception libre. |
| Règles automatiques | Purchasing > Automatic purchase order ; Replenishment > PO Wizard | General vu ; Wizard non ouvert, exécution non explorée. |

## Diagnostiquer une commande

| Besoin | Chemin français (anglais) | Preuve / réserve |
|---|---|---|
| Statut, lignes, dépôt | Ventes > Commandes > [commande] > Vue d'ensemble (Sales > Orders > [order] > Overview) | Overview vu ; boutons observés sur un état Processing seulement. |
| Hold, Unhold, annulation, clôture | Sales > Orders > Bulk actions ; détail > Overview | Hold, Unhold, Cancel et Force to complete vus dans la grille ; Unhold du détail non vérifié. La présence du bouton indique où faire le geste dans le back-office. |
| Adresse, transport | Détail > Overview > Shipping Address / Billing Address / Shipping | icônes vues ; formulaires et point relais non explorés. |
| Réimporter | Détail > Overview > Reimport | bouton vu ; effets non testés. Classe dynamique. |
| Documents, historique, nouvelle expédition ou facture | Détail > Documents / History / New Shipment / New Invoice | Détail des onglets et formulaires non vérifié à l'écran. Facturation et expédition ont un effet externe (classe 3). |
| Suivi et confirmation au canal | Ventes > Expéditions (Sales > Shipments) | grille vue ; Delivery status, Trackings et Confirmed to sales channel séparés ; un rafraîchissement du suivi n'est pas un renvoi au canal. |
| Retour lié à une commande | Détail > RMA ; Ventes > Retours clients (Sales > Customer returns) | onglet non ouvert. grille et Create RMA from order / Receive RMA vus ; traitement non exploré. |

## Réparer une synchro

| Besoin | Chemin français (anglais) | Preuve / réserve |
|---|---|---|
| Activation et contexte | Intégrations > [intégration] > General (Integrations > [integration] > General) | Vérifier les formulaires dans l'écran actuel, selon le connecteur. |
| Exécution, planification, erreurs | Integrations > [intégration] > Feeds / Feed History / Items in error | Panneaux non vérifiés à l'écran. Pour Sync error logs ou Feed execution logs, vérifier l'accès dans myF. |
| Relancer un flux | Integrations > Action ; fiche > Feeds | Vérifier les codes des flux proposés pour l'intégration. |
| Mappings transport, paiement, statut | Integrations > [intégration] | Parent vérifié ; **trois chemins précis non explorés**, ne pas inventer d'onglet. Un mapping local n'est pas une reprise de flux. |
| Commandes non importées, éléments ignorés | Orders not imported / Items ignored | Emplacement exact non vérifié à l'écran. |

## Autres lectures et actions hors vague

| Besoin | Chemin français (anglais) | Preuve / réserve |
|---|---|---|
| Entrepôts, mouvements et inventaires | Inventory > Warehouses, Stock movements, Stock take et Barcode inventory | listes vues. Vérifier à l'écran le formulaire Stock take > New stock take, puis Scan Products et Apply > Validate. Barcode inventory affichait Add Stock : ce n'est pas le comptage d'un document Stock take. |
| Retour fournisseur | Purchasing > Supplier return | grille vue ; retour fournisseur distinct du RMA client. |
| Étiquettes et manifestes | Sales > Shipping labels / Sales > Manifest | Sales > Shipping labels ouvre Carrier accounts ; Sales > Manifest affiche EDI Status. Les réglages transporteur, Automatic manifests et les actions documentaires restent non explorés. |
