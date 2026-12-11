# Wave plan

Use one row per wave. When splitting a monolith, start with the order orchestration hub and one shipping source. Add one channel, site or store per wave. Verify shared flows before adding traffic. Keep the order of later waves provisional until traffic, dependencies and downtime tolerance are known.

| Wave and scope | Authoritative source, live flows and dependencies | Acceptance test, evidence and go/no-go criterion | Decision owner, deadline and rollback | Observation window and exit criteria |
| --- | --- | --- | --- | --- |
| To fill | To fill | To fill | To fill | To fill |

- For each critical interface, test a successful transaction, a failure and replay. Where in scope, follow an order through payment, reservation, picking, label and tracking. For stores, cover replenishment, transfers and end-of-season stock. Use real carrier-account configuration and an authorized production-equivalent label accepted by each in-scope carrier before switching live shipping.
- For each freeze, list which flows stop and where active ones write. A channel can keep accepting orders while downstream writes are frozen. Assign one authorized writer per transaction, record the last captured event, log the delta and deduplicate replay. If replay requires target writes, authorize them before replay. Check the backlog is complete and replay reaches the receiving business state exactly once. Reconcile results before reopening dependent flows.
- Before each go/no-go, run the stock and order reconciliation in [data-reconciliation.md](data-reconciliation.md) on the same snapshot plus movements.
- Give each critical criterion evidence, an owner, a deadline and a verifiable result or merchant-approved threshold. Missing critical evidence blocks go unless the authorized decision-maker explicitly accepts the risk. The merchant sets how long to observe each open wave and what evidence unlocks the next one.
- Rehearse the rollback within the available window. Before target writes, restoring source and routing may suffice if tested. After target writes, stop inflows and reconcile each new order, payment and stock movement before reactivating the source.

## Timed runbook and decision evidence

| Relative time and dependency | Action, environment and writer | Owner and backup | Completion evidence | Stop condition and recovery action |
| --- | --- | --- | --- | --- |
| To fill | To fill | To fill | To fill | To fill |

- Set the order of freeze, checkpoint, snapshot, load, routing switch, replay and reopening against actual system dependencies. Name the staff and providers needed for each step. Include partner availability, queue capacity, backlog catch-up and allowed time without synchronization when checkout stays open. Ask who may pause intake if the queue cannot safely absorb it.
- Rehearse with the same dependencies and use measured runtimes to place the last safe rollback decision. Record approvals and owner availability at each hold point. Before changing routing, test that order, invoice, payment and label references remain unique across systems. Check carrier acceptance, stock publication, payment and the first complete order after reopening.
- In rollback, preserve the target audit trail and compare the two systems from the last verified checkpoints. Identify which paid, issued or shipped actions cannot be undone. Restore or replay only missing authorized business effects, verify the status the customer sees, then reopen. If restoration cannot fit the window or safely preserve those effects, present the risk, containment and fix-forward plan to the named authority for a decision.

## Open orders and purchase orders

Use one row per actual state or subset where handling differs. Work with status totals or anonymized keys. Reconcile against the starting total and check overlaps, such as a return and a refund on the same order.

| Object and state | Import or finish in source, system allowed to write | Who can still edit what, stock and payment affected | Reconciliation key and proof | Owner |
| --- | --- | --- | --- | --- |
| Paid, awaiting picking | To decide | Payment capture, reservation, picking task | Match payment and reservation | To assign |
| Partially shipped or backordered | To decide | Shipped and remaining quantities, existing labels and parcels | Match lines, parcels and tracking | To assign |
| Return or refund pending | To decide | Physical receipt, sellable stock, refund still due | Match return and payment transaction | To assign |
| Purchase order awaiting full or partial receipt | Finish in source if supplier edits or receipts cannot be reconciled in target | Supplier confirmation and edits, quantities received and due | Match purchase order, lines and goods receipts | To assign |

- Compare both treatments per row. Import only if the target can continue at the correct state with identifiers, quantities and links intact. If a supplier, channel or service team can still amend or cancel the transaction, assign one write owner and require reconciliation of changes. Finish in source if those changes cannot be reconciled.
- If writes can route unambiguously by transaction date, have the merchant set the cutoff timestamp, timezone and end of overlap. Keep pre-cutoff transactions writable in source and send new ones to target. Route late events to the original transaction owner even when they arrive after cutoff.
- Before reopening, test relevant exceptions, such as cancellation, refund, partial receipt and replay. Check that events cannot generate duplicate picks, stock movements or refunds.

## Merchant calendar

| Candidate window and trading events | Staff and providers available, leave and cover | Buffer if the season starts early | Freeze, rehearsal, rollback deadline and observation | Decision |
| --- | --- | --- | --- | --- |
| To fill | To fill | To fill | To fill | To fill |

Map peak sales, promotions, launches and stocktakes before proposing a date. Verify that decision-makers and operators cover rollback and the first live operations. Use “missing data” for unknown staffing, rehearsal times or buffer. Have the merchant decide whether to overlap a peak using the flows at risk and the observed rollback time. Verify support coverage for the first live cycles and retain read-only access to legacy history where needed once its authorized writes end.
