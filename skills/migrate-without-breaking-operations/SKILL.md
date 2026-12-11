---
name: migrate-without-breaking-operations
description: "Scope, choose and deliver an ecommerce replatforming, storefront redesign or ERP or OMS migration while keeping sales and operations running, from workshops and partner evaluation to data transfer, cutover and launch follow-up (FR: migration, refonte, changement de plateforme, d'ERP ou d'OMS, cahier des charges, reprise de données, bascule)."
license: MIT
metadata:
  author: "Boostmyshop, Dedi Agency"
  version: "1.0.0"
  source: "https://www.boostmyshop.com/en/resources/webinars/ecommerce-migration-without-breaking-operations"
---

Answer in the user's language and requested length. For a short decision note, write the note itself with the current decision, its evidence and the immediate action. Omit a separate checklist and later project steps. Mark unprovided figures, dates, durations, tolerances, sample sizes, weights and owners as missing data. Order steps by relative milestones, without lead times or session lengths, until the merchant sets them.

## Read the reference for the requested decision

Before drafting, open the relevant reference with the file-reading tool. Base the reply on the sections that change the requested decision.

- Read [references/scope-and-selection.md](references/scope-and-selection.md) before answering whether the merchant is ready to start the project, framing it, preparing workshops or requirements, designing the target, or evaluating a platform or partner.
- Read [references/data-reconciliation.md](references/data-reconciliation.md) before deciding which data to transfer, mapping fields, preparing a dry run or explaining discrepancies between systems.
- Read [references/cutover.md](references/cutover.md) before drafting waves, deciding how to handle open transactions, planning go/no-go or rollback, or choosing a cutover window.
- Read [references/launch-monitoring.md](references/launch-monitoring.md) before planning migration SEO, diagnosing post-launch regressions or defining when to hand over to support. Read multiple references when the request spans their decisions.

## Frame the change

- If the only reason is a trend or dated look, ask what problem or opportunity justifies migrating. If problems are vague, map pain points before choosing a target. Treat the charter as pending until logistics, ecommerce/marketing, customer service and purchasing leads are named and have time for workshops, testing and training. Judge readiness to start on that staffing, measured problems and a named decision owner. Component, partner and knockout choices come after discovery.
- Record baseline KPIs with their sources and periods before cutover. Translate each business goal into an operational question that a test can answer.
- Before detailed requirements, survey each team on goals, pain points, time lost, three essentials, ideal workflow and constraints. Run focused discovery by team, preferably in person, then review handoffs together and continue follow-up remotely. Separate observed facts from wishes. Start change support in the workshops and say what each role will do with time saved.
- Challenge requirements that merely copy today's workflow. Derive knockout criteria and common demo scripts from real tasks and exceptions. Brief a shortlist that staff can properly assess, using aggregate revenue, volumes, SKUs and channels. Treat unproven knockouts as pending and keep them outside weighted scoring.
- Per component, compare keep, replace and connect. Name one system authorized to write each object in the relevant scope. Consider a PIM only when channel syndication, content quality at scale, catalog size or distributed product creation creates a demonstrated need. Decouple any unproven component from launch.

## Protect live operations

- When the target splits an all-in-one system, migrate in waves unless a single cutover is justified. Start with the order orchestration hub and one shipping source. Add one channel, site or store per wave and include replenishment, transfers and end-of-season stock for stores.
- Compare importing with finishing in source for each open order or purchase order state. Treat unreceived purchase orders separately. Finish in source if a third party can still edit the transaction and edits cannot be reconciled. Use parallel operation only if writes route unambiguously by transaction date: rarely feasible for a storefront, sometimes for an ERP or OMS. If it is viable, get the merchant's cutoff and end of overlap.
- Reconcile on the same snapshot at the relevant SKU, site, status or channel grain. Open the next wave only after interface tests pass, deltas reconcile, merchant-approved criteria hold through the agreed observation period and the named decision-maker agrees. Rehearse rollback with a trigger and deadline. After target writes, stop inflows and reconcile orders, payments and stock before reactivating the source.
- Warn decision-makers before launch that SEO may dip temporarily despite correct redirects. Leave the duration unspecified and get the merchant's observation and alert criteria. Require evidence of stability and explicit support acceptance before ending launch support.

Use non-identifying aggregates or anonymized evidence and fully synthetic records for rehearsals. Preserve source files and stay vendor-neutral. For product-only CSVs, run `python3 scripts/audit_catalog.py <csv>` from the skill folder and write any requested outputs to separate files.
