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
| `myf_read_orders` | Choisir `view` ; ses filtres ne sont pas interchangeables. `references` filtre `view: search` et `reference` identifie la commande en `view: detail`. Pour vérifier l’adresse, lire `order.shipping_address_untrusted` ou `order.billing_address_untrusted` dans ce détail. `preparation_queue` ne propose que onhold : pas de filtre instock inventé. En recherche client, un e-mail complet est vérifié sans distinction de casse et peut être partagé. La fenêtre peut être de 31 jours locaux ou réduite à 7 jours pour fort volume. Suivre les bornes et, s’il faut remonter plus loin, la suite vers la fenêtre précédente renvoyée par le serveur. Pour le curseur opaque, conserver filtres et tri. |
| `myf_read_orders` | `awaiting_payment` ne prouve pas un impayé ; `pending` signifie en attente. Factures détaillées et historique absents restent non lus. Pour les avoirs, indiquer Accounting > Customer credit memos. Pour les tarifs, indiquer Sales > Orders > [commande] > Shipping method. Faute de preuve à l’écran, dire « avoirs non lus » ou « tarifs de livraison non lus ». |
| `myf_read_products` | search et detail peuvent lire des dépôts différents ; comparer seulement le périmètre nommé. `query` est pour search, `product` pour detail. units_sold_by_month lit des statistiques myF, 20 produits au plus ; absence de statistique ≠ zéro vente. Lire les attributs exposés dans `view: detail`. |
| `myf_read_customers` | `view: list` filtre les fiches clients. Pour une fiche identifiée, utiliser `view: detail` et `customer_id`. Plusieurs fiches peuvent partager un e-mail complet, vérifié sans distinction de casse. Ne pas attribuer une commande à une fiche unique sur ce seul lien. Dans une suite entre fiche et commandes, `args_from` désigne le champ `*_untrusted` à reprendre comme valeur du filtre. Limiter la réponse aux champs nécessaires, sans y recopier cet e-mail. |
| `myf_find_shipments` | Recherche individuelle sans `view` : `reference`, `tracking_number` et `delivery_status` conservés. Une expédition n’est pas un colis ; ne pas remplacer un filtre de suivi par un bilan agrégé. Le poids total vient de la grille s’il est renseigné. Le filtre `without_manifest` repère les expéditions sans manifeste ; document : Sales > Manifest. |
| `myf_get_channel_health` | Santé globale sans `view` ; `focus` cible imports, suivis ou stock. Le détail d’une exécution se lit avec `myf_get_feed_run`, pas avec un autre focus. |
| `myf_get_feed_run` | Sans `view`, avec `channel`, choisir `which: last` pour la dernière exécution, même réussie. `last_with_errors` cherche la dernière ayant échoué parmi les exécutions récentes lues, cinq au maximum. `errors_only` filtre les détails de l’exécution sélectionnée. Heure de fin non lue. |
| `myf_find_returns` | Retour client (RMA) et retour fournisseur sont distincts ; ne pas déduire un remboursement ou un restock du seul statut traité. |
| `myf_find_notes` | Une échéance locale sans heure ne devient pas un rendez-vous horodaté. Une tâche ne bloque pas la commande et n'envoie pas automatiquement un message. |

Les listes avec `limit` borné à 50 ne garantissent pas une lecture totale. `max_lines` d'un plan peut aller à 100 :
ne pas transformer la limite d'affichage en preuve d'exhaustivité ni en autorisation de confirmer 100 objets.

## Contrats construits : préparer puis suivre la réponse serveur

La classe indiquée entre parenthèses est
celle prévue au contrat ; certaines actions ont une **classe dynamique** : la classe renvoyée par l'aperçu fait foi.

| Préparateur | Actions sélectionnées (classe) | Piège restant |
|---|---|---|
| `myf_prepare_order` | address (1), complete (2), cancel_lines (2), tag_add (1), tag_remove (1) | `cancel_lines` annule certaines unités. Annuler toute la commande, bloquer, débloquer, changer de transporteur, réimporter ou supprimer se fait dans myF. |
| `myf_prepare_note` | create (1), update (1), close (1), reassign (1) | Aucun notify ; échéance et assigné établis. |
