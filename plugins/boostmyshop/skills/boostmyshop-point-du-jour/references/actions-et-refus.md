# Suivi du jour : Organizer et relais métier

Suivre les [quatre parcours Organizer](parcours-actions.md) pour créer, modifier, fermer ou réaffecter une tâche.
Nommer les collègues ambigus ou inactifs renvoyés et demander lequel ; catalogue refusé : écran, aucune supposition.
Lire l’objet lié et les notes ouvertes pour éviter le doublon. Identifier l’assigné ; une échéance sans heure
reste une date locale. La priorité blocking ne met pas une commande en Hold et n’envoie pas de message.

Paramètres : `myf_prepare_note` avec action create, objet/type/référence et titre ; update/close/reassign avec IDs lus.
Pour update, ne transmettre que les champs modifiés ; reassign demande le collègue exact, close ne ferme que la tâche.
Après le nouveau oui citant la référence de l’aperçu, classe 1 puis `myf_find_notes` status all ; lire contenu, statut, assigné et objet inchangé.

## Ne pas transformer le bilan en correction

Hold/Unhold et autres gestes de commande suivent le diagnostic de commande ; reprises, mapping et renvoi de suivi
suivent la synchro. Pour une action construite demandée, appeler son préparateur puis lire la réponse actuelle :
refus/indisponibilité → raison serveur et écran ; aperçu et jeton admissible → nouveau oui citant la référence de l’aperçu et confirmation de sa classe.
Classe 3 : nouveau oui explicite de l’utilisateur habilité citant la référence de l’aperçu.
Un bilan n’autorise aucune confirmation ni lancement implicite. Tags et achats suivent aussi leurs parcours de préparation.

## Signaler

Voir « Signaler » dans `boostmyshop-guide` pour décider si une proposition est justifiée et éviter de la répéter.
Avec `boostmyshop_feedback` (`action: draft`), suivre [le parcours de signalement](ecritures.md#signaler). Compléter
le brouillon si le serveur pose des questions. Attendre le jeton et le résumé avant de demander l’accord sur le texte
exact. Après le oui du tour suivant, appeler `action: send` avec `confirmation_token` et `action_summary` exacts.
Aucune confirmation de classe myF.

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

Règles complètes : [reçu après envoi](ecritures.md#recu-apres-envoi). Le chemin renvoyé par le serveur prime un ancien libellé.
