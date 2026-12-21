# Synchro : flux, mappings et gestes manuels

Avant toute action, suivre [le déroulé commun](parcours-actions.md#deroule-commun) et la ligne de l’action ; aucune exécution promise avant l’aperçu.
Deux actions construites côté canal : mapping (classe 1) et run_feed (classe 3), plus refresh_delivery_status (classe 1) sur l’expédition. Reprendre une erreur ou un import, resynchroniser un objet et renvoyer un suivi : [à faire dans myF](parcours-actions.md#a-faire-dans-myf).
Aucun autre appel pour contourner un refus ou remplacer un geste.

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
| Marquer une expédition confirmée | Suivre le [geste dans myF](parcours-actions.md#prepare-shipment-mark-channel-confirmed). Le marquage n’envoie rien au canal. |
| Planification de flux | **Geste d’écran** ; Integrations > Manage integrations > [intégration] > Feeds / Schedule. Horaires/fuseau à vérifier sur le connecteur ; aucune promesse de modifier le planning. |
| Correction et reprise Fix | Geste d’écran : Items in error > Fix ; aucun appel ni remplacement implicite de toute la table |
| Stock à renvoyer | Geste d’écran : Inventory sync / Sync Inventory > Force to outdated ; distinct du lancement export |
| Supprimer erreurs / confirmer avoirs | Gestes d’écran : Items in error / Creditmemos ; garder les preuves |

Vérifier le formulaire de mapping affiché. Garder les autres correspondances,
nommer les contrôles non faits et ne jamais reconstruire une configuration dont les secrets sont masqués.
`retry_import` et `retry_errors` peuvent viser la même erreur order/route : une seule reprise manuelle, jamais les deux.
Après geste manuel : `myf_get_feed_run` last, santé ciblée et objet métier ; preuve côté canal non lue signalée.
