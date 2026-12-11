# Boostmyshop

[Français](#francais) · [English](#english)

<a id="francais"></a>
## Français

Le plugin `boostmyshop` réunit le connecteur MCP Boostmyshop et sept skills métier. Il aide votre assistant IA
à lire les chiffres de la logistique e-commerce, à expliquer ce qui bloque et à préparer les actions que votre
connexion permet.

### Contenu

- **Un connecteur** : le serveur MCP Boostmyshop, `https://mcp.boostmyshop.com` (HTTP).
- **Sept skills**, chargées seulement quand la demande les concerne :

| Skill | Demande principale |
|---|---|
| `boostmyshop-guide` | Par où commencer, capacités, orientation, lecture simple |
| `boostmyshop-point-du-jour` | Blocages, priorités du jour et suivi des tâches |
| `boostmyshop-organiser-preparation` | Charge, picking et vagues |
| `boostmyshop-traiter-ruptures` | Ruptures, fiche produit, stock, inventaire et transfert |
| `boostmyshop-passer-commandes-fournisseurs` | Achats, colisage, brouillons et réceptions |
| `boostmyshop-diagnostiquer-commande` | Commande identifiée et retour client |
| `boostmyshop-reparer-synchro` | Flux, imports et publication vers les canaux |

Vous pouvez signaler un problème ou suggérer une amélioration. Votre assistant IA rédige le signalement
en décrivant ce que vous cherchiez à faire, ce que vous attendiez et ce qui s’est passé.
Votre question et des références de produit utiles (SKU, nom de produit) pour reproduire le problème peuvent figurer dans le rapport.

Votre assistant IA retire du texte les adresses e-mail, les numéros de téléphone ainsi que les noms et adresses
des clients finaux. Il vous montre le texte exact et l’envoie uniquement après votre accord explicite.
Boostmyshop conserve le signalement envoyé dans un espace privé pour reproduire et corriger le problème.

### Installation

Dans Claude Code, ajoutez la marketplace, puis installez le plugin.

```text
/plugin marketplace add boostmyshoporganization/boostmyshop-ai
/plugin install boostmyshop@boostmyshop
```

Les fichiers du plugin sont disponibles dans le [dépôt Boostmyshop](https://github.com/boostmyshoporganization/boostmyshop-ai).

À la première utilisation, le client demande de connecter votre compte Boostmyshop. Le mode choisi décide de ce
qui est possible : en lecture seule, l'assistant lit, explique et donne le plan et l'écran du back-office ; en
« Lecture et actions », il prépare un aperçu, attend votre « oui » explicite avec la référence de cet aperçu,
puis confirme l’action selon la classe affichée et relit le résultat.
Les droits du compte connecté s’appliquent.

Consultez la [politique de confidentialité](https://www.boostmyshop.com/fr/legal/privacy-policy).

### Licence

Licence MIT : voir [LICENSE](LICENSE).

<a id="english"></a>
## English

The `boostmyshop` plugin bundles the Boostmyshop MCP connector with seven operations skills. It helps your AI
assistant read e-commerce fulfillment figures, explain what is blocking, and prepare the actions your connection
allows. The skills answer in French and understand requests in English.

### What's inside

- **One connector**: the Boostmyshop MCP server, `https://mcp.boostmyshop.com` (HTTP).
- **Seven skills**, loaded only when a request needs them:

| Skill | Main request |
|---|---|
| `boostmyshop-guide` | Where to start, capabilities, routing, simple reads |
| `boostmyshop-point-du-jour` | Daily review: blockers, priorities and task follow-up |
| `boostmyshop-organiser-preparation` | Warehouse workload, picking and waves |
| `boostmyshop-traiter-ruptures` | Stock-outs, product records, stock, stock takes and transfers |
| `boostmyshop-passer-commandes-fournisseurs` | Purchasing, pack sizes, draft purchase orders and receptions |
| `boostmyshop-diagnostiquer-commande` | A named order and customer returns |
| `boostmyshop-reparer-synchro` | Feeds, imports and publishing to sales channels |

You can report a problem or suggest an improvement. Your AI assistant drafts the report, describing what you
were trying to do, what you expected and what happened.
It may include your question and product references (SKU, product name) that help reproduce the problem.

Your AI assistant removes email addresses, phone numbers, and the names and addresses of your customers. It shows
you the exact text and sends it only after you explicitly approve it. Boostmyshop keeps the submitted report
in a private space so it can reproduce and fix the problem.

### Installation

In Claude Code, add the marketplace and install the plugin.

```text
/plugin marketplace add boostmyshoporganization/boostmyshop-ai
/plugin install boostmyshop@boostmyshop
```

The plugin files are available in the [Boostmyshop repository](https://github.com/boostmyshoporganization/boostmyshop-ai).

On first use, the client asks you to connect your Boostmyshop account. The mode you choose decides what is
possible: in read-only mode the assistant reads, explains, and gives you the plan and the back-office screen;
in the « Lecture et actions » (read and actions) mode it prepares a preview, waits for your explicit “yes” with
that preview’s reference, then confirms the action using the class shown and checks the result.
The connected account’s permissions apply.

See the [privacy policy](https://www.boostmyshop.com/en/legal/privacy-policy).

### License

MIT License: see [LICENSE](LICENSE).
