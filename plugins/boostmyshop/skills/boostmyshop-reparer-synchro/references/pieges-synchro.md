# Pièges de diagnostic et corrections ciblées

| Symptôme / mauvaise conclusion | Vérifier | Décision et formulation utiles |
|---|---|---|
| « Pas d'erreur = l'import fonctionne » | Activation, dernier run et dernière réussite lus | L'absence d'alerte ne prouve pas une activité récente. Dire la période et le dernier résultat connu. |
| « Complete = toutes les commandes sont là » | Compteurs, détails d'éléments, erreurs et objets attendus | Exécution terminée peut contenir des erreurs ; created=0 seul n'établit pas une panne. |
| « C'est la dernière erreur du compte » | `which: last_with_errors` examine les exécutions récentes, cinq au maximum. | Dire « dernière exécution avec erreurs parmi les dernières exécutions lues, cinq au maximum ». Si le nombre effectivement lu est fourni, le reprendre. Distinguer incident ancien et courant. |
| « 12 erreurs = 12 commandes » | Références distinctes, types d'objets et tentatives | Compter séparément messages, références et ignorés ; ne pas additionner sans dédoublonnage vérifié. |
| « Ignoré = corrigé » | Items ignored, statut source et règle | Une exclusion peut être voulue. Ignorer ou supprimer ne corrige rien. |
| « Réessayer ne fait que télécharger » | Type réel et règles appliquées lors de la reprise | Une reprise peut facturer, engager le stock, notifier ou écrire au canal ; préparateur construit puis réponse serveur ; confirmation de la classe renvoyée après aperçu et nouveau oui citant sa référence. En classe 3, le oui doit venir de l’utilisateur habilité. |
| « Le flux n'a pas démarré, je relance » | Scheduled / Running, file et dernière exécution | Une mise en file n'est pas un démarrage. Ne pas empiler les tentatives ; Feed History, puis support si nécessaire. |
| « Le flux affiche succès, c'est réparé » | Objet importé/actualisé et résultat canal | Un succès affiché ne prouve pas le résultat métier. Vérifier l'objet importé ou publié. |
| « System est mon canal » | Type d'intégration, boutique et intégration marchande | Présenter System/Cron comme technique ; ne pas le compter comme canal de vente. |

## Commande absente

Chercher la référence dans les commandes globales, puis dans la santé du canal et les erreurs/ignorés.
Contrôler, si lisibles : statut source, date de commande et borne Start from, produit exact, mappings,
dernière exécution d'import. Une commande peut être exclue par une règle ; elle peut aussi être hors
de la fenêtre d'import. Si la preuve manque, l'écrire ; ne pas déduire une suppression d'une liste vide.

Orders not imported est une vue d'erreurs de commandes à sévérité haute pour les intégrations actives.
Même si l'écran global est vide, vérifier la référence côté canal.

Reimport sur une commande déjà dans myF supprime/remplace l'objet avant reprise : ce n'est pas un retry
d'une erreur d'import. Ne jamais utiliser la suppression ou Reimport pour éviter de diagnostiquer la cause.
Réparer une correspondance de statut peut déclencher facturation, annulation ou expédition à la synchro
suivante : expliquer l'action réelle choisie, pas seulement le nom d'un statut.

## Stock publié

Comparer physique, disponible, réservations et **entrepôts sélectionnés pour l'export**, pas le total
physique du compte et le stock du site. Lire les règles du connecteur ; ne pas reconstruire un chiffre
exportable si les réservations ou le périmètre manquent. Vérifier l'association du SKU et la gestion
de stock côté canal si le diagnostic les expose. Les règles kits/alias peuvent changer le produit à lire.

Inventory sync / Sync Inventory distingue quantité envoyée, date et Up to date. Force to outdated
modifie un marqueur local pour rendre le produit éligible au prochain export ; ce n'est ni une correction
physique ni un envoi immédiat. C'est un geste d'écran. Pour l’export construit, appeler le préparateur puis suivre la réponse serveur ; confirmation de la classe renvoyée après aperçu et nouveau oui citant sa référence.
Ne pas saisir un stock arbitraire dans myF ou sur le site pour faire disparaître un écart d'export.

## Suivi non reçu par le canal

Lire le numéro de suivi et l’expédition avec `myf_find_shipments`. Vérifier Confirmed to sales channel dans Integrations > [intégration] > Shipments. Sans preuve, dire « marqueur non relu ». Le mapping de transporteur sortant
est distinct du mapping des méthodes de livraison à l'import. Un suivi absent ou temporaire peut empêcher
l'envoi ; le traitement sans suivi dépend des réglages, ce n'est pas une règle universelle.

Si confirmed=No : lire la cause et le flux réellement proposé. Si confirmed=Yes mais le canal ne montre
rien : vérifier sa preuve avant de proposer un renvoi ; Shipments > mark shipment as not confirmed puis
le flux de confirmation est un parcours manuel avec effets externes. Sur Shopify, un fulfillment déjà
fait peut être ignoré par la reprise ; ne pas promettre de remplacer un suivi existant.
Le renvoi d'un suivi ne crée pas une nouvelle étiquette, ne contacte pas un transporteur et ne prouve
pas à lui seul une livraison au client.
