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

## Actions construites : lectures et limites

| Clé / préparateur | Quand la proposer et quoi lire | Aperçu ou plan à saisir dans myF | Classe prévue | Relecture ; écran si refus ou choix manuel |
|---|---|---|---|---|
| `myf_prepare_order`, `action: address` | Identifier la commande et le type d’adresse. Lire l’adresse initiale dans l’aperçu ou à l’écran myF. | Champs autorisés avant/après ; aucune modification transporteur ni régénération d’étiquette. | 1 | Prendre l’avant/après dans l’aperçu et l’effet attesté dans le reçu. Contrôler l’adresse dans le panneau Shipping Address ou Billing Address. Faute de preuve, dire « adresse non relue ». **Écran :** Sales > Orders > [commande] > Overview > Shipping Address / Billing Address > Edit. |
| <a id="prepare-order-cancel-lines"></a>`myf_prepare_order`, `action: cancel_lines` | Abandon demandé de certaines unités ; lire lignes, restant ouvert, annulé, facturé/expédié et réservations. | Lignes appartenant au parent, unités annulées et réservation après ; jamais unités déjà expédiées. | 2 | `myf_read_orders` (`view: detail`) : relire le restant à expédier et les réservations exposés. Une ligne hors gestion de stock peut garder ses quantités administratives sans compteurs d’entrepôt. Elle ne peut pas être la cible. Sur une commande mixte, le serveur peut fournir l’aperçu d’une ligne comptable mais refuse la confirmation d’une annulation par ligne. Présenter le refus, sans autre appel de confirmation. Vérifier les unités annulées dans le reçu ou Sales > Orders > [commande] > Overview > ITEMS. Faute de preuve, dire « unités annulées non relues ». **Écran :** Sales > Orders > [commande] > Overview > ITEMS > Cancel n units. |
| `myf_prepare_order`, `action: complete` | Clôture forcée expressément demandée ; lire détail, lignes ouvertes et réservations. | Reliquat abandonné et conséquences ; clôture irréversible, aucune expédition fictive. | 2 | `myf_read_orders` detail : statut, lignes et réservations ; Complete ne prouve pas expédié. **Écran :** Sales > Orders > [commande] > Overview > Force to complete. |
| `myf_prepare_order`, `action: tag_add` | Marquer des commandes identifiées pour le suivi ; lire tags actuels et catalogue. | Tag, cibles et création de catalogue uniquement si create_tag_if_missing accepté ; pas de notification. | 1 | `myf_read_orders` (`view: search`, `references` exactes) : lire `tags_untrusted` sur chaque cible. Pour la création du tag au catalogue, utiliser le reçu ou l’écran Tags. Si le champ manque, dire « tags non relus ». **Écran :** Sales > Orders > [commande] > Tags. |
| `myf_prepare_order`, `action: tag_remove` | Retirer un marquage devenu inutile ; lire lien et ID exact du tag. | Lien retiré des seules cibles, sans suppression du catalogue de tags. | 1 | `myf_read_orders` (`view: search`, `references` exactes) : lire `tags_untrusted` sur chaque cible. Vérifier le retrait et les autres tags visibles. Si le champ manque, dire « tags non relus ». **Écran :** Sales > Orders > [commande] > Tags. |

<a id="a-faire-dans-myf"></a>
## À faire dans myF

Aucun aperçu du connecteur pour ces gestes, même si un outil liste leur nom. Nommer le geste demandé, montrer les données lues
et l’écran indiqué. Ne pas le remplacer par une autre écriture. Si le serveur a refusé, relayer son motif. Relire après le geste.

| Geste | À lire et montrer avant | Écran myF | Relecture après le geste |
|---|---|---|---|
| <a id="prepare-order-shipping"></a>**Changer le transporteur ou le relais** (`shipping`) | Méthode ou relais erroné ; lire le transporteur affiché et l’expédition en cours. Montrer le changement voulu ; il ne crée pas de nouvelle étiquette. | **À faire dans myF :** Ventes > Commandes > [commande] > Mode de livraison (Sales > Orders > [order] > Overview > Shipping > Change shipping method). | En `view: detail` de `myf_read_orders`, relire le libellé du transporteur et les expéditions exposées. Contrôler la méthode exacte et le relais à l’écran. Sinon, dire « méthode exacte ou relais non relu ». |
| **Annuler toute la commande** (`cancel`) | Lire état, lignes, préparation, réservations et intégration. Signaler l’effet possible au canal, sans promettre de retour arrière. [Annuler certaines unités](#prepare-order-cancel-lines) est un autre geste : ne pas s’en servir pour vider la commande. | **À faire dans myF :** Ventes > Commandes > [commande] > Annuler (Sales > Orders > [order] > Overview > Cancel). | Détail : statut, restant à expédier et réservations. Contrôler les unités annulées dans Overview > ITEMS. Aucun effet déduit du seul statut. |
| **Bloquer une commande** (`hold`) | Lire état, poste, réservations et intégration. Signaler l’effet possible au canal. | **À faire dans myF :** Ventes > Commandes > [commande] > Bloquer (Sales > Orders > [order] > Overview > Hold). | Détail : statut, réservations et onglet estimé s’ils sont exposés. Contrôler la file réelle dans Sales > Order preparation et l’effet chez le canal. |
| <a id="prepare-order-unhold"></a>**Débloquer une commande** (`unhold`) | Cause de l’attente levée ; lire état, préparation et intégration. Débloquer ne passe pas la commande en traitement. | **À faire dans myF :** Ventes > Commandes > [commande] > Débloquer (Sales > Order preparation > On hold > Unhold). | Détail : statut restauré, réservations et onglet estimé s’ils sont exposés. Vérifier la file réelle dans Sales > Order preparation. Sinon, dire « file de préparation non relue ». |
| **Réimporter une commande déjà dans myF** (`reimport`) | Lire intégration, factures, expéditions, split et préparation. Signaler la suppression avant recréation, le nouvel identifiant possible et l’absence de retour arrière. | **À faire dans myF :** Ventes > Commandes > [commande] > Réimporter (Sales > Orders > [order] > Overview > Reimport). | Demander une preuve fraîche du remplacement. Le détail reconstruit seul ne prouve ni le remplacement ni un mouvement physique. Lire l’impact stock séparément. Si la relecture ne permet pas de trancher, dire « résultat non vérifié ». Jamais de second import pour vérifier. |
| **Passer une commande en traitement** (`processing`) | Lire commande et état courant. Geste distinct du déblocage. | **À faire dans myF :** Ventes > Commandes > [commande] > Changer à « En cours de traitement » (Sales > Orders > [order] > Change to processing). | Relire la commande avec `myf_read_orders` en `view: detail`. |
| **Changer le dépôt d’une ligne** (`line_warehouse`) | Lire ligne, stock et réservation. Ne déduire aucune réservation dans le nouveau dépôt. | **À faire dans myF :** Ventes > Commandes > [commande] > Articles > Changer d’entrepôt (Sales > Orders > [order] > ITEMS > Change warehouse). | Relire la commande avec `myf_read_orders` en `view: detail`. Contrôler le dépôt de la ligne à l’écran. |
| **Remplacer le produit d’une ligne** (`replace_line`) | Lire la ligne, le SKU de remplacement exact, les unités et le colisage. | **À faire dans myF :** Ventes > Commandes > [commande] > Articles > Remplacer par un autre sku (Sales > Orders > [order] > ITEMS > Replace with SKU). | Relire la commande avec `myf_read_orders` en `view: detail` : ligne, unités et réservations exposées. |
