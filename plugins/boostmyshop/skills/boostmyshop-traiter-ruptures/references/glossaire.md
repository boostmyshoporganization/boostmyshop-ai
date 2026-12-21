# Mots du marchand et mots des écrans

Lire par objet : « en cours », « bloqué », « colis » et « étiquette » ont plusieurs sens.
Expliquer le métier en français et reprendre le libellé anglais affiché dans myF, celui de ce compte, pour guider vers l'écran.
Un mot du lexique ne prouve ni la présence du bouton sur ce compte ni sa disponibilité via l'assistant.
Chemins et preuves : [ecrans.md](ecrans.md).
Vérifier l'effet d'une action ou une valeur du compte dans l'aperçu, le reçu ou l'écran concerné.

## Commandes et préparation

| Marchand | Écran / français | Anglais | Distinction utile |
|---|---|---|---|
| Incomplètes, reliquats partiels | Onglet Partielles | Partial | Réservation partielle, pas envoi partiel. |
| Ruptures, attente de stock | Onglet Épuisées | Backorder / Out of stock | Sens par dépôt ; pas stock physique nul automatiquement. |
| Bloquées, suspendues | Onglet Bloquées | On hold | Composition selon réglage du compte. |
| Réserver, allouer | Réservation / Affectation | Reserved / Allocation | Disponible différent du physique. |
| Tag, marquer Urgent | Étiquette de commande | Tag / Tags | Pas une étiquette transporteur. |

## Stock, ruptures, inventaire et transferts

| Marchand | Écran / français | Anglais | Distinction utile |
|---|---|---|---|
| Stock réel | Quantité physique | Physical quantity / On hand | Pas disponible à la vente automatiquement. |
| Dispo, vendable | Quantité disponible | Available quantity | Retrait des réservations selon moteur. |
| Stock bloqué, réservé | Réservé / À expédier | Reserved / Qty to ship | « À expédier » dépend de l'écran. |
| Mini, point de commande | Seuil d'alerte | Warning level | Pas le MOQ fournisseur. |
| Maxi, cible | Stock idéal | Ideal stock level | Pas une quantité commandée. |
| Assistant de stock | Assistant de stock | Stock helper | Save, application et remise à zéro distincts. |
| Sous le mini | Stock bas | Low stock | Statut du besoin, pas statut de commande. |
| Réappro, besoins | Besoins d'approvisionnement | Replenishment / Supply needs | Achat ou transfert : lire la couverture. |
| Déjà commandé | En attente de réception | Waiting for reception | Vérifier achat et reliquat. |
| Ce qui arrive | Produits attendus | Expected products | Pas du physique reçu. |
| Couverture | Date prévue d'arrivée | Estimated time of arrival / ETA | Prévision lue, pas promesse de livraison. |
| Rayon, casier, adresse | Emplacement | Shelf location / Bin location | Pas bac de picking. |
| Stockage multi-emplacements | Stockage chaotique | Chaotic storage | Emplacements et sources requis selon produit. |
| Lot, série, DLC | Traçabilité | Lot / Serial number / Expiration date | Pas une vague. |
| Produit lié, doublon de référence | Alias | Alias / Master product | Ne pas sommer le stock de l'alias et du maître. |
| Pack commercial, kit | Kit et composants | Kit / Components | Pas le colisage d'achat. |
| Réassort réserve vers picking | Recommandation de transfert | Stock transfer recommendations | Besoin proposé, pas transfert créé. |
| TR, navette, transfert | Transfert de stock | Stock transfers | Création puis application/réception distinctes. |
| Mouvement, entrée, sortie | Mouvement de stock | Stock movement | Delta, pas document de transfert nécessairement. |
| Ajuster | Nouveau mouvement | New Stock Movement | Distinguer l’entrée, la sortie et le transfert selon le geste. |
| Inventaire, comptage | Inventaire | Stock take | Document de comptage, pas Barcode inventory. |
| Inventaire complet / partiel | Mode complet / partiel | Full / Partial | Non-scannés à examiner avant validation. |
| Comptage tournant | Sélection de comptage | Cycle count | Sélection des produits, pas troisième mode. |
| Compter puis appliquer | Scanner / Appliquer / Valider | Scan Products / Apply / Validate | Trois gestes distincts. |

## Achats et retours

| Marchand | Écran / français | Anglais | Distinction utile |
|---|---|---|---|
| CF, BC, bon de commande, PO | Commande fournisseur | Purchase order / PO | Un fournisseur et dépôt destinataire lus. |
| Achat pas encore engagé | Brouillon | Draft | Pas un arrivage. |
| En cours chez le fournisseur | Attendue | Expected | Ne prouve pas un e-mail envoyé. |
| Prévenir le fournisseur | Notifier | Notify | Effet externe ; différent de passer en Expected. |
| Fournisseur de l'article | Association produit/fournisseur | Product / Supplier association | Principal, associé et actif distincts. |
| Tarif, PA | Prix d'achat | Buying price | Prix par colis sur un PO. |
| Carton, conditionnement | Unités par colis / Colisage | Pack qty / Pack quantity | Nombre d'unités dans un colis d'achat. |
| Minimum article | Quantité minimale | MOQ | Distinct du minimum monétaire fournisseur. |
| Franco | Seuil de port offert | Free carriage / Free shipping threshold | Montant avec devise et HT lu ; libellé courant à vérifier. |
