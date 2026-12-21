# Préparation : gestes disponibles et replis

Avant toute action, suivre [le déroulé commun](parcours-actions.md#deroule-commun) et la ligne de l’action ; aucune exécution promise avant l’aperçu.

Un scan de mission reste additif et physique ; ne pas rejouer un scan après incident. Tags : métier commande, classe renvoyée par l’aperçu.

## Trois modes, mêmes limites de l’assistant

Créer ou compléter une vague est [à faire dans myF](parcours-actions.md#a-faire-dans-myf), comme créer une mission, ajouter une commande au poste et régler l’opérateur, le dépôt courant ou l’emplacement de packing.
Pour exécuter une règle, indiquer Sales > Order preparation > Batch helper > [règle].
Relire les vagues et les références restant à expédier exposées après le geste manuel. Vérifier les autres appartenances dans Sales > Order preparation > [vague] ou les signaler non relues.
Le contexte utilisateur peut changer de dépôt ; la création native sans ID renvoyé exige une relecture,
jamais une seconde création. Les [modes](vagues-et-modes.md) détaillent règles, tâche et assistant de vague.

## Gestes dans le back-office

Pour `flush_shipped`, relayer le motif de refus si le serveur en a renvoyé un. Indiquer Sales > Order preparation >
In progress > Flush shipped orders. Relire les lignes concernées dans In progress après la purge. Sinon, dire « lignes purgées non relues ».

| Geste à terminer dans myF | Écran myF |
|---|---|
| `ship_all` | Sales > Order preparation > [vague] > Ship all orders ; peut créer facture, expédition et labels |
| Liste de prélèvement | Sales > Order preparation > Active batches > [vague] > Print picking list. Suivre [le parcours de vérification](parcours-actions.md#prepare-wave-print-picking). |
| `download_labels` | [vague terminée] > Download all labels ; aucun téléchargement garanti sans effet |
| `pack`, `generate_label`, `cancel_label`, `quick_pack`, `skip_label` | Sales > Order preparation > Packing ; choisir l’action affichée, aucun label créé pour tester |
| `fix` | New batches / Active batches > Fix ; garder les preuves avant correction |
| Créer/modifier/supprimer une règle | Batch helper > Edit rules ; ne pas promettre un planning |
| Lancement manuel du flux | Integrations > [système] > Schedule > AUTOMATIC_BATCH. L’utilisateur effectue le lancement dans myF. |
| Chariot `assign_cart` / `remove_cart` | Web mobile > préparation > [vague] ; suivre l’écran affiché, bac du banc distinct |

La présence d’un bouton n’établit ni droits ni disponibilité. Si un détail n’est pas visible, le préciser.

## Replis

En cas de refus, suivre [les quatre replis](ecritures.md#replis) avec l’écran du geste.
