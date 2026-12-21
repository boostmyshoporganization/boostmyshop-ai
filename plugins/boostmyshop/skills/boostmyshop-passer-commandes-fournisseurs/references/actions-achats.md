# Achats : unités, limites et écrans

Avant toute action, suivre [le déroulé commun](parcours-actions.md#deroule-commun) et la ligne de l’action ; aucune exécution promise avant l’aperçu.

## Paramètres et unités à conserver dans le plan

- Plan local : 15 minutes ; besoin min/max et fournisseur/destination ne sont pas un jeton d’écriture.
- Brouillon avec une paire fournisseur/dépôt et au plus 100 lignes. Choisir un plan exploitable ou des lignes explicites.
- Lignes : produit exact, colis (`quantity_packs`), unités/colis (`pack_qty`), unités (`quantity`),
  prix HT/colis (`pack_price_ht`) et devise lus ; aucune conversion de remplacement calculée par votre assistant IA.
- Modifier/retirer : appartenance des lignes au parent et quantités déjà reçues vérifiées.
- Réception PO limitée à 50 lignes par appel. Lire les quantités arrivées en colis et unités, les défectueux et les lots/séries nécessaires.
  Aucun arrondi d’une livraison réelle pour remplir un colis ; sans preuve d’unité/source, écran Receive.
- Au plus 50 cibles développées. Respecter la limite renvoyée et faire valider le périmètre exact de chaque aperçu.
- MOQ absent/null : **non renseigné**, distinct de zéro ; changement de prix sans écraser le MOQ.
  Fournisseur principal, délai, arrêt d’approvisionnement et franco sont des conditions distinctes.

## Expected, Notify et réception

Expected et Notify ne sont pas synonymes. Expected peut rendre le PO éligible à e-mail/FTP différés,
ou synchroniser le physique selon moteur/réglage. Le préparateur relit ces effets et les préconditions natives actuelles ; son refus éventuel donne le repli.
Pour notifier, indiquer Purchasing > Purchase orders > [PO] > Notify. Pour établir l’envoi, utiliser la preuve du reçu si elle existe ou l’historique dans myF. Sinon, dire « envoi fournisseur non établi ».
Une clôture abandonne le reliquat sans réception fictive ; aucune annulation de réception complète n’est promise.

## Gestes sans parcours détaillé ici : écran d’abord

Pour les gestes ci-dessous, suivre l’écran indiqué. Pour les gestes des parcours détaillés, la réponse du préparateur fait foi.

| Geste | Écran à donner et limite |
|---|---|
| Notification fournisseur `notify` | Purchasing > Purchase orders > [PO] > Notify ; statut et envoi relus séparément |
| État de réception fournisseur `send_reception_statement` | [PO] > Receptions > Send reception statement |
| Lien ou retrait produit-fournisseur depuis la fiche produit | Purchases > Product/Supplier Association ; pour associer, voir `myf_prepare_supplier`, `action: associate_product` dans les parcours. |
| Suppression d’association `dissociate_product` | Purchasing > Supplier products > [association] > Delete ; distincte de l’association |
| Dupliquer / supprimer PO | Purchasing > Purchase orders > [PO] > Duplicate / Delete |
| Allocation de réception libre à un PO | Purchasing > Free receptions > [réception] > Affecter les produits ; conversion unités/colis non établie, aucune seconde entrée physique |

Créer, scanner et recevoir une réception libre sont des actions construites.
Le scan ajoute des unités. La réception applique le stock. La règle d’achat `run_rule` reste en aperçu seul.
Pour créer un retour fournisseur, indiquer Purchasing > Supplier return > Create.
Après la saisie, relire la référence et le statut avec `myf_find_receptions` (`kind: supplier_returns`). Contrôler les unités dans Purchasing > Supplier return > [retour]. Sinon, dire « unités non relues ».
