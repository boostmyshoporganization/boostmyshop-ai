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

## Actions construites : lectures et limites

| Clé / préparateur | Quand la proposer et quoi lire | Aperçu ou plan à saisir dans myF | Classe prévue | Relecture ; écran si refus ou choix manuel |
|---|---|---|---|---|
| `myf_prepare_order`, `action: address` | Identifier la commande et le type d’adresse. Lire l’adresse initiale dans l’aperçu ou à l’écran myF. | Champs autorisés avant/après ; aucune modification transporteur ni régénération d’étiquette. | 1 | Prendre l’avant/après dans l’aperçu et l’effet attesté dans le reçu. Contrôler l’adresse dans le panneau Shipping Address ou Billing Address. Faute de preuve, dire « adresse non relue ». **Écran :** Sales > Orders > [commande] > Overview > Shipping Address / Billing Address > Edit. |
| `myf_prepare_order`, `action: cancel_lines` | Abandon demandé de certaines unités ; lire lignes, restant ouvert, annulé, facturé/expédié et réservations. | Lignes appartenant au parent, unités annulées et réservation après ; jamais unités déjà expédiées. | 2 | `myf_read_orders` (`view: detail`) : relire le restant à expédier et les réservations exposés. Une ligne hors gestion de stock peut garder ses quantités administratives sans compteurs d’entrepôt. Elle ne peut pas être la cible. Sur une commande mixte, le serveur peut fournir l’aperçu d’une ligne comptable mais refuse la confirmation d’une annulation par ligne. Présenter le refus, sans autre appel de confirmation. Vérifier les unités annulées dans le reçu ou Sales > Orders > [commande] > Overview > ITEMS. Faute de preuve, dire « unités annulées non relues ». **Écran :** Sales > Orders > [commande] > Overview > ITEMS > Cancel n units. |
| `myf_prepare_order`, `action: cancel` | Annulation totale demandée ; lire état natif, préparation, compteurs, intégration et effets externes. | Avant/après, réservations et effets externes par objet ; classe 2 si l’effet reste local, sinon classe 3 ; aucun retour arrière promis. | donnée par l’aperçu | Détail, lignes, réservations et effets réellement observés ; aucun effet déduit du seul statut. **Écran :** Sales > Orders > [commande] > Overview > Cancel. |
| `myf_prepare_order`, `action: complete` | Clôture forcée expressément demandée ; lire détail, lignes ouvertes et réservations. | Reliquat abandonné et conséquences ; clôture irréversible, aucune expédition fictive. | 2 | `myf_read_orders` detail : statut, lignes et réservations ; Complete ne prouve pas expédié. **Écran :** Sales > Orders > [commande] > Overview > Force to complete. |
| `myf_prepare_order`, `action: hold` | Suspendre une commande identifiée ; lire état, banc, réservations et hooks d’intégration. | Mise en attente et effets par objet ; classe 1 si l’effet reste local, sinon classe 3. Inverse unhold soumis à un autre accord. | donnée par l’aperçu | Détail : statut, réservations et onglet estimé s’ils sont exposés. Contrôler la file réelle dans Sales > Order preparation et les effets externes dans le reçu ou chez le canal. **Écran :** Sales > Orders > [commande] > Overview > Hold. |
| `myf_prepare_order`, `action: reimport` | Commande existante à reconstruire depuis sa source ; lire intégration et protections facture/expédition/split. | Suppression avant recréation, nouvel ID possible, effets et absence d’inverse ; classe 2 si l’effet reste local, sinon classe 3. | donnée par l’aperçu | Demander une preuve fraîche du remplacement dans le reçu et la relecture. Le détail reconstruit seul ne prouve ni le remplacement ni un mouvement physique. Lire l’impact stock séparément. Si la relecture ne permet pas de trancher, dire « résultat non vérifié ». Jamais de second import pour vérifier. **Écran :** Sales > Orders > [commande] > Overview > Reimport. |
| `myf_prepare_order`, `action: shipping` | Méthode/relais erroné ; lire méthode exacte disponible, sélection du relais et expédition en cours. | Méthode/relais avant/après, effet local ou hooks ; classe 1 si l’effet reste local, sinon classe 3 ; aucune nouvelle étiquette. | donnée par l’aperçu | En `view: detail` de `myf_read_orders`, relire le libellé du transporteur et les expéditions exposées. Pour la méthode exacte et le relais, utiliser le reçu ou Sales > Orders > [commande] > Overview > Shipping. Sinon, dire « méthode exacte ou relais non relu ». **Écran :** Sales > Orders > [commande] > Overview > Shipping > Change shipping method. |
| `myf_prepare_order`, `action: tag_add` | Marquer des commandes identifiées pour le suivi ; lire tags actuels et catalogue. | Tag, cibles et création de catalogue uniquement si create_tag_if_missing accepté ; pas de notification. | 1 | `myf_read_orders` (`view: search`, `references` exactes) : lire `tags_untrusted` sur chaque cible. Pour la création du tag au catalogue, utiliser le reçu ou l’écran Tags. Si le champ manque, dire « tags non relus ». **Écran :** Sales > Orders > [commande] > Tags. |
| `myf_prepare_order`, `action: tag_remove` | Retirer un marquage devenu inutile ; lire lien et ID exact du tag. | Lien retiré des seules cibles, sans suppression du catalogue de tags. | 1 | `myf_read_orders` (`view: search`, `references` exactes) : lire `tags_untrusted` sur chaque cible. Vérifier le retrait et les autres tags visibles. Si le champ manque, dire « tags non relus ». **Écran :** Sales > Orders > [commande] > Tags. |
| `myf_prepare_order`, `action: unhold` | Cause de l’attente levée ; lire état natif, statut restauré, préparation et hooks. | Sortie de Hold et statut réellement restauré ; classe 1 si l’effet reste local, sinon classe 3 ; pas de passage Processing implicite. | donnée par l’aperçu | Détail : statut, réservations et onglet estimé s’ils sont exposés. Vérifier la file réelle dans Sales > Order preparation. Sinon, dire « file de préparation non relue ». **Écran :** Sales > Order preparation > On hold > Unhold. |

## Aperçu seul : aucune confirmation

Un oui, un drapeau ou une classe théorique ne rendent aucune des lignes suivantes exécutable.
Montrer seulement l’aperçu s’il est disponible, sinon le plan informatif ; aucune mutation ni jeton promis.

| Clé / préparateur | Quand et lecture | Aperçu | Confirmation et repli |
|---|---|---|---|
| `myf_prepare_order`, `action: processing` | Passage en traitement demandé ; lire commande et état courant. | État demandé et conséquences sur préparation/réservations ; distinct d’Unhold. | **Aperçu seul**, confirmation interdite, même après oui ; Sales > Orders > [commande] > Change to processing. Après geste manuel, relire l’objet avec la lecture du métier ; aucune action faite annoncée depuis l’aperçu. |
| `myf_prepare_order`, `action: line_warehouse` | Ligne à servir depuis un autre dépôt ; lire ligne, stock et réservation. | Ligne et ancien/nouveau dépôt, effet sur allocation ; aucune réservation déduite. | **Aperçu seul**, confirmation interdite, même après oui ; Sales > Orders > [commande] > ITEMS > Change warehouse. Après geste manuel, relire l’objet avec la lecture du métier ; aucune action faite annoncée depuis l’aperçu. |
| `myf_prepare_order`, `action: replace_line` | Produit de remplacement demandé ; lire ligne et SKU de remplacement exact. | Ancien/nouveau produit et unités, réservation/colisage ; aucun remplacement automatique. | **Aperçu seul**, confirmation interdite, même après oui ; Sales > Orders > [commande] > ITEMS > Replace with SKU. Après geste manuel, relire l’objet avec la lecture du métier ; aucune action faite annoncée depuis l’aperçu. |
