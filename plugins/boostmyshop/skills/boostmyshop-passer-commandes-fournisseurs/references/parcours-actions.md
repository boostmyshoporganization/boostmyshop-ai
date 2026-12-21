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

## Actions construites : quoi lire et montrer

| Clé / préparateur | Quand la proposer et quoi lire | Aperçu ou plan à saisir dans myF | Classe prévue | Relecture ; écran si refus ou choix manuel |
|---|---|---|---|---|
| `myf_prepare_free_reception`, `action: create` | Marchandise arrivée sans PO à réceptionner ; lire fournisseur, entrepôt et réceptions libres existantes. | Fournisseur, dépôt et libellé facultatif ; aucun mouvement physique ni affectation à un PO. | 1 | `myf_find_receptions` kind free_receptions : document créé et dépôt. **Écran :** Purchasing > Free receptions > Create. |
| `myf_prepare_free_reception`, `action: scan` | Ajouter un comptage constaté à une réception libre identifiée ; lire scans et SKU exact. | Delta additif en unités et total renvoyé ; aucun stock appliqué. Ne pas rescanner après un résultat perdu. | 1 | `myf_find_receptions` (`kind: free_receptions`) : nombre de lignes et total d’unités si renvoyés. Pour le décompte du SKU scanné, lire le reçu ou Purchasing > Free receptions > [réception]. Faute de preuve, dire « comptage du SKU non relu ». **Écran :** Purchasing > Free receptions > [réception] > Scan. |
| `myf_prepare_purchase_order`, `action: cancel` | PO abandonné à la demande ; lire statut, déjà reçu, restant et entrant. | Annulation et retrait du reliquat, réception existante conservée ; aucun stock reçu fictif. | 2 | Détail PO, reliquat/entrant et réceptions ; inverse non garanti. **Écran :** Purchasing > Purchase orders > [PO] > General > Status > Canceled. |
| `myf_prepare_purchase_order`, `action: complete` | Reste non livré définitivement abandonné ; lire PO et réceptions. | Clôture du reliquat et réduction de l’entrant ; aucune réception ni annulation du reçu. | 2 | PO Complete, reliquat et réception inchangée ; ne pas inventer un mouvement. **Écran :** Purchasing > Purchase orders > [PO] > General > Status > Complete. |
| `myf_prepare_purchase_order`, `action: create_draft` | Besoin non couvert à acheter ; lire besoins/arrivages et doublons, fournisseur, dépôt et conditions. | Une paire fournisseur/dépôt, colis × colisage, unités, prix HT/devise ; brouillon sans Expected, Notify ni réception. | 1 | Détail PO créé, référence renvoyée, lignes et statut Draft ; aucun achat attendu déduit. **Écran :** Purchasing > Purchase orders > Create New Purchase Order. |
| `myf_prepare_purchase_order`, `action: eta` | Date prévue, suivi facultatif. Lire le PO, sa date et son reliquat. Suivi seul : [PO] > Miscellaneous > Shipping. | Champs demandés avant/après, date sans garantie, aucune notification ni étiquette. | 1 | Détail PO : date prévue et statut. Pour le suivi, comparer l’avant/après de l’aperçu à l’effet attesté par le reçu ou vérifier [PO] > Miscellaneous > Shipping. Faute de preuve, dire « suivi non relu ». **Écran :** Purchasing > Purchase orders > [PO] > General > Estimated time of arrival. |
| `myf_prepare_purchase_order`, `action: add_line` | Compléter un PO identifié ; lire parent, lignes existantes, fournisseur/produit et conditions. | Nouvelle ligne, unités et colis/prix HT/devise lus ; ne pas doubler un besoin déjà commandé. | 1 | Détail PO : ligne créée et quantités totales renvoyées, autres lignes conservées. **Écran :** Purchasing > Purchase orders > [PO] > Products > Add Products. |
| `myf_prepare_purchase_order`, `action: delete_line` | Retirer une ligne à la demande ; lire parent, appartenance et quantités déjà reçues. | Ligne exacte retirée, reliquat et montant affectés ; aucun effacement de réception ni stock fictif. | 1 | Détail PO : ligne/entrant et réceptions ; absence vérifiée sur liste complète. **Écran :** Purchasing > Purchase orders > [PO] > Products. |
| `myf_prepare_purchase_order`, `action: update_line` | Corriger quantité/prix d’une ligne existante ; lire parent, ligne, reçu et colisage. | Avant/après en colis, unités et prix HT/devise ; aucune conversion inventée ni baisse sous le déjà reçu. | 1 | Détail PO : ligne ciblée et autres lignes, reliquat et montants. **Écran :** Purchasing > Purchase orders > [PO] > Products. |
| `myf_prepare_purchase_order`, `action: expected` | PO à passer Attendue ; lire PO, entrant, moteur et effets e-mail/FTP différés. | Classe 1 entrant seul, classe 2 physique local, classe 3 externe/incertain ; statut séparé de Notify et effets par objet. | donnée par l’aperçu | Détail PO pour le statut et le reliquat. Relire le stock concerné avec le détail produit. Pour la notification, utiliser la preuve d’envoi du reçu si elle existe, ou contrôler Purchasing > Purchase orders > [PO] > History. Faute de preuve, dire « envoi fournisseur non établi ». **Écran :** Purchasing > Purchase orders > [PO] > General > Status > Expected. |
| `myf_prepare_supplier`, `action: associate_product` | Article fournisseur absent pour un achat ; lire fournisseur et SKU exact, associations existantes et conditions. | Fournisseur, produit, prix HT/colis, unités/colis, devise et MOQ renseigné ou non ; aucun PO ni envoi. | 1 | `myf_read_suppliers` detail/catalogue : association unique et conditions ; résolution stock corrigée non généralisée ici. **Écran :** Purchasing > Supplier products > Associate ; variante Purchases > Product/Supplier Association. |
| `myf_prepare_supplier`, `action: terms` | Prix, colisage, MOQ ou délai à corriger sur une association identifiée ; lire ID et valeurs antérieures. | Seuls champs demandés avant/après ; MOQ null reste « non renseigné », distinct de zéro. Changer le prix ne renseigne pas le MOQ. | 1 | `myf_read_suppliers` : association, prix, devise, colisage et MOQ conservé ; null→0 impose nouvel aperçu. **Écran :** Purchasing > Supplier products > [association] > conditions. |

<a id="a-faire-dans-myf"></a>
## À faire dans myF

Aucun aperçu du connecteur pour ces gestes, même si un outil liste leur nom. Nommer le geste demandé, montrer les données lues
et l’écran indiqué. Ne pas le remplacer par une autre écriture. Si le serveur a refusé, relayer son motif. Relire après le geste.

| Geste | À lire et montrer avant | Écran myF | Relecture après le geste |
|---|---|---|---|
| <a id="prepare-purchase-order-receive"></a>**Réceptionner une commande fournisseur** (`receive`) | Livraison constatée ; lire lignes, déjà reçu, reliquat, colisage et stock du dépôt. Montrer la liste à saisir : colis réellement reçus, unités, défectueux, lots et séries nécessaires. La réception ne clôture pas le PO. | **À faire dans myF :** Achats > Commandes fournisseurs > [commande] > Réceptionner (Purchasing > Purchase orders > [PO] > Receive). | PO, `myf_find_receptions` et stock des produits ; chaque entrée prouvée une seule fois. |
| <a id="prepare-free-reception-receive"></a>**Entrer en stock une réception libre** (`receive`) | Arrivée constatée sans PO ; lire la réception, les unités déjà comptées et le stock du dépôt. L’enregistrement à l’écran ajoute les unités scannées au comptage et entre le stock : des unités déjà scannées par le connecteur seraient comptées deux fois. | **À faire dans myF :** Achats > Réceptions libres > [réception] > Scanner les produits > Enregistrer (Purchasing > Free receptions > [reception] > Scan Products > Save). | Relire le statut et le total d’unités exposés par `myf_find_receptions` (`kind: free_receptions`) et le stock par dépôt dans le détail produit. Contrôler les lignes à l’écran. Sinon, dire « détail de réception non relu ». |
| **Lancer une règle d’achat** (`run_rule`) | Lire la règle, sa portée et les besoins. Signaler les brouillons et envois possibles. | **À faire dans myF :** Achats > Réapprovisionnement > Règles de commandes (Purchasing > Automatic purchase order > [règle]). | Relire les achats créés avec `myf_read_purchase_orders`. |

Pour un retour au fournisseur, lire le fournisseur, les produits et les quantités, puis indiquer
Purchasing > Supplier return > Create. Relire le statut et la référence avec `myf_find_receptions`
(`kind: supplier_returns`). Contrôler les unités dans Purchasing > Supplier return > [retour] ou dire « unités non relues ».
