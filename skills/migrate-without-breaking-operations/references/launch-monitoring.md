# Verify launch and hand over to support

## Migration SEO

Record what changes in the domain, URL patterns, rendering, content or languages. Preserve proven URL patterns where possible. If major changes can be separated, sequence them so a regression has fewer plausible causes. If they must coincide, record the attribution risk and preserve a baseline by template and market.

- Build the old URL list from crawls, current and archived sitemaps, CMS exports, landing-page reports, search performance, backlinks and logs where available. Keep discovery sources on each row. Include important media and old redirects. Prioritize checks by supplied revenue, conversions, traffic, links or business importance, with periods attached. Give every known URL a disposition even when its metrics are unavailable.
- Check products, categories, variants, pagination, indexable facets, country/language pages and assets as separate families. For discontinued products, retain a useful, accurate page, redirect to a genuine equivalent, or return 404/410 if withdrawn without a replacement. Match destination by intent, content and language. Avoid sending unrelated old pages to the homepage.
- For a permanent move, set a server-side 301 or 308 directly to the final equivalent. Check status, hops, destination, content and indexability. Update internal links, canonical URLs, hreflang, structured product data and sitemaps to agree with the new URLs. Include only canonical, indexable URLs in the new sitemap. Verify that staging robots rules or noindex directives were removed for the pages meant to go live.
- At launch, capture the final URL delta, verify live priority routes and sample each in-scope family, submit the new sitemap and check both old and new Search Console properties when the domain changes. Use Change of Address after redirects for an eligible domain or subdomain move when the same account owns both Search Console properties. Skip it for path-only, HTTP-to-HTTPS-only or www-to-non-www-only changes. Keep the old host serving redirects and verify their continued operation. For unchanged URLs, focus on content, rendering and indexing parity.

| Old URL and discovery evidence | Page family, market and priority | Keep / move / consolidate / remove | Expected final URL and status | Canonical and indexing checks | Observed result and owner |
| --- | --- | --- | --- | --- | --- |
| To fill | To fill | To fill | To fill | To fill | To fill |

## Launch monitoring and diagnosis

Agree before launch on the baseline, observation cycles, alert criteria, owners, escalation and exit evidence. Explain that organic search may fluctuate through recrawling and reindexing. Investigate observable breaks promptly. Compare like business cycles, keeping campaigns, seasonality and measurement changes visible.

| Signal and scope | Source, freshness and baseline period | Observation cadence and alert rule | Owner and first check | Evidence and action |
| --- | --- | --- | --- | --- |
| To fill | To fill | To fill | To fill | To fill |

- **Findability.** Track old and new response codes, redirect errors, indexing and selected canonicals, sitemap coverage, impressions and clicks. Match old and new landing pages using the URL map and segment by page family and market. Separate an expected old URL dropping from the index from its replacement failing to appear.
- **Purchase.** Independently verify analytics tags and reconcile purchase events with placed orders and captured payments. Inspect checkout progression, payment failures and product availability by channel, including segments outside organic search. If impressions and valid visits are steady but paid orders fall across sources, check the purchase path. If indexed replacements and clicks fall while checkout conversion holds, check redirects, rendering and indexability. Treat patterns as hypotheses until verified.
- **Operations.** Follow accepted orders into reservation, picking, label and carrier tracking. Monitor oldest unprocessed orders, stuck imports, duplicate events, partial receipts, stock publication gaps and return/refund backlog. Compare both the count and age of exceptions by affected site, channel or interface. Verify a business outcome downstream even when an interface reports technical success.
- Keep one incident view with first signal, scope, business impact, evidence, hypothesis, containment, owner and next check. Use the merchant's severity and escalation rules. Separate defects from usage, access and data-correction requests. For material incidents assign command, diagnosis and communication. Before replay, verify the boundary, deduplication key and authorized writer. For an HTTP client, retry a request with a non-idempotent method automatically only with proof that the operation is idempotent or that the first attempt had no effect. Verify downstream reconciliation after recovery.

## Exit and handover

Use one row per exit condition with expected result, business cycle, proof, owner, residual risk and sign-off. Require documented stability across the agreed cycles, accepted reconciliation, controlled incidents and named owners for open issues. Run a support walkthrough using the actual dashboard, alerts, access, procedures, escalation and known workarounds. Require explicit acceptance by the support owner and approval of residual risks by the named authority. Keep handover pending when a critical proof is missing. Assign continuing SEO monitoring to its owner if it extends past the support handover.
