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
Les écrans du tableau servent à appliquer ou vérifier le plan. Si un champ manque à l’écran, le dire et le faire contrôler dans myF.

## Actions construites

| Clé / préparateur | Quand la proposer et quoi lire | Aperçu ou plan à saisir dans myF | Classe prévue | Relecture ; écran si refus ou choix manuel |
|---|---|---|---|---|
| `myf_prepare_channel`, `action: run_feed` | Stock/suivi non publié après diagnostic ; lire santé, flux et dernier run, intégration et code exacts. | Direction, sélection, statut non actif, effets stock/suivi et notifications, absence de réparation de mapping. | 3 | Santé, nouveau run puis résultat métier ; en file ne signifie pas terminé. **Écran :** Integrations > Manage integrations > [intégration] > Feeds > Execute now. |
| `myf_prepare_channel`, `action: mapping` | Code livraison/paiement/statut sans correspondance ; lire l’erreur. Utiliser l’aperçu ou l’écran de configuration pour la correspondance actuelle. | Table avant/après, code source/cible, conservation des autres lignes ; aucun retry implicite. | 1 | Utiliser l’effet attesté par le reçu ou contrôler le mapping à l’écran myF. Faute de preuve, dire « configuration du mapping non relue ». Relire l’erreur séparément avec la santé du canal. **Écran :** Integrations > [intégration] > Configuration > Order import and update > Shipping methods / Payment methods / Order status mapping. |
| `myf_prepare_shipment`, `action: refresh_delivery_status` | Statut de livraison périmé ; lire expédition, suivi, transporteur et état courant. | Expéditions identifiées et actualisation du suivi ; aucun renvoi canal, nouveau colis ou label. | 1 | `myf_find_shipments` : relire le statut exposé et la date d’expédition. Pour la date de mise à jour du suivi, utiliser le reçu ou Sales > Shipments > [expédition] > Trackings. Sinon, dire « date de mise à jour non relue ». Pour la transmission au canal, vérifier Integrations > [intégration] > Shipments et la preuve côté canal. Sinon, dire « transmission non vérifiée ». **Écran :** Sales > Shipments > [expédition] > Update tracking status. |

<a id="a-faire-dans-myf"></a>
## À faire dans myF

Aucun aperçu du connecteur pour ces gestes, même si un outil liste leur nom. Nommer le geste demandé, montrer les données lues
et l’écran indiqué. Ne pas le remplacer par une autre écriture. Si le serveur a refusé, relayer son motif. Relire après le geste.

| Geste | À lire et montrer avant | Écran myF | Relecture après le geste |
|---|---|---|---|
| <a id="prepare-channel-retry-import"></a>**Reprendre l’import d’une commande** (`retry_import`) | Commande absente de myF avec erreur identifiée ; lire référence et erreur de la bonne intégration. Une seule reprise par erreur ; Réimporter ne concerne qu’une commande déjà dans myF. | **À faire dans myF :** Intégrations > Commandes non importées > Réessayer (Integrations > Orders not imported > Retry). | Chercher la commande et lire le run ; son absence reste qualifiée selon la portée. |
| <a id="prepare-channel-retry-errors"></a>**Reprendre des erreurs de synchronisation** (`retry_errors`) | Cause corrigée ; montrer les erreurs exactes de l’intégration. Signaler les effets possibles : facture, stock, notification, canal. Ne pas reprendre aussi l’import de la même commande. | **À faire dans myF :** Intégrations > Erreurs de synchronisation (Integrations > Items in error > Retry). | Dernier run, erreurs et résultat métier ; ignoré ne signifie pas corrigé. |
| <a id="prepare-channel-resync-item"></a>**Resynchroniser un objet précis** (`resync_item`) | Lire intégration, type (commande ou produit) et identité externe unique. Ne pas substituer la référence myF à l’identifiant du canal. | **À faire dans myF :** Intégrations > [intégration] > Outils > Importer ou mettre à jour par ID/référence (Integrations > [integration] > Tools). | Run puis objet importé/publié ; côté canal non lu signalé. |
| <a id="prepare-channel-resend-tracking"></a>**Renvoyer un suivi au canal** (`resend_tracking`) | Expédition existante, suivi non publié ; lire expéditions, numéros de suivi et intégration de destination. Aucun nouveau colis ni étiquette. | **À faire dans myF :** Intégrations > [intégration] > Expéditions (Integrations > [integration] > Shipments). | Relire le suivi de l’expédition et le run. Contrôler le marqueur dans Shipments. Chercher séparément la preuve côté canal. Sinon, dire « transmission non vérifiée ». |
| **Ignorer une erreur d’import** (`ignore_errors`) | Lire l’erreur, la commande et la cause encore visible. Ignorer ne corrige pas la cause. | **À faire dans myF :** Intégrations > Commandes non importées > Ignorer (Integrations > Orders not imported > Ignore). | Relire la file dans cette intégration. À défaut, dire « file non relue ». Relire séparément le statut de la commande si elle existe dans myF. |
| <a id="prepare-shipment-mark-channel-confirmed"></a>**Marquer une expédition confirmée au canal** (`mark_channel_confirmed`) | Expéditions déjà confirmées ; lire intégration et preuves d’envoi. Le marqueur n’envoie aucun suivi au canal. | **À faire dans myF :** Intégrations > [intégration] > Expéditions > À jour = Oui (Integrations > [integration] > Shipments > Up to date = Yes). | Relire le marqueur à cet écran. Sinon, dire « marqueur non relu ». |
