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
| En attente | Statut en attente | Pending | Ne prouve pas un impayé ni une rupture. |
| Validée, en traitement | Statut en cours de traitement | Processing | Pas l'onglet In progress. |
| Mise en pause | Statut bloquée | Hold / Holded | Pas l'ensemble de l'onglet On hold. |
| Paiement à vérifier | Vérification du paiement | Payment Review | Différent de Pending Payments. |
| Pas affectée | Non allouée | Not allocated / Unallocated | Contrôler dépôt et réservation. |
| Erreur transport | Erreur d'étiquette | Shipping Label Error | Lire la cause, pas recréer un label à l'aveugle. |
| Finie, clôturée, annulée | Terminée / Clôturée / Annulée | Complete / Closed / Canceled | Ne prouvent pas une expédition réelle. |
| La prépa | Préparation de commandes | Order preparation | File, poste et vagues sont distincts. |
| Prêtes, à préparer | Onglet En stock | In Stock | Réservation complète ; pas encore lancées. |
| Incomplètes, reliquats partiels | Onglet Partielles | Partial | Réservation partielle, pas envoi partiel. |
| Ruptures, attente de stock | Onglet Épuisées | Backorder / Out of stock | Sens par dépôt ; pas stock physique nul automatiquement. |
| Bloquées, suspendues | Onglet Bloquées | On hold | Composition selon réglage du compte. |
| Établi, poste, banc | Onglet En cours | In progress / bench | Peut garder des expédiées non purgées. |
| Tag, marquer Urgent | Étiquette de commande | Tag / Tags | Pas une étiquette transporteur. |
| Post-it, tâche, bulle bleue | Organisateur | Organizer | Une note ne met pas une commande en attente. |
| Responsable, à faire avant | Assigné à / Échéance | Assigned to / ETA | Une échéance sans heure reste une date. |

## Synchros et expéditions

| Marchand | Écran / français | Anglais | Distinction utile |
|---|---|---|---|
| Synchro, flux | Flux | Feed / Flow | Définition ≠ exécution. |
| Bandeau ou cloche rouge | Erreurs de synchro | Sync error logs / Items in error | Lire cause et objet. |
| Commandes manquantes | Commandes non importées | Orders not imported | Pas forcément absentes du canal. |
