# Préparation : gestes disponibles et replis

Les capacités ci-dessous restent conditionnelles ; relayer tout aperçu en [trois lignes](ecritures.md#apercu-trois-lignes).

Avant toute action, suivre les [parcours et verdicts](parcours-actions.md). Ils donnent quand proposer le geste,
les lectures utiles, l’aperçu, la confirmation ou son interdiction et l’écran de chaque action.

Pour créer, ajouter ou retirer des commandes, ajuster, clôturer ou supprimer une vague, confirmer le picking,
préparer une mission ou régler le banc, appeler le préparateur construit correspondant. La réponse actuelle du serveur
décide : refus/indisponibilité → raison serveur puis écran ; aperçu et jeton admissible → nouveau oui citant la référence de l’aperçu, confirmation de la classe renvoyée et relecture.
Un scan de mission reste additif et physique ; ne pas rejouer un scan après incident. Tags : métier commande, classe renvoyée par l’aperçu.

## Trois modes, mêmes limites de l’assistant

Appeler le préparateur pour le mode construit demandé. En cas de refus, donner sa raison et l’écran : In stock / Partial >
Create a new batch / Add to existing batch. Pour exécuter une règle, indiquer Sales > Order preparation > Batch helper > [règle].
Relire les vagues et les références restant à expédier exposées après le geste manuel. Vérifier les autres appartenances dans Sales > Order preparation > [vague] ou les signaler non relues.
Le contexte utilisateur peut changer de dépôt ; la création native sans ID renvoyé exige une relecture,
jamais une seconde création. Les [modes](vagues-et-modes.md) détaillent règles, tâche et assistant de vague.

## Gestes dans le back-office

Pour `flush_shipped`, relayer le motif de refus si le serveur en a renvoyé un. Indiquer Sales > Order preparation >
In progress > Flush shipped orders. Relire les lignes concernées dans In progress après la purge. Sinon, dire « lignes purgées non relues ».

| Sans préparateur : aucun appel | Écran myF |
|---|---|
| `ship_all` | Sales > Order preparation > [vague] > Ship all orders ; peut créer facture, expédition et labels |
| Liste de prélèvement | Sales > Order preparation > Active batches > [vague] > Print picking list. Suivre [le parcours de vérification](parcours-actions.md#prepare-wave-print-picking). |
| `download_labels` | [vague terminée] > Download all labels ; aucun téléchargement garanti sans effet |
| `pack`, `generate_label`, `cancel_label`, `quick_pack`, `skip_label` | Sales > Order preparation > Packing ; libellé/action à vérifier, aucun label créé pour tester |
| `fix` | New batches / Active batches > Fix ; garder les preuves avant correction |
| Créer/modifier/supprimer une règle | Batch helper > Edit rules ; ne pas promettre un planning |
| Lancement manuel du flux | Integrations > [système] > Schedule > AUTOMATIC_BATCH. L’utilisateur effectue le lancement dans myF. |
| Chariot `assign_cart` / `remove_cart` | Web mobile > préparation > [vague] ; sous-écran à vérifier, bac du banc distinct |

La présence d’un bouton n’établit ni droits ni disponibilité. Les détails non explorés gardent leur réserve.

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
