# Decide and verify what transfers

Use schemas, non-identifying aggregates or synthetic examples for planning. Use fully synthetic records for test loads and document how they were generated. Use aggregate results from authorized operators to review production reconciliation.

## Object inventory and mapping

| Object, grain and business key | Purpose and history needed | Confirmed source and target authority | Disposition and dependencies | Owner and proof |
| --- | --- | --- | --- | --- |
| To fill | To fill | To fill | Migrate / finish in source / archive / exclude / pending | To fill |

- Separate current master data, active work and history. For each object, justify the history needed for a specific workflow or approved obligation. For history left behind, specify who needs read-only access and how they will find it. Preserve consent purpose, evidence and withdrawals when in scope. A consent flag alone cannot establish consent.
- Split open customer and purchase orders by actionable state. Retain the identifiers and relationships needed for downstream actions. For partially shipped orders distinguish shipped, still due and cancelled quantities. For unreceived and partially received purchase orders track supplier amendments, line receipts and remaining quantities separately. Compare the two treatments using the open-transactions grid in [cutover.md](cutover.md) before assigning ownership.
- Pin a read-only extract per object. Record system, schema/version, filters, timestamp and timezone, row count or other provided volume, fingerprint, extraction method and owner. Align snapshots or account for movements across their boundaries. Record explicitly which deltas the load includes.

| Source field and meaning | Source key, grain and relationship | Target field, key and grain | Unit, rule version and invalid/null handling | Reject code, reconciliation check and owner |
| --- | --- | --- | --- | --- |
| To fill | To fill | To fill | To fill | To fill |

- Preserve SKU and GTIN formatting, variant and kit relationships, physical units, order IDs and payment/refund links. Test identifier collisions after normalization, lost leading zeros, orphans, decimal and tax rounding, timezone boundaries, lot and serial tracking where used. Preserve structured attributes by product type. Separate fields used for display from any specifically intended for automated consumers. Recreate stock policy, reorder points and safety stock where they do not carry over, and verify behavior with the receiving team.
- Keep candidate field mappings pending if the row grain, key or relationship is unclear. An export named after a warehouse is insufficient evidence of which stock state the quantity represents. Run the catalog tool on product-only CSVs and review reported issues before changing mappings. Use a separate working copy for corrections.

## Dry run and reconciliation

Record the build, snapshot manifest, mapping version, run ID and observed runtime. Load dependencies in the tested order, for example products and locations before stock keyed to them. Record the input-to-transformation-to-target evidence chain. Run the approved checks and replay the same input or event to verify that it cannot create duplicate orders, movements or refunds. If the dry run uses a different connector, scope or volume from the live plan, document what it leaves unproven.

| Control ID and scope/grain | Source + applicable movements | Target result | Raw difference and cause | Approved tolerance or expected result | Evidence, owner and decision |
| --- | --- | --- | --- | --- | --- |
| To fill | To fill | To fill | To fill | To fill | To fill |

- Account for extracted, excluded, archived, merged, rejected, loaded and unchecked records. Reconcile counts by object and status, validate cross-object links and compare business totals by relevant currency and tax basis. Have authorized operators test individual records or agreed samples as well as totals, and review their aggregate results. A successful import or matching top-line count can hide omissions, duplicates and incorrect joins.
- Compare the same snapshot plus movements using SKU and site for physical stock and each state's confirmed grain for reserved, blocked and inbound stock. Then compare sellable quantities and the published quantity per channel under the merchant's rules, including allocation or publication lag. If physical matches and online availability differs, trace reservation, eligibility and publication for an affected SKU and site before proposing corrections. Check the merchant's explicit inbound availability rule, including any preorder policy.
- For each rejection keep a stable code, reason, rule version, correction owner and reprocessing proof. Change transformations or separate working files, preserve the extract, and rerun affected downstream checks.
- Hand the cutover owner the draft acceptance record, with tested scope, evidence, untested controls, unresolved differences and the signed treatment of any exceptions. Get explicit acceptance from the merchant's authorized approver. Keep the decision pending when a critical proof or decision authority is missing.
