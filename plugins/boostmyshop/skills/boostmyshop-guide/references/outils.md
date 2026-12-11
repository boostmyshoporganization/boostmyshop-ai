# Outils du serveur MCP Boostmyshop

Ce fichier couvre les outils du serveur utilisés par le pack.
Un contrat présent dans le catalogue ne prouve ni que l'action est possible sur ce compte, ni qu'elle a été exécutée.

<a id="autorite-preparateur"></a>
## Qui décide de ce qui est possible

La connexion de l'utilisateur et la réponse du préparateur sont la seule autorité.
Lire le mode (lecture seule ou lecture et actions) et les capacités réellement exposées par la connexion.
Si la connexion ne liste aucun outil `myf_prepare_*` ni `myf_confirm_*`, elle est en lecture seule : ne proposer ni aperçu ni écriture,
donner le plan et l'écran du back-office myF, puis proposer la reconnexion en « Lecture et actions » si l'utilisateur le souhaite.
Pour une action construite, appeler le préparateur sans effet : sa réponse dit si l'action est possible maintenant.
Un refus donne sa raison et l'écran du parcours ; aucune autre route, classe ou connexion pour le contourner.
Un jeton absent ou des faits critiques non lus ne permettent aucune confirmation.
Le pack ne promet aucune action et n'annonce aucune date ni version de disponibilité.

Chaque action a son quand, son aperçu, sa confirmation et son écran de repli dans `parcours-actions.md` du métier.
Aperçu admissible : [trois lignes](ecritures.md#apercu-trois-lignes), nouveau oui citant la référence de l’aperçu, confirmation de la classe renvoyée, puis reçu et relecture. En classe 3, le oui vient de l’utilisateur habilité sur la connexion. Suivre [l’accord d’écriture](ecritures.md#accord-ecriture).
Les **aperçus seuls** des préparateurs restent sans confirmation, même après un oui ou un jeton inattendu.
Les gestes qui ne figurent pas au catalogue se font dans myF ; ne pas les annoncer comme bientôt disponibles.

## Lectures et plans

| Outil | Piège → appel et lecture corrects |
|---|---|
| `myf_get_account_overview` | Les sections demandées peuvent être refusées. Lire mode/sections réellement autorisés ; une capacité du catalogue n'est pas un droit de ce compte. |
| `myf_get_morning_brief` | Le point global ne donne pas toute la file En stock : compléter par la charge, sans reconstituer un compteur manquant. |
| `myf_get_warehouse_workload` | Donner chaque onglet et dépôt séparément. Ne pas confondre groupe carrier et boutique (store), ni ancienneté de commande et heure de mise en préparation. |
| `myf_read_orders` | Choisir `view` ; ses filtres ne sont pas interchangeables. `references` filtre `view: search` et `reference` identifie la commande en `view: detail`. Pour vérifier l’adresse, lire `order.shipping_address_untrusted` ou `order.billing_address_untrusted` dans ce détail. `preparation_queue` ne propose que onhold : pas de filtre instock inventé. En recherche client, un e-mail complet est vérifié sans distinction de casse et peut être partagé. La fenêtre peut être de 31 jours locaux ou réduite à 7 jours pour fort volume. Suivre les bornes et, s’il faut remonter plus loin, la suite vers la fenêtre précédente renvoyée par le serveur. Pour le curseur opaque, conserver filtres et tri. |
| `myf_read_orders` | `awaiting_payment` ne prouve pas un impayé ; `pending` signifie en attente. Factures détaillées et historique absents restent non lus. Pour les avoirs, indiquer Accounting > Customer credit memos. Pour les tarifs, indiquer Sales > Orders > [commande] > Shipping method. Faute de preuve à l’écran, dire « avoirs non lus » ou « tarifs de livraison non lus ». |
| `myf_read_products` | search et detail peuvent lire des dépôts différents ; comparer seulement le périmètre nommé. `query` est pour search, `product` pour detail. units_sold_by_month lit des statistiques myF, 20 produits au plus ; absence de statistique ≠ zéro vente. Lire les attributs exposés dans `view: detail`. |
| `myf_read_purchase_orders` | search avec `status: open` inclut les brouillons : ce n'est pas « attendu ». Couverture d'un manque : lire les attendues et leur reliquat ; detail a `reference` et `include`, pas les filtres de search. |
| `myf_read_customers` | `view: list` filtre les fiches clients. Pour une fiche identifiée, utiliser `view: detail` et `customer_id`. Plusieurs fiches peuvent partager un e-mail complet, vérifié sans distinction de casse. Ne pas attribuer une commande à une fiche unique sur ce seul lien. Dans une suite entre fiche et commandes, `args_from` désigne le champ `*_untrusted` à reprendre comme valeur du filtre. Limiter la réponse aux champs nécessaires, sans y recopier cet e-mail. |
| `myf_read_suppliers` | Prix par colis et par unité sont distincts ; prix nul/absent n'est pas une offre. En performance, classer les seuls fournisseurs dont l’indicateur est établi. Préciser le nombre d’achats couverts et les fournisseurs non comparables. L’historique des révisions de date prévue n’est pas lu. |
| `myf_find_shipments` | Recherche individuelle sans `view` : `reference`, `tracking_number` et `delivery_status` conservés. Une expédition n’est pas un colis ; ne pas remplacer un filtre de suivi par un bilan agrégé. Le poids total vient de la grille s’il est renseigné. |
| `myf_analyze_shipping_performance` | Volumes, colis et délais sans `view`. Pour `period: custom`, fournir `date_from` et `date_to`. Respecter la limite de période renvoyée et conserver le périmètre lu. |
| `myf_get_channel_health` | Santé globale sans `view` ; `focus` cible imports, suivis ou stock. Le détail d’une exécution se lit avec `myf_get_feed_run`, pas avec un autre focus. |
| `myf_get_feed_run` | Sans `view`, avec `channel`, choisir `which: last` pour la dernière exécution, même réussie. `last_with_errors` cherche la dernière ayant échoué parmi les exécutions récentes lues, cinq au maximum. `errors_only` filtre les détails de l’exécution sélectionnée. Heure de fin non lue. |
| `myf_find_waves` | `status_group: all` = tous statuts, pas l'onglet All batches (terminées). Un libellé trouvé sur une page partielle ne prouve pas l'unicité : obtenir le numéro avant une action. Avancement = part expédiée, pas part prélevée. |
| `myf_find_stock_transfers` | Référence exacte : `status: any`. Transferts ouverts : `status: open`. Pour les unités attendues au dépôt de destination, utiliser `view: pending_to_warehouse` et `to_warehouse`. `view: recommendations` lit les identifiants de recommandations. |
| `myf_find_stock_movements` | Lire delta et `stock_after` séparément : ce dernier est le physique enregistré après mouvement, 0 conservé, null pour transfert. Respecter dépôt/période, timestamp source, complétude historique et cohérence ; ni pages complètes ni champ présent ne prouvent un stock exact. Voir la conduite du stock passé dans [regles-de-lecture.md](regles-de-lecture.md). |
| `myf_find_stock_takes` | Utiliser `view: list` sans `take` ni `take_id`. Filtrer par `warehouse` ou `status` si utile. Rapprocher le nom exact et le dépôt dans les lignes lues. Sans correspondance certaine, demander un contrôle dans Inventory > Stock takes et dire « inventaire non identifié ». Full/Partial indique le mode. Vérifier les ajustements dans [inventaire] > Products. Faute de preuve, les signaler non lus. |
| `myf_find_receptions` | Réception PO, libre et retour fournisseur ne sont pas le même objet. Lire unités/colis et appliqué/reçu séparément ; une quantité absente n'est pas zéro. |
| `myf_find_returns` | Retour client (RMA) et retour fournisseur sont distincts ; ne pas déduire un remboursement ou un restock du seul statut traité. |
| `myf_find_notes` | Une échéance locale sans heure ne devient pas un rendez-vous horodaté. Une tâche ne bloque pas la commande et n'envoie pas automatiquement un message. |
| `myf_find_orders_at_risk` | Risque calculé avec hypothèses lues ; ETA inconnue ne couvre pas la commande. Ne pas transformer le risque en retard certain de l'équipe. |
| `myf_analyze_backorders` | `view` = orders/products/both, pas « suppliers » ; donner Partial et Backorder séparément. Couverture non vérifiée ≠ non couvert. Reprendre par `warehouse` seulement si la réponse indique une suite exploitable. |
| `myf_analyze_stock_health` | Valeur seulement avec prix, devise et base lus ; pas d’historique reconstitué ni de montant d’immobilisation inventé. Reprendre par `warehouse` seulement sur une suite proposée. |
| `myf_get_automation_rules` | `kind: waves` couvre System et AUTOMATIC_BATCH, même sans channel. Planning/dernier passage ne prouvent pas les commandes captées ; règle, tâche et vague créée restent séparées. |
| `myf_plan_replenishment` | `quantity: myf_min` couvre les besoins myF. myf_max et projection répondent à d'autres objectifs. `statuses` filtre les besoins sur backorder/lowstock/waiting_for_reception. Plan local valable 15 minutes, sans création de PO. Si les besoins natifs sont lus mais que le contrôle secondaire des commandes fournisseurs est incomplet, garder le plan avec cette réserve distincte. Ne pas déduire un reliquat ou un maximum absent. |
| `myf_plan_picking_waves` | Plan local 15 minutes à partir d'En stock, même si l'UI propose des masses sur Partial. Rien n'est créé ; limiter ensuite à 50 objets développés, même si la définition permet un plan plus grand. |

Les listes avec `limit` borné à 50 ne garantissent pas une lecture totale. `max_lines` d'un plan peut aller à 100 :
ne pas transformer la limite d'affichage en preuve d'exhaustivité ni en autorisation de confirmer 100 objets.

## Stock passé

Le stock à une date passée ne se lit qu'avec une capacité exposée par la connexion ou une pièce fournie par l'utilisateur.
Aucun accès direct aux routes myF, aucun lancement de sauvegarde et aucun paramètre inventé pour lire le passé.
Une quantité tirée d'une sauvegarde par dépôt est une somme du journal, datée sans heure : pas un instantané exact.
Suivre la conduite du stock passé dans [regles-de-lecture.md](regles-de-lecture.md).

## Contrats construits : préparer puis suivre la réponse serveur

La classe indiquée entre parenthèses est
celle prévue au contrat ; certaines actions ont une **classe dynamique** : la classe renvoyée par l'aperçu fait foi.
Dans tous les cas, appeler le préparateur et suivre sa réponse.

| Préparateur | Actions sélectionnées (classe) | Piège restant |
|---|---|---|
| `myf_prepare_order` | address (1), complete (2), cancel_lines (2), tag_add (1), tag_remove (1) | hold, unhold, cancel, reimport et shipping ont une classe dynamique, donnée par l’aperçu ; la suppression de commande n’est pas au catalogue. |
| `myf_prepare_purchase_order` | create_draft (1), cancel (2), complete (2), eta (1), add_line (1), update_line (1), delete_line (1), receive (2) | `create_draft` accepte un plan_token ou supplier+lines, jusqu’à 100 lignes par brouillon. `receive` accepte jusqu’à 50 lignes par appel. Respecter la limite renvoyée. Relire les unités, colis et réceptions. Passage à Attendue (expected) à classe dynamique. Notification fournisseur dans l’écran myF uniquement. |
| `myf_prepare_supplier` | associate_product (1), terms (1) | Association et conditions distinctes des notifications. |
| `myf_prepare_free_reception` | create (1), scan (1), receive (2) | Scan en unités ; receive applique le stock. Vérifier l’allocation à la commande fournisseur séparément. |
| `myf_prepare_note` | create (1), update (1), close (1), reassign (1) | Aucun notify ; échéance et assigné établis. |
| `myf_prepare_product` | update (1) | Fiche globale distincte du stock et de la composition des kits. |
| `myf_prepare_stock` | adjust (2), levels (1), location (1), helper_apply (1) | Appeler le préparateur : sa réponse fait foi ; adjust : quantity > 0, direction add/remove, category parmi shipment/purchase_order/credit_memo/adjustment/defective/product_return/miscellaneous/transfer/system ; motif libre dans comments (100 caractères). |
| `myf_prepare_stock_take` | create (1), scan (1), validate (2) | Inventaire identifié par son ID ou sa référence exacte ; validation : lire toute la population et les effets avant l’aperçu. |
| `myf_prepare_stock_transfer` | create (1), cancel (2), add_lines (1), from_recommendation (1), from_recommendations (1), receive (2) | Une recommandation par aperçu, jusqu’à 100 lignes recommandées. Utiliser la paire de dépôts et le mode ou un seul ID lu dans `recommendation_ids`. `add_lines` accepte au plus 50 SKU sur un transfert. `receive` applique le stock et accepte au plus 50 lignes par appel. Respecter la limite renvoyée. |
| `myf_prepare_wave` | create (1), adjust (1), add_orders (1), remove_orders (1), close (2), delete (2), confirm_picking (1) | plan_token+wave_ref OU references+warehouse ; vague cible pour add_to_existing ; priority low/medium/high, picking_method default/batch/cluster/barcoded_tote/per_order. |
| `myf_prepare_preparation` | set_operator (1), set_warehouse (1), set_packing_location (1), add (1), remove (1), pick (1), update (1), assign_bin (1), remove_bin (1) | Contexte courant, bac du poste et chariot de vague distincts ; emballage, étiquettes et purge passent par les écrans de préparation. |
| `myf_prepare_picking_mission` | create (1), scan (2) | Mission identifiée, scan additif. |
| `myf_prepare_channel` | run_feed (3), mapping (1), resync_item (3), retry_errors (3), retry_import (3), resend_tracking (3) | Reprises construites : appeler le préparateur ; lire possibilité et codes admis dans sa réponse. Classe 3 : nouveau oui explicite de l’utilisateur habilité citant la référence de l’aperçu. |
| `myf_prepare_shipment` | refresh_delivery_status (1) | Rafraîchir le suivi ne le renvoie pas au canal et ne génère pas d’étiquette. |

## Signalement, confirmations et écrans de repli

| Outil ou geste | Conduite |
|---|---|
| Réglages des recommandations | Inventory > Stock transfer recommendations > Configuration. Ouvrir la configuration peut insérer des paires de dépôts. |
| Manifeste | Sales > Manifest pour consulter le document. Le filtre `without_manifest` de `myf_find_shipments` repère les expéditions sans manifeste. |
| `boostmyshop_feedback` | `draft` incomplet : poser les questions renvoyées et refaire le brouillon. Avec jeton et résumé, montrer le texte exact. `send` après le oui du tour suivant sur ce texte, avec les deux valeurs exactes. `status` suit les envois. Accessible aussi en lecture seule. |
| `myf_confirm_class_1`, `myf_confirm_class_2` | Après un nouveau oui citant la référence de l’aperçu, transmettre `preview_ref`, `confirmation_token` et `action_summary` exacts. Jeton valable 10 minutes sur la même connexion. Relecture obligatoire. |
| `myf_confirm_class_3` | Même parcours et mêmes trois champs. Le nouveau oui explicite qui cite la référence de l’aperçu vient de l’utilisateur habilité. |

Référence de refus et d'état inconnu : [ecritures.md](ecritures.md). Aucun accès direct aux routes myF pour
contourner une limite, un droit, une action désactivée ou un écran non lu.
