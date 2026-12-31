# Dubai Police discovery leads — quarantine only

This register is intentionally separate from `data.json` and the tender ingestion pipeline.

- The indexes below are commercial aggregators, not the issuing authority.
- Cross-listing on two aggregator domains is a discovery signal only; they may share upstream sources and are not independent proof.
- Candidate-specific evidence URLs are retained for audit.
- Every row remains `unverified_quarantine`.
- Do not publish, alert on, or treat these as verified opportunities until an accessible Dubai Police original notice or official tender document is captured and checked.
- Conflicting versions for the same external reference must be retained for human review, not silently overwritten.
- No login, supplier credentials, WAF bypass, or access-control circumvention is used.

Discovery indexes:
- https://www.uaetenders.com/authority/dubai-police-tenders-48/
- https://www.tendersontime.com/uae/authority/dubai-police-tenders-48/

Run checks:
`python scripts/validate_dubai_police_candidates.py`
`python -m unittest scripts/test_dubai_police_quarantine.py -v`

This is a safe discovery/review stage, not closure of Dubai Police coverage.


## Official publication and discovery route (checked 2026-12-30)

- Dubai.ae identifies Dubai Police as using a separate procurement/tender platform and links to the public tender service:
  https://www.dubai.ae/ar/government-procurement
- Dubai Police public tender landing page:
  https://www.dubaipolice.gov.ae/app/services/public-tender
  The page is publicly reachable but its HTML response exposes only the application shell, not tender rows or notices.
- Dubai Police supplier services page identifies supplier registration as the route for police tenders:
  https://www.dubaipolice.gov.ae/app/services/
- Digital Dubai's official Smart Supplier service says suppliers can view entity tenders on GRP or Tejari, and lists Dubai Police Department as a participating partner:
  https://partnersportal.smartdubai.ae/Services/Details/5169eaec-a270-4a48-8d88-2510864233d8
- GRP public root was tested without credentials and returned an access-forbidden security response. No attempt was made to bypass it.
- Dubai Law No. 12 of 2020, Article 26, permits public tender announcements through the electronic system and additionally through two daily newspapers, the entity website, or another appropriate means:
  https://dlp.dubai.gov.ae/Legislation%20Reference/2020/Law%20No.%20%2812%29%20of%202020%20Concerning%20Contracts%20and%20Warehouse%20Management%20in%20the%20Government%20of%20Dubai.pdf

Current boundary: an official platform/service route is confirmed, but no candidate-specific original public notice has yet been retrieved. Keep all aggregator-only candidates quarantined. The next safe discovery route is public newspaper archives and other openly accessible official announcement channels; supplier-only GRP/Tejari content is not scraped without authorized access.


## Additional public-source cross-check (checked 2026-12-31)

A fresh cross-check found an important distinction:

- The official eSupply portal's participating-entities list does include **Dubai Police**:
  https://esupply.dubai.gov.ae/web/
- However, Dubai Government's own procurement guidance explicitly says **Dubai Police uses a separate procurement platform**, alongside DEWA:
  https://www.dubai.ae/ar/government-procurement
- The current TenderHub `data.json` snapshot (blob SHA `bdc0c3b6bff9770614326ff216314d372123a7a608aeeee9f9027e2ee5595ecc`) contains 177 eSupply records. A direct scan of every eSupply record's buyer, title, description, and location fields found **zero Dubai Police / شرطة matches**. This is evidence that the currently captured eSupply public list does not supply a police-labelled notice; it is not proof that Police has no tenders.
- The same snapshot's `status.json` is timestamped 2026-12-31 18:54 UTC and reports 177 eSupply records. The source's entity logo/list membership must not be mistaken for an active tender record.
- Search-engine checks of the eight quarantined reference numbers and exact tender titles surfaced aggregator pages, but no indexed Dubai Police original notice or official tender document. Aggregator records therefore remain discovery leads only.

**Conclusion:** eSupply was checked as an additional public route, but it does not close Dubai Police coverage. The authoritative Dubai Government guidance points to a separate Police procurement channel. Keep all eight candidate records quarantined. Do not publish them, infer an empty Police tender list, or claim full coverage. Next safe avenues are openly accessible official announcements/newspaper archives; the supplier-only GRP/Tejari path remains out of scope without authorized public access.
