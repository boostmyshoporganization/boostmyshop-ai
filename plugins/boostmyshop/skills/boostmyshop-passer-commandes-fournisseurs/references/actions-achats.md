# Achats : unités, limites et écrans

Suivre d’abord [les parcours par action](parcours-actions.md).
Les capacités ci-dessous restent conditionnelles à la réponse du préparateur ; relayer tout aperçu en [trois lignes](ecritures.md#apercu-trois-lignes).

Les [parcours par action](parcours-actions.md) donnent quand préparer, quoi montrer et l’écran de repli.
Pour chaque action construite de PO, association fournisseur ou réception libre, **appeler le préparateur sans effet**.
La réponse du serveur fait foi : refus/indisponibilité → raison serveur puis écran ; aperçu et jeton admissible →
nouveau oui citant la référence de l’aperçu, confirmation de la classe renvoyée et relecture. Ne pas promettre l’exécution avant l’aperçu.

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

Créer, scanner et recevoir une réception libre sont des actions construites : appeler le préparateur approprié.
Sa réponse actuelle décide du repli.
Le scan ajoute des unités. La réception applique le stock. La règle d’achat `run_rule` reste en aperçu seul.
Pour créer un retour fournisseur, indiquer Purchasing > Supplier return > Create.
Après la saisie, relire la référence et le statut avec `myf_find_receptions` (`kind: supplier_returns`). Contrôler les unités dans Purchasing > Supplier return > [retour]. Sinon, dire « unités non relues ».

## Accord et reçu

Après un aperçu et un jeton admissible : lire les faits et relayer l’aperçu en trois lignes au plus. Suivre [l’accord d’écriture](ecritures.md#accord-ecriture). Attendre le nouveau oui citant la référence de l’aperçu, transmettre la référence citée, le jeton et le résumé exacts à la classe renvoyée, puis lire le reçu et l’état métier. Jeton : 10 minutes, usage unique ; expiration avant envoi → nouvel aperçu et oui.
Si l’utilisateur refuse, arrêter sans confirmation. Après incident d’envoi : pas de nouvel aperçu pour rejouer.
Refus/perte annoncés d’abord ; effet prouvé = fait en partie, refus sans effet prouvé = échec,
perte ou relecture impossible = inconnu, à vérifier dans myF. Un effet relu n’efface jamais l’incident.

## Replis

- Lecture seule : plan et écran ; mode actions lors d’une reconnexion seulement si souhaitée.
- Droit myF refusé : nommer le droit renvoyé, plan/écran, utilisateur habilité ou administrateur myF ; aucune reconnexion remède.
- Action désactivée : plan/écran et administrateur du compte ; aucun changement de classe ou de connexion.
- Rien à changer : montrer la valeur lue puis arrêter, aucun doublon.
- Donnée critique non lue : nommer le manque ; lectures admises ou écran, aucun chiffre/identifiant inventé.
- Refus/indisponibilité du préparateur : raison effectivement renvoyée par le serveur, puis écran de sa ligne ;
  ne pas substituer une cause supposée à la réponse actuelle, ni contourner le refus.
- Après envoi : séparer vérifié/incertain/non tenté, contrôle dans myF et aucun rejeu ; ne pas dire « rien modifié » sans preuve.

Règles complètes : [reçu puis relecture](ecritures.md#recu-apres-envoi). Le chemin renvoyé par le serveur prime un ancien libellé.
