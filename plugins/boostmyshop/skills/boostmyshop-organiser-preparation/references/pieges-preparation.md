# Pièges de préparation

Lire quand une file, une vague ou une liste ne correspond pas à l'écran.

| Mauvaise conclusion | Vérification et réponse utile | Pourquoi |
|---|---|---|
| « processing = En stock » | lire directement la charge par onglet ; pour une commande, `myf_read_orders` (`view: detail`) | réservation, entrepôt et mapping changent le classement |
| « Tous les onglets vides = aucune commande » | signaler couverture et mapping non lus, vérifier entrepôt et filtres à Sales > Order preparation | mapping vide ou filtres persistants peuvent masquer les files |
| « Partielle ne peut pas entrer en vague » | l’onglet Partial propose aussi Create a new batch / Add to existing batch ; lire les quantités retenues | la proposition locale ne lit qu'En stock, mais l'action de masse couvre aussi Partial |
| « La plus ancienne est prête depuis X heures » | dire « commande créée il y a X heures », seulement si lu | l'âge de la commande ne date pas sa réservation |
| « Plus aucune préparation : le poste est vide » | distinguer lignes restantes et expédiées non purgées ; hors vagues, opérateur courant | une ligne expédiée peut rester au poste |
| « all = All batches » | outil tous statuts, écran terminées seulement | les périmètres diffèrent |
| « Progress = prélevé » | donner pourcentage expédié et reste à expédier ; picking non lu si absent | des lignes Nouveau peuvent déjà avoir été prélevées |
| « Création réussie : voici la dernière vague » | Relire l’entrepôt de la vague et les références restantes exposées. Vérifier les autres appartenances à l’écran de la vague ou les signaler non relues. | création sans id et commandes parfois ignorées |
| « Cinq règles : cinq vagues » | vérifier conditions, seuil et découpage, puis relire le résultat | une règle peut produire zéro, une ou plusieurs vagues |
| « Tâche arrêtée : Batch helper inopérant » | expliquer exécution interactive sans activation ni filtre horaire | assistant de règles et planificateur sont distincts |
| « PDF obtenu : imprimé et étiquettes prêtes » | Suivre [le parcours de vérification](parcours-actions.md#prepare-wave-print-picking). | Vérifier séparément le PDF, l’impression physique et les étiquettes. |
| « Liste vide : relancer Print » | lire vague et mission si stockage chaotique ; indiquer le contrôle dans le détail de vague | Print peut muter le statut et une mission manquante peut faire ignorer la vague |
| « Affecter operator change le poste de tous » | distinguer responsable de vague, utilisateur de création et opérateur courant | les champs ne désignent pas le même contexte |
| « Retirer = annuler la commande » | lire préparation et commande après retrait | remove_orders supprime la préparation, sans annulation commerciale |
| « Clôturée = tout expédié » | Utiliser le reçu pour les sorties et les commandes conservées. Relire le statut de la vague et vérifier les sorties dans Sales > Order preparation > [vague] si le reçu ne les établit pas. | close peut retirer packed et conserver picked sans rendre complete |
| « Fix est une lecture » | geste hors catalogue du pack : donner New batches / Active batches > Fix | recalcule et peut libérer le chariot, donc modifie |
| « Purger seulement les expédiées est sans risque » | préciser contexte et réglage emballées non lu ; aperçu réservé et relais myF | la purge peut supprimer packed et n'a pas d'inverse exact |

Vérifier la cause du symptôme avant de proposer une correction. Un kit
absent de la file peut manquer de composants ; lire `myf_read_products`
(`view: detail`, `product`, `sections: [components, stock]`) plutôt que créer
une vague artificielle. Un chiffre incohérent ne justifie aucun ajustement de stock.

Les champs du détail de vague, des règles et des missions restent à vérifier dans myF.
