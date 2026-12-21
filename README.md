# Boostmyshop AI

## Français

<!-- plugin:fr:start -->
Le plugin Boostmyshop (`plugins/boostmyshop`) : le connecteur MCP Boostmyshop et ses sept skills. Votre assistant IA lit vos chiffres de logistique e-commerce, explique ce qui bloque et prépare les actions que votre connexion permet. Avec votre compte Boostmyshop.
<!-- plugin:fr:end -->

<!-- skills:fr:start -->
Les skills (skills métier autonomes tirées de nos ressources, sans compte)

| Skill | Pour quoi faire |
| --- | --- |
| [`migrate-without-breaking-operations`](skills/migrate-without-breaking-operations/SKILL.md) | Préparer et mener une migration e-commerce tout en maintenant les ventes et les opérations. |
<!-- skills:fr:end -->

## English

<!-- plugin:en:start -->
The Boostmyshop plugin (`plugins/boostmyshop`): the Boostmyshop MCP connector and its seven skills. Your AI assistant reads your e-commerce fulfillment figures, explains what is blocking and prepares the actions your connection allows. With your Boostmyshop account.
<!-- plugin:en:end -->

<!-- skills:en:start -->
Skills (standalone operations skills drawn from Boostmyshop resources, no account needed)

| Skill | What it is for |
| --- | --- |
| [`migrate-without-breaking-operations`](skills/migrate-without-breaking-operations/SKILL.md) | Plan and carry out an e-commerce migration while keeping sales and operations running. |
<!-- skills:en:end -->

## Installation

- **Claude Code** — Ajouter la marketplace / Add the marketplace

  ```text
  /plugin marketplace add boostmyshoporganization/boostmyshop-ai
  /plugin install boostmyshop@boostmyshop
  /plugin install <skill>@boostmyshop
  ```

- **CLI `skills`** — Installer un Skill / Install a Skill

  ```sh
  npx skills add boostmyshoporganization/boostmyshop-ai --skill <skill>
  ```

- **Codex** — Ajouter la marketplace et installer le plugin / Add the marketplace and install the plugin

  ```sh
  codex plugin marketplace add boostmyshoporganization/boostmyshop-ai
  codex plugin add boostmyshop@boostmyshop
  ```
- **Archives ZIP / ZIP archives** — Les archives pour Claude et ChatGPT sont disponibles dans les versions du dépôt / ZIP archives for Claude and ChatGPT are available in [Releases](https://github.com/boostmyshoporganization/boostmyshop-ai/releases). [Guide du plugin Claude / Claude plugin guide](https://support.claude.com/en/articles/13837440-use-plugins-in-claude) · [ChatGPT guide](https://developers.openai.com/plugins/deploy/submission)

## Signaler un problème / Report an issue

Choisissez le formulaire [Plugin](https://github.com/boostmyshoporganization/boostmyshop-ai/issues/new?template=plugin.yml) ou [Skill](https://github.com/boostmyshoporganization/boostmyshop-ai/issues/new?template=skill.yml). Pour une question privée, contactez le [support Boostmyshop](https://help.boostmyshop.com/portal/en/home).

Use the [Plugin](https://github.com/boostmyshoporganization/boostmyshop-ai/issues/new?template=plugin.yml) or [Skill](https://github.com/boostmyshoporganization/boostmyshop-ai/issues/new?template=skill.yml) form. For private account questions, contact [Boostmyshop Support](https://help.boostmyshop.com/portal/en/home).

## Licence / License

[MIT](LICENSE)
