# Où agir dans Boostmyshop

Chemins par métier, libellés anglais entre parenthèses. Mots du marchand : [glossaire.md](glossaire.md).
Si un libellé diffère à l'écran, indiquer le niveau de menu connu et préciser le réglage à vérifier.
Préparation de commandes et Manifest se trouvent sous Expédier (Shipping) ou Ventes (Sales) selon l’affichage de myF.
Un bouton visible ne prouve ni le droit d'agir ni la disponibilité de l'action via votre assistant IA.
L’écran actuel prime ces indications ; ne copier aucun contenu de ligne client.

## Diagnostiquer une commande

| Besoin | Chemin français (anglais) | À vérifier dans l’écran |
|---|---|---|
| Suivi et confirmation au canal | Ventes > Expéditions (Sales > Shipments) | Lire séparément Delivery status, Trackings et Confirmed to sales channel ; un rafraîchissement du suivi n'est pas un renvoi au canal. |

## Réparer une synchro

| Besoin | Chemin français (anglais) | À vérifier dans l’écran |
|---|---|---|
| Activation et contexte | Intégrations > [intégration] > General (Integrations > [integration] > General) | Vérifier les formulaires dans l'écran actuel, selon le connecteur. |
| Exécution, planification, erreurs | Integrations > [intégration] > Feeds / Feed History / Items in error | Vérifier flux, heure et erreur. Pour Sync error logs ou Feed execution logs, vérifier l'accès dans myF. |
| Relancer un flux | Integrations > Action ; fiche > Feeds | Vérifier les codes des flux proposés pour l'intégration. |
| Mappings transport, paiement, statut | Integrations > [intégration] | Vérifier le réglage affiché. Un mapping local ne relance pas le flux. |
| Commandes non importées, éléments ignorés | Intégrations > Commandes non importées (Integrations > Orders not imported) ; Items ignored | Vérifier la raison affichée. Réessayer ou ignorer se fait dans myF. |

## Autres lectures et actions hors vague

| Besoin | Chemin français (anglais) | À vérifier dans l’écran |
|---|---|---|
| Étiquettes et manifestes | Sales > Shipping labels / Sales > Manifest | Sales > Shipping labels ouvre Carrier accounts ; Sales > Manifest affiche EDI Status. Vérifier les réglages du transporteur et Automatic manifests. |
