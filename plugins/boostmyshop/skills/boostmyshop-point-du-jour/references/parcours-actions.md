# Parcours des actions de ce métier

La connexion et la réponse du préparateur font foi : [autorité du préparateur](outils.md#autorite-preparateur).
Préparer sans effet reste possible pour une action construite ; la réponse actuelle du serveur fait foi.
Refus : raison renvoyée puis écran. Aperçu seul ou action refusée : aucune confirmation promise.
Relayer chaque aperçu en [trois lignes au plus](ecritures.md#apercu-trois-lignes).

## Accord, reçu et repli communs

Pour chaque action construite : identité résolue (ID connu préféré, sinon SKU exact), aperçu en trois lignes, puis
nouveau « oui » explicite citant la référence de cet aperçu. Suivre [l’accord d’écriture](ecritures.md#accord-ecriture) et transmettre à la classe renvoyée la référence citée, le jeton et le résumé exacts.
Classe 3 : action construite avec aperçu et jeton admissible ; nouveau oui explicite de l’utilisateur habilité citant la référence de l’aperçu.
Après refus/perte : incident d’abord ; effet prouvé → « fait en partie », refus sans effet prouvé → « échec »,
perte ou lecture impossible → « inconnu, à vérifier dans myF ». Aucun rejeu, nouvel envoi ni inverse automatique.
Si jeton absent : lecture seule → plan/écran et mode actions si demandé ; droit refusé → utilisateur habilité/admin myF ;
action désactivée → admin du compte et même écran ; rien à changer → état lu et arrêt. Aucun refus inventé.
Si l’utilisateur refuse l’aperçu, arrêter sans confirmation et conserver le plan copiable. Ne pas changer de classe.
Les écrans du tableau servent à appliquer ou vérifier le plan ; un champ non exploré reste à vérifier dans myF.

## Actions construites : preuves réelles et limites

| Clé / préparateur | Quand la proposer et quoi lire | Aperçu ou plan à saisir dans myF | Préparation, réponse serveur et confirmation | Relecture et repli |
|---|---|---|---|---|
| <a id="prepare-note-close"></a>`myf_prepare_note`, `action: close` | Tâche terminée à la demande ; lire `myf_find_notes` et note exacte. | Statut ouvert vers fermé, objet lié ; aucune clôture de commande ni notification. | Appeler le préparateur, sans effet ; la réponse du serveur fait foi. Refus ou indisponibilité : raison renvoyée puis écran. Si jeton admissible : aperçu → nouveau oui citant la référence de l’aperçu → `myf_confirm_class_1` selon la classe renvoyée → reçu puis relecture. | `myf_find_notes` status all : note fermée, objet inchangé. **Refus ou choix manuel :** Reports > My organizers / All organizers > [tâche] > Close. |
| <a id="prepare-note-create"></a>`myf_prepare_note`, `action: create` | Suivi concret d’un blocage ; lire notes ouvertes de l’objet pour éviter un doublon et identifier le collègue. | Titre, objet lié, assigné, échéance locale, priorité ; aucune mise en attente commerciale ni notification. | Appeler le préparateur, sans effet ; la réponse du serveur fait foi. Refus ou indisponibilité : raison renvoyée puis écran. Si jeton admissible : aperçu → nouveau oui citant la référence de l’aperçu → `myf_confirm_class_1` selon la classe renvoyée → reçu puis relecture. | `myf_find_notes` : identité, texte, assigné et échéance de la nouvelle tâche. **Refus ou choix manuel :** Reports > My organizers / All organizers > Create. |
| <a id="prepare-note-reassign"></a>`myf_prepare_note`, `action: reassign` | Changer le responsable d’une tâche existante ; lire note et identité du collègue. | Ancien/nouvel assigné, même tâche et échéance ; aucun e-mail à l’assigné. | Appeler le préparateur, sans effet ; la réponse du serveur fait foi. Refus ou indisponibilité : raison renvoyée puis écran. Si jeton admissible : aperçu → nouveau oui citant la référence de l’aperçu → `myf_confirm_class_1` selon la classe renvoyée → reçu puis relecture. | `myf_find_notes` status all : nouvel assigné et objet lié inchangé. **Refus ou choix manuel :** Reports > My organizers / All organizers > [tâche] > Assignee. |
| <a id="prepare-note-update"></a>`myf_prepare_note`, `action: update` | Corriger titre, commentaire, date ou priorité d’une note identifiée ; lire valeurs actuelles. | Champs avant/après, date sans heure inventée ; aucun changement d’assigné non demandé. | Appeler le préparateur, sans effet ; la réponse du serveur fait foi. Refus ou indisponibilité : raison renvoyée puis écran. Si jeton admissible : aperçu → nouveau oui citant la référence de l’aperçu → `myf_confirm_class_1` selon la classe renvoyée → reçu puis relecture. | `myf_find_notes` : valeurs modifiées et identité inchangée. **Refus ou choix manuel :** Reports > My organizers / All organizers > [tâche] > Edit. |

## Aperçu seul : aucune confirmation

Un oui, un drapeau ou une classe théorique ne rendent aucune des lignes suivantes exécutable.
Montrer seulement l’aperçu s’il est disponible, sinon le plan informatif ; aucune mutation ni jeton promis.

| Clé / préparateur | Quand et lecture | Aperçu | Confirmation et repli |
|---|---|---|---|
| <a id="boostmyshop-feedback-draft"></a>`boostmyshop_feedback:draft` ; `boostmyshop_feedback`, `action: draft` puis `send` | Signal retenu par le guide. Décrire le besoin, l’attendu et l’observé. Recueillir l’exemple, la fréquence et l’impact en suivant [les règles de contenu](ecritures.md#signaler). | Brouillon incomplet : compléter selon les questions renvoyées et refaire `draft`. | Attendre le `confirmation_token` et l’`action_summary` du brouillon complet. Montrer le nouveau texte exact, puis `send` avec jeton et résumé exacts après le oui sur ce texte au tour suivant. Aucune confirmation de classe myF. `status` suit les signalements envoyés. Aucun écran myF : signalement géré par Boostmyshop. |
