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
Les écrans du tableau servent à appliquer ou vérifier le plan ; un champ non exploré reste à vérifier dans myF.

## Actions construites : preuves réelles et limites

| Clé / préparateur | Quand la proposer et quoi lire | Aperçu ou plan à saisir dans myF | Classe prévue | Relecture ; écran si refus ou choix manuel |
|---|---|---|---|---|
| `myf_prepare_note`, `action: close` | Tâche terminée à la demande ; lire `myf_find_notes` et note exacte. | Statut ouvert vers fermé, objet lié ; aucune clôture de commande ni notification. | 1 | `myf_find_notes` status all : note fermée, objet inchangé. **Écran :** Reports > My organizers / All organizers > [tâche] > Close. |
| `myf_prepare_note`, `action: create` | Suivi concret d’un blocage ; lire notes ouvertes de l’objet pour éviter un doublon et identifier le collègue. | Titre, objet lié, assigné, échéance locale, priorité ; aucune mise en attente commerciale ni notification. | 1 | `myf_find_notes` : identité, texte, assigné et échéance de la nouvelle tâche. **Écran :** Reports > My organizers / All organizers > Create. |
| `myf_prepare_note`, `action: reassign` | Changer le responsable d’une tâche existante ; lire note et identité du collègue. | Ancien/nouvel assigné, même tâche et échéance ; aucun e-mail à l’assigné. | 1 | `myf_find_notes` status all : nouvel assigné et objet lié inchangé. **Écran :** Reports > My organizers / All organizers > [tâche] > Assignee. |
| `myf_prepare_note`, `action: update` | Corriger titre, commentaire, date ou priorité d’une note identifiée ; lire valeurs actuelles. | Champs avant/après, date sans heure inventée ; aucun changement d’assigné non demandé. | 1 | `myf_find_notes` : valeurs modifiées et identité inchangée. **Écran :** Reports > My organizers / All organizers > [tâche] > Edit. |

## Aperçu seul : aucune confirmation

Un oui, un drapeau ou une classe théorique ne rendent aucune des lignes suivantes exécutable.
Montrer seulement l’aperçu s’il est disponible, sinon le plan informatif ; aucune mutation ni jeton promis.

| Clé / préparateur | Quand et lecture | Aperçu | Confirmation et repli |
|---|---|---|---|
| `boostmyshop_feedback:draft` ; `boostmyshop_feedback`, `action: draft` puis `send` | Signal retenu par le guide. Décrire le besoin, l’attendu et l’observé. Recueillir l’exemple, la fréquence et l’impact en suivant [les règles de contenu](ecritures.md#signaler). | Brouillon incomplet : compléter selon les questions renvoyées et refaire `draft`. | Attendre le `confirmation_token` et l’`action_summary` du brouillon complet. Montrer le nouveau texte exact, puis `send` avec jeton et résumé exacts après le oui sur ce texte au tour suivant. Aucune confirmation de classe myF. `status` suit les signalements envoyés. Aucun écran myF : signalement géré par Boostmyshop. |
