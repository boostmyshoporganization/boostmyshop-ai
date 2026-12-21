# Mots du marchand et mots des écrans

Lire par objet : « en cours », « bloqué », « colis » et « étiquette » ont plusieurs sens.
Expliquer le métier en français et reprendre le libellé anglais affiché dans myF, celui de ce compte, pour guider vers l'écran.
Un mot du lexique ne prouve ni la présence du bouton sur ce compte ni sa disponibilité via l'assistant.
Chemins et preuves : [ecrans.md](ecrans.md).
Vérifier l'effet d'une action ou une valeur du compte dans l'aperçu, le reçu ou l'écran concerné.

## Commandes et préparation

| Marchand | Écran / français | Anglais | Distinction utile |
|---|---|---|---|
| Liste des commandes | Commandes | Sales > Orders | Vue globale avant de conclure à une absence. |
| Débloquer, libérer | Lever la mise en attente | Unhold | Action distincte de Change to processing. |
| La prépa | Préparation de commandes | Order preparation | File, poste et vagues sont distincts. |
| Prêtes, à préparer | Onglet En stock | In Stock | Réservation complète ; pas encore lancées. |
| Incomplètes, reliquats partiels | Onglet Partielles | Partial | Réservation partielle, pas envoi partiel. |
| Ruptures, attente de stock | Onglet Épuisées | Backorder / Out of stock | Sens par dépôt ; pas stock physique nul automatiquement. |
| Bloquées, suspendues | Onglet Bloquées | On hold | Composition selon réglage du compte. |
| Établi, poste, banc | Onglet En cours | In progress / bench | Peut garder des expédiées non purgées. |
| Lancer sur le poste | Préparer | Prepare | Pas « déjà emballée ». |
| Prélevée, emballée, partie | États du poste | Picked / Packed / Shipped | Pas les statuts commerciaux. |
| Réserver, allouer | Réservation / Affectation | Reserved / Allocation | Disponible différent du physique. |
| Tag, marquer Urgent | Étiquette de commande | Tag / Tags | Pas une étiquette transporteur. |
| Vider l'établi | Purger les expédiées | Flush shipped orders | Retrait du poste, pas suppression de commande. |

## Vagues et prélèvement

| Marchand | Écran / français | Anglais | Distinction utile |
|---|---|---|---|
| Batch, lot de prépa | Vague | Wave / Batch | Pas lot de traçabilité. |
| Vagues à lancer | Nouvelles vagues | New batches | Plusieurs statuts possibles. |
| Vagues en travail | Vagues actives | Active batches | Imprimées ou en cours. |
| Historique des vagues finies | Toutes les vagues | All batches | Filtre outil all = tous statuts, autre périmètre. |
| Avancement | Progression | Progress (%) | Mesure la part expédiée. Vérifier le périmètre affiché. |
| Assistant de lots | Assistant de vague | Batch helper | Différent de la règle et de la vague créée. |
| Grouper ces commandes | Créer une vague | Create a new batch | Libellé actuel de l’écran. |
| Compléter la vague | Ajouter à une vague | Add to existing batch | Contexte d'entrepôt à relire. |
| Vague automatique | Règle automatique de vague | Automatic batch rule | Règle, lancement ponctuel et schedule séparés. |
| Bon de prépa | Liste de prélèvement | Picking list | Diffère du bon de livraison en partiel. |
| Tout prélever ensemble | Prélèvement en vrac | Batch picking | Méthode, pas statut. |
| Picking par chariot | Prélèvement par chariot | Cluster picking | Bacs de commandes, pas emplacements de rayon. |
| Picking par bac scanné | Bac code-barres | Barcoded tote picking | Bac du poste distinct du chariot de vague. |
| Douchette, scanette | Lecteur de code-barres | Barcode scanner / PDA | Un scan de mission peut écrire du stock. |
| Mission | Mission de collecte | Picking mission | Différente du scan Barcode inventory. |
| Emballage, mise en colis | Emballer / Valider | Pack / Packing / Commit packing | Peut générer facture, étiquette et notifications. |
| Impression auto | Impression automatique | AutoPrint / AutoPrint Web | Downloaded ne prouve pas l'impression physique. |
