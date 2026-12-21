# Commande et retour client : corrections et refus

Avant toute action, suivre [le déroulé commun](parcours-actions.md#deroule-commun) et la ligne de l’action ; aucune exécution promise avant l’aperçu.

## Corrections construites à préparer

- Adresse : `myf_prepare_order` / `address`, `ids`, `address_kind`, champs street/postal_code/city/country
  effectivement demandés et validés. Classe 1. Lire l’avant/après dans l’aperçu. Pour vérifier l’effet, utiliser
  le reçu ou Sales > Orders > [commande] > Overview > Shipping Address / Billing Address. Sinon, dire « adresse non relue ».
- Clôture forcée `complete`, `ids` : classe 2 ; sur demande explicite ; aucune expédition déduite.
- Tags `tag_add` / `tag_remove` : classe 1 ; lien commande/tag distinct du catalogue.
  Une création de tag absent doit figurer dans l’aperçu et l’accord (`create_tag_if_missing`).
- Notes : parcours Organizer de la skill boostmyshop-point-du-jour,
  ou `myf_prepare_note` sur objet sales_order identifié ; lire les notes ouvertes d’abord, classe 1.

## Annulation de lignes, gestes manuels et reports

- Annulation de lignes : [parcours construit](parcours-actions.md#prepare-order-cancel-lines), pour certaines unités seulement.
- Bloquer, débloquer, annuler toute la commande, réimporter, changer de transporteur, passer en traitement, changer le dépôt ou le produit d’une ligne : [à faire dans myF](parcours-actions.md#a-faire-dans-myf).

Retour client : lire les lignes exposées avec `myf_find_returns`. Vérifier les quantités reçues dans Sales > Customer returns > [retour], ou les signaler non relues. Pour créer un retour, indiquer
Sales > Orders > [commande] > Returns. Pour réceptionner ou traiter, indiquer Sales > Customer returns > [retour]
puis Receive ou Process selon le geste demandé. Après la saisie, relire le retour et le stock concerné pour éviter
une double entrée. Vérifier séparément l’avoir, le remboursement ou l’échange.

Pour une commande absente, les reprises d’import relèvent de synchro ; ne pas utiliser Reimport qui remplace l’existante.

| Écran seulement, sans préparateur | Chemin myF et limite |
|---|---|
| Suppression de commande `delete` | Sales > Orders > [commande] > Delete ; aucune confirmation, suppression distincte d’annulation |
| Création de facture `invoice` | Sales > Orders > [commande] > Invoice / New Invoice ; aucun aperçu ni facture promis |
| Envoi de facture `invoice_notify` | Sales > Invoices > Send invoice email ; aucun e-mail envoyé |
| Expédition manuelle `ship_manual` | Sales > Orders > [commande] > New Shipment ; aucune expédition annoncée sans relecture |
| Produit offert `add_free_product` | Sales > Orders > [commande] > Add Free Product ; aucun ajout annoncé sans relecture |
| Notification d’une tâche | Organizer > [tâche] > Notify assignee ; une note ne l’envoie pas |
| Étiquette | Sales > Order preparation > Packing ou Sales > Shipments > [expédition] ; choisir l’action affichée |
| Réservation manuelle | Products > [produit] > Orders to ship > Stock Allocation ; vérifier la quantité affichée |

Après une saisie manuelle, relire le détail public de l’objet selon le geste. Pour un document absent de cette lecture, contrôler Sales > Orders > [commande] > Documents ou le signaler non lu.
L’absence d’un champ d’annulation ne prouve pas zéro annulé ; une page vide ne prouve pas une suppression.

## Accord, reçu et replis

Suivre [l’accord d’écriture](ecritures.md#accord-ecriture), puis en cas de refus [les quatre replis](ecritures.md#replis) avec l’écran du geste.
