# Pièges achats : symptôme, vérification, décision

Suivre les [parcours par action](parcours-actions.md) avant tout geste : appeler le préparateur sans effet
pour une action construite, puis suivre sa réponse actuelle.

| Symptôme / mauvaise conclusion | Vérifier | Bonne réponse / suite |
|---|---|---|
| « Le produit n'est pas dans les besoins, donc aucun achat » | Entrepôt et filtres de Replenishment ; seuils alerte/idéal, ventes et arrivages lus | Des seuils à zéro après une longue rupture peuvent exclure le produit. Nommer le manque vérifié ; lignes explicites au brouillon si le besoin est établi. |
| « Le PO annulé doit réapparaître dans ma vue filtrée » | Filtres et couverture restante ; besoins du même entrepôt | Retirer le filtre trompeur dans Purchasing > Replenishment et relire. Ne pas inventer une réactivation du besoin. |
| « Fournisseur introuvable = panne » | Fournisseur actif, association au produit, sélection du plan, produit arrêté et entrepôt | Purchasing > Suppliers ; Purchasing > Product / Supplier association (Associated, Primary supplier). Signaler la condition manquante sans activer le fournisseur. |
| « Le prix le plus bas est le meilleur » | Prix HT/unité, colisage, MOQ, devise, minimum fournisseur, franco, délai | Comparer les prix unitaires lus et les contraintes ; un prix de colis n'est pas un prix d'unité. Pas de classement avec un prix nul/absent. |
| « Il manque au franco, j'ajoute ce qui suffit » | Écart monétaire renvoyé, besoin réel, arrondis et MOQ | Présenter le choix à l'acheteur, puis refaire le plan/aperçu s'il change les quantités. |
| « Open = livraison à venir » | Statut de chaque PO | Open contient aussi Draft ; seul un PO attendu vérifié entre dans la couverture attendue. |
| « Expected prouve que le fournisseur a le bon » | État de notification si lisible ; réglages groupés si disponibles | Notification et statut sont distincts ; pas de preuve de livraison d'e-mail par le statut. |
| « Complete veut dire stock reçu » | Documents de réception et compteurs, stock du même entrepôt | Une clôture ne crée pas de réception. Dire ce qui a été reçu et ce qui reste non lu. |
| « Je corrige l'ancien prix et tout se recalcule » | Action réellement demandée et prix de la ligne | Modifier une ligne passe par un aperçu ; Restore prices : écran [PO] > Products ou préparateur si demandé, sa réponse fait foi. |
| « Le stock et le CUMP seront forcément à jour après Receive » | Moteur, réglages et stock relus ; indicateurs de valorisation exposés | Ne promettre ni réservation supplémentaire ni valorisation finale immédiate. |

## Colisage et réception

Sans colisage explicite, la conversion à la création peut dépendre du réglage du compte.
L'association affiche Pack qty, MOQ et Buying price. Pour le colisage de chaque ligne du PO,
s'en tenir aux conversions affichées dans l'aperçu.

Sur un PO : unités = quantité de colis × unités par colis ; sous-total HT = colis × prix HT du colis.
Le champ de façade `quantity` représente les unités et doit être cohérent avec `quantity_packs` et
`pack_qty`. Ne pas faire passer un besoin en unités pour un nombre de colis ; ne pas remplacer un
colisage inconnu par 1. MOQ article et minimum monétaire du fournisseur sont distincts.

Selon le moteur, le colisage appliqué à la réception peut différer de celui de la ligne. S'en tenir à l'aperçu.
Y vérifier la conversion, le moteur et les effets, y compris pour les unités défectueuses et les sources de lots.
Si l'aperçu est incomplet, orienter vers [PO] > Receive et y faire vérifier les éléments manquants.
Si la quantité prévue dépasse le reliquat, faire préciser la quantité à réceptionner et refaire l'aperçu
avant de demander l'accord.

## Couverture des achats

Distinguer ce que prouvent les achats et réceptions lus, la couverture partielle d’un contrôle secondaire
et une limite permanente de la source, comme l’historique des révisions de date prévue. Une réception lue
ne suffit pas à dater ces révisions. Conserver un plan de besoins natifs établi même si le contrôle
secondaire des commandes fournisseurs ne permet pas de préciser tous les achats qui le couvrent.

## Projection

Pour Black Friday, Noël ou un événement personnalisé :

1. Lire d'abord les besoins myF et les arrivages ; ils restent des chiffres myF, pas des estimations.
2. Demander, si ces informations manquent, l’événement, la hausse de ventes attendue et le fournisseur (nom ou code) ou les SKU exacts.
3. Appeler `myf_plan_replenishment` avec `quantity: projection`, `event` choisi et `uplift_pct`.
   - Pour `scope: supplier_range`, renseigner `supplier` avec le nom ou le code du fournisseur.
   - Pour `scope: skus`, renseigner `skus` avec une liste non vide de SKU exacts.
   - Pour `event: black_friday` ou `event: christmas`, reprendre les dates calculées par le serveur.
   - Pour `event: custom`, fournir `event_start` et `event_end` d'après les dates données par l'utilisateur.
   - Renseigner `cover_until` si l'utilisateur choisit une fin de couverture distincte de la fin de l'événement.
4. Présenter le périmètre effectivement couvert (20 produits au maximum) et signaler toute lecture partielle.
   Donner les hypothèses, l'estimation renvoyée, les limites d'historique, les délais et les dates limites lus.
5. Faire le choix d'achat sur le plan retenu ; ne pas commander automatiquement une projection.

Les dates limites viennent de la vue `deadlines`. Un délai fournisseur non lu n'autorise pas une date
limite calculée par l'assistant. Une ETA est une arrivée prévue, jamais une promesse de livraison.
