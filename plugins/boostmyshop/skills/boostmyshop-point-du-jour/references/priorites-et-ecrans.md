# Priorités, contrôles et écrans

À lire si une alerte demande un contrôle supplémentaire ou si deux chiffres semblent se contredire.

## Compléter seulement ce qui change une priorité

| Alerte du point du matin | Lecture complémentaire | Ce qu'il faut dire |
|---|---|---|
| Arrivage en retard | `myf_read_purchase_orders` (`view: search`, `late_only: true`, `status: expected`, `warehouse` si nommé) | Référence, date prévue et retard lus ; un brouillon ne couvre pas le manque |
| Rupture susceptible de retenir des départs | `myf_analyze_backorders` (`view: both`, `warehouse` si nommé) | Couverture lue, non couverte ou non vérifiée ; orienter vers le traitement des ruptures |
| Tâches du jour | `myf_find_notes` (`status: open`, `due: today`) | Objet, responsable abrégé, échéance et priorité effectivement lus |
| Tâches déjà échues | `myf_find_notes` (`status: open`, `due: overdue`) | Échéance dépassée ; une tâche ouverte ne prouve pas que son travail n'a jamais commencé |
| Commande retenue malgré le stock | `myf_read_orders` (`view: detail`, `reference`) | Statut, réservation, onglet, consigne et expédition ; ne pas supposer un besoin d'achat |
| Import absent ou suivi non transmis | `myf_get_channel_health` (`channel`, `focus: orders` ou `shipments`, `reference` si connue) | Raison myF et objets touchés ; l'absence de résultat n'est pas une preuve de réussite |

Les vues `detail` ne prennent pas les filtres de `search`. Les lectures de flux `run` ne prennent ni `focus`
ni `reference`. Ne pas transporter un filtre d'une vue à l'autre.
Une liste s'arrête à 50 lignes ; reprendre la qualification du total donnée par l'outil.
Si le compte ou les données changent entre deux lectures, citer les deux horaires et expliquer l'écart.
Une relecture partielle ne remplace pas la première par un total prétendument exact.

## Arbitrer les urgences

- Un départ menacé avec heure limite lue peut passer avant une anomalie ancienne sans effet actuel.
- Si le flux bloque des commandes absentes, nommer ce périmètre ; ne pas généraliser à tout le canal.
- Un approvisionnement attendu mais tardif appelle d'abord une relance, pas un deuxième achat silencieux.
- Une attente volontaire doit être respectée tant que la consigne n'a pas été clarifiée.
- Si deux urgences se concurrencent, expliquer le critère disponible : heure limite, ancienneté, nombre
  de commandes vérifiées ou dépendance à une action d'un collègue. Sans ces éléments, priorité à vérifier.
- L'absence d'alerte ne démontre pas une surveillance automatique exhaustive des imports.

## Pièges fréquents

| Mauvais raccourci | Contrôle et formulation utiles | Pourquoi |
|---|---|---|
| « Running depuis longtemps : il est bloqué » | Lire la progression et la file ; dire « durée longue, blocage non établi » si nécessaire | La durée normale dépend du traitement |
| « Completed : tout est importé » | Vérifier une commande attendue et les erreurs de cette exécution | Fin technique et résultat métier sont distincts |
| « Le bandeau rouge prouve une panne globale » | Dater l'erreur et regarder les exécutions postérieures | Une erreur peut être historique ou partielle |
| « La tâche de report est close, la commande est libérée » | Relire le statut et la préparation de la commande | Organizer ne remplace pas Hold/Unhold |
| « Bloquées + Épuisées = le total bloqué » | Donner les comptes séparés et le statut si utile | Les onglets sont des vues, pas une partition garantie |
| « Le stock physique est positif, tout part » | Lire disponible et réservation dans le bon entrepôt | Du physique peut être réservé ailleurs |

## Chemins à donner à l'utilisateur

Quand le serveur renvoie un `screen` propre à l'action, le reprendre. Sinon, utiliser les chemins ci-dessous.
Les libellés sont donnés en anglais. Signaler tout formulaire non vérifié à l'écran.
Les boutons dépendent du mode et de l'état de l'objet.

| Besoin | Chemin myF |
|---|---|
| Voir les commandes et un blocage précis | Ventes (Sales) > Commandes (Orders) > [commande] > Overview |
| Voir la file bloquée | Sales > Order preparation > Bloquées (On hold) |
| Voir ce qui peut partir | Sales > Order preparation > En stock (In Stock) |
| Voir les ruptures | Sales > Order preparation > Épuisées (Backorder) ou Partielles (Partial) |
| Retrouver les vagues | Sales > Order preparation > New batches ou Active batches ; All batches est une autre vue |
| Voir une erreur d'import | Integrations > Manage integrations > [intégration] > Items in error |
| Lire l'exécution d'un flux | Integrations > Manage integrations > [intégration] > Feeds History (History ou Flows selon le connecteur) > [exécution] > Details |
| Voir l'approvisionnement en retard | Achats (Purchases) > Commandes fournisseurs (Purchase orders) > [commande fournisseur] |
| Voir les tâches | Reports > All Organizers ; ou Organizer > My tasks / All tasks selon le menu du compte |

Le banc En cours (In progress) dépend du mode de préparation ; le mode vagues peut afficher New batches /
Active batches à sa place. Ne pas demander de changer de mode pour établir le bilan.
