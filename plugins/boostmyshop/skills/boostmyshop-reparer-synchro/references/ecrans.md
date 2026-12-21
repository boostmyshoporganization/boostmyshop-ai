# Où agir dans Boostmyshop

Chemins par métier, libellés anglais entre parenthèses. Mots du marchand : [glossaire.md](glossaire.md).
Pour un chemin non vérifié à l'écran, indiquer le niveau de menu connu et préciser ce qu'il reste à vérifier.
Un bouton visible ne prouve ni le droit d'agir ni la disponibilité de l'action via votre assistant IA.
Une preuve nouvelle dans l’écran actuel prime ces réserves ; ne copier aucun contenu de ligne client.

## Diagnostiquer une commande

| Besoin | Chemin français (anglais) | Preuve / réserve |
|---|---|---|
| Suivi et confirmation au canal | Ventes > Expéditions (Sales > Shipments) | grille vue ; Delivery status, Trackings et Confirmed to sales channel séparés ; un rafraîchissement du suivi n'est pas un renvoi au canal. |

## Réparer une synchro

| Besoin | Chemin français (anglais) | Preuve / réserve |
|---|---|---|
| Activation et contexte | Intégrations > [intégration] > General (Integrations > [integration] > General) | Vérifier les formulaires dans l'écran actuel, selon le connecteur. |
| Exécution, planification, erreurs | Integrations > [intégration] > Feeds / Feed History / Items in error | Panneaux non vérifiés à l'écran. Pour Sync error logs ou Feed execution logs, vérifier l'accès dans myF. |
| Relancer un flux | Integrations > Action ; fiche > Feeds | Vérifier les codes des flux proposés pour l'intégration. |
| Mappings transport, paiement, statut | Integrations > [intégration] | Parent vérifié ; **trois chemins précis non explorés**, ne pas inventer d'onglet. Un mapping local n'est pas une reprise de flux. |
| Commandes non importées, éléments ignorés | Orders not imported / Items ignored | Emplacement exact non vérifié à l'écran. |

## Autres lectures et actions hors vague

| Besoin | Chemin français (anglais) | Preuve / réserve |
|---|---|---|
| Étiquettes et manifestes | Sales > Shipping labels / Sales > Manifest | Sales > Shipping labels ouvre Carrier accounts ; Sales > Manifest affiche EDI Status. Les réglages transporteur, Automatic manifests et les actions documentaires restent non explorés. |
