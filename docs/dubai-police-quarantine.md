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
