# Outils du serveur MCP Boostmyshop

Un contrat présent dans le catalogue ne prouve ni que l'action est possible sur ce compte, ni qu'elle a été exécutée.

<a id="autorite-preparateur"></a>
## Qui décide de ce qui est possible

La connexion de l'utilisateur et la réponse du préparateur sont la seule autorité.
Lire le mode (lecture seule ou lecture et actions) et les capacités réellement exposées par la connexion.
Si la connexion ne liste aucun outil `myf_prepare_*` ni `myf_confirm_*`, elle est en lecture seule : ni aperçu ni écriture, suivre [le repli prévu](ecritures.md#replis).
Un refus donne sa raison et l'écran du parcours, jamais « fait » ; aucune autre route, classe ou connexion pour le contourner.
Un jeton absent ou des faits critiques non lus ne permettent aucune confirmation.
Le pack ne promet aucune action et n'annonce aucune date ni version de disponibilité.

Les **aperçus seuls** des préparateurs restent sans confirmation, même après un oui ou un jeton inattendu.
Les gestes qui ne figurent pas au catalogue se font dans myF, sans aucune confirmation ; ne pas les annoncer comme bientôt disponibles.
Aucun accès direct aux routes myF pour contourner une limite, un droit, une action désactivée ou un écran non lu.

## Lectures et plans

| Outil | Piège → appel et lecture corrects |
|---|---|
| `myf_get_account_overview` | Les sections demandées peuvent être refusées. Lire mode/sections réellement autorisés ; une capacité du catalogue n'est pas un droit de ce compte. |
| `myf_read_orders` | Choisir `view` ; ses filtres ne sont pas interchangeables. `references` filtre `view: search` et `reference` identifie la commande en `view: detail`. Pour vérifier l’adresse, lire `order.shipping_address_untrusted` ou `order.billing_address_untrusted` dans ce détail. `preparation_queue` ne propose que onhold : pas de filtre instock inventé. En recherche client, un e-mail complet est vérifié sans distinction de casse et peut être partagé. La fenêtre peut être de 31 jours locaux ou réduite à 7 jours pour fort volume. Suivre les bornes et, s’il faut remonter plus loin, la suite vers la fenêtre précédente renvoyée par le serveur. Pour le curseur opaque, conserver filtres et tri. |
| `myf_read_orders` | `awaiting_payment` ne prouve pas un impayé ; `pending` signifie en attente. Factures détaillées et historique absents restent non lus. Pour les avoirs, indiquer Accounting > Customer credit memos. Pour les tarifs, indiquer Sales > Orders > [commande] > Shipping method. Faute de preuve à l’écran, dire « avoirs non lus » ou « tarifs de livraison non lus ». |
| `myf_read_products` | search et detail peuvent lire des dépôts différents ; comparer seulement le périmètre nommé. `query` est pour search, `product` pour detail. units_sold_by_month lit des statistiques myF, 20 produits au plus ; absence de statistique ≠ zéro vente. Lire les attributs exposés dans `view: detail`. |
| `myf_read_purchase_orders` | search avec `status: open` inclut les brouillons : ce n'est pas « attendu ». Couverture d'un manque : lire les attendues et leur reliquat ; detail a `reference` et `include`, pas les filtres de search. Une date prévue actuelle ou une réception vérifiée n’établit pas l’historique des révisions de la date. |
| `myf_read_suppliers` | Prix par colis et par unité sont distincts ; prix nul/absent n'est pas une offre. En performance, classer les seuls fournisseurs dont l’indicateur est établi. Préciser le nombre d’achats couverts et les fournisseurs non comparables. L’historique des révisions de date prévue n’est pas lu. |
| `myf_find_stock_transfers` | Référence exacte : `status: any`. Transferts ouverts : `status: open`. Pour les unités attendues au dépôt de destination, utiliser `view: pending_to_warehouse` et `to_warehouse`. `view: recommendations` lit les identifiants de recommandations. Réglages : Inventory > Stock transfer recommendations > Configuration ; ouvrir la configuration peut insérer des paires de dépôts. |
| `myf_find_stock_movements` | Lire delta et `stock_after` séparément : ce dernier est le physique enregistré après mouvement, 0 conservé, null pour transfert. Respecter dépôt/période, timestamp source, complétude historique et cohérence ; ni pages complètes ni champ présent ne prouvent un stock exact. Voir la conduite du stock passé dans [regles-de-lecture.md](regles-de-lecture.md#stock-passe). |
| `myf_find_stock_takes` | Utiliser `view: list` sans `take` ni `take_id`. Filtrer par `warehouse` ou `status` si utile. Rapprocher le nom exact et le dépôt dans les lignes lues. Sans correspondance certaine, demander un contrôle dans Inventory > Stock takes et dire « inventaire non identifié ». Full/Partial indique le mode. Vérifier les ajustements dans [inventaire] > Products. Faute de preuve, les signaler non lus. |
| `myf_find_notes` | Une échéance locale sans heure ne devient pas un rendez-vous horodaté. Une tâche ne bloque pas la commande et n'envoie pas automatiquement un message. |
| `myf_analyze_backorders` | `view` = orders/products/both, pas « suppliers » ; donner Partial et Backorder séparément. Couverture non vérifiée ≠ non couvert. Reprendre par `warehouse` seulement si la réponse indique une suite exploitable. |
| `myf_analyze_stock_health` | Valeur seulement avec prix, devise et base lus ; pas d’historique reconstitué ni de montant d’immobilisation inventé. Reprendre par `warehouse` seulement sur une suite proposée. |
| `myf_plan_replenishment` | `quantity: myf_min` couvre les besoins myF. myf_max et projection répondent à d'autres objectifs. `statuses` filtre les besoins sur backorder/lowstock/waiting_for_reception. Plan local valable 15 minutes, sans création de PO. Si les besoins natifs sont lus mais que le contrôle secondaire des commandes fournisseurs est incomplet, garder le plan avec cette réserve distincte. Ne pas déduire un reliquat ou un maximum absent. |

Les listes avec `limit` borné à 50 ne garantissent pas une lecture totale. `max_lines` d'un plan peut aller à 100 :
ne pas transformer la limite d'affichage en preuve d'exhaustivité ni en autorisation de confirmer 100 objets.

## Contrats construits : préparer puis suivre la réponse serveur

La classe indiquée entre parenthèses est
celle prévue au contrat ; certaines actions ont une **classe dynamique** : la classe renvoyée par l'aperçu fait foi.

| Préparateur | Actions sélectionnées (classe) | Piège restant |
|---|---|---|
| `myf_prepare_order` | address (1), complete (2), cancel_lines (2), tag_add (1), tag_remove (1) | hold, unhold, cancel, reimport et shipping ont une classe dynamique, donnée par l’aperçu ; la suppression de commande n’est pas au catalogue. |
| `myf_prepare_purchase_order` | create_draft (1), cancel (2), complete (2), eta (1), add_line (1), update_line (1), delete_line (1), receive (2) | `create_draft` accepte un plan_token ou supplier+lines, jusqu’à 100 lignes par brouillon. `receive` accepte jusqu’à 50 lignes par appel. Respecter la limite renvoyée. Relire les unités, colis et réceptions. Passage à Attendue (expected) à classe dynamique. Notification fournisseur dans l’écran myF uniquement. |
| `myf_prepare_note` | create (1), update (1), close (1), reassign (1) | Aucun notify ; échéance et assigné établis. |
| `myf_prepare_product` | update (1) | Fiche globale distincte du stock et de la composition des kits. |
| `myf_prepare_stock` | adjust (2), levels (1), location (1), helper_apply (1) | Appeler le préparateur : sa réponse fait foi ; adjust : quantity > 0, direction add/remove, category parmi shipment/purchase_order/credit_memo/adjustment/defective/product_return/miscellaneous/transfer/system ; motif libre dans comments (100 caractères). |
| `myf_prepare_stock_take` | create (1), scan (1), validate (2) | Seulement sur les comptes où Boostmyshop a activé l’inventaire ; ailleurs, il se fait dans myF. Inventaire identifié par son ID ou sa référence exacte ; validation : lire toute la population et les effets avant l’aperçu. |
| `myf_prepare_stock_transfer` | create (1), cancel (2), add_lines (1), from_recommendation (1), from_recommendations (1), receive (2) | Une recommandation par aperçu, jusqu’à 100 lignes recommandées. Utiliser la paire de dépôts et le mode ou un seul ID lu dans `recommendation_ids`. `add_lines` accepte au plus 50 SKU sur un transfert. `receive` applique le stock et accepte au plus 50 lignes par appel. Respecter la limite renvoyée. |
