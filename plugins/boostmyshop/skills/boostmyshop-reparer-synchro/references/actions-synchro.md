# Synchro : reprise réellement montée et écrans

Suivre d’abord [les parcours par action](parcours-actions.md) ; la réponse du préparateur fait foi.
Les capacités ci-dessous restent conditionnelles ; relayer tout aperçu en [trois lignes](ecritures.md#apercu-trois-lignes).

Suivre les [parcours par action](parcours-actions.md) pour les six actions construites : mapping, resync_item,
retry_errors, retry_import, resend_tracking et run_feed. **Appeler le préparateur sans effet**, puis lire sa réponse actuelle.
Refus/indisponibilité : raison serveur puis écran ; aperçu avec jeton admissible : montrer les effets, attendre le nouveau oui citant sa référence,
confirmer la classe renvoyée et relire. Mapping en classe 1 ; reprises en classe 3 : nouveau oui explicite de l’utilisateur habilité citant la référence de l’aperçu.
Ne jamais promettre le lancement avant l’aperçu ni utiliser un autre appel pour contourner un refus.

## Disponibilité et lancement

Utiliser seulement le flux proposé par cette intégration, puis la réponse du préparateur.
Ce qui est admis sur une intégration ne vaut pas pour les autres. Pas de nouveau lancement si déjà en file/en cours.
Après confirmation, lire le reçu. Pour un mapping, vérifier la correspondance attestée dans le reçu ou contrôler l’écran de Configuration ci-dessous. Sinon, dire « configuration du mapping non relue ». Pour un flux, relire l’exécution puis chercher une preuve distincte du résultat métier.

## Mappings et actions manuelles

| Correspondance / demande | Écran et contrôle |
|---|---|
| Transport à l’import | Integrations > [intégration] > Configuration > Order import and update > Shipping methods mapping ; source et cible exactes |
| Paiement | Même section > Payment methods mapping ; jokers non présumés |
| Statut | Même section > Order status mapping ; action et Apply for update distincts du statut |
| Transporteur publié | Configuration > Shipping confirmation > Carrier code mapping ; distinct du mapping entrant |
| Ignorer une erreur | `ignore_errors` : relayer le motif si le serveur a refusé. Integrations > [intégration] > Orders not imported > Ignore, puis relire la file dans cet écran après le geste manuel. Sinon, dire « file non relue ». |
| Marquer une expédition confirmée | `myf_prepare_shipment`, `mark_channel_confirmed` : aperçu seul ; Shipments > Up to date = Yes ; aucun envoi au canal |
| Planification de flux | **Geste d’écran** ; Integrations > Manage integrations > [intégration] > Feeds / Schedule. Horaires/fuseau à vérifier sur le connecteur ; aucune promesse de modifier le planning. |
| Correction et reprise Fix | Geste d’écran : Items in error > Fix ; aucun appel ni remplacement implicite de toute la table |
| Stock à renvoyer | Geste d’écran : Inventory sync / Sync Inventory > Force to outdated ; distinct du lancement export |
| Supprimer erreurs / confirmer avoirs | Gestes d’écran : Items in error / Creditmemos ; garder les preuves |

Les formulaires de mapping restent à vérifier à l’écran. Garder les autres correspondances,
nommer les contrôles non vérifiés et ne jamais reconstruire une configuration dont les secrets sont masqués.
`retry_import` et `retry_errors` peuvent viser la même erreur order/route : une seule reprise manuelle, jamais les deux.
Après geste manuel : `myf_get_feed_run` last, santé ciblée et objet métier ; preuve côté canal non lue signalée.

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
