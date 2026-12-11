# Commande et retour client : corrections et refus

Suivre d’abord [les parcours par action](parcours-actions.md) ; la réponse du préparateur fait foi.
Les capacités ci-dessous restent conditionnelles ; relayer tout aperçu en [trois lignes](ecritures.md#apercu-trois-lignes).

Lire les [parcours par clé](parcours-actions.md) avant tout engagement : réponse serveur, lectures,
aperçu/plan, confirmation admissible et écran. Les actions construites suivent la réponse actuelle du préparateur.

## Corrections construites à préparer

- Adresse : `myf_prepare_order` / `address`, `ids`, `address_kind`, champs street/postal_code/city/country
  effectivement demandés et validés. Classe 1. Lire l’avant/après dans l’aperçu. Pour vérifier l’effet, utiliser
  le reçu ou Sales > Orders > [commande] > Overview > Shipping Address / Billing Address. Sinon, dire « adresse non relue ».
- Clôture forcée `complete`, `ids` : classe 2 ; sur demande explicite ; aucune expédition déduite.
- Tags `tag_add` / `tag_remove` : classe 1 ; lien commande/tag distinct du catalogue.
  Une création de tag absent doit figurer dans l’aperçu et l’accord (`create_tag_if_missing`).
- Notes : parcours Organizer de la skill boostmyshop-point-du-jour,
  ou `myf_prepare_note` sur objet sales_order identifié ; lire les notes ouvertes, puis aperçu, nouveau oui citant sa référence, classe 1 et relecture.

## Préparation actuelle, aperçus seuls et reports

Annulation de lignes et gestes à classe dynamique hold/unhold/cancel/reimport/shipping :
appeler leur préparateur sans effet. Ne pas promettre leur exécution avant l’aperçu. Si le serveur refuse ou annonce
l’indisponibilité, donner sa raison puis l’écran de la ligne. Avec jeton admissible : aperçu, nouveau oui citant sa référence, confirmation de sa classe et relecture.
Retour client : lire les lignes exposées avec `myf_find_returns`. Vérifier les quantités reçues dans Sales > Customer returns > [retour], ou les signaler non relues. Pour créer un retour, indiquer
Sales > Orders > [commande] > Returns. Pour réceptionner ou traiter, indiquer Sales > Customer returns > [retour]
puis Receive ou Process selon le geste demandé. Après la saisie, relire le retour et le stock concerné pour éviter
une double entrée. Vérifier séparément l’avoir, le remboursement ou l’échange.

Processing, line_warehouse et replace_line sont **aperçus seuls** : aucun accord exécutable ; voir leurs trois parcours.
Pour une commande absente, les reprises d’import relèvent de synchro ; ne pas utiliser Reimport qui remplace l’existante.

| Écran seulement, sans préparateur | Chemin myF et limite |
|---|---|
| Suppression de commande `delete` | Sales > Orders > [commande] > Delete ; aucune confirmation, suppression distincte d’annulation |
| Création de facture `invoice` | Sales > Orders > [commande] > Invoice / New Invoice ; aucun aperçu ni facture promis |
| Envoi de facture `invoice_notify` | Sales > Invoices > Send invoice email ; aucun e-mail envoyé |
| Expédition manuelle `ship_manual` | Sales > Orders > [commande] > New Shipment ; aucune expédition annoncée sans relecture |
| Produit offert `add_free_product` | Sales > Orders > [commande] > Add Free Product ; aucun ajout annoncé sans relecture |
| Notification d’une tâche | Organizer > [tâche] > Notify assignee ; une note ne l’envoie pas |
| Étiquette | Sales > Order preparation > Packing ou Sales > Shipments > [expédition] ; action exacte à vérifier |
| Réservation manuelle | Products > [produit] > Orders to ship > Stock Allocation ; sous-écran historique non revalidé |

Après une saisie manuelle, relire le détail public de l’objet selon le geste. Pour un document absent de cette lecture, contrôler Sales > Orders > [commande] > Documents ou le signaler non lu.
L’absence d’un champ d’annulation ne prouve pas zéro annulé ; une page vide ne prouve pas une suppression.

## Accord et reçu

Après un aperçu et un jeton admissible : lire les faits et relayer l’aperçu en trois lignes au plus. Suivre [l’accord d’écriture](ecritures.md#accord-ecriture). Attendre le nouveau oui citant la référence de l’aperçu, transmettre la référence citée, le jeton et le résumé exacts à la classe renvoyée, puis lire le reçu et l’état métier. Jeton : 10 minutes, usage unique ; expiration avant envoi → nouvel aperçu et oui.
Si l’utilisateur refuse, arrêter sans confirmation. Après incident d’envoi : pas de nouvel aperçu pour rejouer.
Refus/perte annoncés d’abord ; effet prouvé = fait en partie, refus sans effet prouvé = échec,
perte ou relecture impossible = inconnu, à vérifier dans myF. Un effet relu n’efface jamais l’incident.

## Replis

- Lecture seule : plan et écran ; mode actions lors d’une reconnexion seulement si souhaitée.
- Droit myF refusé : nommer le droit renvoyé, plan/écran, utilisateur habilité ou administrateur myF ; aucune reconnexion remède.
- Action désactivée : plan/écran et administrateur du compte ; aucun changement de classe ou de connexion.
- Rien à changer : montrer la valeur lue puis arrêter, aucun doublon.
- Donnée critique non lue : nommer le manque ; lectures admises ou écran, aucun chiffre/identifiant inventé.
- Refus/indisponibilité du préparateur : raison effectivement renvoyée par le serveur, puis écran de sa ligne ;
  ne pas substituer une cause supposée à la réponse actuelle, ni contourner le refus.
- Après envoi : séparer vérifié/incertain/non tenté, contrôle dans myF et aucun rejeu ; ne pas dire « rien modifié » sans preuve.

Règles complètes : [écritures et reçu](ecritures.md#recu-apres-envoi). Le chemin renvoyé par le serveur prime un ancien libellé.
