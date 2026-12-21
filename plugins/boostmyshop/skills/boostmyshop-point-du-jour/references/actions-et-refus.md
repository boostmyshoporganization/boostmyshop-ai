# Suivi du jour : Organizer et relais métier

Suivre les [quatre parcours Organizer](parcours-actions.md) pour créer, modifier, fermer ou réaffecter une tâche.
Collègue ambigu, inactif ou non lu : suivre [Collègue à préciser](ecritures.md).
Lire l’objet lié et les notes ouvertes pour éviter le doublon. Identifier l’assigné ; une échéance sans heure
reste une date locale. La priorité blocking ne met pas une commande en Hold et n’envoie pas de message.

Paramètres : `myf_prepare_note` avec action create, objet/type/référence et titre ; update/close/reassign avec IDs lus.
Pour update, ne transmettre que les champs modifiés ; reassign demande le collègue exact, close ne ferme que la tâche.
Après le nouveau oui citant la référence de l’aperçu, classe 1 puis `myf_find_notes` status all ; lire contenu, statut, assigné et objet inchangé.

## Ne pas transformer le bilan en correction

Hold/Unhold suivent le diagnostic de commande ; reprises et renvoi de suivi, la synchro : ces gestes se font dans myF.
Le mapping suit aussi la synchro. Une action construite demandée suit [le déroulé commun](parcours-actions.md#deroule-commun).
Un bilan n’autorise aucune confirmation ni lancement implicite. Tags et achats suivent aussi leurs parcours de préparation.

## Signaler

Voir « Signaler » dans `boostmyshop-guide` pour décider si une proposition est justifiée et éviter de la répéter.
Puis suivre [le parcours de signalement](ecritures.md#signaler).

## Replis

En cas de refus, suivre [les quatre replis](ecritures.md#replis) avec l’écran du geste.
