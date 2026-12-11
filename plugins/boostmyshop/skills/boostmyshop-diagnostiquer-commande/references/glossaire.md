# Mots du marchand et mots des écrans

Lire par objet : « en cours », « bloqué », « colis » et « étiquette » ont plusieurs sens.
Employer le terme français pour expliquer le métier et reprendre le libellé anglais affiché dans myF pour guider vers l'écran.
Un mot du lexique ne prouve ni la présence du bouton sur ce compte ni sa disponibilité via l'assistant.
Niveau de preuve et chemins actuels : [ecrans.md](ecrans.md).

## Compte, dépôts et connexions

| Marchand | Écran / français | Anglais | Distinction utile |
|---|---|---|---|
| BMS, Connect, ERP, back-office | Boostmyshop | Boostmyshop | Le serveur MCP s’appelle Boostmyshop. |
| Instance, compte | Compte | Account | Portée de la connexion, pas boutique. |
| Site, shop, magasin | Boutique | Store | Ni entrepôt ni intégration. |
| Dépôt, entrepôt | Dépôt | Warehouse | Nommer celui effectivement lu. |
| Réserve, picking | Dépôt source / destination | From / To warehouse | Rôles dans un transfert, pas types universels. |
| Dépôt final | Dépôt final | Final Warehouse | Distinct de From et To. |
| Stock virtuel, entrepôt d'attendus | Dépôt des quantités à recevoir | Warehouse for quantities to be received | Ne pas additionner au physique. |
| Stock miroir ou regroupé | Alimenté par groupe | Populate from group | Risque de double comptage. |
| Connecteur, connexion | Intégration | Integration | Peut être technique ou canal de vente. |
| Marketplace, site marchand | Canal de vente | Sales channel | System/Cron ne vendent pas. |
| Cron, automatisme | Tâche / flux planifié | Cron / System / Schedule | Exécution distincte de la définition. |
| Réglages, config | Configuration du compte | Account configuration / Settings | Valeur effective à lire. |
| Profil, droits | Rôle | Role | myF décide des autorisations. |
| Utilisateur technique | Compte API | API account | Ne pas demander ses identifiants. |
| Nouvelle ou ancienne interface | Nouvelle version / historique | V2 / legacy | Un chemin historique peut différer. |
| Mise en prod, phase de test | Mode production / test | Production mode / Test mode | Pas un accord pour changer ce mode. |
| Heure du compte | Fuseau horaire | Time zone | À donner avec l'heure de lecture. |
| Devise du compte | Devise de base | Base currency | Ne remplace pas une devise de commande absente. |

## Commandes et préparation

| Marchand | Écran / français | Anglais | Distinction utile |
|---|---|---|---|
| Cde, CMD, numéro marketplace | Commande client | Order / Sales order | Référence et identifiant technique distincts. |
| Liste des commandes | Commandes | Sales > Orders | Vue globale avant de conclure à une absence. |
| La fiche | Vue d'ensemble de commande | Overview | Distinguer les onglets Documents et History. |
| En attente | Statut en attente | Pending | Ne prouve pas un impayé ni une rupture. |
| Validée, en traitement | Statut en cours de traitement | Processing | Pas l'onglet In progress. |
| Mise en pause | Statut bloquée | Hold / Holded | Pas l'ensemble de l'onglet On hold. |
| Paiement à vérifier | Vérification du paiement | Payment Review | Différent de Pending Payments. |
| Pas affectée | Non allouée | Not allocated / Unallocated | Contrôler dépôt et réservation. |
| Erreur transport | Erreur d'étiquette | Shipping Label Error | Lire la cause, pas recréer un label à l'aveugle. |
| Finie, clôturée, annulée | Terminée / Clôturée / Annulée | Complete / Closed / Canceled | Ne prouvent pas une expédition réelle. |
| Fermer le reliquat | Forcer la clôture | Force to complete | Pas une réception ou une expédition. |
| Débloquer, libérer | Lever la mise en attente | Unhold | Action distincte de Change to processing. |
| Refaire descendre | Réimporter | Reimport | Reconstruction pouvant avoir des effets externes. |
| La prépa | Préparation de commandes | Order preparation | File, poste et vagues sont distincts. |
| Prêtes, à préparer | Onglet En stock | In Stock | Réservation complète ; pas encore lancées. |
| Incomplètes, reliquats partiels | Onglet Partielles | Partial | Réservation partielle, pas envoi partiel. |
| Ruptures, attente de stock | Onglet Épuisées | Backorder / Out of stock | Sens par dépôt ; pas stock physique nul automatiquement. |
| Bloquées, suspendues | Onglet Bloquées | On hold | Composition selon réglage du compte. |
| Établi, poste, banc | Onglet En cours | In progress / bench | Peut garder des expédiées non purgées. |
| Lancer sur le poste | Préparer | Prepare | Pas « déjà emballée ». |
| Prélevée, emballée, partie | États du poste | Picked / Packed / Shipped | Pas les statuts commerciaux. |
| Réserver, allouer | Réservation / Affectation | Reserved / Allocation | Disponible différent du physique. |
| Tag, marquer Urgent | Étiquette de commande | Tag / Tags | Pas une étiquette transporteur. |
| Post-it, tâche, bulle bleue | Organisateur | Organizer | Une note ne met pas une commande en attente. |
| Responsable, à faire avant | Assigné à / Échéance | Assigned to / ETA | Une échéance sans heure reste une date. |
| Vider l'établi | Purger les expédiées | Flush shipped orders | Retrait du poste, pas suppression de commande. |

## Vagues et prélèvement

| Marchand | Écran / français | Anglais | Distinction utile |
|---|---|---|---|
| Batch, lot de prépa | Vague | Wave / Batch | Pas lot de traçabilité. |
| Vagues à lancer | Nouvelles vagues | New batches | Plusieurs statuts possibles. |
| Vagues en travail | Vagues actives | Active batches | Imprimées ou en cours. |
| Historique des vagues finies | Toutes les vagues | All batches | Filtre outil all = tous statuts, autre périmètre. |
| Avancement | Progression | Progress (%) | Mesure la part expédiée. Vérifier le périmètre affiché. |
| Assistant de lots | Assistant de vague | Batch helper | Différent de la règle et de la vague créée. |
| Grouper ces commandes | Créer une vague | Create a new batch | Libellé actuel de l’écran. |
| Compléter la vague | Ajouter à une vague | Add to existing batch | Contexte d'entrepôt à relire. |
| Vague automatique | Règle automatique de vague | Automatic batch rule | Règle, lancement ponctuel et schedule séparés. |
| Bon de prépa | Liste de prélèvement | Picking list | Diffère du bon de livraison en partiel. |
| Tout prélever ensemble | Prélèvement en vrac | Batch picking | Méthode, pas statut. |
| Picking par chariot | Prélèvement par chariot | Cluster picking | Bacs de commandes, pas emplacements de rayon. |
| Picking par bac scanné | Bac code-barres | Barcoded tote picking | Bac du poste distinct du chariot de vague. |
| Douchette, scanette | Lecteur de code-barres | Barcode scanner / PDA | Un scan de mission peut écrire du stock. |
| Mission | Mission de picking | Picking mission | Différente du scan Barcode inventory. |
| Emballage, mise en colis | Emballer / Valider | Pack / Packing / Commit packing | Peut générer facture, étiquette et notifications. |
| Impression auto | Impression automatique | AutoPrint / AutoPrint Web | Downloaded ne prouve pas l'impression physique. |

## Stock, ruptures, inventaire et transferts

| Marchand | Écran / français | Anglais | Distinction utile |
|---|---|---|---|
| Stock réel | Quantité physique | Physical quantity / On hand | Pas disponible à la vente automatiquement. |
| Dispo, vendable | Quantité disponible | Available quantity | Retrait des réservations selon moteur. |
| Stock bloqué, réservé | Réservé / À expédier | Reserved / Qty to ship | « À expédier » dépend de l'écran. |
| Mini, point de commande | Seuil d'alerte | Warning level | Pas le MOQ fournisseur. |
| Maxi, cible | Stock idéal | Ideal stock level | Pas une quantité commandée. |
| Assistant de stock | Assistant de stock | Stock helper | Save, application et remise à zéro distincts. |
| Sous le mini | Stock bas | Low stock | Statut du besoin, pas statut de commande. |
| Réappro, besoins | Besoins d'approvisionnement | Replenishment / Supply needs | Achat ou transfert : lire la couverture. |
| Déjà commandé | En attente de réception | Waiting for reception | Vérifier achat et reliquat. |
| Ce qui arrive | Produits attendus | Expected products | Pas du physique reçu. |
| Couverture | Date prévue d'arrivée | Estimated time of arrival / ETA | Prévision lue, pas promesse de livraison. |
| Rayon, casier, adresse | Emplacement | Shelf location / Bin location | Pas bac de picking. |
| Stockage multi-emplacements | Stockage chaotique | Chaotic storage | Emplacements et sources requis selon produit. |
| Lot, série, DLC | Traçabilité | Lot / Serial number / Expiration date | Pas une vague. |
| Produit lié, doublon de référence | Alias | Alias / Master product | Ne pas sommer le stock de l'alias et du maître. |
| Pack commercial, kit | Kit et composants | Kit / Components | Pas le colisage d'achat. |
| Réassort réserve vers picking | Recommandation de transfert | Stock transfer recommendations | Besoin proposé, pas transfert créé. |
| TR, navette, transfert | Transfert de stock | Stock transfers | Création puis application/réception distinctes. |
| Mouvement, entrée, sortie | Mouvement de stock | Stock movement | Delta, pas document de transfert nécessairement. |
| Ajuster | Nouveau mouvement | New Stock Movement | Distinguer l’entrée, la sortie et le transfert selon le geste. |
| Inventaire, comptage | Inventaire | Stock take | Document de comptage, pas Barcode inventory. |
| Inventaire complet / partiel | Mode complet / partiel | Full / Partial | Non-scannés à examiner avant validation. |
| Comptage tournant | Sélection de comptage | Cycle count | Sélection des produits, pas troisième mode. |
| Compter puis appliquer | Scanner / Appliquer / Valider | Scan Products / Apply / Validate | Trois gestes distincts. |

## Achats et retours

| Marchand | Écran / français | Anglais | Distinction utile |
|---|---|---|---|
| CF, BC, bon de commande, PO | Commande fournisseur | Purchase order / PO | Un fournisseur et dépôt destinataire lus. |
| Achat pas encore engagé | Brouillon | Draft | Pas un arrivage. |
| À approuver / confirmer | Statut fournisseur | To Approve / To Confirm | Options de filtre vues à l’écran. |
| Étiquette en attente | Statut fournisseur | Pending Label | Distinct d'une notification. |
| En cours chez le fournisseur | Attendue | Expected | Ne prouve pas un e-mail envoyé. |
| Prévenir le fournisseur | Notifier | Notify | Effet externe ; différent de passer en Expected. |
| Livrée, soldée | Complète | Complete | Vérifier réceptions ; clôture ≠ stock entré. |
| Fournisseur de l'article | Association produit/fournisseur | Product / Supplier association | Principal, associé et actif distincts. |
| Fournisseur habituel | Fournisseur principal | Primary supplier | Pas garantie de prix le plus bas. |
| Réf fabricant ou fournisseur | Référence fournisseur | Supplier sku / Supplier Ref | Pas toujours le SKU myF. |
| Tarif, PA | Prix d'achat | Buying price | Prix par colis sur un PO. |
| Dernier prix payé | Dernier prix d'achat | Last buying price | Différent du tarif actuel. |
| Carton, conditionnement | Unités par colis / Colisage | Pack qty / Pack quantity | Nombre d'unités dans un colis d'achat. |
| Minimum article | Quantité minimale | MOQ | Distinct du minimum monétaire fournisseur. |
| Franco | Seuil de port offert | Free carriage / Free shipping threshold | Montant avec devise et HT lu ; libellé courant à vérifier. |
| Réceptionner le PO | Recevoir | Receive | Peut appliquer du stock, sans notifier automatiquement. |
| Livraison sans bon de commande | Réception libre | Free reception | Quantités en unités, rapprochement PO distinct. |
| Rapprocher les factures | Rapproché | Reconciled | Pas un mouvement physique. |
| Livraison directe fournisseur | Dropshipping | Drop Shipping | Pas une réception de réassort classique. |
| Retour, SAV | Retour client | Customer return / RMA | Différent du retour fournisseur. |
| Remettre au stock | Remise en stock | Back to Stock / Restock | Pas un remboursement. |
| Défectueux | Défectueux | Defective | Destination et quantité à lire. |
| Renvoi au fournisseur | Retour fournisseur | Supplier return | Notification et sortie physique séparées. |

## Synchros et expéditions

| Marchand | Écran / français | Anglais | Distinction utile |
|---|---|---|---|
| Synchro, flux | Flux | Feed / Flow | Définition ≠ exécution. |
| En file | Planifié | Scheduled | Pas démarré. |
| Tourne, en cours | En exécution | Running | Pas preuve de blocage sans durée/contexte. |
| Logs, dernier passage | Historique d'exécution | Feed History / Feed execution logs | Succès du flux ≠ succès de chaque élément. |
| Bandeau ou cloche rouge | Erreurs de synchro | Sync error logs / Items in error | Lire cause et objet. |
| Commandes manquantes | Commandes non importées | Orders not imported | Pas forcément absentes du canal. |
| Écart écarté | Élément ignoré | Items ignored | Ignoré ≠ corrigé. |
| Forcer, relancer | Exécuter maintenant | Run now / Execute now | Distinguer la mise en file du résultat vérifié. |
| Reprendre, masquer, réparer | Réessayer / Ignorer / Corriger | Retry / Ignore / Fix | Trois gestes distincts. |
| Remontée des commandes | Import commandes | ORDER_SYNC / Sync Orders | Lire la direction. |
| Stock sur le site | Export de stock | EXPORT_STOCK / Stock levels export | Pas une correction du physique myF. |
| Remontée du suivi | Confirmation d'expédition | SHIPPING_CONFIRMATION | Distinct du statut de livraison. |
| Mapping transport ou paiement | Correspondances | Shipping methods / Payment methods mapping | Configuration locale ≠ retry. |
| Envoi, départ | Expédition | Shipment | Peut contenir plusieurs colis. |
| Carton expédié | Colis | Parcel / Package / Box | Pas quantité de colis d'achat. |
| Tracking | Numéro de suivi | Tracking number / Trackings | Pas identifiant de commande. |
| Livré, en anomalie | Statut de livraison | Delivery status | Pas Confirmed to sales channel. |
| Suivi transmis au canal | Confirmé au canal | Confirmed to sales channel | Marqueur à lire séparément. |
| Étiquette transporteur | Étiquette d'expédition | Shipping label | Pas Tag ni code-barres produit. |
| Compte de transport | Compte transporteur | Carrier accounts | Sales > Shipping labels ouvre cette liste. |
| Bordereau de remise | Manifeste | Manifest | EDI Status ≠ impression physique. |
| BL | Bon de livraison | Packing slip / Delivery note | Pas liste de prélèvement. |
| Préparateur qui valide l'envoi | Emballeur | Packer | N'a pas forcément prélevé. |

## Montants et pilotage

| Marchand | Écran / français | Anglais | Distinction utile |
|---|---|---|---|
| CA, ventes | Chiffre d'affaires | Revenue / Turnover / Sales | Période et population à lire. |
| Hors taxes / toutes taxes | HT / TTC | Excl. tax / Incl. tax | Pas de somme entre bases. |
| PMP, CUMP | Coût moyen pondéré | WAC / Cost | Pas dernier prix d'achat. |
| Facture, avoir | Facture / Avoir client | Customer invoice / Customer creditmemo | Objets distincts de l'expédition et du retour. |
| Impayés, encours | Paiements en attente | Pending Payments | Pas déductible du statut Pending. |
| Stock qui dort | Valeur du stock / stock dormant | Stock value / Dead stock | Prix, devise et base nécessaires. |
| Délai de prépa, J+1 | Délai commande → expédition | Shipping delay | Durée calendaire entre commande et expédition. |

Utiliser le libellé affiché dans le compte pour guider l'utilisateur. Les traductions françaises servent de repères.
Vérifier l'effet d'une action ou une valeur du compte dans l'aperçu, le reçu ou l'écran concerné.
