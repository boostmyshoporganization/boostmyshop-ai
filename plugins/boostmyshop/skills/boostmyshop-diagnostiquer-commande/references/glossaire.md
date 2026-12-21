# Mots du marchand et mots des écrans

Lire par objet : « en cours », « bloqué », « colis » et « étiquette » ont plusieurs sens.
Expliquer le métier en français et reprendre le libellé anglais affiché dans myF, celui de ce compte, pour guider vers l'écran.
Un mot du lexique ne prouve ni la présence du bouton sur ce compte ni sa disponibilité via l'assistant.
Chemins et preuves : [ecrans.md](ecrans.md).
Vérifier l'effet d'une action ou une valeur du compte dans l'aperçu, le reçu ou l'écran concerné.

## Commandes et préparation

| Marchand | Écran / français | Anglais | Distinction utile |
|---|---|---|---|
| Cde, CMD, numéro marketplace | Commande client | Order / Sales order | Référence et identifiant technique distincts. |
| Liste des commandes | Commandes | Sales > Orders | Vue globale avant de conclure à une absence. |
| La fiche | Vue d'ensemble de commande | Overview | Distinguer les onglets Documents et History. |
| En attente | Statut en attente | Pending | Ne prouve pas un impayé ni une rupture. |
| Validée, en traitement | Statut en cours de traitement | Processing | Pas l'onglet In progress. |
| Mise en pause | Statut bloquée | Hold / Holded | Pas l'ensemble de l'onglet On hold. |
| Paiement à vérifier | Vérification du paiement | Payment Review | Différent de Pending Payments. |
| Pas affectée | Non allouée | Not allocated / Unallocated | Contrôler dépôt et réservation. |
| Erreur transport | Erreur d'étiquette | Shipping Label Error | Lire la cause, pas recréer un label à l'aveugle. |
| Finie, clôturée, annulée | Terminée / Clôturée / Annulée | Complete / Closed / Canceled | Ne prouvent pas une expédition réelle. |
| Fermer le reliquat | Forcer la clôture | Force to complete | Pas une réception ou une expédition. |
| Débloquer, libérer | Lever la mise en attente | Unhold | Action distincte de Change to processing. |
| Refaire descendre | Réimporter | Reimport | Reconstruction pouvant avoir des effets externes. |
| La prépa | Préparation de commandes | Order preparation | File, poste et vagues sont distincts. |
| Prêtes, à préparer | Onglet En stock | In Stock | Réservation complète ; pas encore lancées. |
| Incomplètes, reliquats partiels | Onglet Partielles | Partial | Réservation partielle, pas envoi partiel. |
| Ruptures, attente de stock | Onglet Épuisées | Backorder / Out of stock | Sens par dépôt ; pas stock physique nul automatiquement. |
| Bloquées, suspendues | Onglet Bloquées | On hold | Composition selon réglage du compte. |
| Établi, poste, banc | Onglet En cours | In progress / bench | Peut garder des expédiées non purgées. |
| Prélevée, emballée, partie | États du poste | Picked / Packed / Shipped | Pas les statuts commerciaux. |
| Réserver, allouer | Réservation / Affectation | Reserved / Allocation | Disponible différent du physique. |
| Tag, marquer Urgent | Étiquette de commande | Tag / Tags | Pas une étiquette transporteur. |
| Post-it, tâche, bulle bleue | Organisateur | Organizer | Une note ne met pas une commande en attente. |
| Responsable, à faire avant | Assigné à / Échéance | Assigned to / ETA | Une échéance sans heure reste une date. |

## Vagues et prélèvement

| Marchand | Écran / français | Anglais | Distinction utile |
|---|---|---|---|
| Vagues à lancer | Nouvelles vagues | New batches | Plusieurs statuts possibles. |
| Vagues en travail | Vagues actives | Active batches | Imprimées ou en cours. |
| Emballage, mise en colis | Emballer / Valider | Pack / Packing / Commit packing | Peut générer facture, étiquette et notifications. |

## Achats et retours

| Marchand | Écran / français | Anglais | Distinction utile |
|---|---|---|---|
| Retour, SAV | Retour client | Customer return / RMA | Différent du retour fournisseur. |
| Remettre au stock | Remise en stock | Back to Stock / Restock | Pas un remboursement. |
| Défectueux | Défectueux | Defective | Destination et quantité à lire. |

## Synchros et expéditions

| Marchand | Écran / français | Anglais | Distinction utile |
|---|---|---|---|
| En file | Planifié | Scheduled | Pas démarré. |
| Tourne, en cours | En exécution | Running | Pas preuve de blocage sans durée/contexte. |
| Bandeau ou cloche rouge | Erreurs de synchro | Sync error logs / Items in error | Lire cause et objet. |
| Commandes manquantes | Commandes non importées | Orders not imported | Pas forcément absentes du canal. |
| Écart écarté | Élément ignoré | Items ignored | Ignoré ≠ corrigé. |
| Reprendre, masquer, réparer | Réessayer / Ignorer / Corriger | Retry / Ignore / Fix | Trois gestes distincts. |
| Remontée du suivi | Confirmation d'expédition | SHIPPING_CONFIRMATION | Distinct du statut de livraison. |
| Envoi, départ | Expédition | Shipment | Peut contenir plusieurs colis. |
| Carton expédié | Colis | Parcel / Package / Box | Pas quantité de colis d'achat. |
| Tracking | Numéro de suivi | Tracking number / Trackings | Pas identifiant de commande. |
| Livré, en anomalie | Statut de livraison | Delivery status | Pas Confirmed to sales channel. |
| Suivi transmis au canal | Confirmé au canal | Confirmed to sales channel | Marqueur à lire séparément. |
| Étiquette transporteur | Étiquette d'expédition | Shipping label | Pas Tag ni code-barres produit. |
| Bordereau de remise | Manifeste | Manifest | EDI Status ≠ impression physique. |
