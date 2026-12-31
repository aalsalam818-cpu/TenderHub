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


## Public-source recheck — 2026-12-31 (second pass)

A second public-web pass produced a useful contradiction, but still no primary-source notice:

- A UAE tender directory page for Dubai Police states “no open tenders” and says it was last updated 2026-12-27: https://uaebusinessgate.ae/buyer/dubai-police. This is a third-party directory, not an official Police source, so it is only a dated cross-check, not authoritative proof of an empty list.
- On the other hand, TendersOnTime and UAETenders show the eight quarantined candidates with publication dates between 2026-12-24 and 2026-12-29 and future deadlines. They hide the purchaser document reference and/or tender notice behind subscriber login; they do not expose the original notice or its official URL. Examples: https://www.tendersontime.com/tenders-details/development-and-modernization-central-prison-secretariat-building-93790e9/ and https://www.tendersontime.com/tenders-details/invitation-tender-calibration-materials-department-nuclear-physics-937027b/.
- Searches for the exact English titles, the supplied reference numbers, and Arabic title phrases did not surface a Police-hosted notice or a readable newspaper clipping. Search results remained aggregator pages.
- Dubai Government's official procurement page remains decisive on platform architecture: it says Police and DEWA each use separate procurement platforms; it also explains that supplier access and tender outcomes are available after registration/login: https://www.dubai.ae/ar/government-procurement.
- The Police public-tender URL still renders only the generic SPA shell to an unauthenticated public fetch: https://www.dubaipolice.gov.ae/app/services/public-tender.

**Decision:** Do not treat the third-party “no open tenders” page as proof of no opportunities, and do not promote the aggregator candidates into TenderHub. The eight candidates remain quarantined. No new official source or machine-readable public feed was found in this pass; Police coverage remains unresolved.


## Second-pass discovery leads — 2026-12-31 (not verified; quarantine only)

A fresh search surfaced additional Police-labelled records. None includes a readable primary-source notice or an official Police URL; do not ingest into production:

| Aggregator reference | Listed title | Listed deadline | Evidence / concern |
|---|---|---:|---|
| 154704456 | Opening Ceremony of the Forensic Medicine Building | 2027-01-12 | TendersOnTime listing; DGMarket public notice list independently displays buyer Dubai Police, created 2026-12-31, deadline 2027-01-12, but its details page was inaccessible. No original Police notice found. |
| 154704454 | Umm Ad Daman UAD Community Center Project | 2027-01-13 | UAETenders/TendersArabia listing; similar project also appears under other IDs and earlier deadlines. |
| 154690929 | Artificial Intelligence System Development Project | 2027-01-12 | TendersOnTime listing; purchaser document reference hidden behind login. |
| 154690928 | Supply and Replacement of Central Air Conditioning Unit / AHU | 2027-01-11 | TendersOnTime listing; purchaser document reference hidden behind login. |
| 154690927 | “He Created 13 Podcasts for Community Programs” | 2027-01-11 | Title appears malformed/unclear; do not infer its scope. |
| 154347184 | Artificial Intelligence System Development Project | 2026-12-30 | Separate older record with visible document reference 825902,1; deadline passed by 2026-12-31. Similar title to 154690929 but not proven same procurement. |
| 154471744 / 153913259 / 152683375 | Umm Ad Daman UAD Community Center Project | 2026-12-31 / 2026-12-24 / 2026-12-24 | Same/similar title appears with multiple references and deadlines across aggregators. Treat as possible repost/duplicate/conflict; do not merge without official reference. |

Cross-check conflict: UAE Business Gate showed “no open tenders” for Dubai Police with an update timestamp of 2026-12-30, while the tender aggregators displayed new Police-labelled records dated 2026-12-30/31. This disagreement is precisely why aggregator listings are not sufficient evidence. The only verified facts from public search are that these third-party pages exist and publish the listed metadata; the procurement notices themselves remain unverified.

Useful source pages: https://www.tendersontime.com/tenders-details/opening-ceremony-forensic-medicine-building-9389a48/ ; https://www.tendersontime.com/tenders-details/artificial-intelligence-system-development-project-9386571/ ; https://www.tendersontime.com/tenders-details/supply-installation-and-replacement-central-air-conditioning-unit-air-handling-unit-9386570/ ; https://www.uaetenders.com/authority/dubai-police-tenders-48/ ; https://webmail.dgmarketbd.com/NoticeList?country=ae ; https://uaebusinessgate.ae/buyer/dubai-police

**Decision remains unchanged:** no candidates promoted to production; Police remains unresolved. No authenticated public feed or original tender file was found in this pass.


## Public-search ceiling and handoff — 2026-12-31

The public, unauthenticated discovery pass has reached its current ceiling:
- Dubai Government confirms Dubai Police uses a separate procurement platform.
- The Police public tender URL exposes only the generic SPA shell to public retrieval; no tender rows or official notice files were exposed.
- Public CMS catalogues expose general service/content/statistics data, not tender notices. Filtered requests return WAF denial; no bypass was attempted.
- GRP/Tejari did not expose a public tender listing without supplier access.
- The public eSupply snapshot contained no buyer-labelled Dubai Police notice, despite directory/partner references to the entity.
- Exact reference/title searches and public newspaper/archive searches did not produce a readable Police-hosted notice or official PDF.
- WAM's 2024 supplier-relations article confirms that Police invites registered suppliers to tenders, but does not publish tender notices or a public feed: https://www.wam.ae/ar/article/b4f7fx0-%D8%B4%D8%B1%D8%B7%D8%A9-%D8%AF%D8%A8%D9%8A-%D8%AA%D8%B1%D9%81%D8%B9-%D8%B9%D8%AF%D8%AF-%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D9%82%D8%AF%D9%85%D8%A9-%D9%84%D9%84%D9%85%D9%88%D8%B1%D8%AF%D9%8A%D9%86
- DGMarket and other commercial index pages expose discovery metadata only; no candidate-specific original official notice was retrieved.

Decision: public unauthenticated research is at a practical ceiling for now. Dubai Police remains unresolved; keep all candidates quarantined. Reopen only if a new official public notice/document/feed appears or authorized supplier access is explicitly provided. Do not bypass WAF/login or infer an empty tender list.

## Handoff to next unresolved source: Jordan JONEPS — 2026-12-31

The official JONEPS portal has a publicly indexed tender invitation list with tender number, title, buyer, type, publication date and deadline, across multiple pages:
https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do

The official user manual says that searching/viewing full tender invitation information through the bidding area requires login:
https://www.joneps.gov.jo/cm/manual/userManual.do?subMenuId=CM10210002

Next test: inspect only the public list/detail paths available without login, compare page totals and record IDs with the existing joneps-index ingestion, and identify whether details/document links are public or restricted. This is an initial audit, not a claim that JONEPS integration is complete or closed.
