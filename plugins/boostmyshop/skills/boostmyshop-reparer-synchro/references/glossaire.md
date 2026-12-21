# Mots du marchand et mots des écrans

Lire par objet : « en cours », « bloqué », « colis » et « étiquette » ont plusieurs sens.
Expliquer le métier en français et reprendre le libellé anglais affiché dans myF, celui de ce compte, pour guider vers l'écran.
Un mot du lexique ne prouve ni la présence du bouton sur ce compte ni sa disponibilité via l'assistant.
Chemins et preuves : [ecrans.md](ecrans.md).
Vérifier l'effet d'une action ou une valeur du compte dans l'aperçu, le reçu ou l'écran concerné.

## Compte, dépôts et connexions

| Marchand | Écran / français | Anglais | Distinction utile |
|---|---|---|---|
| Site, shop, magasin | Boutique | Store | Ni entrepôt ni intégration. |
| Connecteur, connexion | Intégration | Integration | Peut être technique ou canal de vente. |
| Marketplace, site marchand | Canal de vente | Sales channel | System/Cron ne vendent pas. |
| Cron, automatisme | Tâche / flux planifié | Cron / System / Schedule | Exécution distincte de la définition. |

## Synchros et expéditions

| Marchand | Écran / français | Anglais | Distinction utile |
|---|---|---|---|
| Synchro, flux | Flux | Feed / Flow | Définition ≠ exécution. |
| En file | Planifié | Scheduled | Pas démarré. |
| Tourne, en cours | En exécution | Running | Pas preuve de blocage sans durée/contexte. |
| Logs, dernier passage | Historique d'exécution | Feed History / Feed execution logs | Succès du flux ≠ succès de chaque élément. |
| Bandeau ou cloche rouge | Erreurs de synchro | Sync error logs / Items in error | Lire cause et objet. |
| Commandes manquantes | Commandes non importées | Orders not imported | Pas forcément absentes du canal. |
| Écart écarté | Élément ignoré | Items ignored | Ignoré ≠ corrigé. |
| Forcer, relancer | Exécuter maintenant | Run now / Execute now | Distinguer la mise en file du résultat vérifié. |
| Reprendre, masquer, réparer | Réessayer / Ignorer / Corriger | Retry / Ignore / Fix | Trois gestes distincts. |
| Remontée des commandes | Import commandes | ORDER_SYNC / Sync Orders | Lire la direction. |
| Stock sur le site | Export de stock | EXPORT_STOCK / Stock levels export | Pas une correction du physique myF. |
| Remontée du suivi | Confirmation d'expédition | SHIPPING_CONFIRMATION | Distinct du statut de livraison. |
| Mapping transport ou paiement | Correspondances | Shipping methods / Payment methods mapping | Configuration locale ≠ retry. |
| Envoi, départ | Expédition | Shipment | Peut contenir plusieurs colis. |
| Carton expédié | Colis | Parcel / Package / Box | Pas quantité de colis d'achat. |
| Tracking | Numéro de suivi | Tracking number / Trackings | Pas identifiant de commande. |
| Livré, en anomalie | Statut de livraison | Delivery status | Pas Confirmed to sales channel. |
| Suivi transmis au canal | Confirmé au canal | Confirmed to sales channel | Marqueur à lire séparément. |
| Étiquette transporteur | Étiquette d'expédition | Shipping label | Pas Tag ni code-barres produit. |
| Bordereau de remise | Manifeste | Manifest | EDI Status ≠ impression physique. |
