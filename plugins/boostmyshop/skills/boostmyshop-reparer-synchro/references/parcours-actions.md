# Parcours des actions de ce métier

[Qui décide](outils.md#autorite-preparateur) : le préparateur.

<a id="deroule-commun"></a>
## Déroulé commun à chaque action construite

Résoudre d’abord l’identité : ID connu préféré, sinon SKU exact. Puis, pour chaque ligne du tableau :

1. Appeler le préparateur, sans effet ; la réponse du serveur fait foi. Refus, indisponibilité ou jeton absent :
   raison renvoyée, sans en inventer, puis [les quatre replis](ecritures.md#replis) et l’écran de la ligne.
2. Jeton admissible : aperçu en [trois lignes au plus](ecritures.md#apercu-trois-lignes), puis nouveau « oui » explicite citant sa référence.
3. Suivre [l’accord d’écriture](ecritures.md#accord-ecriture) et confirmer la classe renvoyée (`myf_confirm_class_1`, `myf_confirm_class_2`
   ou `myf_confirm_class_3`) avec la référence citée, le jeton et le résumé exacts ; la classe prévue au tableau ne la remplace jamais.
4. Lire le reçu, puis relire comme l’indique la ligne. Après refus ou perte, suivre [les règles après confirmation](ecritures.md#recu-apres-envoi) :
   incident d’abord, aucun rejeu, nouvel envoi ni inverse automatique.

Classe 3 : nouveau oui explicite de l’utilisateur habilité citant la référence de l’aperçu.
Si l’utilisateur refuse l’aperçu, arrêter sans confirmation et conserver le plan copiable. Ne pas changer de classe.
Les écrans du tableau servent à appliquer ou vérifier le plan ; un champ non exploré reste à vérifier dans myF.

## Actions construites

| Clé / préparateur | Quand la proposer et quoi lire | Aperçu ou plan à saisir dans myF | Classe prévue | Relecture ; écran si refus ou choix manuel |
|---|---|---|---|---|
| `myf_prepare_channel`, `action: run_feed` | Stock/suivi non publié après diagnostic ; lire santé, flux et dernier run, intégration et code exacts. | Direction, sélection, statut non actif, effets stock/suivi et notifications, absence de réparation de mapping. | 3 | Santé, nouveau run puis résultat métier ; en file ne signifie pas terminé. **Écran :** Integrations > Manage integrations > [intégration] > Feeds > Execute now. |
| `myf_prepare_channel`, `action: mapping` | Code livraison/paiement/statut sans correspondance ; lire l’erreur. Utiliser l’aperçu ou l’écran de configuration pour la correspondance actuelle. | Table avant/après, code source/cible, conservation des autres lignes ; aucun retry implicite. | 1 | Utiliser l’effet attesté par le reçu ou contrôler le mapping à l’écran myF. Faute de preuve, dire « configuration du mapping non relue ». Relire l’erreur séparément avec la santé du canal. **Écran :** Integrations > [intégration] > Configuration > Order import and update > Shipping methods / Payment methods / Order status mapping. |
| `myf_prepare_channel`, `action: resync_item` | Un objet précis désynchronisé ; lire intégration, type order/product et identité externe unique. | Objet, direction, action induite et effets ; ne pas substituer référence myF à identifiant canal. | 3 | Run puis objet importé/publié ; côté canal non lu signalé. **Écran :** Integrations > [intégration] > Tools > Resynchronize item. |
| `myf_prepare_channel`, `action: retry_errors` | Erreurs identifiées dont la cause est corrigée ; lire error_ids et familles compatibles. | Toutes les erreurs sélectionnées, cause corrigée et effets externes ; pas de double reprise retry_import. | 3 | Dernier run, erreurs et résultat métier ; ignoré ne signifie pas corrigé. **Écran :** Integrations > [intégration] > Items in error > Retry. |
| `myf_prepare_channel`, `action: retry_import` | Commande absente de myF avec erreur order identifiée ; lire référence et erreur de la bonne intégration. | Erreur order unique et effets d’import ; une seule reprise pour la même route/erreur, jamais réimport d’une commande existante. | 3 | Chercher la commande et lire le run ; son absence reste qualifiée selon la portée. **Écran :** Integrations > [intégration] > Orders not imported > Retry. |
| `myf_prepare_channel`, `action: resend_tracking` | Expédition existante, suivi non publié ; lire expéditions et intégration de destination. | IDs d’expédition, suivi lu et portée globale éventuelle du flux ; aucun nouveau colis/label. | 3 | Relire le suivi de l’expédition et le run. Pour le marqueur, contrôler Integrations > [intégration] > Shipments. Chercher séparément la preuve côté canal. Sinon, dire « transmission non vérifiée ». **Écran :** Integrations > [intégration] > Shipments puis Feeds > SHIPPING_CONFIRMATION. |
| `myf_prepare_shipment`, `action: refresh_delivery_status` | Statut de livraison périmé ; lire expédition, suivi, transporteur et état courant. | Expéditions identifiées et actualisation du suivi ; aucun renvoi canal, nouveau colis ou label. | 1 | `myf_find_shipments` : relire le statut exposé et la date d’expédition. Pour la date de mise à jour du suivi, utiliser le reçu ou Sales > Shipments > [expédition] > Trackings. Sinon, dire « date de mise à jour non relue ». Pour la transmission au canal, vérifier Integrations > [intégration] > Shipments et la preuve côté canal. Sinon, dire « transmission non vérifiée ». **Écran :** Sales > Shipments > [expédition] > Update tracking status. |

## Aperçu seul : aucune confirmation

Un oui ou une classe théorique ne rendent aucune des lignes suivantes exécutable.
Montrer seulement l’aperçu s’il est disponible, sinon le plan informatif ; aucune mutation ni jeton promis.

| Clé / préparateur | Quand et lecture | Aperçu | Confirmation et repli |
|---|---|---|---|
| `myf_prepare_shipment`, `action: mark_channel_confirmed` | Marquage administratif d’expéditions déjà confirmées ; lire intégration et preuves d’envoi. | IDs et marqueur avant/après ; aucun envoi du suivi au canal. | **Aperçu seul**, confirmation interdite, même après oui ; Integrations > [intégration] > Shipments > Up to date = Yes. Après le geste manuel, relire le marqueur dans cet écran. Sinon, dire « marqueur non relu ». |

## Gestes dans le back-office

| Geste | Lecture préalable | Écran myF | Vérifications après le geste |
|---|---|---|---|
| `myf_prepare_channel`, `action: ignore_errors` | Lire l’erreur, la commande et la cause encore visible. | Si le serveur a refusé, relayer son motif. **Geste manuel :** Integrations > [intégration] > Orders not imported > Ignore. | Relire la file dans cette intégration après le geste manuel. À défaut, dire « file non relue ». Relire séparément le statut de la commande si elle existe dans myF. |
