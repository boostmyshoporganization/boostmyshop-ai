# Pièges des ruptures et besoins

Suivre les [parcours par action](parcours-actions.md) avant tout geste : appeler le préparateur sans effet
pour une action construite, puis suivre sa réponse actuelle.

Lire quand les quantités ne correspondent pas à l'écran ou qu'un produit disparaît.
Vérifier chaque piste sur les données de la commande ou du produit avant de retenir une cause.

| Mauvaise conclusion | Contrôle et réponse utile | Pourquoi |
|---|---|---|
| « Stock physique positif, donc pas de rupture » | `myf_read_products` (`view: detail`, `sections: [stock, waiting_orders]`), même dépôt ; comparer physique, réservé, disponible lus | le physique peut déjà être réservé à d'autres commandes |
| « Dernier mouvement avant la date = stock exact » | Lire [la conduite du stock passé](regles-de-lecture.md#stock-passe) : ancre fiable, tous les changements intermédiaires et cohérence prouvés ; sinon point courant/journal complet cohérent ou non calculable | des mouvements peuvent manquer malgré toutes les pages lues ; réglage actuel et historique passé sont distincts |
| « stock_after null veut dire zéro » | Conserver 0 lorsqu'il est lu ; null de transfert, champ absent et invalide restent distincts | un transfert n'a pas un solde unique pour ses deux dépôts |
| « Sauvegarde quotidienne = photo exacte du physique » | Repérer la sauvegarde du dépôt à la date demandée. Rapporter la quantité enregistrée, la méthode de calcul et ses limites. | somme du même journal, date seule, fichier réécrit ; ni historique réparé ni instant exact garanti |
| « Net signé partiel = au moins X en stock » | « stock passé exact non calculable avec les données lues » ; au moins seulement pour des comptes non négatifs effectivement lus | des entrées ou sorties manquantes peuvent changer le solde dans les deux sens |
| « Le stock idéal est le seuil de déclenchement » | lire seuil d'alerte et idéal du produit/dépôt puis besoins myF | l'idéal est une cible ; être dessous ne prouve pas un achat à déclencher |
| « Seuil 5, idéal 20 : il suffit de soustraire » | `myf_plan_replenishment` avec le bon dépôt et `quantity` ; reprendre besoin, appro et arrondi lus | réservations, entrées attendues, MOQ et colisage modifient le résultat |
| « Produit absent des besoins = rien à acheter » | lire produit, seuils, association active, entrepôt, achats et filtres Purchasing > Replenishment | zéro/zéro après longue rupture ou des filtres peuvent masquer le produit |
| « Besoin disparu avant réception = bug certain » | lire achats attendus, transferts et calcul des seuils ; donner ce qui reste non lu | un appro attendu peut changer le besoin avant l'entrée physique |
| « Besoin absent après annulation PO : supprimer la PO » | Contrôler le statut, l'entrepôt et les filtres du besoin. Ne pas supprimer automatiquement ; la suppression se fait dans myF. | Une suppression ne garantit pas que le besoin réapparaisse. |
| « Toutes les commandes Bloquées comptent dans les besoins » | lire le manque et les commandes incluses. Signaler toute règle de correspondance ou de calcul non lue. | On hold et Backorder désignent des situations différentes. |
| « Couvert en retard : racheter » | `myf_read_purchase_orders` (`view: search`, `late_only: true`, `sku`) puis détail et tâche de relance | l'achat initial peut toujours arriver |
| « PO open : le stock va arriver » | lire statut expected, destination et reliquat ; Draft n'est pas Expected | open peut inclure des brouillons non attendus |
| « Expected prouve que le fournisseur a reçu l'e-mail » | distinguer statut, notification et éventuel envoi groupé | passage attendu, Notify et livraison effective du message sont différents |
| « PO pour un autre dépôt : transférer aujourd'hui » | lire stock physique source et transfert ouvert ; donner date seulement si lue | l'achat attendu n'est pas encore transférable |
| « Recommandation vide : aucun manque » | `myf_find_stock_transfers` (`view: pending_to_warehouse`, `to_warehouse`) puis lignes | un transfert ouvert peut déjà couvrir le besoin |
| « Création transfert = réassort reçu » | relire document, lignes, statut et stocks ; réception seulement sur demande et constat | création et mouvement physique sont séparés |
| « Aucun transfert listé : aucun transfert n'existe » | dire filtres, pagination et statuts non lus, dont Validated/Synchronized | l'absence dans une lecture limitée n'est pas une preuve d'absence |
| « Un kit a son propre disponible utilisable » | lire `components`, puis chaque composant manquant ; alias : identifier le maître | kit/alias ne désignent pas forcément un stock simple indépendant |
| « Augmentons le délai fournisseur pour faire réapparaître le besoin » | expliquer les seuils ; toute correction demande des valeurs fondées et un engagement distinct | modifier le délai fausse les dates et la planification |
| « 18 dans la ligne achat veut dire 18 unités » | lire colis, unités/colis et unités séparément, prix HT du colis et devise | la ligne fournisseur est comptée en colis |

Une rupture longue peut ramener à zéro les recommandations de seuils faute de
ventes récentes. C'est une cause possible, à vérifier : ne pas augmenter les seuils
ni forcer l'achat automatiquement. Si le besoin en unités est connu mais le prix,
colisage ou fournisseur ne l'est pas, remettre le plan à Purchasing > Replenishment
et Product / Supplier association ; ne pas produire d'aperçu faussement complet.

Un total partiel reste « au moins N » ; une couverture non lue reste « non vérifiée ».
Sur plusieurs dépôts, donner les files séparément ; ne dédupliquer un compte de
commandes que si le résultat de l'outil l'a effectivement fait.
