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
| `myf_get_warehouse_workload` | Donner chaque onglet et dépôt séparément. Ne pas confondre groupe carrier et boutique (store), ni ancienneté de commande et heure de mise en préparation. |
| `myf_read_orders` | Choisir `view` ; ses filtres ne sont pas interchangeables. `references` filtre `view: search` et `reference` identifie la commande en `view: detail`. Pour vérifier l’adresse, lire `order.shipping_address_untrusted` ou `order.billing_address_untrusted` dans ce détail. `preparation_queue` ne propose que onhold : pas de filtre instock inventé. En recherche client, un e-mail complet est vérifié sans distinction de casse et peut être partagé. La fenêtre peut être de 31 jours locaux ou réduite à 7 jours pour fort volume. Suivre les bornes et, s’il faut remonter plus loin, la suite vers la fenêtre précédente renvoyée par le serveur. Pour le curseur opaque, conserver filtres et tri. |
| `myf_read_orders` | `awaiting_payment` ne prouve pas un impayé ; `pending` signifie en attente. Factures détaillées et historique absents restent non lus. Pour les avoirs, indiquer Accounting > Customer credit memos. Pour les tarifs, indiquer Sales > Orders > [commande] > Shipping method. Faute de preuve à l’écran, dire « avoirs non lus » ou « tarifs de livraison non lus ». |
| `myf_read_products` | search et detail peuvent lire des dépôts différents ; comparer seulement le périmètre nommé. `query` est pour search, `product` pour detail. units_sold_by_month lit des statistiques myF, 20 produits au plus ; absence de statistique ≠ zéro vente. Lire les attributs exposés dans `view: detail`. |
| `myf_find_waves` | `status_group: all` = tous statuts, pas l'onglet All batches (terminées). Un libellé trouvé sur une page partielle ne prouve pas l'unicité : obtenir le numéro avant une action. Avancement = part expédiée, pas part prélevée. |
| `myf_find_orders_at_risk` | Risque calculé avec hypothèses lues ; ETA inconnue ne couvre pas la commande. Ne pas transformer le risque en retard certain de l'équipe. |
| `myf_get_automation_rules` | `kind: waves` couvre System et AUTOMATIC_BATCH, même sans channel. Planning/dernier passage ne prouvent pas les commandes captées ; règle, tâche et vague créée restent séparées. |
| `myf_plan_picking_waves` | Plan local 15 minutes à partir d'En stock, même si l'UI propose des masses sur Partial. Rien n'est créé : la vague se crée ensuite dans myF. Limiter chaque vague proposée à 50 commandes, même si la définition permet un plan plus grand. |

Les listes avec `limit` borné à 50 ne garantissent pas une lecture totale. `max_lines` d'un plan peut aller à 100 :
ne pas transformer la limite d'affichage en preuve d'exhaustivité ni en autorisation de confirmer 100 objets.

## Contrats construits : préparer puis suivre la réponse serveur

La classe indiquée entre parenthèses est
celle prévue au contrat ; certaines actions ont une **classe dynamique** : la classe renvoyée par l'aperçu fait foi.

| Préparateur | Actions sélectionnées (classe) | Piège restant |
|---|---|---|
| `myf_prepare_order` | address (1), complete (2), cancel_lines (2), tag_add (1), tag_remove (1) | `cancel_lines` annule certaines unités. Annuler toute la commande, bloquer, débloquer, changer de transporteur, réimporter ou supprimer se fait dans myF. |
| `myf_prepare_wave` | adjust (1), remove_orders (1), close (2), delete (2), confirm_picking (1) | Vague existante seulement : la créer, la compléter ou imprimer sa liste se fait dans myF. priority low/medium/high, picking_method default/batch/cluster/barcoded_tote/per_order. |
| `myf_prepare_preparation` | remove (1), pick (1), update (1), assign_bin (1), remove_bin (1) | Bac du poste et chariot de vague distincts. Ajout au poste, opérateur, dépôt courant, emplacement, emballage, étiquettes et purge se font dans les écrans de préparation. |
| `myf_prepare_picking_mission` | scan (2) | Mission identifiée, scan additif. La mission se crée dans myF. |
