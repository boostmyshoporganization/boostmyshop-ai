# Outils du serveur MCP Boostmyshop

Un contrat présent dans le catalogue ne prouve ni que l'action est possible sur ce compte, ni qu'elle a été exécutée.

<a id="autorite-preparateur"></a>
## Qui décide de ce qui est possible

La connexion de l'utilisateur et la réponse du préparateur sont la seule autorité.
Lire le mode (lecture seule ou lecture et actions) et les capacités réellement exposées par la connexion.
Sans outil `myf_prepare_*` ni `myf_confirm_*`, proposer le plan et l’écran myF selon [les replis](ecritures.md#replis). Conseiller une reconnexion seulement si le serveur indique « lecture seule ». Si le compte limite les actions, reprendre la raison annoncée.
Un refus donne sa raison et l'écran du parcours, jamais « fait » ; aucune autre route, classe ou connexion pour le contourner.
Un jeton absent ou des faits critiques non lus ne permettent aucune confirmation.
Le pack ne promet aucune action et n'annonce aucune date ni version de disponibilité.

Les gestes **À faire dans myF** des parcours n’ont ni aperçu ni confirmation, même si un outil liste leur nom ou après un oui.
Nommer le geste, donner son écran exact, ne pas le remplacer par une autre écriture. De même pour un geste absent du catalogue ; ne pas l’annoncer comme bientôt disponible.
Aucun accès direct aux routes myF pour contourner une limite, un droit, une action désactivée ou un écran non lu.

## Lectures et plans

| Outil | Piège → appel et lecture corrects |
|---|---|
| `myf_get_account_overview` | Les sections demandées peuvent être refusées. Lire mode/sections réellement autorisés ; une capacité du catalogue n'est pas un droit de ce compte. |
| `myf_get_morning_brief` | Le point global ne donne pas toute la file En stock : compléter par la charge, sans reconstituer un compteur manquant. |
| `myf_get_warehouse_workload` | Donner chaque onglet et dépôt séparément. Ne pas confondre groupe carrier et boutique (store), ni ancienneté de commande et heure de mise en préparation. |
| `myf_read_orders` | Choisir `view` ; ses filtres ne sont pas interchangeables. `references` filtre `view: search` et `reference` identifie la commande en `view: detail`. Pour vérifier l’adresse, lire `order.shipping_address_untrusted` ou `order.billing_address_untrusted` dans ce détail. `preparation_queue` ne propose que onhold : pas de filtre instock inventé. En recherche client, un e-mail complet est vérifié sans distinction de casse et peut être partagé. La fenêtre peut être de 31 jours locaux ou réduite à 7 jours pour fort volume. Suivre les bornes et, s’il faut remonter plus loin, la suite vers la fenêtre précédente renvoyée par le serveur. Pour le curseur opaque, conserver filtres et tri. |
| `myf_read_orders` | `awaiting_payment` ne prouve pas un impayé ; `pending` signifie en attente. Factures détaillées et historique absents restent non lus. Pour les avoirs, indiquer Accounting > Customer credit memos. Pour les tarifs, indiquer Sales > Orders > [commande] > Shipping method. Faute de preuve à l’écran, dire « avoirs non lus » ou « tarifs de livraison non lus ». |
| `myf_read_products` | search et detail peuvent lire des dépôts différents ; comparer seulement le périmètre nommé. `query` est pour search, `product` pour detail. units_sold_by_month lit des statistiques myF, 20 produits au plus ; absence de statistique ≠ zéro vente. Lire les attributs exposés dans `view: detail`. |
| `myf_read_purchase_orders` | search avec `status: open` inclut les brouillons : ce n'est pas « attendu ». Couverture d'un manque : lire les attendues et leur reliquat ; detail a `reference` et `include`, pas les filtres de search. Une date prévue actuelle ou une réception vérifiée n’établit pas l’historique des révisions de la date. |
| `myf_read_customers` | `view: list` filtre les fiches clients. Pour une fiche identifiée, utiliser `view: detail` et `customer_id`. Plusieurs fiches peuvent partager un e-mail complet, vérifié sans distinction de casse. Ne pas attribuer une commande à une fiche unique sur ce seul lien. Dans une suite entre fiche et commandes, `args_from` désigne le champ `*_untrusted` à reprendre comme valeur du filtre. Limiter la réponse aux champs nécessaires, sans y recopier cet e-mail. |
| `myf_read_suppliers` | Prix par colis et par unité sont distincts ; prix nul/absent n'est pas une offre. En performance, classer les seuls fournisseurs dont l’indicateur est établi. Préciser le nombre d’achats couverts et les fournisseurs non comparables. L’historique des révisions de date prévue n’est pas lu. |
| `myf_find_shipments` | Recherche individuelle sans `view` : `reference`, `tracking_number` et `delivery_status` conservés. Une expédition n’est pas un colis ; ne pas remplacer un filtre de suivi par un bilan agrégé. Le poids total vient de la grille s’il est renseigné. Le filtre `without_manifest` repère les expéditions sans manifeste ; document : Sales > Manifest. |
| `myf_analyze_shipping_performance` | Volumes, colis et délais sans `view`. Pour `period: custom`, fournir `date_from` et `date_to`. Respecter la limite de période renvoyée et conserver le périmètre lu. |
| `myf_get_channel_health` | Santé globale sans `view` ; `focus` cible imports, suivis ou stock. Le détail d’une exécution se lit avec `myf_get_feed_run`, pas avec un autre focus. |
| `myf_get_feed_run` | Sans `view`, avec `channel`, choisir `which: last` pour la dernière exécution, même réussie. `last_with_errors` cherche la dernière ayant échoué parmi les exécutions récentes lues, cinq au maximum. `errors_only` filtre les détails de l’exécution sélectionnée. Heure de fin non lue. |
| `myf_find_waves` | `status_group: all` = tous statuts, pas l'onglet All batches (terminées). Un libellé trouvé sur une page partielle ne prouve pas l'unicité : obtenir le numéro avant une action. Avancement = part expédiée, pas part prélevée. |
| `myf_find_stock_transfers` | Référence exacte : `status: any`. Transferts ouverts : `status: open`. Pour les unités attendues au dépôt de destination, utiliser `view: pending_to_warehouse` et `to_warehouse`. `view: recommendations` lit les identifiants de recommandations. Réglages : Inventory > Stock transfer recommendations > Configuration ; ouvrir la configuration peut insérer des paires de dépôts. |
| `myf_find_stock_movements` | Lire delta et `stock_after` séparément : ce dernier est le physique enregistré après mouvement, 0 conservé, null pour transfert. Respecter dépôt/période, timestamp source, complétude historique et cohérence ; ni pages complètes ni champ présent ne prouvent un stock exact. Voir la conduite du stock passé dans [regles-de-lecture.md](regles-de-lecture.md#stock-passe). |
| `myf_find_stock_takes` | Utiliser `view: list` sans `take` ni `take_id`. Filtrer par `warehouse` ou `status` si utile. Rapprocher le nom exact et le dépôt dans les lignes lues. Sans correspondance certaine, demander un contrôle dans Inventory > Stock takes et dire « inventaire non identifié ». Full/Partial indique le mode. Vérifier les ajustements dans [inventaire] > Products. Faute de preuve, les signaler non lus. |
| `myf_find_receptions` | Réception PO, libre et retour fournisseur ne sont pas le même objet. Lire unités/colis et appliqué/reçu séparément ; une quantité absente n'est pas zéro. |
| `myf_find_returns` | Retour client (RMA) et retour fournisseur sont distincts ; ne pas déduire un remboursement ou un restock du seul statut traité. |
| `myf_find_notes` | Une échéance locale sans heure ne devient pas un rendez-vous horodaté. Une tâche ne bloque pas la commande et n'envoie pas automatiquement un message. |
| `myf_find_orders_at_risk` | Risque calculé avec hypothèses lues ; ETA inconnue ne couvre pas la commande. Ne pas transformer le risque en retard certain de l'équipe. |
| `myf_analyze_backorders` | `view` = orders/products/both, pas « suppliers » ; donner Partial et Backorder séparément. Couverture non vérifiée ≠ non couvert. Reprendre par `warehouse` seulement si la réponse indique une suite exploitable. |
| `myf_analyze_stock_health` | Valeur seulement avec prix, devise et base lus ; pas d’historique reconstitué ni de montant d’immobilisation inventé. Reprendre par `warehouse` seulement sur une suite proposée. |
| `myf_get_automation_rules` | `kind: waves` couvre System et AUTOMATIC_BATCH, même sans channel. Planning/dernier passage ne prouvent pas les commandes captées ; règle, tâche et vague créée restent séparées. |
| `myf_plan_replenishment` | `quantity: myf_min` couvre les besoins myF. myf_max et projection répondent à d'autres objectifs. `statuses` filtre les besoins sur backorder/lowstock/waiting_for_reception. Plan local valable 15 minutes, sans création de PO. Si les besoins natifs sont lus mais que le contrôle secondaire des commandes fournisseurs est incomplet, garder le plan avec cette réserve distincte. Ne pas déduire un reliquat ou un maximum absent. |
| `myf_plan_picking_waves` | Plan local 15 minutes à partir d'En stock, même si l'UI propose des masses sur Partial. Rien n'est créé : la vague se crée ensuite dans myF. Limiter chaque vague proposée à 50 commandes, même si la définition permet un plan plus grand. |

Les listes avec `limit` borné à 50 ne garantissent pas une lecture totale. `max_lines` d'un plan peut aller à 100 :
ne pas transformer la limite d'affichage en preuve d'exhaustivité ni en autorisation de confirmer 100 objets.
