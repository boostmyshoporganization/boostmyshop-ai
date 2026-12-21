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
| `myf_read_products` | search et detail peuvent lire des dépôts différents ; comparer seulement le périmètre nommé. `query` est pour search, `product` pour detail. units_sold_by_month lit des statistiques myF, 20 produits au plus ; absence de statistique ≠ zéro vente. Lire les attributs exposés dans `view: detail`. |
| `myf_read_purchase_orders` | search avec `status: open` inclut les brouillons : ce n'est pas « attendu ». Couverture d'un manque : lire les attendues et leur reliquat ; detail a `reference` et `include`, pas les filtres de search. Une date prévue actuelle ou une réception vérifiée n’établit pas l’historique des révisions de la date. |
| `myf_read_suppliers` | Prix par colis et par unité sont distincts ; prix nul/absent n'est pas une offre. En performance, classer les seuls fournisseurs dont l’indicateur est établi. Préciser le nombre d’achats couverts et les fournisseurs non comparables. L’historique des révisions de date prévue n’est pas lu. |
| `myf_find_receptions` | Réception PO, libre et retour fournisseur ne sont pas le même objet. Lire unités/colis et appliqué/reçu séparément ; une quantité absente n'est pas zéro. |
| `myf_plan_replenishment` | `quantity: myf_min` couvre les besoins myF. myf_max et projection répondent à d'autres objectifs. `statuses` filtre les besoins sur backorder/lowstock/waiting_for_reception. Plan local valable 15 minutes, sans création de PO. Si les besoins natifs sont lus mais que le contrôle secondaire des commandes fournisseurs est incomplet, garder le plan avec cette réserve distincte. Ne pas déduire un reliquat ou un maximum absent. |

Les listes avec `limit` borné à 50 ne garantissent pas une lecture totale. `max_lines` d'un plan peut aller à 100 :
ne pas transformer la limite d'affichage en preuve d'exhaustivité ni en autorisation de confirmer 100 objets.

## Contrats construits : préparer puis suivre la réponse serveur

La classe indiquée entre parenthèses est
celle prévue au contrat ; certaines actions ont une **classe dynamique** : la classe renvoyée par l'aperçu fait foi.

| Préparateur | Actions sélectionnées (classe) | Piège restant |
|---|---|---|
| `myf_prepare_purchase_order` | create_draft (1), cancel (2), complete (2), eta (1), add_line (1), update_line (1), delete_line (1), expected (classe dynamique) | `create_draft` accepte un plan_token ou supplier+lines, jusqu’à 100 lignes par brouillon. Respecter la limite renvoyée. `expected` passe l’achat à Attendue. Réception et notification du fournisseur se font dans myF. |
| `myf_prepare_supplier` | associate_product (1), terms (1) | Association et conditions distinctes des notifications. |
| `myf_prepare_free_reception` | create (1), scan (1) | Scan en unités, sans entrée en stock : elle se fait dans myF. Vérifier l’allocation à la commande fournisseur séparément. |
