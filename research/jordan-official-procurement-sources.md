# Jordan official procurement source inventory

Research ledger only. This file is not an importer configuration and does not authorize scraping, redistribution, or production ingestion.

Last reviewed: 2026-12-20

## Official government directory

The Prime Ministry's official directory is the authoritative starting index for ministries and attached government entities:
- https://www.pm.gov.jo/AR/Pages/دليل_الوزارات_والدوائر_الحكومية

Ministries listed in that directory (names transcribed from the directory; verify the current portfolio/official domain before implementation):
- Ministry of Defence
- Ministry of Interior
- Ministry of Justice
- Ministry of Foreign Affairs and Expatriates
- Ministry of Finance
- Ministry of Industry, Trade and Supply
- Ministry of Government Communication
- Ministry of Youth
- Ministry of Health
- Ministry of Transport
- Ministry of Public Works and Housing
- Ministry of Education
- Ministry of Water and Irrigation
- Ministry of Energy and Mineral Resources
- Ministry of Environment
- Ministry of Agriculture
- Ministry of Higher Education and Scientific Research
- Ministry of Labour
- Ministry of Political and Parliamentary Affairs
- Ministry of Social Development
- Ministry of Planning and International Cooperation
- Ministry of Awqaf, Islamic Affairs and Holy Places
- Ministry of Culture
- Ministry of Local Administration
- Ministry of Tourism and Antiquities
- Ministry of Digital Economy and Entrepreneurship

The directory also lists the Prime Ministry and many affiliated authorities, departments, funds, regulators, public institutions and universities. These must be inventoried as separate potential buyers/publishers, not assumed to publish on their parent ministry's website.

## Confirmed official procurement/tender pages discovered

| Entity | Official page | Evidence/status | Implementation note |
|---|---|---|---|
| Jordan Online E-Procurement System (JONEPS) | https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do | Central invitation listing exists; search results include buyer, tender type, publish date and closing date. | Primary central source candidate. GitHub runner HTTPS connection timed out in prior probes; do not claim live ingestion works. |
| Government Tenders Department (GTD) | https://www.gtd.gov.jo/Default/EN | Official site exists; current site news/results are not the same as a complete open-tender feed. | Check specific tender-list pages and cross-link to JONEPS. |
| Government Procurement Department (GPD) | https://www.gpd.gov.jo/AR/Pages/العطاءات__المؤرشفة | Official page explicitly says displayed bids are previous/archived and current information is on JONEPS. | Do not ingest archive as open opportunities. |
| Ministry of Planning and International Cooperation | https://www.mop.gov.jo/AR/Modules/Tenders | Official current-tenders page found; page showed notices dated 2026-12-07 to 2026-12-22. | Strong separate ministry-page candidate; verify detail pages, status and reuse terms. |
| Ministry of Public Works and Housing | https://www.mpwh.gov.jo/ar/modules/tenders | Official tenders page found with local tenders and attachments. | Some listed examples had November 2026 deadlines and were expired by review date; still useful as a distinct publishing channel. |
| Ministry of Transport | https://www.mot.gov.jo/ar/modules/tenders | Official current-tenders page found. | Examples shown had November 2026 deadlines; verify each live record before display. |
| Ministry of Industry, Trade and Supply | https://www.mit.gov.jo/AR/Modules/tenders | Official current-tenders page found with tender notices and amendments. | Verify deadline/status and reuse permission for each item. |
| Ministry of Finance | https://www.mof.gov.jo/AR/Pages/العطاءات_المحلية_والخاصة | Official local/private tender information page exists. | It describes process and contact details; confirm whether it exposes a structured current tender list. |
| Ministry of Social Development | https://www.mosd.gov.jo/AR/ListDetails/الاعلانات/27/17157 | Official announcement page includes a tender invitation. | Announcement example was dated February–March 2026; verify current list/feed separately. |
| Ministry of Justice | https://www.moj.gov.jo/AR/ListDetails/الاعلانات/2299/258 | Official announcement page includes a local tender and refers bidders to JONEPS. | Likely an announcement mirror/notice channel; avoid duplicate ingestion without canonical ID. |

## Other official/sector channels to investigate separately

The Prime Ministry directory identifies many potential procuring entities, including:
- Ministry of Finance: Government Procurement Department, Customs, Budget Department, Income and Sales Tax Department, Lands and Survey.
- Ministry of Health: Jordan Food and Drug Administration, Medical Council, hospitals and health bodies.
- Ministry of Public Works and Housing: Government Tenders Department and Housing & Urban Development Corporation.
- Ministry of Water and Irrigation: Water Authority and Jordan Valley Authority.
- Ministry of Transport: Land Transport Regulatory Commission, Civil Aviation Regulatory Commission, Jordan Maritime Commission, Meteorological Department, Hejaz Railway.
- Ministry of Agriculture: National Agricultural Research Center, Agricultural Credit Corporation, Cooperative Corporation.
- Ministry of Labour: Social Security Corporation, Vocational Training Corporation, Development and Employment Fund, Skills Development bodies.
- Ministry of Tourism and Antiquities: Department of Antiquities, Jordan Museum, Jordan Tourism Board.
- Ministry of Digital Economy and Entrepreneurship: National Information Technology Center, Telecommunications Regulatory Commission.
- Other independent authorities, public universities, municipalities, utilities and state-owned companies listed in the official directory.

These are discovery targets, not yet verified tender sources.

## Network probe result (2026-12-20)

Read-only GitHub Actions probe run:
https://github.com/aalsalam818-cpu/TenderHub/actions/runs/50634251466

- Python syntax validation passed.
- CKAN metadata/resource requests to three official Open Data Portal dataset IDs each timed out from the GitHub runner.
- The diagnostic artifact was saved as `jordan-opendata-probe`.
- This establishes timeout from that runner in this test, not that the portal is down or that all access routes fail.

## Rules before any source is enabled

1. Verify the domain belongs to the named public body using the Prime Ministry directory or the body's own official cross-link.
2. Inspect a real listing and detail page; capture exact source URL, buyer, reference number, publication date, deadline and attachment links.
3. Distinguish open tenders, archived tenders, awards/results, procurement plans, auctions and general announcements.
4. Check the page's terms, open-data classification and written permissions before automated collection or republication. Public visibility alone is not permission to republish.
5. Preserve original title/text and official URL; do not infer missing dates, buyer names, values or statuses.
6. Deduplicate central JONEPS notices and ministry mirrors using the tender reference and canonical source.
7. Do not move any source to production until its parser, dates, pagination, attachments, rate limits and legal basis pass tests.



## Additional ministry pages verified (2026-12-20)

The following official pages were independently discovered in web search. A page's existence does not imply every listed notice is an open opportunity; notices may be amendments, awards, expired bids, procurement plans or general announcements.

| Entity | Official page | What the indexed page shows | Status |
|---|---|---|---|
| Ministry of Water and Irrigation | https://mwi.gov.jo/AR/Modules/Tenders | "Current tenders" listing with pagination (40 pages indexed) and separate expired-tenders link; includes Water Authority/Jordan Valley Authority notices. | Confirmed distinct listing; verify each notice and date. |
| Ministry of Energy and Mineral Resources | https://www.memr.gov.jo/ar/modules/tenders | Official tender listing and expired-tenders link; examples include tender notices and query addenda. | Confirmed listing; inspect current status on detail page. |
| Ministry of Education and Human Resources Development | https://moehrd.gov.jo/ar/tenders-section1/1 | "Building and International Projects Tenders" section with multiple pages of notices, maintenance/energy announcements and preliminary awards. | Confirmed specialized tender section; classify notice types. |
| Ministry of Digital Economy and Entrepreneurship | https://www.moict.gov.jo/AR/modules/advancedtenders | Structured table with tender number, title, status, purchase deadline, submission deadline and opening date; includes open framework agreement and annual procurement plan. | Confirmed structured page; distinguish procurement plan from tender invitation. |
| Ministry of Higher Education and Scientific Research | https://www.mohe.gov.jo/ar/modules/tenders | Official current-tenders page; indexed result said no current tenders at time captured. | Confirmed page; zero current notices in captured result, not a broken source. |
| Ministry of Local Administration | https://mola.gov.jo/AR/Modules/Tenders | Official current-tenders page with entries, including long-term training tender and older notices. | Confirmed listing; classify validity and close dates carefully. |
| Ministry of Finance | https://www.mof.gov.jo/AR/Modules/Tenders | Official tender module with search fields, but indexed page displayed zero results at capture. | Confirmed page; need direct live-page check and pagination/API inspection. |
| Ministry of Public Works and Housing | https://www.mpwh.gov.jo/ar/modules/tenders | Listing includes notices for the ministry and other public entities (e.g. Ministry of Foreign Affairs-related work). | Previously identified; note buyer may differ from publisher. |

## Central source confirms coverage beyond ministries

JONEPS public listing includes buyer names such as Civil Aviation Regulatory Commission and Balasmeh Municipality, alongside tender reference, title, category, publish date and submission deadline:
- https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do

Government Tenders Department has a dedicated "Tenders Under Offering" page with tender number, title, issue date, submission date, documents, attachments, addenda and announcement columns:
- https://gtd.gov.jo/AR/Modules/TendersUnderOffering

These are strong candidate sources for discovery and cross-checking, but automated collection/republication still requires terms/permission review and a reliable network path.

## Newly discovered sources still to investigate

The Prime Ministry directory lists many subordinate and independent bodies. Next research pass should check each body independently, prioritizing:
- Water Authority and Jordan Valley Authority (also appear under Ministry of Water and Irrigation)
- National Agricultural Research Center, Agricultural Credit Corporation and Jordan Cooperative Corporation
- Jordan Food and Drug Administration and public hospitals
- Social Security Corporation, Vocational Training Corporation, Development and Employment Fund
- Land Transport Regulatory Commission, Civil Aviation Regulatory Commission, Jordan Maritime Commission
- Telecommunications Regulatory Commission and National Information Technology Center
- Public universities, municipalities, public utilities and state-owned companies

Do not assume a parent ministry's tender page covers its affiliated bodies. Verify their own pages and whether notices are centrally published on JONEPS.


## Additional ministry and affiliated-entity sources verified (2026-12-20)

| Entity | Official tender page / feed | What was verified | Status / caution |
|---|---|---|---|
| Ministry of Agriculture | https://www.moa.gov.jo/ar/modules/tenders | Official current-tenders page with notices; Ministry separately documents RSS for current tenders. | High-priority candidate. RSS endpoint advertised by ministry: https://www.moa.gov.jo/RSSFeeds/RSSTendersAR.aspx . RSS URL was identified from the ministry's own link, but automated retrieval has not yet been validated. |
| National Center for Agricultural Research (NARC) | https://narc.gov.jo/Ar/Modules/Tenders | Separate official tender listing and a distinct archived-tenders page. | Confirmed affiliated entity with its own tender channel; examples captured had deadlines in November 2026 and must be treated as expired now. |
| Ministry of Health | https://moh.gov.jo/ar/modules/tenders | Official current-tenders page; indexed result at review time showed no current tenders. Official tender PDFs also point to this same page. | Confirmed page, no current entries in captured result; JONEPS also shows Ministry of Health buyer records, so cross-check to avoid duplicates. |
| Ministry of Labour | https://www.mol.gov.jo/Ar/Modules/Tenders | Official current, expired, awarded and cancelled tender sections. Ministry also advertises an RSS feed for current tenders. | High-priority candidate. RSS endpoint advertised by ministry: https://www.mol.gov.jo/RSSFeeds/RSSTendersAR.aspx . RSS retrieval not yet validated. |
| Vocational Training Corporation | https://vtc.gov.jo/Ar/Modules/Tenders | Official current-tenders module exists; indexed result showed no content available at capture time. | Page confirmed, but no live records verified. |
| Civil Aviation Regulatory Commission | https://carc.gov.jo/index.php/en/node/1547 | Official "Current Tenders" item pages include start/end dates, tender number, price and tender text. | Confirmed distinct entity page; example found was already closed in Jan 2026. JONEPS also lists this body as buyer. |
| Jordan Valley Authority / Water Authority | https://www.mwi.gov.jo/ar/modules/tenders | Ministry of Water and Irrigation's listing includes Water Authority and Jordan Valley Authority tender notices. | Do not assume these are independent feeds until their own sites/paths are confirmed; central ministry page is verified. |

### Useful confirmed feed detail

The Ministry of Agriculture's RSS page explicitly says its RSS provides titles/summaries with links and offers a separate feed for "current tenders". The tender feed URL exposed by its own page is:
https://www.moa.gov.jo/RSSFeeds/RSSTendersAR.aspx

The Ministry of Labour's RSS page likewise offers a separate "current tenders" feed:
https://www.mol.gov.jo/RSSFeeds/RSSTendersAR.aspx

The RSS endpoints could not be opened by the research browser during this review, so their contents, update frequency and machine-readability remain unverified. The endpoints are leads, not yet validated ingestion sources.

### Ministry tender page empty-state handling

An official page that currently reports "no current tenders" is still a valid source page. The source connector should record a successful empty result distinctly from network failure, parser failure, or a genuinely unavailable page. Do not create placeholder tender records.

### JONEPS cross-check evidence

The public JONEPS list includes Ministry of Health, Civil Aviation Regulatory Commission, municipalities and University of Jordan as buying entities. This confirms that central JONEPS coverage includes a broader set of public bodies than ministries alone; each ministry/agency's own page may be a duplicate announcement channel.


## Public universities, municipalities and other Jordan-based procurers (2026-12-20)

| Entity | Official page | Evidence found | Classification / next check |
|---|---|---|---|
| Mutah University | https://www.mutah.edu.jo/Lists/Tenders/Tenders.aspx | Dedicated "Central Tenders" page with tender reference numbers and titles, including 2026 notices. | Confirmed separate university tender source. Inspect details for issue/closing dates, attachments and whether notices include sales/auctions as well as purchases. |
| Jordan University of Science and Technology (JUST) | https://www.just.edu.jo/News/Lists/New%20Tenders/AllItems.aspx | Official "New Tenders" list; a 2026 tender page exposes reference number, notice text, documents and submission deadline. | Confirmed separate university source. Some documents require fees/deposits; do not imply participation documents are free. |
| Greater Amman Municipality | https://www.gamtenders.gov.jo/internationaltenders.aspx | Official tender portal has a "Current Tenders" section and says website documents are for viewing only; bidders must obtain the official copy from its Tenders Department. | Confirmed distinct municipality portal. Respect its document-access warning; verify local tenders page separately. |
| Yarmouk University | https://yu.edu.jo/index.php/en/ | Official university homepage links to "Tenders"; university news confirms a Procurement and Supplies Department system for managing tenders and bids. | Tender link identified but direct listing URL not yet resolved/validated. Do not use homepage as a feed. |
| German Jordanian University (GJU) | https://www.gju.edu.jo/content/contact-information-tender-inquiries-11157 | Official tender-inquiries contact page identifies Works Tenders contacts and official university email. | Contact evidence only; not a verified tender listing/feed yet. |
| University of Jordan | https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do | JONEPS listing names University of Jordan as a buying entity; separate official university tender portal not confirmed in this pass. | Use JONEPS buyer filter as confirmed central channel; continue searching for direct portal. |
| Public municipalities (examples) | https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do | JONEPS listing includes Balasmeh Municipality and other municipal buyers. | Central channel confirmed. Municipality-specific pages need separate validation. |

### Non-government / international opportunities in Jordan (keep separate from government)

| Publisher | Official page | Evidence | Classification |
|---|---|---|---|
| UNICEF Jordan | https://www.unicef.org/jordan/supply-and-procurement | Official supply/procurement page lists requests for proposals and tender opportunities in Jordan. | International organization, not a Jordanian government body. Keep in a separate publisher category and apply UNICEF terms. |

### Implementation lessons from these sources

- JONEPS is a broad central channel for ministries, municipalities, universities and public authorities; treat its buyer field as the canonical cross-government index where a record exists.
- Direct publisher pages still matter: Mutah, JUST and Greater Amman Municipality publish their own tender material and may include documents or opportunities not fully represented in a central listing.
- Do not treat a link labelled "Tenders" as a verified feed until the actual list URL is reached and tested.
- Preserve the distinction between procurement tenders, sale/auction notices, awards, amendments, procurement plans and document downloads.
- Some institutions charge for tender documents or require bid guarantees; TenderHub should never imply that participation documents are free or that viewing a public notice constitutes eligibility.
- UNICEF is an international organization, not a government procurement source. Keep it in a separate source category.


## Independent authorities and Aqaba procurement (2026-12-20)

| Entity | Official page / evidence | Status and handling |
|---|---|---|
| Aqaba Development Corporation (ADC) | https://www.adc.jo/procurement-tenders?lang=en — dedicated searchable procurement/tenders portal. Search indexing shows a catalogue with status/category/date fields and 2026 notices, alongside result announcements and pre-announcements. | Confirmed direct source. Parser must separate open invitations from pre-announcements, bid results and other announcements; validate pagination, detail links, deadlines and terms before ingestion. |
| Aqaba Special Economic Zone Authority (ASEZA) | https://www.aseza.jo/ — official authority domain; tender notices/documents are published under its EBV4 tender storage paths. A 2026 engineering notice instructs bidders to follow the authority website for documents and addenda and gives an official tender contact. | Confirmed official document publication, but a stable searchable listing/feed URL was not confirmed in this pass. Do not treat document storage as a complete listing. Find and validate the authority's tender index first. |
| Jordan Valley Authority (JVA) | https://www.mwi.gov.jo/AR/Modules/Tenders — Ministry of Water and Irrigation tender section; official 2026 invitation FARA/4/2026 is hosted on the ministry domain and identifies JVA as procuring authority. | Confirmed official tender-document publication for JVA via ministry site. Determine whether ministry tender list exposes JVA items consistently; avoid double-counting with JONEPS. |
| Water Authority of Jordan (WAJ) | https://www.mwi.gov.jo/AR/Modules/Tenders — official ministry tender section; a 2026 WAJ procurement notice directs applicants to download prequalification documents from the Water Authority website. | Confirmed official tender-document path via ministry/authority, but standalone WAJ index/feed not verified. Check JONEPS and ministry listing before creating a separate source. |
| Greater Amman Municipality (GAM) | https://www.gamtenders.gov.jo/internationaltenders.aspx — official tender portal shows a current tenders section and warns that online documents are for viewing only; bidders must obtain the official copy from the Tenders Department even if free. | Confirmed direct source. Do not label web-view copies as official bid sets or imply participation can be completed online. |

### Source classification notes

- JONEPS remains the central government-wide index and already lists public buyers such as the Civil Aviation Regulatory Commission and municipalities; use it for cross-government discovery and deduplicate direct authority pages against JONEPS by buyer + tender number + source URL.
- ADC is a distinct corporate procurement publisher in Aqaba, not the same entity as ASEZA. Keep the publisher identity explicit.
- ASEZA and JVA/WAJ have official tender documents confirmed, but a stable machine-readable list was not validated here; classify as "official documents found / listing unverified", not "automated feed ready".
- For every source, distinguish invitation, prequalification, pre-announcement, addendum, cancellation, award/result and archived notice. A page showing a future or past deadline is not sufficient by itself to determine current status without checking the publisher's latest state.


## Additional directly verified Jordan sources (2026-12-20)

| Publisher | Official listing | Evidence verified | Integration status |
|---|---|---|---|
| National Electric Power Company (NEPCO) | https://www.nepco.com.jo/Tenders.aspx | Official site navigation links to "Tender Announcements" and "Closed Tenders". Current listing contains tender numbers 88/2026, 87/2026, 86/2026, 84/2026, 83/2026, 82/2026 and more, with titles, closing dates and document prices. Some entries explicitly cross-reference JONEPS IDs. | Confirmed direct listing with structured repeatable cards. Strong candidate for parser testing. Deduplicate against JONEPS when a JONEPS reference is present; do not omit document fees. |
| Government Tenders Department (GTD) | https://www.gtd.gov.jo/default/ar | Official homepage itself displays current central tenders and separate financial-results entries; page footer reports last update 2026/11/05. | Confirmed direct official listing. Separate live invitations from financial results/awards and cross-check with JONEPS. |
| Ministry of Local Administration | https://mola.gov.jo/AR/Modules/Tenders | Official current-tenders page includes tender title, date range and detail links; includes 2026 listing as well as older 2025 notices. | Confirmed direct ministry listing. Validate date semantics and expired/ongoing state before import. |
| Greater Irbid Municipality | https://irbid.gov.jo/ | Official municipal site identified; an official municipality RFP notice hosted by Jordan Chamber of Commerce names the municipality as issuer, provides municipality contact details and refers to its official website. | Publisher confirmed, but a dedicated current tender listing/feed was not located. Do not use homepage/news as a tender feed. |
| Ministry of Higher Education and Scientific Research | https://www.mohe.gov.jo/ar/modules/tenders | Official current-tenders page reports no current tenders in the retrieved snapshot and provides a separate expired-tenders link. | Confirmed page, currently empty in retrieved snapshot. Keep monitored; an empty result is not a parser failure and must not create placeholder records. |
| Jordan University tender portal | https://tenders.ju.edu.jo/ | A third-party directory identifies this host as a university tender portal, but direct access returned "Request Rejected" during verification. | Unverified / access blocked in this check. Do not onboard until independently confirmed through the university's official site or a permitted access route. |

### Technical implications

- NEPCO's official list is the strongest new direct-feed candidate in this batch because it exposes tender number, title, closing date and fee in the public page, and links to detail pages.
- NEPCO explicitly marks some opportunities as published through JONEPS and supplies the JONEPS number; implement cross-source deduplication before counting them as separate opportunities.
- GTD's homepage mixes invitations and financial results; the parser must identify record type and must not present results/awards as open opportunities.
- MOLA includes date ranges. Preserve source dates verbatim and determine whether the end date is a closing date or a general publication period from the detail page; do not infer.
- These are research confirmations only. No scraper/importer was enabled, no production records were created, and no main branch or Pages deployment was changed.


## NEPCO technical probe (2026-12-20)

- Added `scripts/probe_nepco.py` and `.github/workflows/probe-nepco.yml` on `feature/jordan-joneps-source`.
- The probe is read-only and bounded: requests the official English public listing, caps response size at 3 MiB, extracts tender numbers, close dates, detail-link count and JONEPS numeric references, and saves a short-lived Actions artifact.
- It fails closed if HTTP is not 200 or minimum structural signals (tender numbers, dates, detail links) are absent. It does not download bid documents, log in, import records, or publish anything.
- Commit containing workflow: `325fb395a39a11f285692253a03b83ea7a0984a97978db2e75121fe62a1239bb`.
- A workflow-run lookup for that commit/event returned no run at the time of this check. Therefore GitHub Actions execution and runner connectivity remain unverified; do not report the probe as passed.
- Public-page inspection confirms the official listing currently exposes bidding numbers, close dates, copy prices and Details links. At least some records include JONEPS cross-reference numbers in their notice text. Keep source status "official listing verified; automated runner probe pending".


### NEPCO live-page spot check (2026-12-20)

The official English listing was opened directly and exposes eight visible tender cards in this snapshot (the current page content includes these bidding numbers):
- 88/2026 — close 2026-12-28; JONEPS reference 2026005116; copy price 50 JOD.
- 87/2026 — close 2026-12-20; JONEPS channel mentioned; detail notice says offers due 14:00 on 2026-12-20; copy price 25 JOD.
- 86/2026 — close 2027-01-31; JONEPS channel mentioned; copy price 50 JOD.
- 84/2026 — close 2027-01-13; copy price 1,080 JOD.
- 83/2026 — close 2026-12-28; JONEPS reference 2026005108; copy price 25 JOD.
- 82/2026 — close 2027-01-31; JONEPS reference 2026005180; copy price 125 JOD.
- 72/2026 — close 2026-12-20; detail notice says offers due 14:00 on 2026-12-20; copy price 125 JOD.
- 60/2026 — close 2027-02-01; copy price 5,000 JOD.

Important: the count in this live snapshot is eight visible cards, not seven. Dates at the listing level are explicit. Treat 87/2026 and 72/2026 as closing on the snapshot date and verify the current state before showing them as open. NEPCO detail notices also include bid security and procurement-document fees; preserve these fields only when actually extracted from the original notice. JONEPS cross-reference mapping must be stored as an alternate source identifier, not as a second opportunity.

Technical probe status: the source's current public path is `https://www.nepco.com.jo/en/tenders.aspx`. The committed probe uses this path. The Actions lookup for commit `325fb395a39a11f285692253a03b83ea7a0984a97978db2e75121fe62a1239bb` returned no workflow run; therefore no automated-runner test has yet been verified. Public browser inspection is not equivalent to a successful GitHub Actions fetch.


## Corrections and verified automation results (2026-12-20)

### NEPCO probe — successful GitHub Actions run

The earlier pending/timeout statements above are superseded by the completed read-only run:
- Workflow run: https://github.com/aalsalam818-cpu/TenderHub/actions/runs/50635693060
- Commit tested: `31283dda4d13aa8b8a90ce260238a1155de8bc7a1f0b5702c02cb45cc268c316`
- Result: job completed successfully; official Arabic listing returned HTTP 200 and 83,375 bytes.
- Parser detected 8 listing records, 8 detail links, 8 closing dates, and 3 JONEPS reference numbers.
- This was a read-only probe. It did not import, deduplicate, or publish tenders.

### NEPCO-to-JONEPS crosswalk diagnostic — successful

Added a per-listing candidate crosswalk to `scripts/probe_nepco.py` and reran the workflow:
- Commit: `97a7cb52298bf2376b7bb5d53ff8d93751f8dced8a5110d627776dd943c0e83e`
- Workflow run: https://github.com/aalsalam818-cpu/TenderHub/actions/runs/50635867115
- Result: all job steps completed successfully, including Python syntax validation, live official listing read, and artifact upload.
- The diagnostic associated these references with the corresponding NEPCO cards:
  - 88/2026 → JONEPS 2026005116
  - 83/2026 → JONEPS 2026005108
  - 82/2026 → JONEPS 2026005180
- The other five records had no numeric JONEPS reference captured in their individual listing-card text. This is not proof that they do not exist in JONEPS.
- Crosswalk values are candidate identifiers for deduplication review, not permission to merge records automatically.

### Ministry of Water and Irrigation — live listing snapshot

Official Arabic listing: https://mwi.gov.jo/AR/Modules/tenders
- The indexed official page reports a 40-page listing and includes notices attributed to the Ministry, Water Authority and Jordan Valley Authority.
- The English listing snapshot reports "There are no current tenders" while the Arabic page contains records. Treat language variants as potentially different content snapshots; do not assume an empty English page means the Arabic source is empty.
- The visible Arabic snapshot includes mixed record types, including invitations and preliminary awards, and several dates in September–October 2026. These must be classified and checked against current status before display.
- This confirms the official listing page and pagination exist. It does not yet verify machine-readable retrieval from GitHub Actions, stable pagination, complete record extraction, or permission to republish.

### Source state correction

NEPCO status is now: **official listing verified; GitHub Actions live read successful; read-only parser diagnostic successful; production importer not implemented or enabled**.

No tender records were imported. No pull request was merged. No main branch or Pages deployment was changed.


### Ministry of Water and Irrigation — pagination evidence requires recheck

A separate page-open inspection of the official Arabic URL returned a snapshot whose footer says last modified 12/02/2026 and shows page 1 of 23, with ten visible detail links. This conflicts with a fresher search-index snapshot that showed different notices and 40 pages. One detail URL was not accessible to the research browser. Therefore:
- Do not hard-code a 23- or 40-page count.
- Do not treat the indexed dates/records as a verified live feed.
- The page appears to include a loading step and a selector for Ministry / Water Authority / Jordan Valley Authority; dynamic loading and filter behavior need direct runner inspection.
- Status remains: official page confirmed; current dynamic listing, pagination, detail access, and automated retrieval unverified.


### MWI read-only runner probe prepared (2026-12-20)

- Added `scripts/probe_mwi.py` and `.github/workflows/probe-mwi.yml` on `feature/jordan-joneps-source`.
- The probe requests only the first official Arabic listing page, caps the response at 4 MiB, records visible detail-like links and pagination text, and uploads a short-lived report. It does not fetch tender documents, log in, import, or publish.
- Corrected the whitespace regexes after reviewing the saved script.
- Latest script commit: `c2b894cf5f72b2ebced31d6ae1998eaeabc076d825584eb4ef432525e8512411`.
- GitHub Actions lookup for this commit/event returned no workflow run. Therefore the runner test has **not** been confirmed and no HTTP/parser result from GitHub Actions is available yet.
- Web-indexed official Arabic listing currently shows 40 pages and mixed notice types, while the English mirror says there are no current tenders. This is an index snapshot, not a runner test; page count and live status must be read from the actual page at execution time.
- Source state: official listing confirmed; read-only probe committed on research branch; automated execution pending; production import disabled.


### Government Tenders Department (GTD) — source review and runner probe prepared (2026-12-20)

- Official domain: https://www.gtd.gov.jo/
- Official tender announcements are published as PDF documents under the GTD domain; an official PDF result includes a 2026/93 central tender announcement and directs bidders to obtain documents through GTD or JONEPS.
- Added `scripts/probe_gtd.py` and `.github/workflows/probe-gtd.yml` on this research branch. The probe is read-only: it requests the candidate official tender module page, checks domain/department identity, and lists PDF/tender-related links; it does not download documents, import records, or publish.
- Corrected the PDF URL matcher after reviewing the saved script.
- The page URL used for the runner probe is `https://www.gtd.gov.jo/AR/Modules/Tenders`; its exact live response remains to be verified by GitHub Actions.
- Important distinction: the Government Procurement Department (GPD) English page says its bids information is previous/archived and points users to JONEPS for current bids. Do not mix GPD archive entries with current GTD notices.
- Latest GTD probe workflow commit: `400390cc856d5c04da3fb50a283f2711887eb83c2a80e34e437b5d0fee7c7bb1`. GitHub Actions lookup returned no run, so runner connectivity and parsing remain unverified.
- Source state: official GTD PDF evidence confirmed; candidate listing page and read-only probe prepared; no production import, merge, or deployment.


### Universities and Greater Amman Municipality — official source review (2026-12-20)

#### Mutah University — strongest university candidate
- Official central tenders list: https://www.mutah.edu.jo/Lists/Tenders/Tenders.aspx
- Official list exposes tender numbers, titles and links to detail records. Detail records expose issue date, closing date and attached PDF names.
- Example detail page: https://www.mutah.edu.jo/Lists/Tenders/Disp_Form.aspx?ID=462
- The indexed detail for 80/ل ف/2026 shows issue date 2026-12-15 and closing date 2026-12-20. It is now at its stated closing date, so do not show it as open without checking the current time/status and official page.
- Classification must separate invitations from sales/auctions (بيع), awards/results and re-tenders. List/detail structure is confirmed from official pages; automated access, pagination completeness and permission for republication remain untested.

#### Jordan University of Science and Technology (JUST)
- Official central tenders list: https://www.just.edu.jo/Units_and_offices/Units/IndependentUnits/CentralTendersDepartment/Pages/Tenders.aspx
- Official page separates “New Tenders” from “Awarding Tenders” and provides individual announcement links.
- Example official detail page: https://www.just.edu.jo/News/Lists/New%20Tenders/display.aspx?ContentTypeId=0x010400CAA0184EDC00D749A0C4197BDCA6A47A00DE6F66DDAFDF50408B4BE2C367C4D1D5&ID=1537&List=cdfc7bf7-a587-4994-9758-1dd157eaab70
- Detail contains a tender notice and attachments; some opportunities require company registration and payment for tender documents. Never infer that the tender package is free or that public announcement equals unrestricted reuse.
- Official list/detail confirmed; live automated retrieval and pagination still require a controlled runner test.

#### Yarmouk University
- Official tendering portal: https://tendering.yu.edu.jo/tendering/
- Current indexed portal says “لا يوجد عطاءات حاليا” (no current tenders).
- The portal explicitly warns that displayed specifications/conditions are for viewing only and may change; the purchased copy from the university procurement department is the authoritative version.
- Treat empty current listing as a valid zero-result snapshot, not a broken source. Do not manufacture placeholder tenders. Official portal confirmed; automated retrieval not tested.

#### Greater Amman Municipality
- Official tender announcement list: https://media.ammancity.gov.jo/AR/List/اعلانات_العطاءات
- Official detail example: https://media.ammancity.gov.jo/AR/ListDetails/اعلانات_العطاءات/1117/37
- The list contains dated announcements; detail pages expose tabular tender/auction numbers, titles, bid securities, document prices, bidder qualifications and key deadlines.
- The source mixes tenders and auctions and may use attached announcement images; OCR would require confidence thresholds and human review. Parse table text where available; never infer values from low-confidence OCR.
- Official listing and detail structure confirmed; direct automated retrieval, pagination and reuse permission not yet tested.

#### Deduplication / classification rules
- Preserve each issuer's own reference number and source URL.
- Do not merge a university or municipality notice with a JONEPS/NEPCO/ADC item based only on similar title or tender number; require an exact cross-reference or human review.
- Distinguish invitation, re-tender, amendment/extension, auction/sale, award/result, and archive.
- Store sale of assets/auctions separately from procurement opportunities unless the product explicitly supports both.
- Recheck deadline and status at ingestion time; old indexed snapshots are not proof of an open opportunity.
- All four sources remain research-only. No production import, no PR merge, and no Pages deployment.


### Additional Jordan university sources — official evidence (2026-12-20)

#### University of Jordan (UJ)
- Official Central Tenders portal: https://tenders.ju.edu.jo/Home.aspx
- The university itself references this portal for following central tender announcements; its procurement notices also appear in JONEPS.
- JONEPS official current-list snapshot shows University of Jordan buyer notices, e.g. medical equipment for the university hospital, JONEPS reference 2026005120-00, with a stated closing date 04/01/2027 in the indexed snapshot.
- Treat the university portal and JONEPS as two source representations of potentially the same procurement. Preserve both source URLs and cross-reference only when exact identifiers match; deduplicate only on verified JONEPS reference.
- Portal machine access and terms remain untested.

#### Al al-Bayt University
- Official procurement department documents are hosted on the university domain under https://aabu.edu.jo/EN/Departments/tenders/
- Official tender document example: https://aabu.edu.jo/EN/Departments/tenders/Documents/doc02772520260610124654.pdf
- The indexed PDF identifies tender 2026/13, describes supply/installation/operation of laboratory equipment and gives an offer deadline of 2026/06/30. This is historical now and must not be surfaced as open.
- Another official procurement document says tender-document copies are sold electronically through eFAWATEERcom and emailed to the bidder; this confirms document acquisition can involve payment and that public PDF access does not mean free participation.
- Source has official PDF evidence; live listing, pagination, and automated retrieval are untested.

#### Ministry of Higher Education and Scientific Research
- Official currently-offered tenders page: https://www.mohe.gov.jo/EN/Modules/Tenders
- The indexed official page says “There are no current tenders” and shows last update 2026/07/29.
- Record this as a zero-result page snapshot, not a failed source. The page includes a loading placeholder; dynamic result retrieval is unverified.
- Do not invent empty-state tender records.

#### Additional official JONEPS buyer evidence
- Official JONEPS listing snapshot shows active records from the University of Jordan and many municipalities, with procurement ID, buyer, category, publication and closing dates, and status flags.
- Example listing URL: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=0000000000&subMenuId=EP03020000&upperMenuId=EP03000000
- JONEPS is the primary cross-agency reference for records explicitly published there. A ministry/university/municipality's own notice may be a companion source, not a separate tender.

#### Data-quality notes
- Current status must be evaluated against the deadline and status shown at the time of retrieval; historical search-index snapshots must not be labelled open.
- Keep tender package price/payment requirements as bidder-facing metadata only; never imply documents are free.
- Treat source-page availability, parser success, current tender status, and permission to republish as four separate checks.


#### Jordan University Hospital — separate buyer sub-source
- Official hospital domain: https://hospital.ju.edu.jo/
- Official Tenders and Supply Department PDFs are published under `/tender_sub/`; example: https://hospital.ju.edu.jo/tender_sub/226000002.pdf
- The official PDF identifies the Tenders and Supply Department and gives a 2026-01-25 offer deadline. This example is historical and is not an open opportunity.
- Hospital procurement notices should be treated as a distinct buying unit from the University of Jordan central tenders portal. Link/merge only when an exact JONEPS or hospital reference confirms the relationship.
- PDF notice confirms official publication and contact/submission instructions; current listing endpoint and automated retrieval are not verified.

#### University of Jordan portal access caveat
- The official portal URL is https://tenders.ju.edu.jo/Home.aspx and is referenced by the university's own public tender announcements.
- A web research request to the portal returned “Request Rejected”; this is a browser/research-access observation only, not proof that the portal is down or blocks all automated clients.
- Do not build a scraper workaround or infer hidden endpoints. Use JONEPS public listing as a parallel official source and request an approved integration path if needed.

#### Current primary-source cross-check
- Official JONEPS listing is publicly searchable and exposes procurement ID, tender title, buyer, type, publication date, deadline, and status flags. Example current snapshot includes buyer “الجامعة الأردنية” with ID 2026005120-00 and deadline 04/01/2027.
- Source: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- The snapshot is time-sensitive and must be fetched afresh at ingestion; do not reuse search-index dates as a current live status.


## Municipalities and Aqaba authorities — additional source review (2026-12-20)

### Aqaba Special Economic Zone Authority (ASEZA)
- Official Arabic current-tenders page: https://www.aseza.jo/Ar/Modules/Tenders
- The official page exposes a current-tenders section, a separate expired-tenders route, filters, and a link to the authority's tender automation platform.
- The captured page includes mixed record types: invitations, amendments/addenda, preliminary financial-opening results, technical evaluation results and preliminary awards. The parser must classify these separately; do not display results or addenda as new open opportunities.
- Example invitation shown in the captured listing: supplies tender 144/2026, dated 2026-12-01 to 2026-12-22. Its status must be refreshed from the official detail page at ingestion time.
- Official automation-platform guide page: https://aseza.jo/AR/Pages/منصة_أتمتة_عطاءات_السلطة?View=8469 . It provides user guidance for login, registration and purchasing tender copies. Do not assume the portal's underlying data is open or scrape behind authentication.
- Official department page identifies a Directorate of Engineering Bids and a Tender Department: https://aseza.jo/AR/Pages/مديرية_العطاءات_الهندسية
- Status: official listing and organizational responsibility confirmed; dynamic pagination/detail retrieval, automated runner access and reuse permission not tested. Research-only.

### Aqaba Development Corporation (ADC) — separate procuring entity
- Official procurement portal: https://www.adc.jo/procurement-tenders?lang=en
- The portal describes a supplier/contractor opportunity platform and exposes tender cards with reference number, category, published date and deadline. Indexed snapshots show 20 open procurement opportunities in the portal header; individual page snapshots also show older 2026 notices, so do not treat the header count or stale card status as live without a fresh retrieval.
- Pagination snapshots expose separate records such as tender 24/A/2026 and pre-announcement/award-result notices. Classify invitation, pre-announcement, amendment and award/result separately.
- ADC is ASEZA's development arm, not the same buyer as ASEZA; keep separate publisher/entity IDs and do not merge their notices.
- Status: official procurement portal confirmed; live status, pagination completeness, machine access and reuse terms remain untested. Research-only.

### Greater Irbid Municipality
- Official tenders and bids category page: https://irbid.gov.jo/?page_id=7050
- Official tenders page: https://irbid.gov.jo/?page_id=9263 . The indexed page shows procurement-style posts (e.g. galvanized sheet and traffic-record books) dated 2025-10-12; category archive https://irbid.gov.jo/?cat=75 shows older tender/auction posts from 2024.
- Official announcements page: https://irbid.gov.jo/?page_id=6998 includes a structured tender invitation format with tender number, title, bid security, document price, sale deadline, submission deadline and opening date; it also states that tender documents are obtained from the municipality's Tenders Department for a fee and may require commercial registration/authorization.
- Municipality's own public material identifies a Tenders Department. The public pages contain historic and potentially repeated content; a fresh current opportunity was not confirmed in this search snapshot.
- Status: official tender/announcement pages confirmed; currentness, pagination, direct detail consistency, automation and republication permission untested. Research-only. Preserve document fees and bidder requirements when explicitly shown.

### Greater Madaba Municipality
- Official municipal engineering directorate page: https://madaba.gov.jo/مديريّات-البلديّة/مديريّة-الأشغال-والخدمات-الهندسيّة/
- It identifies a dedicated Tender Section within the Engineering and Works Services Directorate. This confirms procurement responsibility, but not a public tender-list feed.
- A Petra news item dated 2026-08-18 reported that the municipality issued a stormwater tender; this is secondary reporting, not the municipality's own procurement listing: https://petra.gov.jo/ag/ang/index.php/en/news/madaba-tenders-jd1-million-water-drainage-project
- Status: official municipal department confirmed; no dedicated official public listing/feed verified. Do not ingest the Petra story as a primary municipal tender record. Continue searching for official listing or JONEPS canonical record.

### Other municipality checks
- No verified official tender-list URL for Zarqa Municipality was established in this pass. Do not invent a path or onboard a generic municipality homepage as a feed.
- JONEPS remains the central discovery/cross-check channel for municipal buyers where an exact buyer and tender reference are shown.

### Implementation and legal cautions
- Treat ASEZA, ADC, Greater Irbid Municipality and Greater Madaba Municipality as separate entities.
- Distinguish tender invitations from addenda/extensions, opening results, technical evaluation, preliminary awards, auctions and archived notices.
- Do not infer a current open status from search-index snapshots or a page header count; refresh the exact detail page and its dates/status at ingestion.
- No importer was enabled and no tender data was added to the live application. This inventory update is documentation only on the research branch.


## Further Jordan municipality, university and development-program sources (2026-12-20)

### Zarqa Works Directorate — Ministry of Public Works and Housing
- Official dedicated listing: https://mpwh.gov.jo/AR/List/عطاءات_مديرية_اشغال_الزرقاء
- The official page snapshot exposes 26 pages and records with tender name, reference number, type and detail link. Examples include maintenance tenders ش ز-1-2027 and ش ز-2-2027, an explicit cancellation notice for ش ز-1-2027, and older 2026 notices.
- Detail route example: https://mpwh.gov.jo/AR/ListDetails/عطاءات_مديرية_اشغال_الزرقاء/4089/12133
- This is the Zarqa Works Directorate under the Ministry of Public Works, not Zarqa Municipality. Keep buyer/publisher identity distinct. The page mixes invitations and cancellation decisions; cancellation must update the original record only when an exact reference matches.
- Status: official listing and detail route confirmed; current live pagination, automated access and reuse permission untested. Research-only.

### Tafila Technical University (TTU)
- Official Supplies and Procurement Directorate: https://www.ttu.edu.jo/en/uni-departments/supplies-and-procurement-directorate/
- The official page lists procurement/tender announcements, including works tenders, requests for quotations, insurance management, and separate sale/rental announcements.
- Example titles in the indexed snapshot include works tender 1/ش/2026, request for quotations 20/2026 and 19/2026, and an olive-sale notice. The examples are dated October/September 2026 and must be checked for current status before display.
- Classification: procurement invitation, RFQ, sale and lease are separate record types. Official page confirmed; pagination, detail attachments, automated retrieval and reuse terms untested. Research-only.

### Hashemite University
- Official tender announcements portal: https://hu.edu.jo/en/tenders_anno.aspx?t=0
- The page explicitly separates tenders, sub-tender announcements, central tender announcements, and separate archives for each category.
- This is a stronger verified listing entry point than a generic purchasing-department description. The page's underlying announcement links, current records, pagination and attachments still need individual inspection and runner testing.
- Status: official tender portal confirmed; current records and automated retrieval untested. Research-only.

### Al-Balqa Applied University (BAU)
- Official procurement announcement example: https://www.bau.edu.jo/News/NewsDetail.aspx?newsSourceType=1&news_id=17976
- The official university news item is titled “إعلان طرح عطاءات صادر عن جامعة البلقاء التطبيقية” and includes attachments. It confirms a direct tender-announcement channel on the university domain.
- Status: official announcement/detail confirmed; a stable dedicated tender-list feed and pagination not yet identified. Do not treat the general news page as a complete feed until the archive/filter path is verified. Research-only.

### Millennium Challenge Account — Jordan (MCA-Jordan)
- Official procurement landing page: https://mca-jordan.gov.jo/
- The official site navigation exposes separate “Tenders Announcements” and “Awarded Contracts” sections.
- Awarded contracts page: https://mca-jordan.gov.jo/page/Default.aspx?page=Awarded_Contracts . The captured table contains historic contract awards, procurement IDs, tender numbers, winning bidders, duration and prices.
- MCA-Jordan is a project/program procurement publisher, not a Jordanian ministry or municipality. Keep it in a separate publisher category, and do not import its awarded-contract archive as open tenders.
- Status: official procurement navigation and award-results page confirmed; current tender-announcement listing and reuse terms require separate inspection. Research-only.

### Yarmouk University — portal status clarification
- Official tender portal: https://tendering.yu.edu.jo/Tendering/
- Current indexed page says there are no current tenders and explains that online specifications are for viewing only; the purchased copy from the university's Supplies and Procurement Department is authoritative. It also describes document fees and bid security requirements.
- Treat the empty page as a valid zero-result snapshot. Do not create placeholder records or imply the tender documents are free.
- Status: official portal confirmed; automated retrieval and terms for republication untested.

### Classification and identity controls
- Zarqa Works Directorate is not Zarqa Municipality; keep separate entity records.
- University portals may split central tenders, sub-tenders, RFQs, auctions/sales, leases, archives and awards. Preserve the portal's original category.
- MCA-Jordan award records are completed contract outcomes, not current tender opportunities.
- No scraper/importer was enabled and no tender records were added to the live application. This update is documentation-only on feature/jordan-joneps-source.


## Additional Jordan authorities and PPP procurement channels (2026-12-20)

### Public-Private Partnership Unit (PPPU), Ministry of Investment
- Official tender section is linked from the unit's navigation as “Tenders”: https://www.pppu.gov.jo/En/ArchivedTendersDetails/Ministry_of_Investment_Announces_the_Tender_for_the_NonRevenue_Water_NRW_Reduction_Project_%E2%80%93_PerformanceBased_Contract_PBC
- Official detail example: the Ministry of Investment / PPPU invited qualifications for the Non-Revenue Water Reduction Project in cooperation with the Water Authority of Jordan and Miyahuna Company. The page identifies the RFQ process, the intended contracting authority, the two-stage qualification/proposal process, document-request email and a historical deadline of 2026-04-23.
- Another PPPU announcement for Al-Mujib pumped-hydroelectric storage describes RFQ/RFP stages, paid qualification documents and a submission deadline of 2027-01-18. This is a live-looking opportunity in the captured search result; refresh the official page and deadline before display.
- Classification: RFQ/PPP concession/project procurement, not a conventional goods/works tender. Preserve the project company/contracting authority, qualification stage, paid-document requirements and deadlines. Do not duplicate the same project under Ministry of Investment, WAJ and Miyahuna without exact identifiers.
- Status: official tender-detail pages and PPP procurement process confirmed; a stable complete listing endpoint, automated retrieval, pagination and reuse permission remain untested. Research-only.
- Evidence URLs: https://www.pppu.gov.jo/En/NewsDetails/Request_for_Qualification_RFQ_Announcement and https://www.pppu.gov.jo/En/ArchivedTendersDetails/Ministry_of_Investment_Announces_the_Tender_for_the_NonRevenue_Water_NRW_Reduction_Project_%E2%80%93_PerformanceBased_Contract_PBC

### JONEPS — additional structured procurement pathways
- Main public invitation list: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- Public prequalification invitations list: https://www.joneps.gov.jo/ep/invt/selectListPQAL.do?menuId=EP03000000
- The JONEPS interface exposes separate navigation for annual procurement plans, prequalification invitations, tender invitations and expressions of interest. Do not restrict TenderHub's JONEPS coverage to ordinary tender invitations only.
- A current indexed snapshot includes buyers such as the Civil Aviation Regulatory Commission, municipalities, University of Jordan and Government Procurement Department, with reference numbers, buyer, category, publication and closing dates. Another snapshot shows the Jordan Electric Power Company and Jordan Valley Authority as buyers.
- Status: public list and prequalification page confirmed from official JONEPS pages; expression-of-interest route and annual plans require separate inspection of their list pages and data fields. Machine access from the GitHub runner remains constrained/unverified as recorded above.
- Deduplication: JONEPS reference is canonical when explicitly present. Treat a publisher's separate notice as a linked representation only after exact reference matching.

### Water Authority of Jordan (WAJ) and Jordan Valley Authority (JVA) — issuer identity
- Ministry of Water and Irrigation's official tender listing includes notices attributed to the Ministry, WAJ and JVA, but those are distinct buying/implementing entities and should retain separate buyer IDs.
- Official tender documents identify WAJ Tender Department and JVA as procurement actors; a notice can name WAJ as procuring entity while a utility/company (e.g. Yarmouk Water Company) is the end beneficiary.
- Example official MWI-hosted PDF for a Yarmouk Water Company spare-parts procurement identifies WAJ as procuring entity, has a KfW-funded procurement reference, and states that documents were paid for in the historical 2026 process. Do not infer that the utility itself issued the tender.
- Status: official document evidence confirms distinct issuer/beneficiary roles; a separate stable WAJ/JVA listing feed beyond the MWI page has not been verified. Research-only.

### Government Procurement Department (GPD) — strict archive distinction
- Official English page: https://www.gpd.gov.jo/Default/EN/
- The page explicitly says its displayed bid information represents previous/archived bids and directs users to JONEPS for current bid information.
- It also has medicine/supplies tender-administration pages, opening minutes, referrals and annual purchase plans. These may be useful for historical outcomes and procurement planning, but must not be treated as a current open-tender feed without a separately verified live invitation.
- Status: archive/administrative pages confirmed; JONEPS remains the primary current invitation route. Do not ingest archived GPD records as open opportunities.

### New source-handling rules
- Add RFQs, expressions of interest, prequalification, PPP concessions and annual procurement plans as separate opportunity/notice types, not as ordinary tender invitations.
- Track publisher, buying entity, implementing agency and end beneficiary as separate fields where the source distinguishes them.
- Keep historic awards, opening minutes, cancellations, extensions and archived bids out of the open-opportunity feed unless linked as status updates to an exact matching tender.
- No source in this section has been enabled in production. This is documentation-only on feature/jordan-joneps-source; no tender records imported, no merge, and no Pages deployment.


## Electricity and water utility companies — source audit (2026-12-20)

### National Electric Power Company (NEPCO)
- Official Arabic tender list: https://www.nepco.com.jo/tenders.aspx
- Official English tender list: https://www.nepco.com.jo/en/Tenders.aspx
- Listing and detail pages expose bidding number, title, first-time/re-tender indicator, closing date, document price, detailed instructions and attachments. Some notices explicitly state they are published through JONEPS and include the exact JONEPS reference.
- A fresh official listing snapshot on 2026-12-20 includes bidding 72/2026 closing 2026-12-20, 83/2026 closing 2026-12-28 (JONEPS 2026005108), 82/2026 closing 2027-01-31 (JONEPS 2026005180), and 60/2026 closing 2027-02-01. These are a dated research snapshot, not a guarantee they remain open at display time; recheck deadline/status on every refresh.
- Status: official list and detail pages confirmed; separate GitHub Actions retrieval was previously successful (see NEPCO probe record above). Preserve JONEPS cross-reference and do not duplicate matching notices.

### Jordan Electric Power Company (JEPCO)
- Official Arabic tender invitation page: https://www.jepco.com.jo/ar/Home/Tender-Invitation
- Official company homepage links to “عرض المناقصات الحالية” and says it provides current tenders and electronic copies of terms/specifications: https://www.jepco.com.jo/ar
- Search-indexed detail on the invitation page is historical (example JEP 70/2021, deadline 2022-01-19), so the page's existence is confirmed but current live content and pagination are not. Do not present the old example as an open opportunity.
- Status: official tender channel identified; fresh tender records, automated retrieval, pagination, attachments and reuse permission remain untested.

### Electricity Distribution Company (EDCO)
- Official tender portal referenced in a published tender notice: https://edco.jo/BidsPages/BidsAndTender
- A published notice also points applicants to the company's registration portal to obtain tender specifications and pay document fees. This indicates that some procurement steps may require registration/login; do not bypass access controls.
- Important ownership correction: EDCO is not currently a government-owned SOE. The available corporate ownership history says KEC acquired 100% of EDCO in 2008. Keep EDCO in a broader utility procurement-source category, not in the government-owned companies category.
- Status: portal URL identified from a tender notice; current public listing content and unauthenticated automated retrieval are not verified. A third-party tender mirror is not a substitute for the official EDCO source.

### Water utility buyer identities and source coverage
- The Ministry of Water and Irrigation's National Water Strategy identifies three regional service companies: Aqaba Water Company (south), Jordan Water Company / Miyahuna (central), and Yarmouk Water Company (north); WAJ retains ownership of national water/wastewater infrastructure. Keep MWI, WAJ, JVA and each operating company as distinct issuer/buyer IDs where the notice identifies them.
- Official company domains identified in a sector directory:
  - Miyahuna: https://www.miyahuna.com.jo/
  - Aqaba Water: https://aw.jo/web/
  - Yarmouk Water: http://www.yw.com.jo/EN/
- A World Bank procurement notice identifies Miyahuna as the buyer for a water-network works procurement, and official MWI-hosted notices document WAJ RFIs/EOIs and direct users to the MWI tender page. These confirm procurement activity and issuer roles, but do not establish a stable public tender-list endpoint on each water company's own website.
- Status: company identities and official domains identified; separate live tender feeds on Miyahuna, Aqaba Water and Yarmouk Water are not yet verified. Do not scrape login-only pages or treat donor portals as the original issuer. For donor-funded projects, retain both the borrower/buyer and donor publication channel, with original notice URL.

### Classification / implementation decisions
- Keep NEPCO and JEPCO separate: national transmission/wholesale buyer vs regional electricity distributor.
- Keep EDCO out of the state-owned-enterprise subset; it can still be indexed as a utility publisher if its official public notices are accessible.
- Do not assume all water utility procurements appear on the MWI listing. Add a company-specific feed only after a public official listing is verified.
- Treat login/registration/document-purchase steps as application requirements, not as permission for TenderHub to access private portal data.
- No new source in this section has been enabled in production. This update is research documentation only on feature/jordan-joneps-source; no merge, tender import or Pages deployment.


## Transport, ports and airport procurement-source audit (2026-12-20)

### Aqaba Development Corporation (ADC)
- Official procurement portal: https://www.adc.jo/procurement-tenders
- Individual detail pages expose status, reference number, category, publication date, deadline and tender instructions. The portal separates invitations from technical-bid results and other procurement announcements; ingest each notice type distinctly.
- Example detail pages identified in the current research snapshot:
  - Tender 100/A/2026, access-road works for the new Aqaba port: https://adc.jo/procurement-tenders/tender-no-100a2026
  - Tender 90/A/2026, marine works for the new oil terminal: https://adc.jo/procurement-tenders/tender-no-90a2026
- Snapshot caution: one page's status label says “Open for Bidding” while its deadline may already have passed by the time the user sees it. Derive display status from a fresh source check and deadline, and flag conflicting status/date rather than trusting a stale badge.
- Status: official listing and detail records confirmed; previous source inventory notes its pagination/listing. Automated runner extraction and legal reuse terms remain unverified.

### Jordan Maritime Commission (JMC)
- Official website: https://www.jma.gov.jo/en/
- The homepage provides a direct “Tenders” link but its current official notices panel states that no notices are currently available.
- JMC is a maritime regulator, not itself the port operator. Keep regulator and operating companies as distinct publisher/buyer entities.
- Status: official tender navigation confirmed; current notice feed empty in the captured page. The exact tender-list target and automated retrieval are not yet verified.

### Aqaba Company for Ports Operation and Management (ACPO)
- Official company website: https://www.acpom.com.jo/Default/EN
- Homepage includes a “Tenders” link. ADC's official partnerships page describes ACPO as the successor entity responsible for managing/operating Aqaba port assets under a management agreement.
- Status: official tender navigation and operator role confirmed; tender destination, current public notices, pagination and automated retrieval remain unverified. Do not infer tenders from the homepage link alone.

### Jordan Industrial Ports Company (JIPC)
- Official company domain identified: https://www.jipc-jo.com/
- A Jordan Maritime Commission compliance document identifies JIPC as the operator of the Industrial Port facility in Aqaba. This confirms an operator role, not a tender feed.
- Status: no official public tender-list page verified yet. Do not add as an active source until a direct procurement page or notice is found.

### Aqaba Container Terminal (ACT)
- ADC's official port/partnership material identifies Aqaba Container Terminal Company as the developer, manager and operator of the container terminal.
- Status: operating role identified, but a direct official public tender listing was not verified in this pass. Keep as a source-discovery lead only.

### Jordan Airports Company (JAC)
- The company's mandate includes managing/operating airports and airport infrastructure; an official company annual report identifies it as the Government of Jordan's investment arm for airport management.
- A historical company announcement for tenders 2/2/2/2025 and 2/2/3/2025 was found on its social channel, but no current official tender listing page was verified.
- Status: historical procurement activity confirmed; social reposts and historical notices are not a reliable current feed. Require an official company-hosted notice or confirmed official procurement page before enabling ingestion.

### Bus Rapid Transit (BRT) — PPPU / Ministry of Investment
- Official Ministry of Investment announcement confirms a prequalification process for the Bus Rapid Transit Bus Operator Project — Phase One and explicitly states that the prequalification list is not a contract award; shortlisted applicants are to be invited to the RFP stage.
- Official announcement: https://www.moin.gov.jo/En/NewsDetails/Announcement_of_the_Prequalified_Applicants_List
- Classification: PPP / bus-operator concession, with RFQ then RFP stages. Keep prequalification result separate from tender invitation and award.
- Status: official project announcement confirmed; it is not a direct recurring procurement feed for the Ministry of Transport or a bus operator.

### Source identity and implementation rules
- ADC, JMC, ACPO, JIPC, ACT and JAC are distinct entities; do not collapse the port regulator, asset owner/developer, terminal operators and airport operator into one “Jordan Ports” or “Transport Ministry” publisher.
- ADC's tender portal can include projects for port infrastructure and oil-terminal works; retain ADC as publisher and separately record the project/beneficiary/operator when explicitly stated.
- Do not treat social-media announcements as an authoritative recurring feed unless the organization itself confirms that channel as its official publication route and the notice is traceable to an official source.
- No source in this section has been enabled in production. This update is research documentation only on feature/jordan-joneps-source; no merge, tender import or Pages deployment.


## Telecom operators and independent ICT authorities — source audit (2026-12-20)

### Telecommunications Regulatory Commission (TRC)
- Official commission profile confirms it is an independent governmental regulator for telecommunications, IT and postal services: https://www.trc.gov.jo/EN/Pages/About_the_Commission
- Official current-licensees directory identifies licensed operators including Zain, Orange Jordan, Umniah and Jordan Telecommunications Company / Jordan Telecom Group: https://trc.gov.jo/EN/List/Current_Licensees
- TRC's official tender-document directory contains an RFP for the Mobile Number Portability Clearinghouse. The document specifies a response deadline of 2026-07-05, so it is historical by the date of this audit and must not be displayed as open.
- Status: government buyer/regulator and official tender-document path confirmed; no stable public live tender-list page or feed/pagination endpoint verified. Search-indexed PDFs can be historical. Monitor only after identifying an official listing page and current status.
- Evidence: https://trc.gov.jo/EBV4.0/Root_Storage/AR/EB_Tenders/MNP_RFP_after_resolving_all_MNOs_comments_after_inserting_dates_21052026_CLEAN.pdf

### Zain Jordan
- Official supplier registration portal: https://www.jo.zain.com/english/Pages/ProspectiveSupplier.aspx
- The page invites prospective suppliers to submit company profiles into Zain's supplier database and explicitly says registration is not approval and does not itself create a procurement relationship.
- Classification: supplier onboarding / vendor registration, not a public tender listing. Do not ingest the registration form as an opportunity and do not automate submissions.
- Status: official supplier portal confirmed; public tender feed not verified.

### Orange Jordan
- Official corporate website and investor-relations page identify the company and its sourcing/supply-chain function, but this audit did not verify a public procurement tender list or public supplier registration portal.
- Official investor-relations page: https://orange.jo/en/corporate/investors-relations
- Status: no verified public tender feed. Keep as a discovery lead only; do not use third-party tender mirrors as authoritative source.

### Umniah
- TRC's official licensee directory confirms Umniah Mobile Company as a licensed operator. This audit did not verify an official public tender-list page or supplier portal for Umniah.
- Status: operator identity confirmed, procurement source not verified. Discovery lead only.

### Jordan Telecom Group
- TRC's licensee directory identifies Jordan Telecommunications Company and lists the Jordan Telecom Group website. This confirms the regulated entity but not a tender feed.
- Status: no official public tender list verified in this pass. Discovery lead only.

### Jordan Enterprise Development Corporation (JEDCO)
- Official JEDCO profile states it is a government independent corporation supporting private-sector/SME development: https://www.jedco.gov.jo/EN/Pages/About_JEDCO
- Official news page includes procurement-related announcements, including a Procurement Specialist vacancy for a donor-funded program. This is a recruitment notice, not a procurement tender; do not classify jobs as opportunities to bid.
- JEDCO launched SMEHub with government partners in December 2026 according to Petra's report. Treat SMEHub as a business-support / government-contract access platform lead, not a confirmed tender feed until its public opportunity data and official operator documentation are inspected.
- Status: government corporation and procurement-related news confirmed; a public recurring tender listing was not verified. Research lead only.
- Evidence: https://www.jedco.gov.jo/EN/Modules/News and https://www.jedco.gov.jo/EN/Pages/About_JEDCO

### Data classification rules
- Separate public-sector buyer entities (e.g. TRC, JEDCO) from privately operated telecom licensees (Zain, Orange, Umniah, Jordan Telecom Group).
- Supplier registration portals are vendor onboarding tools, not tender feeds. Preserve their URL only as a supplier-registration reference, not as a bid opportunity.
- Recruitment for procurement staff, corporate news, regulatory consultations and historical RFP PDFs must not be mixed into open tenders.
- Only ingest telecom-company procurement opportunities when an official public notice/listing is verified and its current status/deadline can be checked without login or access-control bypass.
- No source in this section has been enabled in production. Documentation only on feature/jordan-joneps-source; no tender import, merge or Pages deployment.


## Public health, medicines and medical-device procurement audit (2026-12-20)

### Jordan Food and Drug Administration (JFDA)
- Official current-tenders listing: https://www.jfda.jo/AR/Modules/Tenders
- Official procurement unit page: https://www.jfda.jo/Ar/Pages/وحدة_العطاءات_والمشتريات
- Official detail pages expose notice title, buyer, procurement/tender number where assigned, goods/services description, document price, deadline, bid-opening time, requirements and sometimes attachments. The list separates current tenders from ended tenders.
- Examples in the indexed snapshot include tender 37-2026 (Dell Storage + VMware maintenance) and tender 36-2026 (supply and installation of split air conditioners); both have historical November 2026 deadlines and must be treated as closed, not current.
- The JFDA also publishes direct-purchase quotation requests, which may have no conventional tender number. Preserve notice type and any “no number” value; do not fabricate a tender ID.
- Status: official listing, procurement unit and detail structure confirmed. The list's dynamic loading, pagination and GitHub-runner retrieval are not tested. No production ingestion.

### Government Procurement Department (GPD) — centralized medicine and medical-supply procurement
- Official department homepage: https://www.gpd.gov.jo/Default/EN/
- The department describes its mandate as unified procurement of medicines and medical supplies for the public health sector, including the Ministry of Health, Royal Medical Services and Jordan's university hospitals/other approved participants.
- Its navigation exposes Medicines Tenders and Supplies Tenders, with advertisements, opening minutes, referrals, archives and live-broadcast pages. The live-broadcast bidders/participants portals explicitly require username and password.
- Important distinction: the department's generic “Tenders” section says its displayed bid information is previous/archived and directs users to JONEPS for current bids. Do not confuse archived bid records, opening minutes, referrals or login-only bidder portals with a public live opportunity feed.
- Official law page describes the joint procurement scope and participating public bodies: https://www.gpd.gov.jo/EN/Pages/Laws__
- Status: official mandate, navigation and access restrictions confirmed; public live medicines/supplies list endpoints, machine-readable data and unauthenticated runner access still need separate tests. Research-only.

### Ministry of Health (MoH)
- Official tender landing page previously identified: https://moh.gov.jo/ar/modules/tenders
- MoH procurement includes medicines, vaccines, consumables, hospital maintenance and medical equipment. Some purchases are centralized through GPD/JONEPS; retain the named procuring entity from each actual notice rather than automatically attributing all health tenders to MoH.
- The ministry's annual statistical report identifies dedicated procurement/supply directorates and a special-tenders unit, but this does not establish a separate public feed for each hospital or directorate.
- Status: official ministry and tender page confirmed in prior source inventory; current list contents and automated retrieval are not verified in this audit.

### Royal Medical Services (RMS), University Hospitals and King Hussein Cancer Center
- The GPD's official mandate identifies Royal Medical Services and official university hospitals among public-sector participants in joint medicine/supplies procurement. A separate historical US Commercial Service guide says the Royal Medical Services and University of Jordan Hospital also issue some of their own tenders; treat this as a discovery lead, not current proof of an active feed.
- University of Jordan Hospital's tender PDF endpoint and independent buyer identity are already documented in the earlier hospital section of this file.
- King Hussein Cancer Center is a distinct institution; this pass did not verify an official public procurement/tender listing. Do not treat its contact pages or third-party tender listings as a tender source.
- Status: separate-buyer candidates retained for discovery; no new live feed verified for RMS or KHCC in this pass.

### Data rules for health procurement
- Model joint framework/central medicine procurement separately from direct hospital procurement and from regulator (JFDA) procurement.
- Separate tender invitation, direct-purchase request for quotations, prequalification, opening minutes, referral/award, cancellation and archive.
- A tender can concern medicine or medical equipment without being issued by JFDA; JFDA is a regulator and also a buyer for its own institutional needs. Use the issuer printed on each notice.
- Do not crawl username/password portals or infer private bidder access. Public notices may link to paid or restricted bidding documents; preserve those application requirements without attempting to access them.
- No source in this section has been enabled in production. Documentation only on feature/jordan-joneps-source; no tender import, merge or Pages deployment.


## Financial, tax, customs and social-security institutions — source audit (2026-12-20)

### Central Bank of Jordan (CBJ)
- Official tender listing: https://www.cbj.gov.jo/EN/List/Tenders
- The public listing exposes downloadable tender documents and distinguishes “bids under consideration”, “joint assigned bids” and “joint tenders”. These are different lifecycle states; do not show assigned bids as open opportunities.
- Current indexed listing includes downloadable files but the captured page does not expose a clear structured table of tender numbers/deadlines in text.
- Status: official tender page and document categories confirmed; document parsing, current open/closed status, pagination and GitHub-runner access remain untested. Research-only.

### Income and Sales Tax Department (ISTD)
- Official tenders page: https://www.istd.gov.jo/EN/List/Tenders
- The page lists procurement notices such as buffet/food services, photocopying services and Oracle software license renewal, with downloadable files.
- The indexed snapshot does not provide reliable current closing dates in extracted text. Parse dates from the original official attachments only after validating the document and page; never infer an open status from the listing title.
- Status: official page and downloadable notices confirmed; dynamic pagination, date extraction and automated retrieval remain untested. Research-only.

### Social Security Investment Fund (SSIF)
- Official website: https://www.ssif.gov.jo/Default/en
- The fund launched a portal for submitting applications to lease certain properties/land owned by Social Security. This is a property-leasing opportunity/application channel, not automatically a procurement tender.
- Open Government Data portal has an SSIF annual procurement plan dataset for 2024 under the Open Jordanian License: https://opendata.gov.jo/en/dataset/metadata/ssif-annual-procurement-plan-2024-2928-2024
- The 2024 plan is historical planning data, not current tender invitations. Retain it under “procurement plans” with its year and license metadata.
- Status: official fund site, property application portal announcement and open-data procurement-plan record confirmed; no recurring live tender feed verified.

### Social Security Corporation (SSC)
- SSC and SSIF must be separate organizational identities: the Corporation administers social security, while the Fund manages investments. Procurement-plan records for SSIF must not be attributed to SSC automatically.
- An older official ICT-service annex lists SSC among entities using procurement-related SMS notifications, but this is not proof of a current tender feed or current alert subscription.
- Status: distinct entities confirmed; current public SSC tender listing not verified in this pass.

### Jordan Customs Department
- Official website: https://www.customs.gov.jo/
- Customs appears as a public buyer/entity in historical official e-procurement integration documentation, but this pass did not verify a current official tender-list page on its own domain.
- Status: entity discovery lead only; do not create a source adapter until a current official procurement page or JONEPS buyer record is verified.

### Companies Control Department (CCD)
- Official website: https://ccd.gov.jo/
- CCD appears in an older official government e-services/procurement integration list, but this is not a current tender notice or evidence of an active procurement feed.
- Status: discovery lead only; JONEPS buyer search and official current tender page still need confirmation.

### Institutional distinctions and data rules
- CBJ and ISTD are direct public-sector buyer sources with official tender pages; validate each attached document for number, deadline, scope and status.
- SSIF property leasing, procurement plans and actual procurement invitations are three separate opportunity types.
- SSC and SSIF are distinct legal/operational entities; do not merge their publisher IDs.
- Customs and CCD remain candidate buyers until a current official listing or JONEPS record is verified.
- Historical ICT annexes, old plans and archived bid files are source-discovery evidence, not live opportunities.
- No source in this section has been enabled in production. Documentation only on feature/jordan-joneps-source; no tender import, merge or Pages deployment.


## Additional public institutions and national procurement coverage (2026-12-20)

### Audit Bureau (ديوان المحاسبة)
- Official website: https://www.ab.gov.jo/Default/EN/
- Its mandate covers ministries, departments, public institutions, independent official entities, municipal boards and companies in which government owns 50% or more.
- The Bureau is a supreme audit institution, not a normal procuring entity or tender publisher. Do not ingest audit reports, audit findings or its own institutional notices as procurement opportunities.
- Status: official mandate confirmed; no tender feed is claimed.

### General Budget Department (دائرة الموازنة العامة)
- Official 2026 General Budget Law institutional directory: https://gbd.gov.jo/en/releases/law-min
- The directory is a valuable authoritative buyer/entity registry. It lists, among others, Land Transport Regulatory Commission, Civil Aviation Regulatory Commission, Jordan Maritime Commission, Housing and Urban Development Corporation, Jordan Hejaz Railways, Jordan Airports Company, Jordan Atomic Energy Commission, Energy and Minerals Regulatory Commission, Jordan Co-operative Corporation, Water Authority, NEPCO, Miyahuna, Aqaba Water, Samra Electric Power Company, Yarmouk Water Company, High Health Council, Jordan Medical Council, JFDA, Prince Hamza Hospital, National Aid Fund and other public entities.
- Classification: budget directory and organization registry, not a tender feed. Use it to build/validate publisher and buyer identities and sector groupings; do not create tender records from budget entries.
- Status: official 2026 directory confirmed; no procurement listing is implied.

### Procurement system coverage — important legal/operational note
- WTO's Jordan trade-policy review describes Government Procurement Regulation No. 8 of 2022, the division of responsibility between GTD (works/engineering services) and GPD (goods/consultancy services), and JONEPS as the electronic publication system for invitations, evaluations where applicable and awards: https://www.wto.org/english/tratop_e/tpr_e/s446_e.pdf
- IMF's 2026 Jordan review states that since 2025 government entities have been mandated by Cabinet circular to use JONEPS, with rollout expanding toward full coverage by 2027: https://www.elibrary.imf.org/abstract/journals/002/2026/146/article-A001-en.xml
- Implementation decision: JONEPS should be the first discovery/checking layer for public-sector procurement. A ministry or institution website is a supplementary official source, especially for documents/annexes or notices not readily exposed in JONEPS. Still retain the original issuer and source URL.
- Do not interpret broad legal coverage as proof that every entity has a live public listing or that all records are accessible to an unauthenticated crawler. Verify per entity and per notice.

### UNICEF Jordan — international organization publisher (separate from government)
- Official supply/procurement page: https://www.unicef.org/jordan/supply-and-procurement
- The official page currently lists multiple 2026 requests for proposals for local transportation, courier services, office furniture, WASH evaluation, team-building and rehabilitation/upgrade services.
- Classification: international organization procurement, not a Jordanian government tender. Maintain a separate publisher type and apply UNICEF-specific submission/eligibility terms and deadlines.
- Status: official live procurement page confirmed in current search snapshot; each notice deadline and attachments must be rechecked on the detail page before surfacing as open.

### Source taxonomy rules
- Separate procuring entities, regulatory/audit bodies, budget registries, international organizations and procurement platforms.
- Use the General Budget Department's official entity directory as a cross-check for public buyer identity, not as a source of opportunities.
- Prioritize JONEPS discovery for public entities, then cross-link official entity notices only by exact tender reference or manual review.
- No source in this section has been enabled in production. Documentation only on feature/jordan-joneps-source; no tender import, merge or Pages deployment.


## Follow-up verification — JONEPS buyer coverage and entity discovery (2026-12-20)

### JONEPS current invitation list — live discovery checkpoint
- Official invitation-list page: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=0000000000&subMenuId=EP03020000&upperMenuId=EP03000000
- Current search snapshot displayed invitations dated 2026-12-09, including New Rahab Municipality, Ministry of Health and the University of Jordan Hospital/University of Jordan procurement.
- Example references in that snapshot: 2026005156-00 (New Rahab Municipality), 2026005084-00 (Ministry of Health), 2026005120-00 (University of Jordan hospital requirement).
- Treat these only as discovery examples from the captured page, not a guaranteed current/open status at ingestion time. Always re-fetch the invitation detail and deadline immediately before display.
- JONEPS prequalification/EOI page: https://www.joneps.gov.jo/ep/invt/selectListPQAL.do?menuId=EP03000000. It exposes separate lists for prequalification and expressions of interest; these must not be mislabeled as ordinary tender invitations.

### German Jordanian University (الجامعة الألمانية الأردنية)
- Official notice PDF discovered: https://www.gju.edu.jo/sites/default/files/tenders/ln_ltrh.pdf
- The notice explicitly identifies the German Jordanian University as a public university and says its tenders are issued through JONEPS. The notice carries a JONEPS invitation reference and directs bidders to obtain documents and submit through the electronic system.
- Classification: government university / buying entity. JONEPS remains the canonical opportunity source; the university PDF is an official supplementary notice/document source.
- Do not ingest the indexed example as an open opportunity: its stated document-purchase and submission dates are in October/November 2026 and must be rechecked against JONEPS for status and amendments.
- Status: official source and procurement-channel relationship confirmed; no independent recurring feed or automated fetch test established.

### Official government entity directory — additional buyer leads
- Official directory: https://gbd.gov.jo/en/government-websites/
- It lists public entities including Free Zones Corporation, General Supplies Department, Civil Service Consumer Corporation, Jordan Enterprise Development Corporation (JEDCO), Jordan Industrial Estates Company, Jordan Standards and Metrology Organization, Jordan Food and Drug Administration, Jordan Post, Jordan Radio and Television Corporation, Jordan Securities Commission, Jordan Customs and others.
- This is an entity directory, not a tender feed. Use it to expand the buyer registry and then verify each entity against JONEPS and its own official procurement pages.
- Search performed for Jordan Post, Free Zones Corporation, Jordan Industrial Estates Company, Jordan Standards and Metrology Organization and Civil Service Consumer Corporation did not establish a current official public tender listing for those entities. Keep them as buyer-discovery leads only; do not invent source URLs or adapters.

### Government Procurement Department (GPD) archive distinction
- Official page: https://www.gpd.gov.jo/Default/EN/
- The department explicitly states that its general tenders information represents previous/archived bids and directs users to JONEPS for current bid information. It separately exposes medicines and supplies sections, including opening minutes, referrals and archived tenders.
- Classification: archive and supplementary lifecycle-document publisher, not the primary current invitation feed. Do not mark archived entries as open.

### Aqaba Development Corporation (ADC) status-quality warning
- Official portal: https://www.adc.jo/procurement-tenders?lang=en
- The portal mixes invitations with lifecycle announcements (including pre-audit financial offer results) in the same results area. Some cards may display an "Open for Bidding" badge while their dates are already past in the captured page.
- Implementation: status must be derived from notice type, explicit deadline, amendments/cancellation and latest detail—not from a badge alone. Keep invitations, opening results, evaluation results and awards as distinct event types.
- Status: official portal confirmed; no automated runner test or production import claimed.

### Implementation checkpoint
- All findings above are research documentation only on feature/jordan-joneps-source.
- No source adapter was enabled, no live production tender data was imported, no pull request was merged and no GitHub Pages deployment was triggered.


## Institutional successor and buyer-registry corrections (2026-12-20)

### General Supplies Department (GSD) — successor mapping
- Official GPD welcome note: https://www.gpd.gov.jo/En/Pages/Welcome_Note
- The Government Procurement Department states it was established on 28 October 2019 as the administrative and legal successor to both the General Supplies Department and the Unified Procurement Department.
- Data rule: do not create a separate current publisher/feed identity for the former General Supplies Department. Preserve historical source aliases and map legacy records to the successor with an explicit predecessor/successor relationship; do not rewrite the original issuer on old notices.
- Current general bid information on GPD's website is explicitly archived; current public invitations should be checked in JONEPS. Medicines and supplies pages may contain lifecycle/archival information and must be typed by event, not assumed open.

### Jordan Standards and Metrology Organization (JSMO)
- Official organization page: https://www.jsmo.gov.jo/EN/Pages/About_the_Organization
- Official financial/administrative organizational-unit page: https://www.jsmo.gov.jo/EN/ListDetails/Organizational_Units/1235/7
- JSMO is a public organization with financial and administrative autonomy. Its official Bidding and Procurement Division implements purchases, follows up bids with relevant authorities, manages guarantees and prepares annual purchasing plans.
- Classification: confirmed public buyer / procurement function. The pages reviewed establish the internal procurement role but do not establish a public recurring tender listing or automated feed.
- Implementation: search JONEPS by buying entity and retain JSMO as its own buyer. Do not create a scraper for an unverified endpoint; use the organization's official procurement contact only for clarification if needed.

### Civil Service Consumer Corporation (CSCC) — legal transition
- Petra report on Official Gazette publication: https://petra.gov.jo/evolution/manager/index.php/en/news/official-gazette-publishes-law-repealing-civil-service-consumer-corporation%C2%A0
- Law No. 15 of 2026 repeals the Civil Service Consumer Corporation law and provides for dissolution after 120 days from publication, with the Military Consumer Establishment assuming legal status, operations, rights, obligations and assets. The report is dated 10 September 2026; the transition period had not yet elapsed as of this research checkpoint (20 December 2026).
- Data rule: retain CSCC as a distinct historical buyer through the legal transition; model the Military Consumer Establishment as successor only when the effective date and official legal record are verified. Do not merge historical CSCC notices into the successor's current feed.
- Status: legal transition documented; no official public tender feed for either entity established in this research.

### Buyer discovery vs tender-feed status
- JSMO is confirmed as a public procuring entity but no standalone public tender listing was verified in this pass.
- GPD's general tender list is archived and directs users to JONEPS for current invitations. Its medicines/supplies sections expose historic notices and procurement lifecycle information; they are not to be treated as current open tenders without a current dated notice.
- These are registry and classification corrections only. No new scraper, source adapter, production import, merge or Pages deployment was performed.


## Additional verified Jordan tender publishers and procurement discovery channels (2026-12-20)

### Samra Electric Power Company (SEPCO)
- Official company profile: https://www.sepco.com.jo/en/about-us
- Official tenders landing page: https://www.sepco.com.jo/en/tenders
- Open tenders listing: https://www.sepco.com.jo/en/tenders/1
- Tender news / clarification and opening-result history: https://www.sepco.com.jo/en/tenders-news
- The company states it was established by the Government of Jordan and is wholly government-owned. Its official open-tenders page exposes tender reference, title, guarantee, document price, publication date, document-purchase deadline, closing date, status, extensions and details/attachments.
- The captured listing contained multiple 2026 notices whose displayed closing dates were in November 2026. These are historical by the 20 December 2026 research checkpoint and must not be shown as open without a fresh current listing and detail check.
- Classification: government-owned company / direct procurement publisher; distinguish its invitations from tender news, clarifications and opening results.
- Status: public listing structure confirmed in web research; automated GitHub Actions fetch, pagination completeness and attachment parsing have not been tested. Do not enable in production yet.

### Jordan Securities Commission (JSC)
- Official tender information page: https://www.jsc.gov.jo/NewsGroup/en/information
- The official page exposes a searchable tender-information category with subject, publication date and valid-until fields.
- Classification: public regulatory authority / potential direct buyer source.
- Status: official tender listing page confirmed, but no current notice details or downloadable attachments were validated in this pass; no automated fetch test. Check JONEPS buyer records and the detail pages before creating an adapter.

### JEDCO SMEHub — procurement discovery / bidder-support channel
- Official platform: https://www.smehub.jo/
- JEDCO and Jordan's official news agency announced SMEHub's launch on 15 December 2026. The platform describes a section for viewing government tenders and applying through the official system under each tender's conditions; it also provides enterprise registration, classification and support-program discovery.
- Classification: bidder-support and opportunity-discovery portal, not the authoritative issuer for government invitations. Preserve the actual buying entity and original JONEPS/source URL; do not create a second tender record merely because the same opportunity is surfaced on SMEHub.
- Status: platform homepage and tender-navigation function confirmed; the tender catalogue's underlying data, public accessibility, terms, API/feed and automated retrieval were not tested. JONEPS remains canonical for government tender status.
- Launch announcement: https://petra.gov.jo/index.php/ar/news/جيدكو-تدشن-المنصة-الوطنية-للمنشآت-الصغيرة-والمتوسطة

### Source-priority and deduplication update
- For public-sector invitations, query JONEPS first and use issuer pages (such as SEPCO or JSC) for supplementary details, documents, clarifications and amendments.
- Treat SMEHub as a discovery surface only until its data provenance and reuse terms are documented. Do not treat its appearance of a tender as proof of a separate issuer.
- A listing with an expired deadline is historical even if a page category or status badge says "Open"; recheck the detail, extensions and cancellation notices.
- No adapter, production import, merge or Pages deployment was performed for these findings.


## Water utilities — official tender pages and ownership map (2026-12-20)

### Aqaba Water Company (شركة مياه العقبة)
- Official tender category: https://aw.jo/category/العطاءات/
- Official tender archive/list: https://aw.jo/العطاءات/
- The official page displays dated tender announcements and downloadable notice attachments. It includes invitation notices, re-tenders, extensions and other procurement-related notices; the same category also includes at least one scrap auction and management/operation project notices.
- Ownership context: official Ministry of Water and Irrigation sector report describes Aqaba Water Company as 85% owned by Water Authority of Jordan and 15% by Aqaba Development Corporation. Keep it as its own buying entity, linked to its parent owners; do not merge it with WAJ or ADC.
- Classification: public-sector affiliated water utility / direct tender publisher.
- Status: official listing and attachment pattern confirmed; current items in the captured page were dated September–November 2026, so they are not automatically open as of 20 December. Automated fetch, full pagination, attachment extraction and reuse terms remain untested.
- Data rule: distinguish tender invitations, re-tenders, extensions, contract/management project notices and auctions. A downloadable notice is not necessarily permission to republish its full document.

### Yarmouk Water Company (شركة مياه اليرموك)
- Official current tenders page: https://www.yw.com.jo/Tenders.aspx
- Official archive: https://yw.com.jo/ArchTenders.aspx
- Official notice explaining the publication-channel change: https://www.yw.com.jo/News.aspx?ID_Contant=6303
- On 21 June 2026 the company announced it would stop publishing tender announcements in local newspapers and publish all tender notices and related correspondence on its website and the notice board of its Tenders and Procurement Directorate.
- The current page exposes reference, title, publication date, sale/submission dates, document price and links to notice documents. The page snapshot also contains apparent date inconsistencies (for example a displayed 2026 notice with a February 2026 date while other rows are December 2026); never infer deadline validity from a single malformed table row. Parse the attached signed notice and amendments.
- Classification: WAJ-owned water utility / direct tender publisher; distinct from Water Authority of Jordan and from Miyahuna/Aqaba Water.
- Status: official feed and official publication-channel change confirmed; automated fetch, pagination and PDF parser not tested.

### Miyahuna (شركة مياه الأردن — مياهنا)
- Official company website: https://www.miyahuna.com.jo/
- The Ministry of Water and Irrigation sector report identifies Miyahuna as a WAJ-owned utility responsible for water and sanitation in Amman, Zarqa and Madaba areas. Keep it as a distinct buyer.
- A World Bank procurement notice published in April 2026 identifies Miyahuna as the procuring organization for the Al Hizam DZ02 water-network design/build contract and gives its official website and procurement contact. That specific notice had a 20 May 2026 submission deadline and is historical, not open.
- Status: buyer identity and a donor-funded procurement example confirmed; this pass did not validate a current public tender-list URL on Miyahuna's own domain. Do not use third-party tender aggregators as the canonical feed and do not create a crawler until the official page/feed is located and tested.
- PPP projects involving MoIN/PPPU and WAJ/Miyahuna must retain the actual contracting authority, implementing utility and PPP publisher as separate roles; do not create duplicate buyer notices.

### Water-sector buyer relationships and source rules
- WAJ created/owns the three operating utilities Miyahuna, Aqaba Water and Yarmouk Water; retain four separate buyer IDs (WAJ plus each utility) and model ownership/parent relationships separately.
- The Ministry of Water and Irrigation's official report records Aqaba Water's 85% WAJ / 15% ADC shareholding. Do not infer that ADC is the issuer of Aqaba Water's notices.
- JONEPS is the central cross-check for government procurement, while each utility's official page may carry its own notices, amendments and attachments. Deduplicate only on exact tender reference plus buyer identity or a reviewed cross-reference.
- No water-company adapter, production import, merge or Pages deployment was performed in this pass.


## Electricity and energy-sector procurement publishers — follow-up (2026-12-20)

### NEPCO — live listing checkpoint refresh
- Official tender list: https://www.nepco.com.jo/en/tenders.aspx
- Current page snapshot on 20 December 2026 displayed:
  - 83/2026, JONEPS 2026005108, close date 2026-12-28.
  - 82/2026, JONEPS 2026005180, close date 2027-01-31.
  - 72/2026, close date 2026-12-20.
  - 60/2026, close date 2027-02-01.
- Treat the date 2026-12-20 as closing today, not safely open after the day ends; immediately recheck the official detail and any extension/cancellation before displaying. The other dates are page-snapshot values and also require live detail verification.
- NEPCO's official sector structure identifies it as the sole transmission company and says it is wholly government-owned; the three distribution companies (JEPCO, IDECO and EDCO) are currently privately owned. Keep public ownership labels distinct from regulated-utility status.
- Status: live listing snapshot verified; earlier GitHub Actions probe passed for NEPCO HTML extraction, but the current snapshot values have not yet been processed by the runner and are not imported into production.

### Energy and Minerals Regulatory Commission (EMRC)
- Official current tenders page: https://emrc.gov.jo/Ar/Modules/Tenders
- Captured page lists a 2026/07/06 re-invitation No. 1/2026 for offers to sell damaged materials, supplies and various batteries.
- Classification: regulator and public buyer for its own procurement; this specific item is a sale/disposal opportunity, not a procurement invitation. Model it as asset disposal / sale and do not mix it into tender-buying opportunities.
- Status: official listing confirmed, but the captured item is dated July 2026 and its current validity/closing date must be checked in the detail page. Automated retrieval and attachment parsing untested.

### Central Electricity Generating Company (CEGCO)
- Official advertised tenders page: https://www.cegco.com.jo/View_Article.aspx?ID=287&Ic=0&name=Advertised+Tenders&ttype=0&type=1
- Official Arabic tenders page: https://www.cegco.com.jo/view_articlear.aspx?ic=0&id=287&name=tenders&ttype=0&type=1
- The public listing is paginated and exposes tender ID, subject, closing date and download/detail link. The indexed advertised list currently shows older entries (latest visible example dated 22 May 2023); Arabic page snapshot likewise surfaced historical 2023/2024 entries. Do not treat it as a current open feed without a fresh page and notice-level verification.
- Ownership note: CEGCO is not wholly government-owned. Its official history and shareholder page report 51% controlling stake through Enara/ACWA Power, 40% Government of Jordan and 9% Social Security Investment Fund. It is a mixed-ownership power generator; classify separately from fully state-owned NEPCO and avoid labeling it wholly government-owned.
- Classification: mixed-ownership generation company / official tender publisher with an apparently stale public listing.
- Status: listing and ownership structure confirmed; no current live invitation, runner test or production import confirmed.

### Jordan Electric Power Company (JEPCO)
- Official tender invitation page: https://www.jepco.com.jo/ar/Home/Tender-Invitation
- The page snapshot exposes a historical tender invitation (JEP 70/2021, due 19 January 2022) and associated clarifications/addendum. No recent invitation was visible in the captured result.
- Classification: privately owned electricity distribution company, not a government-owned buyer. It may still be relevant as a private-sector opportunity publisher, but keep it outside the public-sector-only source group.
- Status: official page confirmed, but current feed activity not established; do not create an active source adapter until current notices are found and tested.

### Distribution utilities — ownership correction
- NEPCO's official sector structure says JEPCO, Irbid District Electricity Company (IDECO) and Electricity Distribution Company (EDCO) are currently privately owned.
- KEC's official company profiles state that KEC acquired 100% of EDCO in 2008 and EDCO acquired 55.4% of IDECO in 2009. Model EDCO and IDECO as separate private-sector utility buyers, with ownership relationship, not as government-owned companies.
- Status: official sector and corporate ownership statements confirmed; no new current public tender feeds for IDECO or EDCO were verified in this pass.

### Ministry of Energy and Mineral Resources (MEMR)
- Official tenders page: https://www.memr.gov.jo/en/modules/tenders
- Captured page states there are no current tenders and links to ended tenders.
- Classification: ministry buyer page; a zero-current-items snapshot is not evidence of a broken feed. Keep it in the monitored source registry with last-checked time and zero-result state rather than inventing opportunities.
- Status: official page confirmed; automated retrieval not tested.

### Energy-sector data and lifecycle safeguards
- Separate generation, transmission, distribution and regulatory bodies. Do not infer government ownership from operating in a regulated national electricity sector.
- Separate procurement invitations from sales of scrap/land, asset disposals, award notices, clarifications and addenda.
- For a page with old dated rows, retain it as an official historical/archive source but do not show old rows as live opportunities.
- No new energy-sector adapter, production import, merge or Pages deployment was performed in this pass.


## Transport, rail, ports and airport procurement — follow-up (2026-12-20)

### Jordan Hejaz Railway Corporation (JHR)
- Official tender archive/list: https://jhr.gov.jo/tenders-archive
- Official Ministry of Transport partner profile: https://www.mot.gov.jo/EN/ListDetails/Partners/42/3
- The official archive lists distinct tender announcements with reference, description and date ranges. Examples in the captured page include 8/2026 (maintenance of engineers' building / Amman station; 18–25 November 2026), locomotive diesel-engine spare parts (October 2026), legal collection services and a BOT investment/land auction.
- Classification: statutory railway corporation / direct publisher. Keep its tender notices separate from investment auctions and BOT concessions.
- Status: official archive confirmed; examples above had expired by 20 December 2026. Detail pages, latest amendments, attachment downloads and automated fetch have not been tested. No active opportunity is asserted.

### Jordan Maritime Commission (JMC)
- Official tender page: https://www.jma.gov.jo/en/tenders/
- Official homepage: https://www.jma.gov.jo/en/
- The official homepage links to current tender notices, while its latest captured notices section says no notices are currently available. The dedicated tender page exists but the captured page did not expose individual records.
- Classification: maritime regulator / potential direct buyer for its own procurement; it is not a port operator or the issuer of Aqaba Development Corporation/port-company tenders.
- Status: official tender endpoint and current zero-notice state confirmed; no individual live notice, attachments, pagination or automated fetch verified. Monitor zero-result status rather than treating the source as broken.

### Ministry of Transport (MoT)
- Official currently offered tenders: https://www.mot.gov.jo/EN/modules/tenders
- Official archived tenders: https://www.mot.gov.jo/AR/Modules/ArchivedTenders
- The current-tenders page explicitly reports no current tenders in the captured snapshot. The archive exposes dated notices including procurement invitations, maintenance, IT projects, resale auctions and preliminary award notices.
- Classification: ministry direct buyer / official archive. Separate invitations from resale/asset auctions and award events.
- Status: official current and archive pages confirmed; current listing is zero-result in this snapshot. Archived examples are not open opportunities. Automated retrieval not tested.

### Aqaba Development Corporation — port and terminal project classification
- Official detailed notice: https://adc.jo/procurement-tenders/tender-no-90a2026
- Tender 90/A/2026 concerns EPC marine works for a new oil terminal at Aqaba Port. The detail page showed a deadline of 16 December 2026; therefore it is expired as of the 20 December 2026 checkpoint unless a formal extension/re-tender is published.
- Classification: ADC is the issuer; the port/terminal location does not make Jordan Maritime Commission or another port operator the buyer. Preserve ADC as buyer and tag the opportunity with port infrastructure / EPC / energy logistics sectors.
- Status: detail and original deadline confirmed; no extension or current reopening verified. Do not show as open.

### Jordan Airports Company and airport authorities — source boundary
- The current JONEPS invitation list includes Civil Aviation Regulatory Commission as the buying entity for a maintenance tender at Queen Alia International Airport (reference 2026004658-01 in the captured listing, published 9 December 2026 with a stated submission date 13 December 2026).
- This is a Civil Aviation Regulatory Commission procurement notice, not evidence that Jordan Airports Company issued it. The stated deadline has passed by the research checkpoint.
- Jordan Airports Company remains a distinct entity from Civil Aviation Regulatory Commission and airport operators. No independent current public tender listing for Jordan Airports Company was verified in this pass.
- Implementation: use JONEPS buyer identity exactly as displayed; do not infer issuer from airport/site/location names.

### Transport opportunity type and source rules
- Classify conventional procurement, railway maintenance, rolling-stock spares, investment/land auctions, BOT/PPP concessions, opening/award events and asset disposals as separate record types.
- JHR and MoT archives are valid official historical sources but dated entries must not be presented as current invitations.
- JMC's empty official notice area is a valid zero-result check, not proof of a broken page.
- No new transport-sector adapter, production import, merge or Pages deployment was performed.


## Health-sector procurement — official channels and buyer boundaries (2026-12-20)

### Government Procurement Department — centralized medicines and medical supplies
- Official department portal: https://www.gpd.gov.jo/Default/EN/
- The department describes its joint procurement role for medicines and medical supplies for the public health sector, including Ministry of Health, Royal Medical Services and Jordan's official university hospitals. The 2026 government budget chapter also identifies Prince Hamza Hospital and other Cabinet-approved entities in the covered group.
- The GPD general "Tenders" page explicitly says its bid information is previous/archived and directs users to JONEPS for current invitations. Separate Medicines Tenders and Supplies Tenders areas expose notices, opening minutes, live broadcasts, referrals and archives.
- Classification: central procurement publisher / contracting authority for covered joint-purchase categories. Do not create duplicate issuer records for each beneficiary hospital when GPD is the actual buying entity; preserve beneficiary/receiving institution as a separate field.
- Status: official mandate and lifecycle sections confirmed; individual medicines/supplies listings and login/access requirements must be checked per notice. Do not scrape authenticated streams or infer live status from archive pages.

### Ministry of Health — direct works and other procurement
- Official tender page: https://moh.gov.jo/ar/modules/tenders
- JONEPS current invitation list snapshot includes Ministry of Health tender 2026005084-00, works for establishing a specialized dental center at Al-Tawal Al-Janoubi health center, with displayed submission deadline 22 December 2026.
- The deadline is two days after this research checkpoint and must be refreshed on JONEPS and the tender detail before showing as open. This is a JONEPS invitation with Ministry of Health as buyer; it is not a GPD central medicines purchase.
- Classification: direct ministry buyer for its own works and non-centralized procurement; medicines/medical devices covered by joint procurement should retain GPD as issuer where shown.
- Status: current-list example confirmed from JONEPS snapshot; ministry's own page automation and detail/attachment parsing not tested.

### Royal Medical Services (RMS)
- Official website: https://jrms.jaf.mil.jo/
- Government procurement policy/budget documents identify RMS as a beneficiary in centralized medicine and medical-supply purchasing; current JONEPS search should be used to determine whether a specific invitation is issued by RMS directly or by GPD centrally.
- Classification: public military healthcare institution / beneficiary and potential direct buyer for its own works/services. Do not assume every medical tender mentioning RMS is issued by RMS.
- Status: institutional identity and central-procurement relationship confirmed; no standalone current public RMS tender listing or unauthenticated recurring feed verified in this pass.

### Jordan University Hospital (JUH)
- Official tender-document directory: https://hospital.ju.edu.jo/tender_sub/
- Example official procurement request PDF: https://hospital.ju.edu.jo/tender_sub/226000040.pdf
- The hospital's Tenders and Supply Department issues itemized requests for quotations and states submission routes in its own documents. This establishes a distinct hospital procurement publisher, separate from the University of Jordan's central university buyer profile.
- JONEPS current invitation list snapshot also includes tender 2026005120-00 for supply, installation, operation and maintenance of medical equipment for the anesthesia and resuscitation department at Jordan University Hospital; the list displays 4 January 2027 as submission deadline.
- Classification: public university hospital / direct buyer for its own procurement. Preserve the distinction between hospital-issued RFQs and JONEPS-issued university tenders, checking the exact issuer on each notice.
- Status: official PDF and current JONEPS listing example confirmed; directory pagination, current open documents and automated PDF retrieval not tested.

### Prince Hamza Hospital and official university hospitals
- The 2026 government budget chapter assigns the Government Procurement Department a centralized procurement role for medicines, medical supplies and devices for Ministry of Health, RMS, Prince Hamza Hospital and official university hospitals.
- A JONEPS invitation snapshot includes tender 2026005146-00 for cardiac electrophysiology/ablation consumables, pacemakers and pediatric interventional catheterization supplies for Prince Hamza Government Hospital, with GPD shown as the buying entity and 3 January 2027 as displayed deadline.
- Data rule: issuer = GPD; beneficiary/end-user = Prince Hamza Hospital. Do not create a separate Prince Hamza buyer invitation for this same tender unless the official record identifies the hospital as issuer.
- Status: role and example confirmed; deadline and attachments require live recheck.

### Jordan Food and Drug Administration (JFDA)
- Official tenders page: https://www.jfda.jo/AR/Modules/Tenders
- JFDA is a regulator and can also procure for its own operations. Its tender listing was previously identified, but the current pass did not validate a new live notice or the complete pagination.
- Classification: separate regulator/direct buyer for its own notices; do not confuse regulatory approvals or product registration requirements with tender announcements.
- Status: official listing endpoint known; current listing refresh and automated retrieval remain untested.

### Health-sector deduplication and event rules
- Separate GPD central medicine/supply invitations from Ministry of Health construction/works and from each hospital's own direct procurement.
- Store buyer/contracting authority, beneficiary/end-user, procurement category and funding/central-purchase programme as distinct fields.
- Treat RFQs, tenders, framework agreements, opening minutes, referrals, awards, amendments and archived notices as distinct lifecycle event types.
- JONEPS snapshot dates are discovery evidence only; recheck detail page, extensions and cancellations immediately before publishing any open/closing status.
- No health-sector adapter, production import, merge or Pages deployment was performed in this pass.


## Economic, industrial and Aqaba-zone procurement — follow-up (2026-12-20)

### Aqaba Special Economic Zone Authority (ASEZA) — fresh notice-level checks
- Official tender portal: https://www.aseza.jo/Ar/Modules/Tenders
- Official invitation PDF, engineering tender 39/2026: https://www.aseza.jo/EBV4.0/Root_Storage/AR/EB_Tenders/عطاءات%20هندسيه/2026/39/اعلان_دعوة_39.pdf
- The official PDF states a final written-questions deadline of 22 December 2026 and bid submission deadline of 11 January 2027 at noon. Treat as a potentially live notice on the 20 December checkpoint, but verify amendments and cancellation before showing it.
- Official amended invitation PDF 37/2026: https://www.aseza.jo/EBV4.0/Root_Storage/AR/EB_Tenders/عطاءات%20هندسيه/2026/37/اعلان_معدل_37.pdf states bid submission deadline 21 December 2026 at noon. It is closing imminently; never display as safely open after the deadline without a fresh official check.
- Official supplies invitation 136/2026 for various vehicles is dated 18 November 2026: https://www.aseza.jo/EBV4.0/Root_Storage/AR/EB_Tenders/العطاءات/2026/136/اعلان_دعوة_العطاء_لوازم_رقم_136-2026.pdf. Extract and verify its exact deadline from the full PDF before classifying status.
- Official supplies tender 51/2026 for supplying and operating a mobile application system is documented in its tender document: https://aseza.jo/EBV4.0/Root_Storage/AR/EB_Tenders/العطاءات/2026/51/وثائق_العطاء.pdf. This is evidence of a notice/document, not evidence that it remains open.
- Classification: public authority / direct procurement publisher. Separate engineering works from supplies, services, amendments and award lifecycle events.
- Status: official PDFs and deadline text verified in search snapshots; full portal pagination, attachment completeness, crawler and terms/reuse not tested.

### Ministry of Industry, Trade and Supply (MIT)
- Official website: https://www.mit.gov.jo/Default/En
- The official website navigation exposes a Tenders section. The current pass confirmed the official ministry site and section but did not establish a current open notice or a stable public listing endpoint.
- Classification: ministry buyer / candidate direct publisher. Do not create a recurring feed adapter until the Tenders section and notice details are verified.
- Status: official site and tender navigation confirmed; live feed and automation untested.

### Jordan Enterprise Development Corporation (JEDCO) — SMEHub launch
- Official JEDCO website: https://www.jedco.gov.jo/EN/Pages/About_JEDCO
- SMEHub: https://www.smehub.jo/
- Petra announcement dated 15 December 2026 confirms JEDCO launched SMEHub in partnership with MIT, with cooperation from GPD and GTD. It consolidates business support and lets enterprises explore government procurement opportunities; it is an access/discovery platform, not the original contracting authority.
- Data rule: keep SMEHub as a discovery channel and link opportunities to their true JONEPS/issuer records. Do not create duplicate tenders from SMEHub cards. Its underlying catalogue/API/feed and reuse terms have not been tested.
- Status: launch and institutional role confirmed; no automated retrieval or production source activation.

### Industrial and free-zone entities — unresolved buyer leads
- Government entity directory includes Jordan Industrial Estates Company, Free Zones Corporation and other public entities. These remain buyer-registry leads, not tender feeds, until an official current procurement page or JONEPS buyer record is verified.
- Do not treat Jordan Chamber of Industry or Amman Chamber of Industry as government buyers; they are membership/business associations. They may be private procurement publishers only if a public tender page is verified.
- Status: no new recurring official tender feeds for these industrial/free-zone leads were established in this pass.

### Economic-sector source rules
- ASEZA is the issuer for its own notices even when works are located in Aqaba or concern industrial/port infrastructure.
- Distinguish notice PDFs, amendments, bid deadlines, opening minutes and awards. A PDF found by search does not prove current open status.
- SMEHub is a discovery interface; JONEPS and the named procuring entity remain the authoritative record.
- No economic/industrial adapter, production import, merge or Pages deployment was performed.


## Municipalities and local authorities — JONEPS cross-check (2026-12-20)

### JONEPS municipality buyer coverage
- Central official invitation search: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- The captured official list shows 776 invitations over 78 pages and explicitly exposes buyer, tender number, title, type, publication date and submission deadline. This is a key discovery channel for municipalities that lack independent tender portals.
- Municipal buyer examples visible in the captured official list:
  - بلدية الباسلية — 2026005164-00, street paving/culverts, displayed deadline 17 Dec 2026 (past at 20 Dec checkpoint).
  - بلدية رحاب الجديدة — 2026005156-00, multipurpose hall in Ain village, second invitation, displayed deadline 30 Dec 2026.
  - بلدية حوشا — 2026005147-00, computer equipment, displayed deadline 15 Dec 2026 (past).
  - بلدية الحسينية — 2026004623-00, road construction/maintenance, marked cancelled despite a displayed historical date. Never infer status from date alone.
- The list includes procurement buyer field and a separate requesting entity field; store both independently.
- Status: official JONEPS listing snapshot confirmed; every notice detail, amendment and current status must be rechecked before publication.

### Ma'an, Jerash and Sahab — secondary discovery leads
- Third-party listing identifies Ma'an Greater Municipality tender 2026005106-00, opening and paving streets, displayed deadline 23 Dec 2026; Jerash Greater Municipality tender 2026005149-00, drainage hot spots, displayed deadline 23 Dec 2026; Sahab Municipality tender 2026005103-00, lighting maintenance, displayed deadline 20 Dec 2026.
- These are discovery leads only, not primary evidence. Resolve each exact reference on JONEPS and inspect its official notice and amendments before adding any tender record.
- Third-party listings may misstate countdowns/time zones or translated titles. Preserve Arabic original from JONEPS; do not ingest machine translations as original text.

### Greater Amman Municipality (GAM)
- Official tender portal: https://www.gamtenders.gov.jo/internationaltenders.aspx
- Official portal notice states documents shown online are for viewing only; bidders must obtain the formal version from GAM's Tendering Department, even when the displayed copy is free.
- The portal currently lists the Smart Traffic Management and Monitoring / Smart Violation procurement (Tender No. 1/1/2027). Search snapshots and newspaper notices show inconsistent dates across copies: portal table displays 7 Dec 2026 as tender date and a separate date field; a newspaper notice dated 2 Dec gives 7 Dec 2026 as an RFP/document-related deadline, while a later 3 Dec publication gives 1 Feb 2027 as proposal submission deadline. Do not normalize this conflict or publish an open/closing status until the latest official portal notice and amendments are checked.
- Classification: GAM is a direct public municipal procurer with its own portal and official tendering department. Preserve official notice version and amendments, and mark displayed web copies as view-only.
- Status: official portal and notice existence confirmed; exact deadline conflict unresolved; automated retrieval not tested.

### Municipal feed design and safeguards
- Use JONEPS as the common discovery layer for municipalities with no independently verified public feed.
- Add a municipality-specific source only after verifying an official page and stable notice detail URLs.
- Maintain separate authority identities: Greater Amman Municipality, Greater Irbid Municipality, Greater Zarqa Municipality, Greater Ma'an Municipality, Jerash Greater Municipality, Sahab Municipality, and each smaller municipality as distinct buyers where JONEPS names them.
- Keep municipal notices, public works directorate notices, municipal auctions/sales/leasing, and municipal procurement plans as separate event classes.
- Do not assume every municipality has a public tender page or that all municipality procurement is published on a municipality website.
- No municipal adapter, production import, merge or Pages deployment was performed in this pass.


## State-owned and independent public-sector companies — verification pass (2026-12-20)

### National Electric Power Company (NEPCO)
- Official English tender listing: https://nepco.com.jo/en/Tenders.aspx
- Official Arabic tender listing: https://www.nepco.com.jo/Tenders.aspx
- NEPCO's official sector-structure page states that the national transmission company is wholly owned by the Jordanian government; it is the sole transmission company in the sector. The same page says distribution companies are currently privately owned, so do not classify JEPCO, IDECO or EDCO as state-owned buyers.
- Fresh official listing snapshot on 20 December 2026 showed:
  - 83/2026, supply of filters for central HVAC/ventilation, close date 28 December 2026; notice identifies JONEPS reference 2026005108.
  - 82/2026, power converters, close date 31 January 2027; notice identifies JONEPS reference 2026005180.
  - 72/2026, 132 kV busbar disconnectors at Ishtafina substation, displayed close date 20 December 2026.
  - 60/2026, design/supply/installation/commissioning of New Marka and Abu Nseir substations, displayed close date 1 February 2027.
- Status: official listing and current snapshot confirmed. The 72/2026 deadline is the current calendar date; do not claim it remains open without checking exact closing time and any extension. The other dates are listing values and must be refreshed at detail page before publication.
- Implementation: treat NEPCO as direct publisher and link its own reference to the JONEPS reference where exact match is stated. Deduplicate by issuer + exact reference, but preserve each official source URL and notice copy. Automated collection and reuse permission remain untested.

### Samra Electric Power Company (SEPCO)
- Official open-tenders page: https://sepco.com.jo/en/tenders/1
- Official tenders landing page: https://sepco.com.jo/en/tenders
- Official tender-news page: https://www.sepco.com.jo/en/tenders-news
- The company describes itself as a private shareholding company established by the Government of Jordan. Do not label it wholly government-owned based only on this wording; ownership structure requires separate authoritative evidence.
- The open-tenders page is a structured table exposing tender number, title, guarantee, document price, publication date, copy-purchase deadline, closing date, status, extensions and detail/attachment links. However, the captured rows were largely October/November 2026 and already past by 20 December 2026, despite appearing under an “Open Tenders” heading.
- Tender-news is a separate lifecycle/clarification/results channel; an example row 11/2026 “Supply of Filters” records publication news, not proof of current availability.
- Status: official direct-publisher pages and table fields confirmed; the current snapshot demonstrates that the heading/status label can be stale. Recompute status from the latest notice, amendments and exact deadline; never trust “Open Tenders” label alone. Automated fetch, pagination completeness and reuse terms not tested.

### Aqaba Development Corporation (ADC)
- Official procurement portal: https://www.adc.jo/procurement-tenders?lang=en
- The portal is a searchable direct procurement channel and displays categories, reference numbers, publication dates, deadlines, status filters and tender detail links. It also mixes procurement invitations with pre-announcements, opening/financial results and other announcements.
- Snapshot captured on 20 December 2026 displayed 53 results and a headline count of 20 open procurement opportunities. Yet featured records included deadlines 30 September, 19 October, 9 December and 16 December 2026. This indicates the headline/status presentation may not reliably establish that an individual tender is still open.
- A previously documented EPC marine-works notice 90/A/2026 had a 16 December 2026 deadline and is expired at this checkpoint unless a formal extension or re-tender is found.
- Status: dedicated official portal and structured listing confirmed; detail links and mixed lifecycle types visible. Do not import the aggregate “open” count as an opportunity status. Inspect each detail notice and amendments. Automated retrieval, pagination/API and reuse permission not tested.

### Aqaba Company for Ports Operation and Management (ACPO)
- Official company homepage: https://www.acpom.com.jo/Default/EN
- The official homepage exposes a “Tenders” navigation link, but the destination and tender records could not be independently opened/validated during this pass.
- The Ministry of Transport's sector strategy identifies ACPO as the operator of Aqaba's new port, oil/LPG terminal, passenger terminal, general-cargo berths and dry-bulk berths. This identifies its operational role, not proof of a current tender feed or state ownership.
- Status: official company identity and Tenders navigation lead confirmed; destination, records, buyer identity on notices, pagination and automated access remain unverified. Keep as a discovery lead only, not an enabled source.

### Electricity-sector buyer boundaries
- NEPCO's official sector-structure page distinguishes generation, transmission and distribution. It states NEPCO is wholly government-owned and that distribution companies are privately owned.
- The generation-sector list includes Central Electricity Generating Company, Samra Electric Power Company and independent power producers. Inclusion in a sector list is not proof of public ownership.
- Keep NEPCO, SEPCO, CEGCO, private distribution utilities and independent power producers as distinct legal buyers/publishers. Do not infer ownership or issuer from a company name or sector role.
- Official sector structure: https://www.nepco.com.jo/en/SectorStructure.aspx

### Public-company source handling rules
- Separate legal ownership classification from operational/public-service role and from actual tender publisher identity.
- Treat direct company pages as supplementary publisher channels; JONEPS remains the cross-check where the notice explicitly carries a JONEPS reference.
- Calculate open/closed status from the most recent official notice and amendments, not page headings, badges or aggregate counters.
- Store procurement invitations, pre-announcements, clarifications, opening records, awards/results, auctions and concession/PPP opportunities as distinct event types.
- No company-sector adapter, production import, merge or Pages deployment was performed in this pass. All new findings remain research-only pending parser, access and reuse review.


## Funds, cooperative bodies and social-security procurement — verification pass (2026-12-20)

### Agricultural Credit Corporation (ACC)
- Official tenders and announcements page: https://www.acc.gov.jo/en/ads
- The official page exposes a long list of procurement notices, amendments/extensions, cancellations, preliminary/final referrals and public auctions. It is a genuine direct-publisher channel, not merely an institutional homepage.
- Fresh indexed page snapshot includes tender 5/2026 for laptops, colour laser printers, scanners, toner and drums, plus a notice extending the document-purchase and bid-submission periods. The actual revised closing date must be read from the extension detail; do not infer it from the listing title.
- The same page contains explicit cancellation notices for 3/2026 (laptops/printers) and 1/2026 (roof insulation). These must be represented as cancellation events and must suppress the original opportunity from open status.
- Older entries include auctions and awards; keep them separate from procurement invitations.
- Status: official listing and lifecycle examples confirmed; full detail-page date extraction, pagination, automated retrieval and reuse permission not tested.

### Development and Employment Fund (DEF)
- Official current-tenders page: https://www.def.gov.jo/Ar/Modules/Tenders
- Official archived tender detail examples:
  - https://def.gov.jo/Ar/ArchivedTendersDetails/دعوة_العطاء_رقم_22026فرعي
  - https://def.gov.jo/Ar/ArchivedTendersDetails/دعوة_العطاء_رقم_32026فرعي
- The fund's official profile identifies it as a government institution with financial and administrative independence.
- The current-tenders page snapshot dated 11 October–15 December 2026 displayed a referral notice for sub-tender 3/2026, not a fresh invitation. Therefore the page heading “current tenders” does not mean every row is an open bid.
- Archived detail pages expose exact tender name, number, document-sale deadline and submission deadline. The examples 2-2026 and 3-2026 had submission deadlines in June and September 2026 respectively and are expired by this review checkpoint.
- Status: official listing and detailed historical tender pages confirmed; lifecycle classification essential. Current open invitation not established in this snapshot. Automated retrieval and reuse permission not tested.

### Jordan Cooperative Corporation (JCC)
- Official current-tenders page: https://www.jcc.gov.jo/Ar/Modules/Tenders
- Official archive: https://jcc.gov.jo/Ar/Modules/ArchivedTenders
- Official institutional profile: https://jcc.gov.jo/En/Pages/About_the_Foundation
- The corporation is a statutory public institution with legal personality and financial/administrative independence. The current page snapshot showed an empty state, while the archive exposes five pages of older records.
- Archive examples include extension of a supply tender for plastic bags for seed multiplication stations, purchase of desktop/laptop computers (2026), and sale of damaged screening products. The latter is a sale/disposal, not a procurement invitation.
- Status: official current and archive endpoints confirmed; current page empty at capture time, historical archive useful for lifecycle testing. Do not ingest archived items as open. Automated retrieval and reuse permission not tested.

### Social Security Corporation (SSC) — notice hosted by Ministry of Digital Economy
- Official detailed tender notice hosted on Ministry of Digital Economy and Entrepreneurship website: https://www.modee.gov.jo/En/TendersAdvancedDetails/Business_Process_Reengineering_Social_Security_Corporation_SSC
- The page documents tender 25/eGovt/2026 for business-process reengineering at the Social Security Corporation. It lists status “Bids Evaluation”, purchasing-document dates 22 June–22 July 2026, submission/opening on 22 July 2026, document cost JOD 75 and bid bond JOD 1,800, plus attachments and a notice that participation is through JONEPS.
- Buyer/beneficiary = Social Security Corporation; publishing page = Ministry of Digital Economy; procurement platform = JONEPS. Keep these as separate fields and link the official source page to the central tender record.
- Status: one detailed historic notice verified; no independent SSC tender-list/feed verified. This page is not evidence of an SSC-owned recurring tender feed and the tender is closed/in evaluation at the captured state.

### Other public bodies — no feed claim yet
- Jordan Cooperative Corporation and Development and Employment Fund have direct official tender pages as above.
- The Jordan government entity directory identifies Development and Employment Fund as a government-established institution. Its legal identity is confirmed, but directory presence alone is not a tender source.
- No recurring official tender feed for Social Security Corporation itself was established in this pass. Search current JONEPS buyer records and cross-linked ministry pages per notice; do not create a separate SSC adapter from a single historic project page.

### Source and event handling
- For ACC, DEF and JCC, retain notice lifecycle events: invitation, extension, amendment, cancellation, referral/award, archive and auction/sale.
- A row appearing under “current tenders” may be a referral/award notice. Inspect the detail record before assigning opportunity status.
- Preserve original Arabic titles and exact official deadlines; do not rely on machine-translated third-party listings.
- For SSC, distinguish contracting authority, beneficiary, publisher website and electronic procurement platform.
- No funds/cooperative/social-security adapter, production import, merge or Pages deployment was performed in this pass. Findings remain research-only pending parser, access and reuse review.


## Regulators and standards authorities — verification pass (2026-12-20)

### Jordan Standards and Metrology Organization (JSMO)
- Official current-tenders page: https://www.jsmo.gov.jo/AR/Modules/tenders
- Official expired-tenders archive: https://jsmo.gov.jo/Ar/Modules/ArchivedTenders
- Official organizational-unit page explicitly identifies a Tenders and Procurement Section responsible for purchasing materials/services, tender follow-up, guarantees and annual procurement plans: https://www.jsmo.gov.jo/AR/ListDetails/الوحدات_التنظيمية/1204/10
- The current page currently renders a loading/empty placeholder in the indexed snapshot, so no current live invitation was verified from that page. The archive shows tender 1/2026 for desktop computers with dates 7–21 October 2026; JSMO announcements show preliminary referral dated 1 November 2026. Treat as a completed lifecycle, not an open tender.
- Classification: independent public standards institution and direct buyer for its own procurement.
- Status: official current page, archive, procurement unit and lifecycle notice confirmed; live list payload, detail attachments, pagination, automation and reuse permission not tested.

### Energy and Minerals Regulatory Commission (EMRC)
- Official current-tenders page: https://emrc.gov.jo/Ar/Modules/Tenders
- The official page exposes a 6 July 2026 re-invitation to sell damaged materials, supplies and various batteries (1/2026). This is a sale/disposal event, not a procurement opportunity.
- Official profile describes EMRC as a government authority with legal personality and financial/administrative independence: https://www.emrc.gov.jo/AR/Pages/نبذة_عن_الهيئة
- Classification: independent regulator and direct buyer for its own purchases; classify sales/disposals separately.
- Status: official tender page and a dated notice confirmed, but no current procurement invitation verified in this snapshot. The listing has a loading placeholder and may be dynamically populated. Detail documents, automation and reuse permission not tested.

### Jordan Securities Commission (JSC)
- Official tender announcement: https://www.jsc.gov.jo/News/ar/12748
- Tender 9/2026 for purchase and supply of computers was published 3 November 2026. The notice stated document-purchase deadline 9 November 2026 and bid-submission deadline 29 November 2026 at noon; documents cost JOD 50 and bid guarantee was 3% of the total offer.
- This notice is expired as of 20 December 2026. The announcement demonstrates a direct JSC procurement channel through its official news/announcement system, but does not prove a dedicated recurring tender-list/feed.
- Classification: financial-market regulator and direct buyer for its own procurement.
- Status: one official detailed historic tender verified; no recurring tender feed, pagination, machine-readable interface or reuse permission confirmed.

### Telecommunications Regulatory Commission (TRC)
- Official authority profile: https://www.trc.gov.jo/AR/Pages/نبذة_عن_الهيئة identifies TRC as an independent government regulator of telecommunications, IT and postal sectors.
- Official homepage/current-licensee directories are institutional/regulatory content; this pass did not verify a public recurring tender list or a current TRC procurement notice.
- Classification: independent regulator and potential direct buyer, but not yet a verified tender source.
- Status: institutional identity confirmed; no standalone current public tender feed established. Use JONEPS buyer search and official announcements as discovery routes; do not enable a TRC-specific adapter without a tender notice/list and stable detail URLs.

### Regulator-source handling rules
- Do not classify regulatory licences, consultation papers, enforcement notices, market reports or licensee directories as procurement opportunities.
- JSMO archive and JSC notice demonstrate direct procurement announcements, but their old deadlines must remain closed/archived.
- EMRC's documented 2026/07/06 notice is an asset sale, not a buyer-side tender.
- A regulator with procurement authority is only a candidate buyer until an actual procurement invitation or stable official listing is found.
- No regulator adapter, production import, merge or Pages deployment was performed in this pass. All findings remain research-only pending dynamic-page inspection, parser tests, access and reuse review.


## Customs, land administration and national security institutions — verification pass (2026-12-20)

### Jordan Customs Department (JCD)
- Official notice confirms that the department began using JONEPS for procurement of goods and services: https://www.customs.gov.jo/Ar/NewsDetails/الجمارك_تعلن_عن_استخدام_نظام_الشراء_الإلكتروني__JONEPS__في_عمليات_الشراء_والخدمات
- The department's announcement was last updated 11 August 2026 and explicitly describes JONEPS as the electronic purchasing route for its supplies and services. Treat JONEPS as the canonical tender listing for current Customs procurement, rather than relying on a separate assumed Customs feed.
- JONEPS public expression-of-interest listing includes historical Customs-related records, including 2026001403-02 (equipment procurement for Customs, published 6 May 2026) and 2024000609-03 (logistics/operations/maintenance project at New Amman Customs Center, published 17 April 2024). In the captured EOI list, the displayed buying entity for the 2026 item is Ministry of Digital Economy and Entrepreneurship; preserve the exact JONEPS buyer field and do not override it based on the beneficiary named in the title.
- A Customs official statement of interest for GIS asset-management feasibility is a market-sounding/RFI-style announcement, not a commitment to issue a tender or contract: https://www.customs.gov.jo/En/NewsDetails/Statement_of_Interest
- Status: official adoption of JONEPS confirmed; separate current Customs tender-list page not established. Treat Customs as a JONEPS buyer/beneficiary identity and keep RFIs/market-sounding separate from tender invitations. A 2026 maintenance tender found only on third-party aggregators is not used as primary evidence until resolved to its official JONEPS record.
- Automated retrieval and republication permissions remain untested.

### Department of Lands and Survey (DLS)
- Official department homepage: https://www.dls.gov.jo/default/en
- Official Open Government Data Portal dataset: https://opendata.gov.jo/ar/dataset/metadata/tenders-from-the-department-of-lands-and-survey-3337-2024
- The dataset is explicitly titled “Tenders from the Department of Lands and Survey”, classified as public/non-private, and lists the Open Jordanian License. It contains five downloadable PDF resources including generator maintenance, printer/plotter maintenance extensions, fire-alarm maintenance and electronic-payment service maintenance.
- Dataset last updated 16 July 2025. This is a useful official open-data historical archive, not evidence of a current 2026 tender feed. Do not label these old PDFs as open opportunities.
- Current DLS opportunities should be discovered and cross-checked through JONEPS; a third-party 2026 listing surfaced reference 2026004892-02 for Eaton UPS maintenance, but this pass did not retrieve the official JONEPS detail page, so do not treat that third-party result as verified tender evidence.
- Status: official dataset and licence metadata confirmed; current DLS listing/feed and automated download/update schedule not tested.

### National Cyber Security Center (NCSC)
- Official site: https://ncsc.jo/Ar/Modules/Tenders
- Official JONEPS tender detail example: https://www.joneps.gov.jo/pt/pcm/selectAdminNoticeDetail.do?menuId=PT01000000&noneMn=Y&seqno=521&subMenuId=PT01010101&upperMenuId=PT01010000
- Official JONEPS work-detail example: https://www.joneps.gov.jo/ep/invt/WorkDetails.do?frameworkAgreementSeq=&intrlLocalTypeCd=EP0061&invtYn=Y&searchConditions=undefined&tendCategCd=EP1312&tendMthodCd=EP0021&tendNo=2025001260&tendSeq=00
- JONEPS identifies NCSC as buyer for tender 2025001260-00 (specialized training to solve Capture the Flag challenges), with the buyer field explicitly showing the National Cyber Security Center. The JONEPS attachments index also exposes 2026 RFP documents for “Waei platform content enhancement” and “Cybersecurity Ambassadors”. These establish current/recent procurement activity through the central system.
- NCSC's official tender page directs users to JONEPS for its 2025 tender listings and links to its expired-tenders archive. The page rendered an empty/loading placeholder in the captured current snapshot; do not treat that as a functioning live independent feed.
- Classification: independent national cybersecurity authority and confirmed JONEPS buyer. Use JONEPS as canonical live source; NCSC site/archives are supplementary.
- Status: buyer identity and official tender documents confirmed; current independent NCSC listing payload and automation not tested.

### National Center for Security and Crisis Management (NCSCM) — distinct entity
- Official current-tenders page: https://www.ncscm.gov.jo/AR/Modules/Tenders
- The official page snapshot lists procurement notices for wireless phones, GPU data-processing server, Tableau licences, OTP authentication system, network switches, computers and server/storage development, with date ranges extending to 31 December 2026. It also shows pagination (three pages).
- This entity is the National Center for Security and Crisis Management, not the National Cyber Security Center (NCSC). Keep separate authority IDs, names and source domains.
- Status: official current-tenders listing and multiple notice titles/date ranges confirmed in indexed snapshot. Before showing any as open, inspect each notice detail and latest addenda/cancellation; the page's common end date may be a listing validity date rather than bid deadline. Detail fields, attachments, pagination completeness, automated fetch and reuse permission not tested.

### Entity separation and data rules
- Jordan Customs, Department of Lands and Survey, National Cyber Security Center, and National Center for Security and Crisis Management are four distinct buyer identities.
- Do not confuse NCSC (cybersecurity) with NCSCM (security and crisis management); their official domains and tender channels differ.
- Do not treat an RFI/statement of interest, an open-data archive resource, an EOI, a procurement plan or a third-party aggregator card as an active tender invitation.
- Prefer JONEPS for current tender status where the entity uses it; preserve the buyer and requesting-entity fields exactly as the central record shows.
- No customs/lands/security adapter, production import, merge or Pages deployment was performed. Findings remain research-only pending notice-level parser tests, network access, and terms/reuse review.


## Oversight, geospatial and transport regulators — verification pass (2026-12-20)

### Audit Bureau (ديوان المحاسبة)
- Official site navigation exposes a dedicated “Tenders” section: https://www.audit-bureau.gov.jo/Default/EN/
- The current indexed homepage exposes the menu but not the tender-list contents (the page snapshot remains at a loading placeholder). No actual notice, date, attachment, or working listing endpoint was verified in this pass.
- The Bureau's mandate covers ministries, departments, agencies, public institutions, municipalities and government-owned companies with at least 50% government shareholding; this is useful for institutional identity/coverage, not proof that every auditee is a buyer or publishes tenders on its own website.
- Classification: potential direct source, not yet notice-verified. Search JONEPS buyer records first; do not create an active-feed adapter from a menu label alone.
- References: https://www.audit-bureau.gov.jo/Default/EN/ ; https://ab.gov.jo/en/Pages/Contact_Us

### Royal Jordanian Geographic Centre (RJGC)
- Official homepage has a combined “Tenders and Announcements” feed: https://rjgc.gov.jo/?lang=en
- The indexed page shows a 17 September 2026 notice titled “Sale tender for unserviceable supplies at the Royal Jordanian Geographic Centre / 2026”. This is an asset-disposal/sale notice, not a purchase opportunity. Other entries on the same feed include recruitment notices, which must be filtered out as non-procurement.
- The official Procurement Department description confirms it handles direct purchases, requests for quotations, tender/solicitation referral decisions, and purchases through the General Supplies Department: https://rjgc.gov.jo/index.php/en/node/100
- Classification: official combined announcements feed and procurement function confirmed; this sample verifies a sale/disposal only, not an active procurement invitation. Parse announcement category/type and buyer identity; don't ingest jobs as tenders.
- Automation, attachment extraction and republication terms not tested.

### Civil Aviation Regulatory Commission (CARC)
- Official current/archive tender hub: https://carc.gov.jo/index.php/en/tenders
- A specific official 2026 notice states the tender was published on JONEPS and that all tender procedures are to be conducted through JONEPS, with only bid guarantees deposited at the Commission: https://carc.gov.jo/index.php/ar/node/1641
- This confirms the intended canonical current-tender route is JONEPS even though CARC also retains a local current/archive landing page. The local page is supplementary and useful for historical context/attachments; JONEPS controls current submission and status.
- Do not assume old CARC website notices are current. Verify exact tender number, latest JONEPS record, addenda and deadline before display.

### Land Transport Regulatory Commission (LTRC)
- Official domain and procurement correspondence are evidenced in LTRC tender documents, including the Commission's tender committee address and procurement email: https://ltrc.gov.jo/sites/default/files/rfp_its_final.pdf
- Older official invitation documents also direct procurement correspondence to Tender@ltrc.gov.jo: https://epayment.ltrc.gov.jo/sites/default/files/letter_of_invitation6-9.pdf
- This pass did not establish a current official tender listing page or a current 2026 notice. Treat the PDFs as evidence of procurement function only, not as a current feed.
- A search result that appeared to identify an LTRC “Currently Offered Tenders” page actually resolves to the Ministry of Awqaf domain; it is a false/misindexed result and must not be recorded as LTRC's page.
- Classification: procurement function confirmed historically; current channel and automated retrieval unverified. Search JONEPS buyer name and obtain an official current notice before building an adapter.

### Royal Jordanian Geographic Centre, Audit Bureau and CARC ingestion cautions
- Separate procurement invitations from disposal/sale notices, jobs, general announcements and historical tender archives.
- For CARC, use JONEPS as the canonical current status when the Commission itself directs bidders there.
- A dedicated navigation item or a PDF mentioning a procurement department is not enough to mark a source as a functioning current tender feed.
- No production source was enabled, no adapter was written, and no merge/deployment was performed. This section is research-only pending detail-level, pagination, attachment, automation and terms/reuse checks.


## SME access platforms and international organizations in Jordan — source classification (2026-12-20)

### Jordan Enterprise Development Corporation (JEDCO) and SMEHub
- Petra's official news report dated 15 December 2026 confirms launch of SMEHub by JEDCO in partnership with the Ministry of Industry, Trade and Supply, with Government Procurement Department and Government Tenders Department cooperation: https://petra.gov.jo/ourwebftp/index.php/en/news/jedco-launches-smehub-to-expand-business-access-to-government-contracts
- SMEHub is described as a digital platform for SME classification, business support, financing and access to government-contract opportunities; the report does not establish that it publishes a public tender notice feed.
- Classification: procurement-market access/support platform, not a tender source unless a dedicated public opportunity listing and its records are independently verified. Do not create a tender scraper for SMEHub based solely on the launch announcement.

### UNICEF Jordan — international organization opportunities (separate collection)
- Official UNICEF Jordan supply and procurement page: https://www.unicef.org/jordan/supply-and-procurement
- The official page currently lists multiple 2026 requests for proposals, including local transportation services (LRPS 2026-9204949), courier services (LRPS 2026-9204701), office furniture (2026-9204092), WASH programme evaluation (2026-9203926), and other services.
- These are UNICEF procurement opportunities in Jordan, not Jordanian government tenders. Keep a separate source-owner category (UN agency/international organization) and separate buyer IDs, eligibility, currency, deadlines, document links and submission routes.
- Before presenting any listed opportunity as open, inspect the individual notice for closing date, amendments and cancellation. The page-level list alone is not enough to establish current status.
- This is a useful expansion beyond government procurement, but it should be an optional “international organizations” collection, not merged into the national government-tender total.

### Current official source cross-check — central channels
- JONEPS public home snapshot dated 7 December 2026 shows recent tender titles and a range of buyer agencies; its tender-list pages expose tender reference, buyer, type, publication date and submission deadline. This reinforces JONEPS as the central discovery source, but a list snapshot is not a complete national buyer directory.
- Government Tenders Department official page currently lists central bids including 80/2026, 69/2026, 74/2026 and 94/2026; the dedicated “Tenders Under Offering” page exposes fields for tender number, title, issue date, submission date, documents, attachments, addenda and announcement. These are two related but distinct central-government source interfaces.
- Government Procurement Department explicitly states that its website's tender information is previous/archived and directs users to JONEPS for current tenders. Preserve its medicines/supplies archive, opening minutes, live broadcasts, referrals and annual purchase plans as lifecycle/history datasets, not as the current live invitation feed.
- Reference pages: https://www.joneps.gov.jo/ ; https://gtd.gov.jo/Default/Ar/ ; https://gtd.gov.jo/AR/Modules/TendersUnderOffering ; https://www.gpd.gov.jo/default/ar

### Classification rules
- Keep Jordan government buyers, municipalities/public authorities, state-owned companies, UN agencies and other international organizations as distinct source-owner classes.
- A business-support portal, supplier-registration page, procurement plan or contract-access service is not automatically a tender listing.
- Count a tender only after verifying a specific notice and its buyer/issuer, notice type, deadline, source URL and current lifecycle status.
- No production adapter, automated schedule, merge or deployment was performed in this pass. All additions are research/classification only; automation and reuse permissions remain untested.


## UNDP, UNGM and World Bank procurement — verification pass (2026-12-20)

### UNDP Jordan
- Official country procurement page: https://www.undp.org/jordan/procurement
- The page explains UNDP procurement methods (RFQ, ITB, RFP and micro-purchasing) and points users toward procurement announcements. It is a useful country landing page, but current notice-level discovery is more complete through UNGM and the linked UNDP Quantum procurement notice.
- A UNGM public notice for UNDP Jordan was verified: UNDP-JOR-00741,1, “Supply, Delivery, Installation, Testing, Commissioning, and Training Services”, RFQ; published 1 November 2026; stated deadline 30 December 2026 04:00 GMT-5. The notice page was edited 7 December 2026 and reports no revisions at that point. It links to the UNDP procurement notice and Quantum negotiation, supplier registration and supporting documents.
- Because the deadline is displayed in GMT-5 while the solicitation is for Jordan, preserve the timezone exactly and verify the solicitation document's authoritative submission time before converting/displaying a local deadline. At the 20 December 2026 research snapshot, this notice is a candidate open opportunity, but final status should be refreshed from UNGM/Quantum and its documents.
- UNGM is the public notice discovery surface; UNDP Quantum is the submission/negotiation system. Keep the notice URL, linked negotiation ID, source owner and submission channel separately.

### UNGM — international procurement discovery
- UNGM public notice example for UNDP Jordan: https://www.ungm.org/Public/Notice/320720
- This verifies that UNGM can expose Jordan-beneficiary procurement notices from international organizations with notice type, reference, publication date, deadline, beneficiary country, revisions and links to solicitation/submission systems.
- Classification: international organization opportunities, separate from Jordanian government procurement. A notice beneficiary country of Jordan does not make the issuer a Jordanian government buyer.
- For ingestion, filter by beneficiary country and issuer separately; retain notice reference, notice type, revision timestamp, exact deadline/timezone, source link and the official submission route. Avoid treating supplier-registration links or generic procurement policy pages as opportunities.

### World Bank — Jordan project procurement notices
- Official World Bank procurement detail page: https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00473889
- Verified notice OP00473889 under project P512635, “Support to Resilient and Sustainable Social Protection in Jordan”: Request for Expression of Interest, published status shown by the portal, borrower reference JO-SRSSP-CS-INDV-008, individual consultant selection, organization/department Ministry of Planning and International Cooperation, submission deadline 19 October 2026.
- This is an individual consultant EOI, not a goods/works tender. The deadline has passed as of the 20 December 2026 research snapshot; retain it as historical/closed unless a formal extension/reissue is found.
- Classification: donor-financed project procurement / consulting opportunity. The World Bank portal is the discovery source, while the borrower/government agency is the implementing or contracting entity. Preserve both identities and project ID.
- The World Bank page provides a useful structured notice record; no automated API/feed, attachment parsing or republication rights were tested in this pass.

### UNOPS Jordan
- Official country profile: https://www.unops.org/jordan
- The country page confirms UNOPS operations and projects in Jordan, including health, water, education and infrastructure, but this pass did not verify a Jordan-specific current tender feed or notice listing on the country page.
- Classification: potential international source owner; do not enable a Jordan tender adapter based on a country profile alone. Search UNGM and UNOPS' official procurement notice channels for specific Jordan-beneficiary notices before recording a live opportunity.

### Integration and status rules
- Keep at least four issuer classes distinct: Jordanian government/public entities; UN agencies (e.g. UNICEF, UNDP, UNOPS); international/donor procurement portals (e.g. World Bank); and private/NGO issuers.
- For donor-financed procurement, distinguish the financier/project, borrower/implementing agency, issuer, beneficiary country and submission platform. They are not interchangeable buyer fields.
- Classify notice types explicitly: ITB, RFP, RFQ, EOI/REOI, individual consultant, prequalification, contract award and cancellation. Do not flatten all into “tender”.
- No production adapter, scheduled fetch, merge or deployment was performed. Research only; status refresh, API/feed availability, attachment parsing, automation and terms/reuse checks remain pending.


## Additional UN agencies in Jordan — UNGM notice verification (2026-12-20)

### UN Women Jordan
- Verified current UNGM RFP: UNW-JOR-2026-00092, “RFP for Market Assessment, Product Selection”.
- Published 14 December 2026; deadline shown as 26 December 2026 03:47 (GMT-5); beneficiary country Jordan. The notice directs suppliers to the Quantum supplier portal and links to solicitation documents.
- At the 20 December 2026 snapshot, this is a candidate active opportunity. Preserve the displayed timezone exactly; confirm deadline and any revisions in the solicitation/Quantum system before showing it as open.
- Source: https://www.ungm.org/Public/Notice/325639
- Classification: UN agency opportunity, not Jordan government tender.

### UNRWA Jordan
- Verified UNGM EOI: EOIW-26-001, “Expression of Interest (EOI) for Prequalification of Construction, Maintenance and Civil Works Contractors for UNRWA Operations in Jordan”.
- Published 17 December 2026; deadline 31 December 2027 13:00 (GMT+3); beneficiary country Jordan. It seeks a roster of qualified contractors for future works and is a prequalification/EOI, not an immediate priced works tender.
- Source: https://www.ungm.org/Public/Notice/325990
- Classification: UN agency EOI/prequalification. Keep in a distinct notice type and do not imply guaranteed future invitations or contract award.

### International Organization for Migration (IOM)
- Verified UNGM RFQ 30000036882, reference JO10-2026-285 / JO42000003616, IT equipment for the EU-funded Support to Access to Justice in Jordan project.
- Published 12 November 2026; deadline 26 November 2026 13:42 (GMT+0), expired at this research snapshot. The procurement supports the Ministry of Justice and selected courts, but the issuer is IOM, not the Ministry.
- Source: https://www.ungm.org/Public/Notice/322394
- Classification: IOM procurement / donor-funded support project; preserve IOM as issuer and Ministry of Justice as beneficiary/implementing counterpart.

### World Health Organization (WHO) Jordan
- Verified EOI/EM/JOR/11/01, reference EM/ACO/JOR/P/0009747, for prequalification of vendors across multiple categories including events, IT, medical/lab equipment, medical supplies, construction, catering and logistics.
- Published 9 November 2026; deadline 21 November 2026 00:00 (GMT+3), expired. The notice explicitly states that the EOI is not a solicitation and does not invite a financial offer; it may create a vendor pool for later RFQs/ITBs/RFPs.
- Source: https://www.ungm.org/Public/Notice/321704
- Classification: vendor prequalification/EOI, not a tender invitation.

### UNHCR Jordan
- Official UNHCR supplier page states that notices are listed newest-first and, if no notices are listed, UNHCR is not currently requesting proposals or quotations: https://www.unhcr.org/jo/get-involved/become-supplier
- UNGM examples verified in 2026 include RFP/UNHCR/JOR/2026/3295 for interactive self-service kiosks (published 2 August; deadline 12 September 2026), ITB/UNHCR/JOR/2026/2600 for toners and cartridges (deadline 24 May 2026), and RFQ 3702 for CCTV maintenance in Azraq Camp (deadline 29 October 2026). All are expired at the research snapshot.
- Classification: UNHCR country supplier page plus UNGM notices; use the official page as an additional status channel and UNGM as a structured discovery channel. Do not infer a currently open opportunity from historical UNGM notices.

### Food and Agriculture Organization (FAO) Jordan
- Verified UNGM ITB 2026/FNJOR/FNJOR/138646 for a vehicle for FAO Jordan, published 20 October 2026; deadline 15 November 2026, expired.
- Verified UNGM RFP 2026/FNJOR/FNJOR/138657 for services supporting alternative local market access for smallholder horticulture farmers in the Jordan Valley, published 15 October 2026; deadline 19 November 2026, expired.
- Both notices require submission through UNGM. Sources: https://www.ungm.org/Public/Notice/318902 and https://www.ungm.org/Public/Notice/318377
- Classification: FAO procurement opportunities in Jordan; keep separate from government procurement and distinguish goods ITB from services RFP.

### UNOPS Jordan — notice-level evidence
- Verified UNGM RFQ/2026/65084 for conservation/restoration tools for the Department of General Antiquities, Jordan; published 20 October 2026; deadline 3 November 2026, expired. The notice states that responses are submitted through UNOPS eSourcing via UNGM.
- Source: https://www.ungm.org/Public/Notice/318907
- This provides notice-level evidence of UNOPS procurement benefiting a Jordanian government department. It does not establish that the Department of General Antiquities itself issued the procurement; issuer remains UNOPS.

### WFP — channel caveat
- WFP supplier guidance describes its e-tendering platform as In-Tend and explains that supplier registration/roster approval is distinct from receiving an invitation to bid. The guidance is general and does not verify a Jordan-specific live notice in this pass.
- Sources: https://www.ungm.org/Shared/KnowledgeCenter/Document?documentId=482822&widgetId=1008#page=6 and https://www.ungm.org/Shared/KnowledgeCenter/Document?documentId=482822&widgetId=1008#page=4
- Classification: do not assume every WFP opportunity is discoverable on UNGM; search its official In-Tend channel separately. No current Jordan-specific WFP notice or automated feed verified here.

### International opportunity status and data model
- New candidate current opportunity at snapshot: UN Women RFP UNW-JOR-2026-00092 (deadline timezone must be validated).
- Long-horizon EOI/prequalification: UNRWA EOIW-26-001 (deadline 31 December 2027); not an immediate tender.
- Verified expired notices: IOM, WHO, UNHCR, FAO and UNOPS examples above. Keep them as history only, not open cards.
- Preserve issuer, beneficiary country, implementing counterpart, donor/project, notice reference, notice type, published timestamp, deadline plus timezone, revisions, attachment list and submission system as separate fields.
- No production integration, adapter, scheduled fetch, merge or deployment was performed. Notice-level source discovery is verified; API/feed automation, attachments, status refresh and republication permissions remain untested.


## Development-bank and bilateral-donor procurement — verification pass (2026-12-20)

### European Bank for Reconstruction and Development (EBRD) — ECEPP
- EBRD states that procurement, prequalification, shortlisting and contract-award notices for EBRD-loan or EBRD-administered-grant financed contracts are now published on its Client eProcurement Portal (ECEPP): https://www.ebrd.com/home/work-with-us/project-procurement/procurement-notices.html
- Verified Jordan notice: project 56399, “Jordan: Shallala Wastewater Treatment Plant Rehabilitation and Expansion Works including Operation and Maintenance”; client Water Authority Jordan (WAJ); ECEPP ID 45743808; works; invitation for prequalification; published 28 September 2026; notice page shows closing date 12 January 2027 10:00. Search results have shown a conflicting 14 December 2026 close date in an older ECEPP index snapshot, so status/deadline must be re-read from the live detail notice and latest addenda before display.
- Official notice: https://ecepp.ebrd.com/delta/viewNotice.html?accessCode=NDE97GG5HH&locale=en
- Verified related consultancy prequalification under the same project: ECEPP ID 45744314, “PIU Support and Construction Supervision Consultancy Services”, published 19 August 2026, deadline 12 October 2026; closed at this research snapshot. Official notice: https://ecepp.ebrd.com/delta/viewNotice.html?accessCode=36RE2839AN&locale=en
- Verified EBRD General Procurement Notice for “NEPCO-Grid upgrades (NEPCO-Northern green substations and Northern green transmission line)”, project 55727, Jordan, client National Electric Power Company (NEPCO), published 26 July 2026. This is a General Procurement Notice (forward pipeline), not a live invitation to bid: https://ecepp.ebrd.com/delta/noticeSearchResults.html
- Classification: EBRD is financier; WAJ/NEPCO are client/implementing entities; ECEPP is notice and procurement channel. Keep all roles separate. EBRD's general procurement page explicitly says ECEPP is the primary publication platform for these client procurements.
- ECEPP listing and detail pages are notice-level sources; automated pagination/API, attachment retrieval, revisions and reuse permissions were not tested.

### European Union Delegation to Jordan / EEAS
- Official EU Delegation notice for service vehicle, reference EEAS/DELJORA/2026/005, published 19 October 2026; expression-of-interest registration deadline 2 November 2026. The notice anticipated a later procurement procedure. The registration deadline is past at this snapshot; do not display as open: https://www.eeas.europa.eu/delegations/jordan/call-expression-interest-provision-service-vehicle-duty-free-vehicle_en
- Official EU Delegation notice for ICT support services, reference EEAS/DELJORA/2026/003, published 20 September 2026; EOI registration deadline 4 October 2026; anticipated a negotiated procedure in October. Expired EOI stage: https://www.eeas.europa.eu/delegations/jordan/call-expression-interest-provision-ict-support-services_en
- Official EU Delegation notice for communication/social-media services, reference EEAS/DELJORA/2026/002, published 2 August 2026; EOI deadline 16 August 2026. It states eligible provider establishments in Jordan, Lebanon, Palestine and Egypt; expired EOI stage: https://www.eeas.europa.eu/delegations/jordan/call-expression-interest-provision-communication-and-social-media-services-mena-region-1_en
- Classification: EU/EEAS procurement is separate from Jordan government procurement. An expression-of-interest registration deadline is not necessarily the later bid deadline; track stages and subsequent invitation separately. No current open EEAS opportunity verified in this pass.

### German development cooperation — GIZ Jordan
- GIZ Jordan's official LinkedIn company account publishes tender invitations and directs interested Jordan-registered companies to email an expression of interest to JO_Quotation@giz.de to receive documents after screening. Examples include tender 7000018525 (EV charging workshop; deadline 30 July 2026), 7000015821 (conference systems; deadline 8 July 2026), 10023932 (IT equipment; deadline 29 June 2026), and 10036514 (digital platform for desalination facilities; EOI deadline 23 August 2026). These examples are all expired at the 20 December 2026 snapshot.
- GIZ says on its posts that its company page is where its Jordan tenders are announced: https://www.linkedin.com/company/giz-jordan
- Individual examples: https://www.linkedin.com/posts/giz-jordan_invitation-for-tender-number-7000018525-activity-7487016382539427840--wHU ; https://www.linkedin.com/posts/giz-jordan_invitation-for-tender-number-7000015821-activity-7478319063832788992-XY-A ; https://www.linkedin.com/posts/giz-jordan_invitation-for-tender-number-10023932-procurement-activity-7475057619808894977-SoIl
- Classification: official organization social channel is a discovery surface, while solicitation documents are supplied after eligibility screening. Treat each post as a procurement notice only after validating date, eligibility, reference and actual solicitation; preserve EOI registration versus bid submission stages. Social-channel ingestion reliability and reuse permissions remain untested.

### Agence Française de Développement (AFD)
- AFD's official procurement guidance states that bid invitations, EOIs, prequalification and award notices for projects financed by AFD abroad are published through its AFD/dgMarket notice portal: https://www.afd.fr/en/bid-invitations-and-procurement
- Portal: https://tenders-afd.dgmarket.com/index.do
- This pass did not verify a specific Jordan-beneficiary AFD procurement notice with sufficient notice-level detail. Treat AFD/dgMarket as a potential discovery source to filter by Jordan and verify actual notices, not as evidence of a current Jordan opportunity.

### KfW and other bilateral channels
- No KfW-specific Jordan procurement notice or official Jordan tender feed was verified in this pass. Do not add a KfW active-source adapter based on project finance or country presence alone.
- For donor-funded procurements, search the financing institution's notice system and the implementing buyer's official channel; keep the financier, borrower, client, issuer and beneficiary as distinct fields.

### Donor-funded opportunity integration rules
- Distinguish EBRD ECEPP, EU/EEAS, GIZ social-channel notices, AFD/dgMarket, UNGM and World Bank project procurement as separate source adapters and issuer classes.
- Notice types must preserve General Procurement Notice, Invitation for Prequalification, EOI, RFQ, ITB, RFP, invitation to tender and contract award as distinct lifecycle stages.
- Do not count a General Procurement Notice or EOI as an open bid invitation. Keep all deadlines with timezone and stage label.
- No adapter, scheduled fetch, production import, merge or deployment was performed. Research-only; automation, attachment retrieval, live revision checks and reuse permissions remain pending.


## Water and electricity utilities — follow-up verification (2026-12-20)

### Jordan Water Company — Miyahuna
- Official domain: https://www.miyahuna.com.jo/ ; the homepage was not accessible to the web retrieval layer in this pass. Official-domain tender-document evidence is available in archived PDFs, including the company's own invitation for the South Amman WWTP local reuse system: https://www.miyahuna.com.jo/ebv4.0/root_storage/ar/eb_tenders/c-t-24-0034-a.pdf . The document explicitly identifies Jordan Water Company – Miyahuna as Employer and its Procurement Manager as the contact.
- Official-domain historical tender document for C-T-23-0058-AF also directs bidders to the Miyahuna website and its Tenders & Procurement Directorate: https://www.miyahuna.com.jo/ebv4.0/root_storage/ar/eb_tenders/c-t-23-0058-af.pdf .
- Jordan government open-data catalogue has a Miyahuna dataset titled “Water Lines and House Connections Tenders”; its last update is 2024-10-15, so it is a stale dataset and not evidence of a current live feed: https://jordan.gov.jo/en/CustomPages/OpenDataItemDetails?hdn=3319&name=Waters+Jordan+Company+Miyahuna .
- Third-party tender aggregators currently index Miyahuna notices (examples include O-P-26-133-A/2026, C-T-26-0098-A/2026, C-T-26-0101-A/2026 and C-T-26-0102-A/2026), but their displayed data and deadlines have not been independently reconciled against an accessible official Miyahuna notice or official procurement portal in this pass. Do not ingest these aggregator pages as primary source records or mark their notices officially verified. Use them only as discovery leads; confirm each tender number, document, amendments and deadline from Miyahuna/JONEPS before publication.
- Classification: institution and official tender-document channel confirmed; historical tender PDFs confirmed; a current official machine-readable listing/feed, automation reliability, attachments at scale and reuse permissions remain unverified.

### National Electric Power Company (NEPCO)
- Official Arabic tender listing: https://nepco.com.jo/tenders.aspx ; official English listing: https://nepco.com.jo/en/Tenders.aspx . Both are direct company pages and show tender numbers, titles, close dates and detail links. NEPCO states it is wholly owned by the Jordanian government: https://www.nepco.com.jo/en/SectorStructure.aspx .
- Current snapshot on 2026-12-20: Arabic listing includes 88/2026 (general safety materials; JONEPS 2026005116; close date shown 2026-12-28), 87/2026 (computer consumables; close date shown 2026-12-20), 86/2026 (transformer oil testing devices; close date shown 2027-01-31), and 84/2026 (railway/phosphate OHTL crossing modifications; close date shown 2027-01-13). English listing additionally shows 83/2026 (HVAC filters; JONEPS 2026005108; close date 2026-12-28), 82/2026 (power converters; JONEPS 2026005180; close date 2027-01-31), 72/2026 (132 kV busbar disconnectors; close date 2026-12-20), and 60/2026 (New Marka and Abu Nseir substations; close date 2027-02-01).
- Critical discrepancy: the official PDF for tender 84/2026 states a submission deadline of 2026-12-23 at 2:00 PM Amman local time, while the official English listing snapshot shows 2027-01-13. Treat this as a material source/document conflict; do not display a definitive deadline or “open” status until the latest addendum or official detail page resolves it. Preserve both source observations and flag for human review.
- Several NEPCO tenders are also published through JONEPS. Deduplicate by buyer + tender number, preserve both the NEPCO notice URL and JONEPS ID/URL, and prefer the latest authoritative amendment for lifecycle status.
- Classification: official source and multiple actual notices confirmed; historical automated probe exists in earlier research, but this pass does not re-test the production fetcher. Attachment parsing, revision monitoring and reuse permissions still require validation.

### Irbid District Electricity Company (IDECO)
- Official company website: https://www.ideco.com.jo/ideconewsite/ ; its navigation explicitly includes “Tenders and Bids”. Official tender documents are hosted under https://www.ideco.com.jo/portal/TendersUploades/ .
- Actual 2026 tender evidence: official PDF “Tender No. 10/2026” contains detailed special requirements: https://www.ideco.com.jo/portal/TendersUploades/tender%20no.%2010%20-%202026%20gsf.pdf . Another official 2026 call-off tender document is hosted on the same domain: https://www.ideco.com.jo/portal/TendersUploades/call%20off%20contract%20no.%202%20-%202026%20gsf.pdf .
- Ownership context: KEC describes IDECO as a distribution company in which EDCO took over KEC's 55.4% shares in 2009; the company's historic public-sector origin does not make it a wholly government-owned entity today. See https://www.kec.jo/irbid-district-electricity-distribution-company-ideco .
- Classification: independent official tender-document channel confirmed with actual 2026 documents; a current consolidated listing/feed and current deadlines were not established in this pass. Do not assume all documents found in search are still open.

### Jordan Electric Power Company (JEPCO)
- Official tender invitation page: https://www.jepco.com.jo/ar/Home/Tender-Invitation . The page states that amendments and clarifications are published on the same page, but the indexed example is the historical JEP 70/2021 smart-meter procurement with 2022 deadline.
- Official historical clarification documents for JEP 60/2021 and smart-meter procurement are hosted on JEPCO's own domain; these confirm document/clarification handling but do not prove a current 2026 opportunity.
- Classification: official tender page confirmed, but current 2026 notice activity not verified in this pass. Keep as a monitored/discovery source only; do not infer current open tenders from historic content.

### Electricity Distribution Company (EDCO)
- KEC's official corporate pages confirm EDCO's ownership and southern/eastern concession area, and describe the privatization history; this is context, not a tender feed: https://www.kec.jo/electricity-distribution-company-edco .
- No independently verified official EDCO tender-listing URL or current official tender document was established in this pass. Third-party aggregators are discovery leads only and must not be promoted to primary-source status.
- Classification: buyer identity and ownership context verified; official tender feed and current notice verification pending.

### Electricity sector coverage rules
- Keep NEPCO (government-owned transmission company) distinct from the privately owned distribution companies JEPCO, IDECO and EDCO. Do not label all electricity-sector buyers as government agencies.
- Treat generation companies (CEGCO, SEPCO, IPPs and others) as separate buyers; their tenders require their own official-source verification rather than inheriting NEPCO status.
- Use JONEPS where the buyer explicitly publishes through it, but retain direct company notice pages as parallel evidence and deduplicate by exact buyer/reference.
- Do not treat third-party tender aggregators as authoritative sources. Discovery only; confirm official source URL, issuer, exact reference, tender type, current stage, amendments and deadline.
- No new adapter, schedule, production import, merge or deployment was performed. Research-only; automation, attachment retrieval, live revision checks and reuse permissions remain pending.


## Electricity generation companies — verification pass (2026-12-20)

### Samra Electric Power Company (SEPCO)
- Official open-tenders page: https://www.sepco.com.jo/en/tenders/1 ; official tender-news lifecycle page: https://sepco.com.jo/ar/tenders-news ; company profile: https://sepco.com.jo/en/about-us .
- The official open-tenders snapshot lists multiple 2026 notices including 108/2026, 107/2026, 104/2026, 103/2026, 102/2026, 106/2026, 105/2026 and others. The displayed deadlines for the first group are in November 2026 and are already past as of 2026-12-20; do not label them open solely because they remain in the “Open Tenders” page.
- The tender-news page supplies lifecycle clues, including “Tender has been published” and explicit “تم الاحالة للعطاء” (awarded/referral) statuses for some references such as 90/2026, 89/2026, 82/2026, 85/2026 and 80/2026. The page is not a reliable substitute for checking each detail and addendum; retain status as source-reported and timestamped.
- Ownership inconsistency: SEPCO's own About Us page says the company is wholly owned by the Jordanian government, while its English Tenders and Contact pages describe it as a private shareholding company. NEPCO's sector-structure page lists SEPCO among generation companies but does not resolve ownership. Record this conflict; do not assign a definitive ownership class until official shareholder records are checked.
- Official supplier registration and tender submission forms are available, but these are workflow pages, not tender listings: https://sepco.com.jo/en/suppliersreg1 and https://www.sepco.com.jo/en/node/add/tender_submission?cid=1447 .
- Classification: official tender listing and separate lifecycle/news listing confirmed, with actual 2026 notices. Listing contains stale past-deadline records in its “Open” category. A production adapter must independently reconcile close date, extension, cancellation, award/referral and detail-page status. Automated fetch, attachment integrity, and reuse permissions remain untested.

### Central Electricity Generating Company (CEGCO)
- Official advertised-tenders page: https://www.cegco.com.jo/View_Article.aspx?ID=287&Ic=0&name=Advertised+Tenders&ttype=0&type=1 ; official awarded-tenders page: https://www.cegco.com.jo/View_Article.aspx?ID=287&Ic=0&name=Awarded+Tenders&ttype=2&type=1 ; official company homepage: https://cegco.com.jo/ .
- The advertised-tenders page currently indexed shows historical records with latest visible examples from 2023 and earlier, including sales/disposals. The awarded-tenders page shows historical award records. No live 2026 procurement invitation was verified in this pass.
- CEGCO's homepage identifies the company as an electricity generator and links to Tenders; Amman Stock Exchange company profile provides corporate identity. NEPCO's sector structure lists CEGCO as one of Jordan's generation-sector companies.
- Classification: official advertised and awarded tender pages confirmed, but current 2026 invitation activity not verified. Keep as a monitored source, do not show historical notices as open. Distinguish procurement from asset sale/disposal notices.

### Other generation companies / IPPs
- NEPCO's official sector-structure page lists East Amman Generating Company, Qatraneh Generating Company, Amman Asia Power Company (IPP3) and AES Levant Holding B.V. Jordan (IPP4) as generation-sector participants: https://www.nepco.com.jo/en/SectorStructure.aspx .
- This establishes sector identity only. No official tender listing or 2026 notice for these entities was verified in this pass. Do not inherit SEPCO/CEGCO sources or enable adapters based only on sector membership.
- Classification: named buyers/market participants confirmed; tender-source status unknown/pending verification.

### Generation-sector integration rules
- Preserve the generation company as buyer/issuer; preserve NEPCO as transmission purchaser/offtaker only when the notice explicitly identifies it in that role. Do not merge distinct companies into a generic “Jordan Electricity” buyer.
- SEPCO status needs special handling: a page category named “Open Tenders” does not override a past closing date or later award notice. Calculate status from notice deadline plus verified extensions and lifecycle events, with conflict flags.
- Keep “tender invitation”, “clarification/addendum”, “bid opening”, “referral/award”, “sale/disposal” and “supplier registration” as separate event types.
- Ownership is not inferred from historical establishment by government. Record the contradictory official SEPCO descriptions pending shareholder verification.
- No adapter, scheduler, production import, merge or deployment was performed. Research-only; automated retrieval, revision monitoring, attachment parsing and reuse permissions remain pending.


## Renewable energy, petroleum and gas — verification pass (2026-12-20)

### Ministry of Energy and Mineral Resources (MEMR) — oil, gas and renewables
- Official ended-tenders archive: https://www.memr.gov.jo/En/Modules/ArchivedTenders ; official tender navigation exposes both “Currently Offered Tenders” and “Ended Tenders”.
- The archive contains actual 2026 notices and lifecycle events: re-tender 11/M/WORKS/2026 for technical services to optimize oil and petroleum-products storage (15–25 Oct 2026); tender 5/M/WORKS/2026 for gas transmission pipeline technical services; tender 3/M/WORKS/2026 for drilling an oil well in Jafr (28 Apr–1 Jun 2026); and an explicit cancellation of the 200 MW solar project's EOI (23 Dec 2025–31 Jan 2026).
- Petra's 18 Oct 2026 report independently confirms the re-issuance of 11/M/WORKS/2026 and describes the scope and qualification requirements. It is closed; do not surface it as open.
- MEMR announced upcoming competitive tenders for a 200 MW solar project, 100 MW wind project, 100 MW/4-hour battery storage, and 450 MW/7-hour pumped-storage hydropower. These are forward-looking investment announcements, not issued tender invitations yet; do not create tender records until formal solicitation documents are published.
- Classification: official archive and multiple actual notices verified; archive snapshot on the site says last updated 31/07/2026 and may not reflect all later events, so use page/detail timestamps and Petra corroboration. Automated polling and reuse permissions remain untested.

### Jordan Petroleum Refinery Company (JPRC / JoPetrol)
- Official current tender page: https://www.jopetrol.jo/En/Modules/Tenders . On the 2026-12-20 retrieval snapshot, the page explicitly states “There are no current tenders”.
- The official page includes date-range filters and the company’s e-services/supplier portal. The page also displays shareholder count and paid capital; do not infer state ownership from the company name or energy-sector role.
- 2026 tender announcements are discoverable in newspaper PDF archives and third-party aggregators. One August 2026 newspaper notice listed works, supplies, bids and an auction with September deadlines; these are historical/closed. Aggregator listings currently show apparent December 2026/January 2027 opportunities, but they conflict with the official current page's “no current tenders” snapshot. Do not mark those aggregator records open until the corresponding live official JPRC tender detail and current addendum are verified.
- Classification: official listing endpoint confirmed and current snapshot says no current tenders; historical public notices confirmed; live open tenders not confirmed in this pass. Keep the official page as monitored source and use third-party sources only as discovery leads.

### National Petroleum Company (NPC)
- An official-looking newspaper PDF announcement identifies National Petroleum Company PLC and tender SPV-04/2026 for field surveying, underground utilities detection and geotechnical investigations for a pipeline route, with a stated deadline of 30 August 2026.
- The notice is closed and the newspaper PDF is not the company's own web domain. This pass did not verify a first-party NPC tender listing or document URL. Treat it as a historical lead only; do not register a verified first-party adapter until the company source is located.

### Public–Private Partnership Unit (PPPU) — Al-Mujib pumped hydro
- Official PPPU notice: https://www.pppu.gov.jo/En/NewsDetails/Request_for_Qualification_RFQ_Announcement ; Request for Qualification for Al-Mujib 450 MW Pumped Hydro Energy Storage Project under BOOT/PPP.
- The notice is dated 15 Oct 2026. It says RFQ applications are due 18 Jan 2027 at 12:00 PM Jordan local time. This is a current qualification stage, not a final construction bid invitation; only shortlisted applicants progress to RFP. RFQ documents require a JOD 1,000 (or USD equivalent) fee and company registration evidence.
- Classification: official RFQ and procurement stages verified. Keep project sponsor/client, PPPU procurement authority and eventual project company/implementer as distinct roles. Do not classify the RFQ as an ordinary goods/services tender.

### EDAMA — energy, water and environment opportunity board
- Official opportunities page: https://edama.jo/tenders/ ; EDAMA explicitly says it lists its own RFP/RFQ opportunities and opportunities related to Jordan's energy and environment sector.
- Current listing includes Industrial Symbiosis Implementation Expert, reference A_T_2.4_0393_5, announced 15 Dec 2026. The detail page https://edama.jo/tor-is-implementation-expert/ contains a date conflict: “Final Submission on: January 14, 2026” despite announcement date 15 Dec 2026, and clarification questions are accepted until 2 Jan 2027. Do not infer the final deadline is 14 Jan 2027; flag the date contradiction for human review and request issuer clarification.
- Other listed items include Stakeholders Zoning Expert (27 Oct 2026), Service Provider Assignment (11 Oct 2026), and renewable-energy labour-market research (15 Sep 2026). Verify each detail page and closing date individually; list publication alone is not proof of current openness.
- Classification: independent sector opportunity discovery board confirmed; issuer varies by opportunity. Preserve EDAMA as publisher/platform and actual contracting organization as buyer where specified. No automated ingestion or reuse permissions verified.

### Energy and petroleum integration rules
- Distinguish MEMR government procurements/investment RFQs, PPPU PPP qualification processes, JPRC company procurement, NPC notices, and EDAMA/sector opportunity listings.
- Preserve procurement stage exactly: investment announcement, EOI/REOI, RFQ/qualification, RFP, ITB/tender, addendum, cancellation, award, auction/sale.
- A future project announcement is not a live tender. An RFQ is not an RFP. A listing titled “currently offered” does not override contradictory date or lifecycle evidence.
- Where dates conflict (EDAMA final deadline; third-party JPRC listings vs official “no current tenders”), show a review flag and avoid inventing a corrected date/status.
- No adapter, schedule, production import, merge or deployment was performed. Research-only; automation, revision checks, attachment retrieval and reuse permissions remain pending.


## Mining, phosphate, potash and fertilizers — verification pass (2026-12-20)

### Jordan Phosphate Mines Company (JPMC)
- Official Arabic tender portal: https://www.jpmc.com.jo/ar/tender ; official English tender portal: https://www.jpmc.com.jo/en/tender .
- The official live listing snapshot retrieved 2026-12-20 shows:
  - T2026/51 SH, phosphogypsum utilization to produce sulfuric acid under BOOT at Shidiya; extension notice shows closing date 2026-12-28.
  - T2026/55 SH, open-pit mining and financing/design/construction/operation/transfer of phosphate beneficiation plants for Areas 1, 2 and 3 at Shidiya under BOOT; published 2026-12-13, closing 2027-01-31. Detail page: https://www.jpmc.com.jo/ar/tender/tender-announcement-no-t202655-sh-open-pit-mining-and-the-financing-design-construction-operation-and-transfer-of-a-phosphate-beneficiation-plant-area-1-area-2-and-area-3-shidiya-hashemite-kingdom-of-jordan-build-own-operate-and-transfer-b .
  - T2026/46 SH and T2026/53 SH are mining/screening/handling works with past December deadlines in the snapshot; do not show open absent verified extensions.
  - T2026/52 F staff transport and T2026/43 ALL sea/air freight notices have past deadlines in the snapshot.
- The portal has separate current and ended tender categories. Preserve Arabic and English title, exact reference, tender category (including SH/F/ALL), original detail URL, dates and extensions. Distinguish BOOT investment/concession tenders from ordinary supply or works procurement.
- Petra reports JPMC signed a USD 100m contract on 2026-12-16 to build a DAP production unit and storage warehouse with a local consortium. This is a signed contract/award news item, not an open tender; do not create a live invitation from the news report.
- Classification: official portal and actual current 2026/27 invitations confirmed; detail pages and amendments must be monitored for final status. Automation, attachment download and reuse permissions remain untested.

### Arab Potash Company (APC)
- Official active tenders page: https://www.arabpotash.com/EN/Modules/Tenders ; official supplier e-service page: https://www.arabpotash.com/EN/Pages/Eservice . The e-service page confirms supplier registration and secured supplier lifecycle portal, and explicitly directs suppliers to the public Active Tenders page for open notices.
- Official active-tender snapshot:
  - IFB 202604166/EB, Digital Twin Framework and Deployment Enablement consultancy; purchase date 2026-12-21, closing 2027-01-10, document price JOD 116, bid bond JOD 5,500.
  - IFB 202603994/NA, package substations for township; closing date shown on the official portal 2026-12-27 in the current snapshot.
  - Other visible notices include IFB 202604008/NA radial tubeless tires and earlier 2026 construction, gas pipeline protection and equipment tenders; each must be checked individually because some listed “active” records have historical/past close dates.
- The APC portal includes a link to awarded tenders. Keep award notices distinct from active invitations. Supplier registration/e-service is not itself a public tender notice.
- Classification: official tender listing and supplier portal confirmed, with actual live notices; automation, pagination coverage, detail/addendum reconciliation and reuse permissions remain untested.

### Jordan Advanced Company for Specialty Fertilizer Industries (JASFert)
- A third-party tender index reports JAS 01-2026 for basic engineering services for the Phosphoric Acid and Specialty Fertilizers Complex, with bid deadline 2026-10-26 (closed). It describes JASFert as a joint venture established by JPMC and APC and gives a tender contact at tender@jasfert.com. Source: https://www.globaltenders.com/freetenders-detail/Basic-Engineering-Services-For-The-Phosphoric-Acid-And-Speciality-Fertilizers-Complex-GTF027946 .
- Petra confirms JPMC and APC signed a partnership agreement on 2026-07-19 to develop an integrated industrial complex and establish JASFert. Official Petra report: https://petra.gov.jo/dotcleen/index.php/en/news/arab-potash-phosphate-mines-companies-to-establish-integrated-fertilizer-industrial-complex .
- No first-party JASFert tender listing or original solicitation document was independently verified in this pass. Treat JAS 01-2026 as a discovery lead only, not a primary-source verified tender. Do not activate a JASFert adapter until a first-party domain/document or official buyer confirmation is obtained.

### Mining and fertilizer source classification rules
- Keep JPMC and APC as distinct buyers with independent tender portals. JASFert is a separately incorporated joint venture/project company only after its legal identity and first-party procurement channel are verified.
- Separate ordinary procurement, mining/beneficiation works, BOOT/PPP investment concessions, auctions/sales, supplier registration, addenda and award/contract news.
- Do not treat a signed contract or strategic investment announcement as a tender invitation.
- For listings with past close dates still shown in “Active Tenders”, calculate lifecycle from deadline plus official extension/cancellation/award evidence; flag discrepancies for review.
- Do not rely on tender aggregators as primary sources. They may identify leads but every notice must be confirmed on the issuer's own portal or original signed solicitation.
- No adapter, schedule, production import, merge or deployment was performed. Research-only; automated retrieval, attachment integrity, revision monitoring and reuse permissions remain pending.


## Industrial estates, Aqaba ports and logistics — verification pass (2026-12-20)

### Aqaba Development Corporation (ADC) — port and logistics procurement
- Official procurement portal: https://www.adc.jo/procurement-tenders?lang=en . The portal provides 53 result records in the current indexed snapshot, with reference, publication date, deadline, category, detail page and attachments. It mixes invitations, pre-announcements, amendments, bid-result announcements and other procurement lifecycle records; do not treat every row as a live bid.
- Actual notice 100/A/2026: access road works leading to the new Aqaba Port for Marine Services; published 22 Nov 2026, submission deadline 21 Dec 2026 at noon Jordan local time. The notice includes GTD contractor classification and tender security. Detail: https://www.adc.jo/procurement-tenders/tender-no-100a2026 .
- Tender 90/A/2026 marine works for new oil terminal had deadline 16 Dec 2026 and is closed as of this verification date, despite portal status text “Open for Bidding”; detail: https://adc.jo/procurement-tenders/tender-no-90a2026 .
- EPC pre-announcement for the new oil terminal (27 Sep 2026) is explicitly a pre-announcement anticipating formal RFP release, not the RFP itself: https://www.adc.jo/procurement-tenders/announcement-epc-tender-new-oil-terminal .
- Official ADC news in late 2026 confirms an EPC tender has been issued for marine civil works and a specialized EOT operator tender is expected to follow. News is contextual corroboration; create tender records only from formal solicitation notices.
- Classification: official portal and actual notices confirmed; lifecycle labels can be stale and must be recomputed from deadlines, addenda and award/cancellation notices. Automation, attachment validation and reuse permissions remain untested.

### Aqaba Special Economic Zone Authority (ASEZA)
- Official notice PDF for supplies tender 136/2026: supply of various vehicles. Issued 18 Nov 2026; bid submission deadline 22 Dec 2026 at 12:00 noon; sale of tender documents ends 21 Dec 2026. Official PDF: https://www.aseza.jo/EBV4.0/Root_Storage/AR/EB_Tenders/العطاءات/2026/136/اعلان_دعوة_العطاء_لوازم_رقم_136-2026.pdf .
- ASEZA is the issuing authority for this tender, distinct from ADC. Keep the two buyer entities separate even when projects are in Aqaba and ADC operates port infrastructure.
- Classification: official original notice PDF and deadline verified; listing/feed automation and amendments still need checking.

### Aqaba Company for Ports Operation and Management (ACPOM)
- Official company page: https://www.acpom.com.jo/Default/En ; official About Us: https://www.acpom.com.jo/EN/Pages/About_Us .
- Official page includes a “Tenders” navigation link, but this pass did not verify the destination listing or a current notice. The About Us page says ACPOM manages, operates and maintains port assets and was converted in 2017 into a limited-liability company wholly owned by the government. ADC describes it as state-backed and as operating assets owned by ADC.
- Classification: buyer/operator identity and government ownership context verified; a working first-party tender feed and current notices remain unverified. Do not assume ADC notices are ACPOM tenders.

### Jordan Industrial Ports Company (JIPC)
- Official homepage: https://www.jipc-jo.com/ identifies JIPC as an Aqaba-based industrial port company focused on fertilizer commerce, vessel services, cargo handling, storage and port maintenance.
- This pass did not locate a working official tender listing or verify an actual 2026 JIPC tender invitation. Do not treat its corporate services or homepage as a tender source.
- Classification: company and port-operator identity confirmed; tender feed/current notice pending.

### Aqaba Container Terminal (ACT)
- Official operator/terminal information is available through https://www.apmterminals.com/aqaba and terminal documents hosted on APM Terminals' domain. A 2025 newspaper-hosted notice shows ACT issued a 2025 tender and provides Procurement/Supply Chain contact, but no first-party ACT 2026 tender notice or public tender-list page was verified in this pass.
- Treat the newspaper PDF as historical discovery evidence only; do not register it as a first-party source. Verify any future notice against ACT/terminal procurement channels and original solicitation.
- Classification: terminal identity and historical tender activity confirmed; current first-party listing and 2026 opportunities not verified.

### Industrial estates / other logistics channels
- ADC's official transport and logistics page describes port and logistics infrastructure, operating concessions and partners including APM Terminals, AD Ports Group, JPMC, Jordan Industrial Ports Company and NEPCO. This is an ecosystem map, not proof that each partner has a public tender feed.
- No current first-party tender listing for Jordan Industrial Estates Company (JIEC) was verified in this pass. Keep it pending rather than deriving procurement activity from industrial-estate operations.
- No adapter should be inferred for AD Ports Group, APM Terminals or concession operators from ADC's own tender portal; each legal entity needs its own issuer/source verification.

### Port and logistics integration rules
- Keep ADC, ASEZA, ACPOM, JIPC, ACT, JIEC and concession operators as distinct legal buyers/publishers. Do not merge all Aqaba notices into one buyer.
- Preserve formal notice type: pre-announcement, RFQ/EOI, RFP/ITB, addendum, deadline extension, bid-result announcement, award, cancellation, concession/BOOT/EOT opportunity.
- “Open for Bidding” is not authoritative where the deadline has passed. Calculate status from the latest official deadline and verified lifecycle events; raise a review flag on conflict.
- Distinguish port construction procurement from long-term concession/investment opportunities and from routine port service tariffs/procedures.
- No adapter, schedule, production import, merge or deployment was performed. Research-only; automated retrieval, attachment integrity, revision monitoring and reuse permissions remain pending.


## Industrial estates and SME development procurement — verification pass (2026-12-20)

### Jordan Industrial Estates Company (JIEC)
- Official corporate website: https://www.jiec.com/en/ . It identifies JIEC as the developer/operator of a nationwide industrial-estate network and lists a “Tenders” navigation item among quick links. The official site describes nine industrial estates, while older indexed versions show eight; estate-count figures are time/version-sensitive and must not be used as procurement data.
- Official JIEC tender page indexed at https://www.jiec.com/en/tenders/ . A prior research snapshot surfaced official notices 11/2025 and 12/2025 for garden/cleaning works at Madaba Industrial Estate. These are historical procurement examples, not current open tenders as of 20 Dec 2026. Preserve them as evidence that JIEC has a first-party tender channel, but re-check the live page and each original notice before importing.
- JIEC is a private shareholding company/legal successor to the former public corporation under the Development Zones Law; do not automatically classify every JIEC procurement as a central-government ministry tender. The buyer remains JIEC.
- Classification: first-party tender channel and historical tender records confirmed; current open notice status not established in this pass. Do not claim a live 2026 JIEC tender.

### Jordan Enterprise Development Corporation (JEDCO)
- Official website: https://jedco.gov.jo/ and contact page https://jedco.gov.jo/EN/Pages/Contact_Addresses . Official pages establish JEDCO as a government development body supporting MSMEs and provide procurement contact information, but this pass did not establish a stable, machine-readable public tender-list feed on its website.
- JEDCO has published procurement notices through its official social channel and the Jordan News Agency. Examples surfaced include media-content production (published Aug 2026; bid deadline 6 Sep 2026) and communications-strategy consultancy (deadline 11 Oct 2026). These are closed historical examples; social/news republication is useful discovery evidence but should link to the original JEDCO solicitation or procurement department for authoritative documents.
- On 15 Dec 2026 JEDCO launched SMEHub with the Ministry of Industry, Trade and Supply, GPD and GTD, intended to connect SMEs to government contracts, financing and support services. SMEHub is an SME-access/support platform, not itself a tender issuer or proof of a separate tender feed. Keep JEDCO tenders distinct from government tenders merely surfaced through SMEHub.
- Classification: issuer identity and historical procurement activity confirmed; official live tender index/feed and automated retrieval not verified.

### Al Daman for Development Zones Company (DDC) and development-zone subsidiaries
- Official DDC website: https://ddc.com.jo/en/ . DDC states it is owned by the Social Security Investment Fund and holds 100% of North Development Corporation (Irbid Development Area) and 80% of Mafraq Development Corporation (King Hussein Bin Talal Development Zone).
- The ownership/holding structure does not prove a public tender feed. This pass did not verify a live official procurement page or current solicitation for DDC, North Development Corporation or Mafraq Development Corporation.
- Keep each legal issuer separate. Do not assign a DDC notice to the subsidiary, or vice versa, without the named contracting entity on the notice.
- Classification: corporate structure and zone roles confirmed; tender listing/current notices pending. Official site access may require normal browser verification due to anti-bot interstitials.

### TenderHub treatment and controls
- Add JIEC as an official-source candidate with historical tender evidence; monitor its first-party Tenders route and preserve each notice/attachment. Do not label archived 2025 notices as open.
- Add JEDCO as an issuer/discovery candidate, but do not mark it as an automated feed until a stable official list or direct procurement-document route is verified. Keep SMEHub as a business-support/contract-access platform, not as an issuer.
- Add DDC, North Development Corporation and Mafraq Development Corporation to the source-discovery register only; no tender adapter until a first-party solicitation channel is found.
- Preserve issuer legal name, procurement channel, notice URL, original document, issue date, deadline, amendment history, and procurement lifecycle stage. Distinguish central-government tenders, state-owned-company tenders, private shareholding company procurement, and development-zone/concession opportunities.
- No scraper, adapter, schedule, production import, merge or deployment was performed. Research and documentation only; permissions, rate limits, and reuse rights remain to be checked before automation.


## Independent government-company and authority channels — cross-check (2026-12-20)

### NEPCO — National Electric Power Company: direct site plus JONEPS mirror
- Official English listing: https://nepco.com.jo/en/Tenders.aspx ; Arabic: https://nepco.com.jo/tenders.aspx .
- The company publishes tender cards on its own site, but several notices explicitly state they are issued through JONEPS and provide the matching JONEPS reference. Examples in the current snapshot: NEPCO 83/2026 corresponds to JONEPS 2026005108; NEPCO 82/2026 corresponds to JONEPS 2026005180; Arabic listing shows NEPCO 88/2026 with JONEPS 2026005116. NEPCO 84/2026 also appears on both languages of the company site, with close date 13 Jan 2027 in the latest English snapshot.
- Integration: treat NEPCO as the contracting buyer and NEPCO's own page as a useful mirror/detail source, but deduplicate the JONEPS and NEPCO records using buyer + NEPCO tender number + JONEPS number where available. Preserve both URLs and record source-of-truth/last-modified provenance. Do not create two opportunities from the same tender.
- A previous NEPCO deadline discrepancy (Arabic/English/attached notice) remains a reason to capture deadline from the signed notice and flag conflicts rather than blindly trust the listing.
- Classification: direct company tender page confirmed; many notices are centrally published through JONEPS too. Automated retrieval and legal reuse permission remain untested.

### ASEZA — Aqaba Special Economic Zone Authority: distinct live procurement portal
- Official active list: https://www.aseza.jo/Ar/Modules/Tenders ; archive: https://aseza.jo/AR/Modules/ArchivedTenders ; automation guide: https://aseza.jo/AR/Pages/منصة_أتمتة_عطاءات_السلطة?View=8469 .
- The live list is not merely a one-off PDF: it shows multiple pages and mixed procurement lifecycle entries, including invitations, amendments, preliminary evaluation results and preliminary awards. The separate archive has extensive historical records. Engineering tenders are also published through a dedicated engineering tenders route/category and PDF documents.
- Snapshot examples: supplies tender 144/2026 for ornaments/decorations had deadline 22 Dec 2026; supplies tender 140/2026 for an electronic collection/debtor-management system had deadline 29 Dec 2026; tender 139/2026 for a data hall had an amended deadline 28 Dec 2026. The same list also shows result/award notices and tenders whose deadlines had passed, so list membership alone does not mean open.
- Tender 136/2026 vehicle supply: original official PDF confirms deadline 22 Dec 2026 at noon, document sale until 21 Dec. Preserve the original PDF and monitor addenda.
- Integration: high-priority first-party source candidate with at least two distinct routes/categories (supplies and engineering), plus archive and tender automation portal. Parse notice type and amended deadline; do not classify preliminary opening/evaluation/award as a new invitation. Need inspect the platform's terms, authentication boundaries and technical access before automation.
- Classification: official current/archived portal and official PDFs verified; not yet integrated or tested.

### Jordan Airports Company (JAC)
- Government Budget Department's 2026 budget-law chapter identifies Jordan Airports Company as a private shareholding company wholly owned by the government. Official budget PDF: https://gbd.gov.jo/uploads/files/gbd/law-min/2026/en/8169.pdf .
- Ministry of Transport reporting in 2026 says requirements were being completed in preparation for tender documents related to development and operation of Amman Civil Airport. This is preparation, not proof that the tender has been formally issued: https://www.mot.gov.jo/Ar/NewsDetails/وزيرة_النقل_تتابع_مستجدات_ترخيص_وتشغيل_مطار_عمان_المدني .
- No public JAC tender-list/feed or current JAC-issued solicitation was verified in this pass. Historical airport runway works were issued by GTD with JAC as beneficiary, so the issuing buyer and beneficiary must not be conflated.
- Classification: government ownership and future procurement pipeline context verified; no active first-party JAC feed/current invitation. Monitor JAC and Ministry of Transport, but create a tender only when the formal invitation is published by the named issuer.

### Central procurement boundary — GPD and JONEPS
- GPD's own site states that its tender information pages represent previous/archived tenders and that current tenders should be consulted through JONEPS. Its medication/supplies pages include notices, bid-opening records, livestreams, referrals and archives: https://www.gpd.gov.jo/Default/Ar .
- JONEPS is the central live invitation index and exposes buyer, requesting entity, tender type, publish date, deadline and lifecycle stage. Use it as the canonical common discovery/index layer for public entities that issue through the platform; preserve issuer pages as corroborating/detail sources.
- Integration rule: do not add every public company as an independent feed solely because it appears as a buyer on JONEPS. Register buyer identity separately from the source endpoint. A company may have its own public page that mirrors JONEPS, a genuinely separate portal, or no public feed at all.
- No adapter, scraper, schedule, production import, merge or deployment was performed. Research-only; automation, attachment checks, terms, rate limits and reuse permissions remain pending.


## Health, hospitals and universities — procurement-source verification (2026-12-20)

### Government Procurement Department (GPD) — centralized public-health procurement
- Official English portal: https://www.gpd.gov.jo/Default/EN/ . GPD states its remit is unified procurement of medicines and medical supplies for the public health sector, including Ministry of Health and Royal Medical Services.
- The official site explicitly says its bid information is previous/archived and directs users to JONEPS for current bids. It separately exposes medicines and supplies notices, bid-opening records, referrals/awards, archives and annual purchase plans.
- TenderHub rule: model GPD as a central procurement issuer/channel and JONEPS as the current tender publication platform where the live solicitation is hosted. Do not create a second live tender from GPD's archived copy. Preserve GPD's historical lifecycle documents as supporting records.
- Classification: official remit and archive/current-platform distinction verified; current tender source should be JONEPS.

### Jordan University Hospital (JUH)
- Official hospital tender-document host: https://hospital.ju.edu.jo/tender_sub/ . Official PDFs show a dedicated Tenders and Supply Department, procurement request numbers, supplier instructions and formal referral/award documents.
- A recent third-party listing reports an anaesthesia/resuscitation medical-equipment tender with deadline 4 Jan 2027, but this pass did not retrieve its original official solicitation PDF or verify its official current status. Treat this as a discovery lead only; confirm through JONEPS and/or the hospital's own PDF before importing.
- Historical official PDF example: purchase request 224001192 for medical supplies. It establishes the direct document pattern but is not a current opportunity.
- Classification: first-party document repository confirmed; no independently verified current open JUH notice in this pass. Do not treat third-party tender aggregators as primary sources.

### Jordan University of Science and Technology (JUST)
- Official tenders page: https://www.just.edu.jo/ar/News/Pages/Tenders.aspx . It has separate “New Tenders” and “Awarding Tenders” sections. The university also lists a Central Tenders Department and Central Supplies Unit in its official organization directory.
- This pass confirmed a first-party tender landing page, but its current notice rows/documents were not independently extracted from the official page. Third-party indexed current examples are discovery leads only and must be matched to the original JUST notice or JONEPS.
- Classification: official tender page and responsible department verified; live notice ingestion requires direct-page and document validation.

### The Hashemite University (HU)
- Official tender announcement page: https://hu.edu.jo/unitcenter/tender_anno.aspx?t=0 . It exposes year, tender number, description, publication date, start date, closing date, document fee, guarantee, notes and downloadable documents.
- Official current snapshot includes 2026 tender 53 for HVAC chillers at the library (re-tender), closing 13 Jan 2027; tender 83 stationery, closing 11 Jan 2027; tender 79 computers/printers, closing 11 Jan 2027. It also shows notices with 21 Dec deadlines; those must be closed after the deadline and not shown as live.
- Tender 73 for chronic-disease medicines for the university health centre is a university procurement notice, not automatically a national Ministry of Health/GPD medicines tender. Keep the buyer as The Hashemite University.
- Classification: first-party live listing and downloadable documents confirmed; preserve each row's dates and amendments and validate PDF content.

### Royal Medical Services (RMS) and UN procurement
- GPD's official remit includes public-health medicine/supply procurement for RMS; current centralized medicines/supplies bids should be sourced through JONEPS/GPD as applicable.
- UNGM official notice ITB/2026/65229, issued by UNOPS, concerns medical equipment for Princess Muna Al-Hussein Maternity Hospital at King Hussein Medical Center/RMS. It was published 26 Nov 2026 and the notice includes amendments and clarifications; the beneficiary is RMS, but the contracting/procuring issuer is UNOPS. Its response is through UNOPS eSourcing/UNGM.
- TenderHub must create an UNOPS-issued record with RMS as beneficiary, not an RMS-issued record. Track amendments and latest deadline from the official UNGM notice. Verify deadline from the latest amendment before displaying an open status.
- Third-party RMS tender listings are discovery only unless the solicitation is confirmed through JONEPS, RMS official channels, or UNGM when UNOPS is the issuer.

### Ministry of Health and other public hospitals
- GPD is the central procurement route for medicines and medical supplies for the public health sector; do not assume every Ministry of Health or hospital maintenance/works procurement is centrally handled by GPD.
- For each MoH directorate, hospital, Royal Medical Services unit, and university hospital, identify the contracting entity and verify whether the actual solicitation is on JONEPS, a first-party portal, or an international agency system.
- No separate current Ministry of Health direct public tender feed was verified in this pass. Keep MoH and hospitals in the source inventory, but do not activate an unverified adapter.

### TenderHub integration and data-quality rules
- Maintain separate entities: GPD (central buyer/channel), JONEPS (publication platform), MoH, RMS, JUH, JUST, The Hashemite University, UNOPS, and the beneficiary hospital/site.
- A university's own procurement for its health centre is not automatically GPD national medicine procurement.
- A UNOPS solicitation for an RMS facility is UNOPS-issued and RMS-beneficiary; never collapse issuer and beneficiary.
- Distinguish invitation, re-tender, extension, addendum, bid opening, referral/award, archive and annual plan. A procurement plan is not an invitation.
- Use official downloadable PDF/document as the evidence record; preserve document checksum, source URL, tender number, dates, addenda, buyer and beneficiary. Compare official portal metadata against the original PDF and flag conflicts for human review.
- No adapter, scraper, schedule, production import, merge or deployment was performed. Research/documentation only; reuse permissions and automated access remain unverified.


## Additional official university and health procurement verification — 2026-12-20

### Al-Balqa Applied University (BAU)
- First-party procurement/tenders page: https://www.bau.edu.jo/bauar/Units/Tenders/Tender_Main.aspx
- Official page exposes current tender number, subject, copy fee, closing date, opening date, bid security and specification/document access. Its procurement directorate states that it procures supplies and works for the university and affiliated colleges.
- Snapshot observed 20 Dec 2026: tender 97-2026 for admission/registration printing supplies has a listed deadline 28 Dec 2026; tender 89-2026 diesel and tender 99-2026 training services and tender 100-2026 curtains show 15/16 Dec deadlines and must not be treated as open on the snapshot date without an official extension.
- The university news feed also lists repeated procurement notices throughout 2026. Treat the tender table as primary and news feed as a discovery/notification channel.
- Classification: first-party source and structured listing confirmed; document downloads and amendments should be captured per tender. Do not infer opening/closing time where only a date is published.

### Mutah University
- First-party central tenders list: https://www.mutah.edu.jo/Lists/Tenders/Tenders.aspx
- Official SharePoint list exposes tender number, publication date, closing date, title and linked documents; individual tender detail pages and original PDFs are available.
- Snapshot observed 20 Dec 2026: tender 75/ت/2026 for operation/management of internal golf-cart transport is a re-tender with listed closing date 30 Dec 2026. Tender 80/ل ف/2026 for an Umrah trip has closing date 20 Dec 2026; because no exact closing time is visible, mark deadline-day status for human/time validation rather than assuming it remains open all day. Several November notices have passed their listed deadlines.
- Official PDF for 77/ل ف/2026 confirms tender-document structure and the university's procurement contact, but its 23 Nov deadline is historical.
- Classification: first-party list + individual detail pages + PDFs confirmed. Preserve re-tender status, attachments and deadline date; monitor changes to individual SharePoint list items.

### Government Procurement Department (GPD) / centralized health procurement
- Official site: https://www.gpd.gov.jo/Default/EN/
- GPD explicitly says its bid information represents previous/archived bids and directs users to JONEPS for current bids. Its remit includes unified medicine and medical-supply procurement for the public health sector, including Ministry of Health and Royal Medical Services.
- Classification: official historical/archive and context source; do not ingest its archived bid lists as current opportunities. Use JONEPS for current centralized procurement and retain GPD for archive, referrals, opening minutes and purchasing-plan context where available.

### Jordan University Hospital (JUH)
- Official hospital document domain: https://hospital.ju.edu.jo/tender_sub/
- Official PDF example 226000002 is a purchase request/quotation form with a deadline 25 Jan 2026, so it is historical evidence of first-party document publishing, not a current opportunity.
- A third-party index reports a medical-equipment procurement for the Anesthesia and Resuscitation Department, allegedly closing 4 Jan 2027. This pass did not locate the matching official JUH notice/PDF; treat it strictly as a discovery lead and do not import as confirmed until matched against the hospital's official tender page/PDF or JONEPS.
- Classification: first-party PDF pattern confirmed; no independently verified current JUH live tender in this pass.

### UNOPS procurement benefiting Royal Medical Services (RMS)
- Official UNGM notice: https://www.ungm.org/Public/Notice/323860
- ITB/2026/65229 was issued by UNOPS for medical equipment at Princess Muna Al-Hussein Maternity Hospital / King Hussein Medical Center (RMS beneficiary). UNGM shows publication 26 Nov 2026 and a displayed deadline 5 Jan 2027, while the amendment history says the bid deadline was extended by two weeks and instructs suppliers to consult the UNOPS eSourcing record for the updated deadline.
- Treat the amendment-history/displayed-deadline mismatch as a mandatory human-review flag; the latest eSourcing deadline must be checked before showing an open status. Issuer=UNOPS; beneficiary=RMS.
- Classification: official international procurement channel confirmed; preserve amendments, clarifications and linked eSourcing documents.

### Cross-source rules added
- Keep each university as its own buyer/source where it publishes a first-party independent procurement list; do not collapse BAU or Mutah notices into JONEPS unless the exact same procurement reference is demonstrably duplicated there.
- Treat date-only closing deadlines as ambiguous on the deadline day unless the official document supplies a time/time zone.
- A first-party listing may contain expired items; calculate lifecycle from closing date plus verified amendments, not the page heading “current tenders”.
- Third-party aggregator records remain discovery leads only. Require matching official notice/document before ingestion.
- No scraper, adapter, scheduler, production import, merge or deployment was performed. Research/documentation only; automated access and reuse permissions remain unverified.


## Further university procurement cross-check — 2026-12-20

### Yarmouk University (YU)
- First-party tendering portal: https://tendering.yu.edu.jo/tendering/
- The official page snapshot retrieved 20 Dec 2026 states “لا يوجد عطاءات حاليا” (no tenders currently). It also warns that online specifications are for viewing only and may be amended; the purchased copy from the university procurement department is the authoritative version.
- JONEPS is independently showing Yarmouk as a buyer for recent procurements. An indexed notice for gypsum board materials identifies JONEPS ref 2026004967-01 and university tender Q.Sh 145-2026, with a 6 Dec 2026 close date; this is historical, not open. The third-party index is discovery only; use the JONEPS record and original university documents for ingestion.
- Classification: first-party portal confirmed, but currently empty on the snapshot; do not infer there are no Yarmouk procurements overall, because the central JONEPS channel may carry them. Do not activate a separate crawler until page access, update behavior, and permission are checked.
- The portal's warning about purchased specifications must be preserved: public preview is not necessarily the legally authoritative tender pack.

### University of Jordan (UJ)
- Official tender document domain: https://tenders.ju.edu.jo/
- The official domain hosts tender PDFs, including tender 21-2026, confirming a first-party document repository. However, current listings found in the official JONEPS portal identify UJ as buyer and provide the current procurement metadata.
- JONEPS snapshot retrieved 20 Dec 2026 includes UJ tender 2026005120-00 for medical equipment for the Anesthesia and Resuscitation Department at the University Hospital, deadline 4 Jan 2027; and 2026004729-01 for food/nutrition supplies, deadline 28 Dec 2026. The UJ hospital medical-equipment notice is issued by the University of Jordan, not by the hospital as a separate buyer unless the official notice says otherwise.
- Classification: official UJ PDF repository + JONEPS current listing confirmed. Treat JONEPS as the primary current feed; use UJ PDFs as authoritative supporting documents and amendments. Avoid creating duplicate records from a PDF and its JONEPS row.

### Jordan University of Science and Technology (JUST)
- Previously verified first-party tender landing page: https://www.just.edu.jo/ar/News/Pages/Tenders.aspx with separate new and awarded tender sections.
- Current third-party index reported three JUST notices with 23 Dec 2026 deadlines (leather goods, smart-agriculture laboratory equipment, graduation gowns). These remain discovery leads only in this pass because their exact current JONEPS references and original JUST PDFs were not extracted from first-party pages.
- Classification unchanged: first-party portal confirmed, but validate each current notice against the official JUST page/JONEPS and its original document before ingestion.

### JONEPS cross-check and integration rule
- Official JONEPS tender invitation search: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=EP03000000&noneMn=Y
- Its public table exposes buyer, tender reference, title, procurement type, publication date, closing date and lifecycle status; snapshot retrieved 20 Dec 2026 showed UJ and Ministry of Health notices with December 2026 / January 2027 deadlines.
- For universities that publish through JONEPS, model the university as buyer and JONEPS as publication/transaction platform; attach first-party university PDF as the source document when available. Do not create a second opportunity for the same buyer + exact tender reference.
- Do not treat annual procurement plans, third-party indexes, or portal “no tenders” banners as equivalent to a current invitation list.
- No scraper, adapter, schedule, production import, merge or deployment was performed. Research/documentation only; automated access and reuse permissions remain unverified.


## Health regulators and research/scientific institutions — official source audit, 2026-12-20

### Jordan Food and Drug Administration (JFDA)
- First-party tenders page: https://www.jfda.jo/AR/Modules/Tenders
- First-party procurement unit description: https://www.jfda.jo/Ar/Pages/وحدة_العطاءات_والمشتريات
- The JFDA page exposes a current-tenders section and a separate expired-tenders archive, with individual detail pages containing the original notice and deadline. This is a confirmed independent first-party publication channel.
- Snapshot indexed in this audit includes tender 37-2026 for Dell Storage + VMware system maintenance, published 4 Nov 2026 and closed 16 Nov 2026; and direct-purchase requests with November 2026 deadlines. These are expired as of 20 Dec 2026 and must not be shown as open. Do not mistake the page heading “current tenders” for proof that every listed row remains live.
- JFDA's own contact directory identifies a tenders/procurement unit, corroborating operational responsibility.
- Classification: first-party source confirmed; archive/live lifecycle requires date-and-amendment validation. Keep direct purchase requests as a distinct procurement method, not the same as a formal open tender.

### National Agricultural Research Center (NARC)
- First-party tenders page: https://www.narc.gov.jo/AR/Modules/Tenders
- The official page lists tender 14-2026 (laboratory supplies/equipment) and tender 13-2026 (laboratory equipment), both published 25 Oct 2026 and closed 15 Nov 2026 in the retrieved snapshot.
- Official PDF documents are hosted on the NARC domain, confirming the center's own tender-document repository. The center describes itself as the national government agricultural research institution and scientific arm of the Ministry of Agriculture.
- Classification: independent first-party listing + official document evidence confirmed; the observed 2026 notices are historical/closed as of 20 Dec 2026. Do not import as open. Preserve buyer as NARC, not Ministry of Agriculture, unless the actual notice names the ministry as buyer.

### National Center for Research and Development (NCRD)
- First-party tenders page: https://www.ncrd.gov.jo/tenders
- Official tender 4/2026 for supply/installation of traditional and hydroponic greenhouses and beehives was published 10 Sep 2026 and closed 1 Oct 2026. The official page includes tender conditions, submission method, fees, bid security, funding/project context and downloadable PDF attachments.
- The notice says bids were submitted physically to the center's procurement committee; this is a first-party publication channel, but it does not establish that all future notices use the same submission method.
- Classification: independent official tender page + original documents confirmed; tender 4/2026 is closed. Monitor the official page for new notices; preserve attachments and procurement method. Do not confuse NCRD (National Center for Research and Development) with similarly named research bodies or the National Center for Human Resources Development.

### Jordan Standards and Metrology Organization (JSMO)
- First-party tenders page: https://www.jsmo.gov.jo/AR/Modules/tenders
- Official organizational directory identifies a Bidding and Procurement Division responsible for the organization's purchases, tenders, financial guarantees and annual purchasing plan.
- The tenders page currently renders an empty/loading state in the retrieved snapshot; no current live notice was independently confirmed in this pass.
- Classification: official procurement responsibility and tender page confirmed, but no current notice feed content verified. Keep as a monitored candidate, not a proven live feed. Do not infer “no tenders” solely from an empty dynamic page.

### Royal Scientific Society (RSS)
- Official FAQ/contact page states RSS is an independent, non-governmental, not-for-profit multidisciplinary science institution established by Royal Charter, rather than a public entity.
- RSS has laboratories, research and consulting services, but this audit did not verify a public tender/invitation listing for its own procurements.
- Classification: not a government buyer by default; exclude from government tender source inventory unless a specific public procurement notice names RSS as the contracting buyer or RSS publishes a verifiable supplier opportunity. Do not confuse its national role with government legal status.

### JONEPS examples and health-sector issuer rules
- Official JONEPS search page: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=0000000000
- Search snapshot includes Ministry of Health tender 2026005084-00 for works at Al-Tawal Al-Janoubi health center, closing 22 Dec 2026, and UJ tender 2026005120-00 for medical equipment at the University Hospital, closing 4 Jan 2027.
- Official JONEPS attachment for Ministry of Health tender ص/8/2026 concerns maintenance of Ramtha Government Hospital; it confirms MoH-issued tender documents are hosted through JONEPS.
- Classification: JONEPS remains a primary current channel for centralized government procurement. Keep issuer/buyer distinct from the facility or laboratory receiving the goods/services. Verify any displayed live state against deadline and amendments.

### Cross-source classification rules
- JFDA and NARC have their own first-party tender pages and document links; maintain them as independent source channels while deduplicating identical notices against JONEPS by buyer + exact tender reference.
- NCRD has an independent page and downloadable documents, but the observed tender is closed; capture its stated physical submission method rather than assuming e-submission.
- JSMO has an official procurement division and tender page, but an empty dynamic page is not evidence that no tenders exist.
- RSS is independent/non-governmental; do not classify as a government procurement authority without a specific buyer/issuer notice.
- Separate formal tenders, direct purchases/requests for quotations, archived notices, annual plans and awards. Do not show closed November/October 2026 notices as open on 20 Dec 2026.
- No scraper, adapter, schedule, production import, merge or deployment was performed. Research/documentation only; automated access and reuse permissions remain unverified.


## Jordan-wide source inventory and automation-readiness audit — 2026-12-20

### Tier A — primary channels confirmed; suitable for controlled adapter feasibility tests
1. JONEPS — national e-procurement invitation, prequalification, EOI, annual plans, contract/open-data guidance. Official listing exposes buyer, reference, title, procurement type, publication date, closing date and lifecycle-stage controls. It is the first priority for central-government current notices. The portal also exposes terms of use and procurement/open-contracting standards; inspect these before any automated extraction or reuse.
2. Government Tenders Department (GTD) — official works-tender channel and archive. Keep separate from JONEPS where the department is the actual issuer; detect mirrored records by buyer + exact reference.
3. ASEZA / ADC — official Aqaba procurement pages and project-specific notices; separate the authority and development corporation as distinct buyers, and deduplicate cross-posted opportunities.
4. JPMC and Arab Potash Company (APC) — official company tender pages with original notices/documents. Preserve company identity and any BOOT/PPP/concession structure; do not treat signed project contracts as open invitations.
5. JIEC, JFDA, NARC, NCRD, The Hashemite University, Al-Balqa Applied University, Mutah University, University of Jordan and JUST — first-party pages or repositories confirmed in the preceding sector entries. Treat each as an independent source only where the actual buyer and notice are first-party verified; cross-check JONEPS before creating a separate record.
6. NEPCO and other utility/municipal/university portals documented in their individual sections — controlled feasibility only after checking whether each is a true independent feed or a mirror.

### Tier B — official source identified; page/data behavior or current notice evidence needs manual validation
- Miyahuna, Water Authority of Jordan, Yarmouk Water, Aqaba Water, IDECO, JEPCO, EDCO, SEPCO, CEGCO, JPRC, MEMR/PPPU, JSMO, Jordan University Hospital, Ministry of Health direct notices, Royal Medical Services direct notices, Greater Amman Municipality, Customs, Civil Aviation Regulatory Commission, transport/rail/maritime entities and other ministries/municipalities listed in earlier inventory.
- For each candidate, record: exact official landing page; whether the page is a listing or only a PDF/archive; pagination and dynamic-loading behavior; last observed update; whether attachments are public; whether login is required; and whether the same notice is already published on JONEPS or UNGM.
- Do not promote a candidate to Tier A based only on a government-domain homepage, a directory entry, a third-party aggregator, or an empty page.

### Tier C — discovery-only or exclude from government-buyer feeds
- Third-party tender aggregators and scraped indexes: discovery leads only; never the canonical notice URL or status authority.
- RSS and other independent/non-government institutions: do not classify as government buyers unless a specific public tender names them as issuer/buyer.
- Investment announcements, signed contracts, procurement plans, archived awards, cancelled notices and future project pipelines: not open tender invitations.
- UNGM/UNOPS/UNDP and other international agencies: maintain a separate international-procurement source family, with issuer and local beneficiary represented separately.

### Confirmed architecture/data principles for Jordan
- Use JONEPS as the national current-notice baseline, not as proof that every public corporation or independent company publishes there.
- Model source portal, contracting buyer, requesting entity, beneficiary/site, funding agency and publication platform as separate fields/entities.
- Canonical identity key: buyer/issuer + exact original tender reference. Use JONEPS reference as an additional cross-reference, not as a replacement for the issuer's own reference.
- Preserve multiple official URLs for a single notice (JONEPS row, buyer detail page, original PDF, addenda, e-submission page) as source evidence on one record.
- Lifecycle state must be derived from the latest official amendment plus closing timestamp and cancellation/award evidence. A portal status label alone is insufficient.
- Date-only deadlines are timezone-ambiguous on the closing day; mark “deadline-day verification required” unless an official document supplies time and timezone.
- Keep invitation, prequalification, EOI, RFQ/direct purchase, annual plan, clarification, addendum/extension, bid opening, cancellation, preliminary referral, final award and archive as distinct event types.
- Publicly viewable documents do not automatically grant permission to scrape, republish, mirror attachments or reuse structured data. Check each portal's terms, robots/access restrictions, and applicable procurement/open-data rules before automation.

### Proposed non-production automation test plan
1. **Permission gate:** collect terms of use, robots/access policy, API/open-data availability and written reuse conditions for each Tier A source. No requests that bypass authentication, CAPTCHA, rate limits or technical restrictions.
2. **Read-only discovery:** manually inspect one listing page and one original document per source; document pagination, stable identifiers, update cadence, encoding, RTL text, attachment formats and link stability.
3. **Parser fixtures:** save a small set of already-public sample pages/PDFs as local test fixtures where permitted; tests must not call production websites by default.
4. **Field extraction tests:** assert exact buyer, original reference, title, category, publish date, closing date/time/timezone, original URL, document URL, amendments, notice type and lifecycle stage. Missing/conflicting values must remain null/flagged, never guessed.
5. **Deduplication tests:** same buyer + exact tender reference across JONEPS and buyer portal becomes one opportunity with multiple source links; different buyers or different references remain separate even if titles resemble one another.
6. **Lifecycle tests:** expired deadline, amended deadline, cancelled notice, award notice, re-tender, date-only deadline and stale “open” label must produce correct state or human-review flag.
7. **Change detection:** compare content hashes and key fields; distinguish a new notice from an amendment, attachment replacement, page redesign or archive movement. Retain prior versions and timestamps.
8. **Reliability and safety:** bounded request rate, caching, retry/backoff, timeouts, parser failure alerts, source health dashboard, audit log, backups and restore test. A source outage must never silently erase existing opportunities.
9. **Human review:** require review for conflicting dates, missing buyer/reference, changed attachment, ambiguous issuer/beneficiary, access restrictions, and uncertain cancellation/award status.
10. **Release gate:** only after permission, fixture tests, duplicate tests, lifecycle tests, rollback and backup/restore all pass may a source be proposed for activation. User approval is required before production activation or deployment.

### Current audit outcome
- This is a research prioritization, not a claim that every listed source has been recently live-tested.
- Tier A means the official publication channel was evidenced in the sector research; it does not mean automated access or republishing permission is approved.
- No live scraper, adapter, cron/scheduler, background polling, production import, merge, deployment or paid service was started. Documentation only.


## JONEPS public-access and automation feasibility review — 2026-12-20

### Public listing observations
- Official public homepage: https://www.joneps.gov.jo/
- Homepage exposes a public notice feed with categories (works, supplies, services, technical services, medicines), search inputs, recent notice headlines and dates, plus links to tender invitations, annual procurement plans, dashboards and the Open Contracting Data Standard (OCDS) section.
- Public prequalification listing: https://www.joneps.gov.jo/ep/invt/selectListPQAL.do?menuId=EP03000000 . The indexed public table exposes invitation reference, title, purchasing entity, tender type and publication date; deadline may be blank for prequalification records. Do not apply ordinary tender closing-date rules to a prequalification stage.
- Official dashboard pages expose aggregate purchasing statistics and buyer participation, but aggregate charts are not a substitute for an individual tender record.
- Official user manual explicitly says detailed search of tender invitations under the supplier “Bidding” workflow requires login. Therefore distinguish the publicly visible homepage/list snippets from authenticated supplier transaction/detail workflows. Do not automate authenticated access or use supplier credentials for a public-feed adapter.

### Open Contracting Data Standard (OCDS) discovery
- Official JONEPS page “About the Open Contracting Data Standard” states that JONEPS prepared experimental OCDS data in machine-readable JSON, linking procurement planning, tendering, awards, standing offers/supply arrangements, contract history and implementation information using unique identifiers; the page describes coverage of procurement data since 2018.
- This is a promising official structured-data route, but the public page reviewed describes an experimental dataset and does not itself establish a current stable API endpoint, complete real-time coverage, refresh frequency, license, or permission for automated reuse.
- Required next check before implementation: locate the actual downloadable JSON dataset/endpoint and metadata; record publication/update timestamps, schema version, coverage gaps, stable IDs, license/reuse conditions, and whether current 2026 notices are included. If no current endpoint or reuse permission is confirmed, treat OCDS as a research/reference dataset, not a production feed.

### Terms and access restrictions
- JONEPS homepage links to “Terms of Use”. Official published terms prohibit accessing data not intended for the user, logging into unauthorized accounts/servers, vulnerability testing without written authorization, and actions that overload or disrupt the service.
- The public terms document found in this review has a 2022 policy date; confirm the current live terms page before any production adapter. This review does not establish that bulk scraping or republication is permitted.
- The official user manual states that tender-invitation detail search in the supplier bidding workflow requires login. Access to that workflow is not part of this public-source assessment.
- No CAPTCHA bypass, login automation, endpoint probing, vulnerability scan, high-volume requests or stress test was performed.

### Preliminary feasibility decision
- **Public homepage feed:** feasible for a manual/read-only prototype assessment only; not yet approved for unattended scraping or republishing.
- **Public prequalification list:** visible in public indexed output; may be suitable for low-rate read-only testing after terms and stability review. Model it as prequalification, not an open tender invitation.
- **Authenticated bidding details:** not suitable for a public unattended adapter based on current evidence; require official API/access authorization or a separate written agreement.
- **OCDS JSON:** strongest candidate for structured ingestion if the actual dataset, current coverage, license and update cadence can be verified. Endpoint and reuse permission remain unresolved.
- **Annual plans, dashboards and award/opening results:** useful as separate procurement lifecycle records, not as additional open tender opportunities.

### Proposed JONEPS fixture tests (not executed against live production)
1. Store public homepage snapshot as a permitted local fixture and assert that categories, notice reference/title/date and original URL are captured without assuming the page's full contents are exposed.
2. Store one public prequalification example and assert its stage is “prequalification”; a blank response deadline must remain null, not be guessed.
3. If an OCDS JSON export is located and licensed, validate JSON schema, release IDs, tender/award/contract linkage, buyer IDs, dates, amendments and update timestamps.
4. Compare JONEPS reference and buyer's original reference; preserve both and do not deduplicate on title alone.
5. Confirm that opening result, preliminary referral, final award, contract and implementation are lifecycle events attached to the original procurement, not duplicate opportunities.
6. Simulate an expired date, extension, cancellation, empty feed, delayed update, duplicate record and source outage using local fixtures only.
7. Require manual approval before enabling any polling, ingestion, public redistribution or production display.

### JONEPS audit conclusion
- Official public information and procurement lifecycle documentation are confirmed.
- The portal provides a public homepage feed and a public prequalification listing; detailed supplier bidding search requires login according to its own manual.
- JONEPS describes experimental OCDS JSON data, but a stable current public API/export, refresh schedule and reuse license were not verified in this pass.
- Do not mark JONEPS as “automatic integration ready” yet. Current status: **official source confirmed; public low-rate prototype feasibility pending; production automation and republication permission unapproved**.
- No scraper, API client, polling job, scheduler, production import, merge, deployment or paid service was started. Research/documentation only.


## JONEPS OCDS dataset endpoint verification — 2026-12-20

### What the official download page actually offers
- Official OCDS download page: https://www.joneps.gov.jo/pt/plm/moveSinglePageDownloadOcds.do?menuId=PT05000000&subMenuId=PT05010200&upperMenuId=PT05010000
- The page labels the downloadable files as “archived experimental OCDS data” and explicitly says the pilot implements OCDS 1.1 on archived financial data.
- The visible dataset choices are fiscal-year JSON packages labelled 2019–2020, 2020–2021, 2021–2022, and a final entry displayed as 2022–2022 (the last label appears anomalous and must be checked against the actual file metadata before relying on it).
- The official “About OCDS” page says the pilot was created under Jordan's 2021–2025 Open Government Partnership action plan, includes selected procurement-cycle stages, and covers procurement-system data primarily since 2018. This is historical/pilot context, not evidence of a live 2026 API.
- The page was discoverable in search, but the web page opener could not retrieve the page's internal download links in this audit. Therefore no exact JSON file URL, file size, checksum, schema validation result, last-modified date, or actual package contents were independently obtained.
- Official references: download page https://www.joneps.gov.jo/pt/plm/moveSinglePageDownloadOcds.do?menuId=PT05000000&subMenuId=PT05010200&upperMenuId=PT05010000 ; explanatory page https://www.joneps.gov.jo/pt/plm/moveSinglePageAboutOcds.do?menuId=PT05000000&subMenuId=PT05010100&upperMenuId=PT05010000 .

### Feasibility decision updated
- The existence of an official OCDS JSON download is confirmed, but it is explicitly an **archived experimental dataset**, with the latest visible fiscal-year label ending 2022. It is not a verified current feed for 2026 tenders.
- Do not connect this archive as TenderHub's live tender source, do not infer current notices from it, and do not schedule recurring downloads as a substitute for a live feed.
- The archive may be useful for historical research, buyer-name normalization, reference-pattern discovery, and testing an OCDS parser after the actual JSON package is manually downloaded and validated.
- A current 2026 public OCDS endpoint/API, refresh cadence, and reuse license remain unverified. JONEPS public homepage notices remain a separate possible read-only discovery path, subject to current terms and stability; detailed supplier bidding functions require login per the portal's own manual as documented above.
- The official OCDS standard distinguishes releases (immutable change events) and records (compiled/versioned process histories). If a future live feed is authorized and conforms, TenderHub should retain each release and link them by OCID rather than overwrite the previous state.

### Manual validation checklist before any historical import
1. Download the archive only through the official JONEPS download page and record the exact file URL, download timestamp, file size and SHA-256.
2. Inspect the package metadata and confirm the fiscal-year label, OCDS version, publisher, publication timestamp, coverage and number of records.
3. Validate JSON against the stated OCDS 1.1 schema; do not assume conformance from the page label alone.
4. Inspect a sample of buyer, tender, award and contract records; record coverage gaps and whether the package contains full documents or only references.
5. Confirm licensing/reuse terms for redistribution and derived datasets before importing content into TenderHub.
6. Keep any accepted archive in a clearly labelled historical dataset, separate from current open opportunities.
- No JSON package was downloaded, parsed or schema-validated in this pass. No API call, scraper, recurring job, production import, merge or deployment was started. Documentation only.

### Final JONEPS OCDS status
- Official archival JSON pilot: **confirmed**.
- Live/current 2026 OCDS API or dataset: **not verified**.
- Automated current tender updates via OCDS: **not ready**.
- Historical archive use for internal parser/normalization tests: **candidate only, pending download, validation and reuse review**.


## Jordan Open Government Data Portal — GPD tender datasets audit — 2026-12-20

### Clarification of the previously identified dataset
- The dataset titled “Tenders of government entities and units benefiting from the Government Procurement Department” is published by the Government Procurement Department (GPD) under the Jordanian Open Government Data License.
- Its activity page shows two update events described only as “updated” around one year ago; the dataset is described as annual financial values of tenders benefiting government entities/units. This is not evidence of a live feed of current tender invitations.
- The portal API guide documents CKAN-style metadata retrieval using package_show and the package identifier: tenders-of-government-entities-and-units-benefiting-from-the-government-procurement-depart-1231-2020. Metadata retrieval is documented, but actual resource file contents were not downloaded or inspected in this pass.
- Dataset page: https://opendata.gov.jo/ar/dataset/groups/tenders-of-government-entities-and-units-benefiting-from-the-government-procurement-depart-1231-2021
- API guide: https://opendata.gov.jo/ar/dataset/api_guide/tenders-of-government-entities-and-units-benefiting-from-the-government-procurement-depart-1231-2020
- Activity: https://opendata.gov.jo/ar/dataset/activity/tenders-of-government-entities-and-units-benefiting-from-the-government-procurement-depart-1231-2021

### Better-matched GPD tender invitation datasets found
- “Tender invitations of supplies” (2022 dataset) is published by GPD, provides a CSV resource, and portal metadata says last updated 16 July 2025; the dataset year remains 2022. Its CSV resource metadata reports a 2022 description and a 16 July 2025 resource update. This is a historical annual dataset, not proof of a 2025/2026 live feed.
  - Dataset: https://opendata.gov.jo/ar/dataset/tender-invitations-of-supplies-2414-2022
  - Metadata: https://opendata.gov.jo/ar/dataset/metadata/tender-invitations-of-supplies-2414-2022
- “Tender invitations of consultancy and non-consultancy services” (2022 dataset) also provides a CSV resource; metadata says last updated 16 July 2025, while the dataset describes invitations for 2022. The resource metadata says the data store is not enabled and does not contain all records from the source file, so API preview/query should not be assumed complete; the original CSV download must be checked directly.
  - Dataset: https://opendata.gov.jo/ar/dataset/tender-invitations-of-services-2415-2022
  - Resource metadata: https://opendata.gov.jo/ar/dataset/tender-invitations-of-services-2415-2022/resource/9d861f8c-2a01-47a7-8d4d-2bfd7592b42a
- GPD's own “Supplies Tenders” page explicitly says its tender information is previous/archived and directs users to JONEPS for current tenders. Thus the legacy GPD tender page is not a current feed.
  - Official page: https://gpd.gov.jo/Ar/Pages/SuppliesTenders
- GPD's e-services guide says JONEPS is where users can view all published tender invitations. This supports JONEPS as the primary current-publication portal, but does not by itself prove anonymous machine-readable access or scraping permission.
  - Official guide: https://www.gpd.gov.jo/AR/List/دليل_خدمات_الدائرة_الالكترونية
- The Jordan government open-data portal overview says data published under the Jordanian Open Government Data License may be reused and redistributed subject to the license and policy conditions. Check the actual license text and each dataset's metadata before republishing any files.

### Practical decision for TenderHub
- Government open-data portal API: suitable for discovering dataset metadata and resource URLs; not yet validated as a dependable live tender API.
- GPD 2022 supplies/services CSVs: useful candidate historical fixtures only after downloading and inspecting exact file contents, columns, dates, and completeness.
- GPD annual financial-value dataset: context/statistics only; do not classify it as tender notices.
- GPD archived tender page: historical reference only.
- JONEPS remains the primary current invitation source. Public access is confirmed at a human-viewable level; anonymous stable structured feed, update cadence, and automated reuse permission remain unverified.
- No resource CSV was downloaded or parsed, no API client/poller was implemented, and no production ingestion or deployment was started.


## Government open-data CSV inspection — metadata verified, file contents pending (2026-12-20)

### Official dataset and resource evidence
- The Jordan Open Government Data Portal identifies the Government Procurement Department (GPD) as publisher of a dataset titled “Tender invitations of supplies” / Arabic “عطاءات اللوازم المطروحة على نظام الشراء الالكتروني”. The dataset page exposes the Jordanian Open Government Data License and a CKAN `package_show` API guide.
  - Dataset/API guide: https://opendata.gov.jo/en/dataset/api_guide/tender-invitations-of-supplies-2414-2022
  - Dataset ID: `tender-invitations-of-supplies-2414-2022`
  - Resource download URL shown in the API guide's example response: https://opendata.gov.jo/dataset/MIGRATED-2414-2022/resource/0d4841bf-5ac9-413f-a5ea-20640e25d13b/download/-2022.csv
  - The example metadata reports CSV, size 131,950 bytes, package/resource metadata updated 2025-07-16, and resource URL as an upload. The example response is documentation evidence, not proof that the current file bytes were downloaded or parsed.
- The GPD organization page lists 50 datasets overall; examples include supplies and services tender invitations, procurement contracts/purchase orders, estimated costs, award decisions for supplies/services in 2022, and annual statistics. These are different data types and must not all be treated as open tender notices.
  - Organization listing: https://opendata.gov.jo/ar/organization/gpdgov-migrated_2165
- The 2022-filtered organization page lists eight datasets, including tender invitations of services and supplies, estimated cost, procurement contracts, annual procurement-method statistics, objections statistics, and a tender-award dataset. A 2022 year filter and 2025 migration/update timestamps indicate historical datasets, not a current 2026 feed.
- The portal user manual says downloads are available without sign-in, data is reusable under the Jordanian Open Government Data License, API endpoints include `package_show` and `package_search`, and users should respect rate limits / avoid bursts of requests.
  - Manual: https://ogd.echo.jo/en/pages/user-manual
- GPD's 2023 annual report states 15 datasets were published to the government open-data platform and enumerates 2023/2022 CSVs for purchase orders and estimated costs. This supports historical/open-data publication, not live tender synchronization.

### Inspection status and schema decision
- Confirmed from official portal metadata: publisher, dataset title, license label, dataset identifier, CSV format, one example resource URL, example file size, and metadata update timestamp.
- Not verified: actual CSV header row, row count, encoding/delimiter, date formats, tender-reference coverage, whether the CSV is an individual notice register or a summary/export, completeness, current file bytes, or whether a newer resource exists. Do not invent field names or describe contents as inspected.
- The dataset title “tender invitations of supplies” makes it a stronger historical fixture candidate than the earlier financial-value-only dataset, but it is explicitly associated with 2022 and should not power current alerts.
- The dataset titled “tenders of government entities and units benefiting from GPD” has an example CSV resource described as annual financial values by beneficiary; treat it as financial statistics, not a tender-notice list.
- Tender award data, purchase orders/contracts, and estimated-cost datasets should be modelled as separate procurement lifecycle / financial records, linked to tender notices only when exact reference identifiers are present and verified.
- No actual CSV file was downloaded or parsed during this research step. The CSV schema and record-level suitability remain pending.
- Safe next step: obtain and inspect the public CSV bytes in a controlled, low-rate manner, then record exact headers, sample row structure, row count, date/reference coverage, and encoding. Do not ingest historical records as current tenders. No polling, production adapter, or deployment has been started.


## CSV resource verification attempt — download not completed (2026-12-20)

- Rechecked the official dataset metadata page. It confirms dataset year 2022, publisher GPD, one resource, CSV format, listed size 131,950 bytes, and metadata last updated 2025-07-16. The dataset page's state is labelled active, but that describes the dataset record's publication state, not whether its tender notices are currently open.
  - Metadata page: https://opendata.gov.jo/ar/dataset/metadata/tender-invitations-of-supplies-2414-2022
- The official API-guide example response includes a quality-assessment note stating that the file had not been downloaded at the time of scoring; its CSV format score was inferred from the URL extension. Therefore the portal's displayed format/size metadata is not evidence that the file's actual content or schema was validated by the portal's quality scoring.
  - API guide: https://opendata.gov.jo/en/dataset/api_guide/tender-invitations-of-supplies-2414-2022
- Attempted to open the direct CSV download and CKAN `package_show` API through the available research browser; both returned an internal access error. A separate runtime download attempt failed at DNS resolution from this environment. These are limitations of this research environment and do not prove that the public portal itself is down or that the CSV URL is invalid.
- No byte-level file inspection was achieved. Accordingly, no claims are made about headers, rows, dates, encoding, references, or data quality.
- The API-guide example shows a `license_url` value pointing to an Instagram URL while the license identifier/title says “Open Jordonian License”. Treat the license label as portal metadata only until the actual license text and its authoritative URL are verified; do not infer reuse rights from the malformed example field alone.
- Practical decision unchanged: historical 2022 CSV remains a candidate fixture only; not a verified schema and not a current tender feed. Next safe route is to obtain the file from a normal browser session or request a verified direct resource from the portal owner, then inspect it locally before any adapter work. No production ingestion, polling, or deployment was started.


## GPD services CSV and newer-year dataset check (2026-12-20)

### Services tender invitations dataset
- Official metadata page confirms a separate GPD dataset titled “عطاءات الخدمات الاستشارية وغير الاستشارية المطروحة على نظام الشراء الإلكتروني” / “tender invitations of services”.
  - Metadata: https://opendata.gov.jo/ar/dataset/metadata/tender-invitations-of-services-2415-2022
  - Dataset identifier: `tender-invitations-of-services-2415-2022`
  - Publisher: Government Procurement Department.
  - Dataset year: 2022.
  - Resource count: 1; format listed as CSV.
  - Metadata last updated: 2025-07-16 09:59.
  - Portal state shown as active, which is the publication state of this dataset record, not evidence that notices within it remain open.
- The 2022-filtered GPD organization listing shows eight datasets. It lists the services and supplies invitation datasets alongside estimated costs, procurement contracts, annual procurement-method statistics, objections statistics, and award data. These are distinct data categories, not eight live tender feeds.
  - Listing: https://opendata.gov.jo/en/organization/gpdgov-migrated_2165?ds_year=2022
- A search of the GPD organization listing and official annual-report evidence did not establish a newer (2023–2026) tender-invitations CSV dataset. The GPD 2023 annual report documents 2023 CSV datasets for purchase orders and estimated costs and reports 15 datasets published overall; it does not, in the evidence reviewed, establish a 2023 tender-invitations CSV.
  - Annual report: https://gpd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/annual_reports_2023-1_compressed.pdf#page=21
- The government portal's open-data overview describes reuse and redistribution under the Jordanian Open Government Data License and related policy, but the specific dataset's API-guide example has a malformed `license_url` pointing to Instagram. Verify the authoritative license text before republication or redistribution.
  - Government open-data policy overview: https://www.jordan.gov.jo/ar/custompages/opendata

### Decision
- The services CSV is another historical 2022 fixture candidate, not a current feed.
- There is no verified evidence in the reviewed official catalogue for a newer 2023–2026 CSV of tender invitations from GPD.
- The portal catalogue is useful for discovering official datasets, but its dataset-level “active” status and 2025 metadata timestamps must not be misrepresented as current tender activity.
- Actual CSV bytes for the services resource have not been downloaded or parsed; headers, row count, dates, references, encoding, and completeness remain unknown.
- Next research path: inspect the 2023 annual report and GPD's current JONEPS-facing public notices for any separately published newer tender-invitation data or official export/API. Do not create a production adapter or infer live data from historical CSVs.


## Return to current JONEPS public listings — live 2026 evidence (2026-12-20)

### Current primary source evidence
- GPD's current official homepage explicitly states that its own tender pages are previous/archived and directs visitors to JONEPS for current tender information. This confirms JONEPS, not GPD's old tender archive, as the current primary portal.
  - GPD: https://www.gpd.gov.jo/default/ar
- JONEPS public homepage currently exposes a recent tender-notice feed with visible entries dated 07/12/2026 across works, supplies and other categories. The displayed examples include road/municipal works, medical supplies, and maintenance/equipment supply. This is human-visible evidence of recent notices; each item still needs its own detail-page check for exact reference, buyer, deadline, attachments, amendments, and status.
  - Homepage: https://www.joneps.gov.jo/
- JONEPS public annual procurement plan listing displays 2026 records and fields: plan number, institution/buyer, fiscal year, and publication date. Visible examples include Greater Mafraq Municipality (A4202600030-00), Cities and Villages Development Bank (A4202600029-00), National Electric Power Company (A4202600005-00), Ministry of Foreign Affairs (A4202600027-00), Ministry of Agriculture (A4202600026-00), National Agricultural Research Center (A4202600024-00), and others. The page reports 69 results across seven pages. Annual plans are forward-looking procurement plans, not actual tender invitations; model them as a separate record type.
  - Listing: https://www.joneps.gov.jo/ep/prpn/selectListPrcureAnnuPlanAL.do?menuId=EP03000000&subMenuId=EP03010100&upperMenuId=EP03010000
- JONEPS public prequalification listing displays eight records, including 2026 entries for the Ministry of Digital Economy and Entrepreneurship (SANAD AI interactive chatbot platform) and Jordan Customs (operations/control center systems and equipment). It exposes prequalification reference, title, buyer, type, publication date, and closing date (blank for some records). A prequalification must be modelled as its own stage/type; a blank deadline must remain unknown, not inferred.
  - Listing: https://www.joneps.gov.jo/ep/invt/selectListPQAL.do?menuId=EP03000000
- JONEPS dashboard pages expose procurement statistics and buyer/category dimensions, but statistical dashboard values are not individual tender notices and must not be imported as notices.
  - Dashboard example: https://www.joneps.gov.jo/ds/genral/ObjSuppStatistic.do?menuId=DS10000000&sub=&upperMenuId=DS10100000
- The 2023 GPD annual report contains a section describing JONEPS public-facing homepage components, including tender invitations, annual procurement plans, and the Open Contracting Data Standard link. This corroborates the distinction between notices, plans, and structured-data pages; it does not establish a current stable public API.
  - Report: https://gpd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/annual_reports_2023-1_compressed.pdf#page=68

### Updated source decision
- Highest-priority current public source: JONEPS public tender-notice feed and its public detail pages, subject to terms, rate limits, stable page behavior, and permitted reuse checks.
- Separate record types required: tender invitation, prequalification, expression of interest, annual procurement plan, amendment/extension, opening/award/cancellation, and statistics.
- The current public evidence is stronger than the historical 2022 CSVs for finding 2026 procurement activity. It is still browser-visible evidence only: anonymous machine-readable export/API, unattended collection permission, and robust change detection remain unverified.
- Do not derive tender closing dates from annual plans or dashboard statistics. Do not treat prequalification as a normal tender. Preserve exact source wording and links.
- Next safe work: map the public tender-list/detail navigation and fields for a small manually reviewed sample, then compare the portal's current Terms of Use and reuse conditions before any automated read-only adapter. No crawler, scheduled polling, production ingestion, merge, or deployment has been started.


## JONEPS public tender-list and detail-field mapping (2026-12-20)

### Public list page: fields and observed behavior
- Official public list URL: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- Search fields exposed on the page include tender reference, tender name, tender type, local/international, sub-type, funding source, sections, tender status, fiscal year, procurement method, purchasing entity, requesting entity, bid-submission deadline range, publication-date range, category/classification, and tender stage.
- Result columns exposed publicly: tender reference, tender name, purchasing entity, tender type, publication date, and last date for bid submission.
- The indexed public page snapshot reports 776 results over 78 pages. This is a snapshot count, not a stable API pagination contract; verify at runtime before relying on it.
- Example rows in the public snapshot include:
  - Reference 2026004658-01, maintenance/insulation of Queen Alia Airport air-traffic-control tower roof; Civil Aviation Regulatory Commission; works; published 09/12/2026; deadline 13/12/2026.
  - Reference 2026005164-00, road paving/culverts for Al-Basiliya Municipality; works; published 09/12/2026; deadline 17/12/2026.
  - Reference 2026005147-00, purchase of computers; Hosha Municipality; supplies; published 09/12/2026; deadline 15/12/2026.
  - Reference 2026005146-00, cardiac consumables and devices for Prince Hamzah Government Hospital; GPD; supplies; published 09/12/2026; deadline 03/01/2027.
  - A row appears with a blank reference and title blank in the extracted snapshot, while another row shows a cancelled tender. Treat incomplete extracted rows as unusable until manually checked; preserve cancellation as a lifecycle event/status, not a current open opportunity.
  - Source: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- Dates above are copied from the public search snapshot. Since current date is 20 Dec 2026, the December 13, 15, and 17 deadlines are past unless a later official amendment extended them. Do not label them open based on their old list row alone.

### Public detail-page field map
- Official detail route surfaced by the portal: https://www.joneps.gov.jo/ep/invt/compareTendInvitPopup.do
- The page labels sections for general information, tender information, price/participation guarantee, and attached documents.
- Publicly exposed field labels include: tender reference, related tender reference, bid language, tender stage, tender status, submission method, local/international, purchasing entity, contract-management entity, buyer address, Arabic and English tender names, description, tender type/subtype, procurement method, e-shopping flag, participation type, maximum consortium members, consortium approval authority, clarification deadline, bid-submission start, bid-submission deadline, submission location, bid-opening date/location, bid validity, pre-bid meeting date/location, evaluation weight, delay penalties, sections, framework agreement, reverse auction, document price, and bid guarantee.
- The detail page notes that bidders can view tender documents and special conditions through the site and that registration is required; it states registration is free. Therefore public metadata visibility does not mean attachments/specifications are anonymously downloadable.
- The extracted detail page showed the attachment table headings (number, document name, file name) but no attachment rows in the indexed output. Do not claim that files are publicly downloadable.
- Official user manual says detailed tender-invitation search is part of the authenticated supplier bidding workflow. This is a key distinction: public list snapshots expose a useful subset, while detailed records and documents may require registration/login.
  - Manual: https://www.joneps.gov.jo/cm/manual/userManual.do?subMenuId=CM10210002

### Safe TenderHub data model implications
- Public-list fields can map to a provisional read-only discovery record: exact reference, exact title, buyer, type, publication date, displayed deadline, and canonical source URL.
- Detailed-only fields must remain null/unavailable until anonymously and lawfully accessible or officially provided; do not infer them.
- Store raw displayed status separately from derived lifecycle status. A past deadline, cancellation, extension, or later award can change the lifecycle; preserve amendment evidence and source timestamps.
- Keep procurement method, buyer, requesting entity, contract-management entity, funder, and beneficiary as distinct entities/roles.
- Treat attachments as metadata-only unless the portal explicitly permits anonymous download and reuse.
- Current public evidence does not settle automated access permission, stable pagination, rate limits for this endpoint, or commercial redistribution rights. The portal's contact page lists joneps@gpd.gov.jo and helpdesk numbers; seek written permission/API details before unattended polling.
  - Contact: https://www.joneps.gov.jo/pt/plm/moveSinglePageContactUs.do

### Decision
- Public listing is a credible manual discovery source with a useful minimum field set.
- Public detail metadata is partially visible in the indexed page, but authenticated access requirements for deeper tender search and documents remain.
- No crawler, scraper, polling schedule, production adapter, or automatic status derivation has been implemented or activated. No deployed app change has been made.
- Next safe step: prepare a concise official request to JONEPS/GPD asking for a documented public API/OCDS export, anonymous fields/attachments access, update cadence, rate limits, and permission to store, translate, and republish notice metadata with attribution.


## Official JONEPS/OCDS data-access request preparation (2026-12-20)

### Verified contact routes
- JONEPS official contact page lists the system email `joneps@gpd.gov.jo` and service-center phone numbers 0782007789 and 0782007791.
  - Contact page: https://www.joneps.gov.jo/pt/plm/moveSinglePageContactUs.do
- The dedicated OCDS contact page explicitly directs inquiries about the OCDS pilot to the National Information Line at `0096265301714`, Sunday–Thursday, 08:00–15:30 Asia/Amman, or through the JONEPS contact form.
  - OCDS contact page: https://www.joneps.gov.jo/pt/plm/moveSinglePageContractOcds.do?menuId=PT05000000&subMenuId=PT05010300&upperMenuId=PT05010000
- JONEPS describes its OCDS publication as a pilot based on archived financial data and provides downloadable JSON files for financial years 2019–2020 through 2022–2022. No current 2026 OCDS feed URL, refresh schedule, or API contract was found in the reviewed official pages.
  - OCDS overview: https://www.joneps.gov.jo/pt/plm/moveSinglePageAboutOcds.do?menuId=PT05000000&subMenuId=PT05010100&upperMenuId=PT05010000
  - OCDS downloads: https://www.joneps.gov.jo/pt/plm/moveSinglePageDownloadOcds.do?menuId=PT05000000&subMenuId=PT05010200&upperMenuId=PT05010000

### Questions to request in writing
1. Is there a current, documented public API, OCDS endpoint, bulk export, RSS feed, or other machine-readable feed for current notices and amendments?
2. If available, provide the base URL, API/OCDS version, schema, pagination method, authentication requirements, and sample response.
3. Which record types are covered: plans, invitations, prequalification, EOI, clarifications, amendments/extensions, cancellations, opening results, awards, contracts, and implementation?
4. What is the update cadence and expected publication delay? Are historical records and changes retrievable?
5. Which fields and attachments are anonymously accessible? Which require supplier login or payment?
6. What request rate limits and technical usage rules apply?
7. May TenderHub store, normalize, translate, cache, display, and republish notice metadata and links, with attribution to JONEPS/GPD? Are there restrictions on commercial use?
8. Is there an official attribution statement or data-use agreement that should accompany republication?

### Operational decision
- The request is prepared as a draft only; no email, web form, or phone call has been sent or made.
- Do not begin automated polling, downloading restricted attachments, or republishing metadata until JONEPS/GPD provides the relevant technical documentation and written reuse conditions.
- If no API exists, ask whether a low-frequency read-only public-list integration is permitted and what access pattern they recommend.


## Government Tenders Department (GTD) official document cross-check (2026-12-20)

### Official tender-document evidence
- A first-party GTD-issued PDF hosted on the official JONEPS domain is available for Central Tender 2026/115, “Irbid Ring Road – Phase 1 – Part 3”, beneficiary Ministry of Public Works and Housing.
- The official announcement identifies GTD as issuer, Ministry of Public Works and Housing as beneficiary, gives reference 2026/115 and JONEPS tender reference 2026004955-00 is a separate tender (do not conflate these). The PDF describes contractor eligibility/classification, document fee, e-payment, site visit, clarification deadline and directs applicants to obtain the invitation through GTD or JONEPS.
- This demonstrates that GTD tender announcements can be published as official downloadable documents linked from JONEPS, with richer eligibility and procurement conditions than the list row. It does not establish that every attachment is publicly downloadable or reusable.
  - Official PDF: https://www.joneps.gov.jo/um/attachment/5207c301-62d5-4b9b-ae97-a7015c8a961c/download
- GTD's official Tenders Opening page displays historic opening-result entries (including 2024 tenders) and attached result documents. This is a distinct lifecycle source for opening/evaluation stages, not a current invitation feed.
  - Official page: https://www.gtd.gov.jo/EN/modules/tendersopening

### Deadline/amendment conflict — important validation case
- Third-party discovery sources report Central Tender 127/2026, JONEPS reference 2026004955-00, as amended twice, with a revised closing date of 30 December 2026. One other third-party result reports an earlier date of 21 December 2026. These are discovery leads only; neither overrides the official JONEPS/GTD notice or amendment.
- As of 20 December 2026, the official source must be checked for the latest amendment before any display of “open” status. Until verified, mark the deadline/status as “needs official confirmation” rather than choosing either date.
  - Third-party comparison leads: https://freetender.net/tender/tender-jo-2026004955-00 and https://munaqasatai.com/en/tender/2026004955-00
- GTD's official opening-result page currently indexed in this review exposes older 2024 rows; it may be useful for retrospective lifecycle research, but no 2026 result coverage was verified there.

### Source architecture decision
- Keep GTD as the issuing/contracting department where stated; keep beneficiary agency separately.
- Store both the GTD tender number (e.g. 2026/115) and JONEPS electronic tender reference (when both exist) as distinct identifiers with source context. Never assume they are interchangeable.
- Store official notice PDFs and amendments as source-linked documents only when accessible under permitted use; preserve their publication date and document version.
- Treat third-party portals as alerts/discovery signals only. They can reveal possible amendments or date conflicts but must trigger a check against the latest official JONEPS/GTD document.
- No automated retrieval, ingestion, or status change was implemented. No deployment or live application changes were made.
- Next step: review GTD's current official tender pages and public amendment/announcement document patterns, then document a safe source-by-source verification rule.


## Ministry-level official-source verification: Public Works, Water, Local Administration (2026-12-20)

### Ministry of Public Works and Housing (MPWH)
- Official tenders landing page separates local tenders, directorate tenders, and other tenders; it also exposes current offerings, bid-opening results, preliminary awards, live broadcasts and recordings:
  https://mpwh.gov.jo/AR/Pages/عطاءات_وزارة_الاشغال
- Official local tender list:
  https://mpwh.gov.jo/Ar/Modules/Tenders
  Search-index snapshot returned local notices with publication/closing dates in October-November 2026 (e.g. local references ش/2026/60, 61, 62, 63). As of 20 December those dates are past; do not label them open based on page section title alone.
- Directorate tender portal lists separate pages for all governorate directorates (Aqaba, Irbid, Zarqa, Ma'an, Ajloun, Balqa, Jerash, Madaba, Karak, Mafraq, Capital, Tafileh):
  https://www.mpwh.gov.jo/Ar/Pages/gov_tender
- MPWH ended-tenders archive is paginated and contains dated historical notices:
  https://www.mpwh.gov.jo/Ar/Modules/ArchivedTenders
- Ingestion design: crawl/list the central local-tender page and each directorate page separately; capture category (local/directorate/other), tender reference, title, dates, detail URL, attachments, and lifecycle stage. Do not infer that the directorate index contains all directorate notices until each subpage is checked.

### Ministry of Water and Irrigation (MWI)
- Official current-offerings page:
  https://www.mwi.gov.jo/ar/modules/tenders
- The page reports 40 pages and mixes tender invitations with preliminary award notices in its visible records. Example entries include supplies, drilling works, consultancy and water-system engineering; this is a mixed procurement portfolio rather than a clean invitations-only list.
- The English counterpart returned “There are no current tenders” while the Arabic page returned records. Treat Arabic/English disagreement as a source-quality warning; prefer neither language silently. Keep locale and retrieval time, compare records, and require detail-page confirmation before status decisions.
- Ingestion design: classify each card by notice type (invitation, preliminary award, etc.), keep the original language/title, and retain page number. Never treat every row as a new open invitation.

### Ministry of Local Administration (MoLA)
- Official tenders page:
  https://mola.gov.jo/AR/Modules/Tenders
- Its indexed snapshot includes an item labelled “currently offered” with a broad date span and older 2025 notices, so the page heading is not a reliable lifecycle signal by itself.
- A Ministry news item dated 31 May 2026 urges municipalities to activate JONEPS. This supports JONEPS as a central procurement route, but does not prove every municipality is fully onboarded or that MoLA's own tender page is complete:
  https://www.mola.gov.jo/AR//NewsDetails/وزير_الإدارة_المحلية_يلتقي_رؤساء_لجان_بلديات_البلقاء_والزرقاء_ويؤكد_أهمية_الاستعداد_للصيف
- Ingestion design: treat MoLA's own page as a supplementary ministry source; municipality-specific opportunities must be cross-checked against JONEPS and the issuing municipality's own official page.

### Cross-source safeguards
- Official pages can retain expired entries under “currently offered”; deadline and latest amendment/cancellation must be evaluated, not page label.
- Water page Arabic/English discrepancy and MoLA's stale-looking “current” listing are test cases for TenderHub's source-quality warnings.
- MPWH directorate pages are distinct collection endpoints and should not be assumed covered by the central tender list.
- Preserve each source's own reference; do not merge an MPWH local reference or GTD central reference with a JONEPS ID unless a document explicitly links them.
- These are research findings only. No crawler, production integration, status update, or deployment was performed.


## Health, medicines, and higher-education procurement source checks (2026-12-20)

### Ministry of Health and centralized medicine procurement
- The official GPD English homepage states that current bids should be viewed on JONEPS; its own medicine and supplies tender sections are described as previous/archived bids. GPD's mandate includes unified procurement of medicines and medical supplies for the public health sector, including the Ministry of Health and Royal Medical Services.
  - GPD: https://www.gpd.gov.jo/Default/EN/
  - Current central tender list: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- JONEPS public-list snapshot on 20 December 2026 includes Ministry of Health works (e.g. dental-specialty-centre construction at Al-Tawal Al-Janoubi health centre) and Ministry of Health medicine notices. It also includes GPD-issued medical supplies for government hospitals. These must be separated by buyer/issuer and category rather than grouped under a generic “hospital tender”.
- A Petra report dated 13 August 2026 says the Ministry of Health was preparing medicine procurement tenders for the following year and coordinating procurement, supply, storage and distribution. This is context, not a tender notice or a feed.
  - Petra: https://petra.gov.jo/www/index.php/en/news/health-ministry-adopts-new-mechanism-to-ensure-medicine-availability

### Royal Medical Services (RMS)
- The official RMS site exposes a “Tenders” entry and an electronic-services tender route, but this review did not verify a complete, current public tender list or stable downloadable notice index.
  - Official home: https://jrms.jaf.mil.jo/Default.aspx
- Treat RMS as a candidate first-party source to investigate, not as a confirmed automated feed. Do not assume that GPD/JONEPS covers every RMS purchase or that every RMS tender is publicly accessible.

### University of Jordan and Jordan University Hospital
- JONEPS public tender list includes a University of Jordan purchase for supply, installation, operation and maintenance of medical equipment for the Department of Anesthesiology and Resuscitation at Jordan University Hospital, with closing date shown as 4 January 2027 in the retrieved snapshot. This is a direct example of a university/hospital buyer appearing in the central platform.
- The University of Jordan also maintains a dedicated tenders domain with downloadable tender PDFs:
  https://tenders.ju.edu.jo/
- Jordan University Hospital publishes tender/supply documents and award decisions on its official hospital subdomain; one indexed 2026 PDF is an initial award decision with a stated objection period. This is lifecycle/award evidence, not an invitation:
  https://hospital.ju.edu.jo/tender_sub/11-0001-2026.pdf
- Architecture: use JONEPS as the central notice source where present, university/hospital official domains as supplementary document and lifecycle sources. Preserve the distinct buyer, issuing department, reference, notice stage, and original PDF.

### Higher education institutions
- The Ministry of Higher Education official directory lists public universities including University of Jordan, Yarmouk, Mutah, Jordan University of Science and Technology, Hashemite, Al al-Bayt, Balqa Applied, Al-Hussein Bin Talal, Tafila Technical and German Jordanian University.
  - Directory: https://mohe.gov.jo/EN/List/Official_Jordanian__Universities_
- JUST official quick-links page exposes separate “Tenders” and “Purchases” entries. This confirms an official procurement navigation point, but not a verified current machine-readable feed:
  https://www.just.edu.jo/Pages/QuickLinks.aspx
- The Ministry of Higher Education tender page returned “There are no current tenders” in the indexed English view and showed a last-update date of 29 July 2026. Treat the ministry page as a separate source, not a substitute for each university's procurement page:
  https://www.mohe.gov.jo/EN/Modules/Tenders
- Discovery rule: build an institution-by-institution directory from the ministry's official university list; then verify each institution's own tender/purchases page, language variants, archive and notice PDFs. Do not claim that the ministry directory itself publishes all university tenders.

### Data-quality and classification rules
- Classify notices into medicines, medical devices, hospital supplies, health-facility works, consulting/services, university goods/services/works, preliminary award, final award, and cancellation.
- Do not infer that a GPD archive entry is current. Use JONEPS for current public bid invitations where its official page directs users there.
- Keep university and hospital standalone tender PDFs as supplementary official evidence; do not duplicate a JONEPS record when references or documents show they describe the same procurement.
- RMS and individual university portals remain “candidate / needs endpoint verification” until a current list, pagination, document access and reuse conditions are checked.
- No automated feed, production ingestion, status update, or deployment was implemented.


## 2026-12-20 research update — Greater Amman Municipality procurement portal

### Verified official source
- Greater Amman Municipality (GAM) operates a dedicated official procurement/tender portal:
  https://gamtenders.gov.jo/
- The portal separates local tenders, international tenders, bid-opening results, and archives. Its public listing exposes tender number and title; result/detail pages can expose bid bond, document fee, bid-opening decision, and detail links.
- Official portal notice: documents displayed online are for viewing only. A bidder must obtain the official tender copy from GAM's Tenders and Procurement Department to participate, even when the online document is free. Do not represent portal PDFs as the complete official bidding package.
- The portal instructs interested companies to register on the site to receive updates. Treat registration-dependent notifications as unavailable to anonymous ingestion unless an authorized access method is documented.
- Portal archive is a distinct lifecycle section; archive entries must not be imported as open opportunities without current official evidence.
- GAM's own announcement guidance instructs bidders to monitor the portal for addenda and updates. TenderHub should therefore preserve amendment history and re-check the source before showing a deadline as current.
- Official tender contact appearing in portal documents: gam.tenders@ammancity.gov.jo. Contact details are for user-facing source reference only; no contact was made by TenderHub.

### Implementation notes (research only)
- Register GAM as a distinct issuer/source, separate from JONEPS and GPD.
- Keep the GAM tender number exactly as published; do not merge records solely because title text resembles a JONEPS notice. Link records only after matching issuer/buyer, exact reference, dates and original documents.
- Model separate sections/statuses for local notices, international notices, bid-opening results and archive.
- Preserve original page URL and each document URL; mark displayed documents as “viewing copy / official participation copy obtained separately”.
- Verify page pagination, detail-page fields, attachment behavior, update cadence, and explicit reuse permission before any automated collection or republication. Public visibility alone is not permission.
- Do not infer that the latest indexed listing is still open. Confirm deadlines and later addenda/cancellations from the live official notice.
- No crawler, polling job, production source activation, deployment, or merge was performed.

### Official source URLs
- Portal home: https://gamtenders.gov.jo/
- Local bid-opening/results page: https://gamtenders.gov.jo/adopenloctenders.aspx
- Archive: https://gamtenders.gov.jo/adlocalenarchive.aspx
- Official GAM public announcements: https://media.ammancity.gov.jo/AR/ListDetails/الاعلانات/1095/10150


## 2026-12-20 research update — Jordan municipalities: Irbid, Zarqa, Aqaba

### Greater Irbid Municipality — independent official tender pages
- Official municipality website: https://irbid.gov.jo/
- Official “Tenders and Bids” page: https://irbid.gov.jo/?page_id=7050
- Official tenders category/list: https://irbid.gov.jo/?page_id=9263
- The official site has separate navigation for tenders, bids, and announcements. The indexed tender list shows individual notices with titles and publication dates; examples include galvanized sheet, traffic-record books, printing, ink, maintenance and other supplies, with visible entries from 2025 and earlier.
- The category/list is an independent municipal source, but the indexed page does not establish a dependable live feed or current 2026 open notices. Treat as supplementary/legacy source until pagination, detail records, attachments, update cadence and reuse permissions are verified.
- Keep Irbid-issued reference and JONEPS reference separate; cross-link only after exact reference/document evidence confirms same procurement.

### Greater Zarqa Municipality — JONEPS evidence; independent portal not confirmed
- The official JONEPS tender list is the primary verified public source for notices issued by Greater Zarqa Municipality. Example records indexed by third-party discovery services include JONEPS refs 2026004783-00 and 2026004784-00; these examples are already past their published deadlines by 20 Dec 2026 and must not be shown as open.
- JONEPS listing: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- Third-party aggregators are discovery-only. Their descriptions suggest Zarqa notices are submitted through JONEPS, but do not treat aggregator pages as official evidence or use them as the canonical source.
- No separate official Greater Zarqa Municipality tender portal/list was verified in this research pass. Do not invent or assume one. Re-check the municipality's official website/contact route in a later pass.
- The Ministry of Public Works and Housing has a separate official “Zarqa Works Directorate tenders” list:
  https://mpwh.gov.jo/AR/List/عطاءات_مديرية_اشغال_الزرقاء
  This is NOT the Greater Zarqa Municipality. It lists ministry/directorate works tenders, with its own reference series (e.g. ش ز-2-2027 and ش ز-1-2027). Keep issuer attribution distinct.

### Aqaba — ASEZA independent official portal and automation platform
- Current tenders page: https://aseza.jo/AR/Modules/Tenders
- Tender automation platform information page: https://aseza.jo/AR/Pages/منصة_أتمتة_عطاءات_السلطة
- The authority's official site has a categorized current-tenders page, a route to ended tenders, and a dedicated tender automation platform with user guidance for registration and buying tender documents.
- Official tender PDFs can contain addenda and specific clarification/submission deadlines. Example official PDF indexed for a works tender (ref 39/هــ/2026) gives a written-questions deadline of 22 Dec 2026 and a bid submission deadline of 11 Jan 2027 at 12:00 noon. These dates apply only to that notice and must be rechecked against any later addenda/cancellation before display.
- Example PDF: https://www.aseza.jo/EBV4.0/Root_Storage/AR/EB_Tenders/عطاءات%20هندسيه/2026/39/اعلان_دعوة_39.pdf
- The same PDF tells bidders to monitor the authority website for later addenda/committee decisions and states that bidders must be registered in the national e-invoicing system. Do not convert these bidder obligations into a TenderHub requirement.
- Portal guidance shows registration and document-purchase workflows; do not assume anonymous access to all attachments or automated access is authorized.
- Model ASEZA as a distinct issuing authority and source, not as a municipality or JONEPS mirror. Preserve ASEZA's own tender reference, any linked electronic reference, source PDF, amendments, and status.

### Source classification and data-quality decisions
- Irbid: official independent supplementary source; current-feed reliability and reuse permission unverified.
- Zarqa Municipality: JONEPS is the verified primary public tender source in this pass; no independent municipal tender feed confirmed.
- Zarqa Works Directorate (MPWH): separate official issuer/source; do not confuse with Zarqa Municipality.
- ASEZA: independent official authority portal plus tender automation platform; attachments/registration and reuse conditions need verification.
- Never rely on a third-party aggregator for official status, deadlines, or source permission. Use it only to discover a reference, then resolve against JONEPS or the issuer's own portal.
- No crawler, scheduled polling, production source activation, merge, or deployment was performed.


## 2026-12-20 research update — Salt, Madaba and Karak municipal coverage

### Greater Salt Municipality — official tender announcements page
- Official bids page: https://www.salt.gov.jo/index.php/en/bids
- The official page is a mixed announcements/bids listing, not a clean tender-only API. It includes tender notices, municipal organization notices, auctions/investment notices, and historical records.
- The indexed official page contains tender entries including rainwater drainage tender 48/2026, as well as 2026-numbered municipal tenders and older archived notices. Treat each record according to its own type; do not ingest all entries under “bids” as procurement opportunities.
- The municipality's separate home domain is https://www.salt-gov.com/ar ; verify canonical domain and cross-domain redirects before configuring a collector.
- Classification: official independent municipal notice page; mixed content and historical/current status need per-record validation. No public API or reuse permission verified.

### Greater Madaba Municipality — official website announcements, tender department
- Official municipality website: https://madaba.gov.jo/
- The homepage exposes an official announcements feed and contains procurement-related announcements, including a request for offers for supply of lighting poles and accessories (10 Aug 2025) and other works/maintenance announcements. It is not a dedicated current tender list in the evidence retrieved.
- The municipality's official Engineering Works and Services Directorate page identifies a dedicated Tenders Section and responsibilities for preparing tender documents for municipal construction projects:
  https://madaba.gov.jo/مديريّات-البلديّة/مديريّة-الأشغال-والخدمات-الهندسيّة/
- Petra reported that Greater Madaba Municipality floated a JOD 1 million rainwater drainage tender in Aug 2026. Petra is a government news agency and a useful discovery/confirmation lead, but the canonical notice and tender documents should be resolved on the municipality's own website or JONEPS before ingestion:
  https://petra.gov.jo/adm_program/index.php/ar/news/مليون-دينار-لمعالجة-13-موقعا-لتجمع-مياه-الأمطار-في-مادبا
- Classification: official municipality website is a supplementary source; tender-specific direct endpoint, complete current list, attachments and reuse permission remain unverified. Do not mark Petra stories as the issuer's canonical tender notice.

### Karak — distinguish municipality from Ministry of Public Works directorate
- No dedicated Greater Karak Municipality tender page was confirmed in this search pass.
- The Ministry of Public Works and Housing has an official Karak Works Directorate tender list:
  https://mpwh.gov.jo/AR/List/عطاءات_مديرية_اشغال_الكرك
- The MPWH page has 11 pages of records and distinguishes notices, bid-opening outcomes and preliminary/final awards. Examples in the indexed list include works tenders and equipment rentals in 2026. This is an official ministry directorate source, NOT a Greater Karak Municipality source.
- GTD also publishes central tenders for projects in Karak. Example official GTD notice: tender 98/2026 for supervision of rehabilitation/development works at Karak Castle square and surrounding buildings; the procuring entity is the Ministry of Tourism and Antiquities, not Karak Municipality:
  https://gtd.gov.jo/Ar/tendersopeningdetails/الإشراف_على_أعمال_تأهيل_وتطوير_ساحة_قلعة_الكرك_والمباني_المحيطة_بها___محافظة_الكرك_800
- JONEPS may list municipality-issued procurement notices; query the exact buying entity and preserve JONEPS reference. Do not substitute the MPWH Karak Works Directorate page for municipal coverage.
- Classification: MPWH Karak Works Directorate is a confirmed separate official source; Greater Karak Municipality independent tender endpoint remains unverified.

### Cross-source decisions
- Salt: official independent mixed tender/announcement page; requires classification and per-record status validation.
- Madaba: official municipal announcements and tender department identified; no dedicated tender feed verified yet.
- Karak: official MPWH directorate source confirmed; independent Greater Karak Municipality feed not verified.
- JONEPS remains the central public discovery/listing route for participating municipal buyers. Use exact buyer name and tender reference for cross-linking; never merge on title similarity alone.
- News coverage (Petra) and third-party aggregators are discovery/verification leads, not canonical source records.
- No crawler, polling schedule, production source activation, merge, or deployment was performed.


## 2026-12-20 research update — Jerash, Ajloun, Mafraq and Tafileh

### Greater Jerash Municipality
- JONEPS public tender listing contains buyer-issued records for Greater Jerash Municipality. Example indexed row: tender 2026003194-04, road reconstruction/paving, published 08/09/2026; its displayed deadline in that snapshot is 09/09/2026, therefore it is historical and must not be shown as open.
- Another JONEPS-linked notice discovered by a third-party index is reference 2026005110-00, a municipal building meeting-room/offices project, with a stated deadline on 20 Dec 2026. Because the third-party page is not the official record and the date is today, do not show it as open/closed without resolving the current official JONEPS detail and any amendment.
- JONEPS official listing: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- No independent Greater Jerash Municipality tender portal was verified in this pass. Use JONEPS as the verified public source, and revisit the municipality site for supplementary notices.

### Greater Ajloun Municipality
- An announcement published in Al-Rai on 13 Aug 2026, attributed to Greater Ajloun Municipality, directs interested contractors to JONEPS and identifies municipal tender 13/2026 for rehabilitation of the Anjara–Rajeb road infrastructure, with electronic reference printed as 2026-029-700.
- Source copy: https://alrai.com/alraijordan/uploads/images/2026/08/13/762285.pdf
- This is a newspaper-hosted copy of a municipal announcement, not the canonical issuer page. Use it only as a discovery lead; resolve notice, documents, status and amendments on JONEPS before ingestion.
- No separate official municipal tender portal was confirmed in this pass.

### Greater Mafraq Municipality
- Official JONEPS annual procurement plan listing shows Greater Mafraq Municipality plan A4202600030-00, fiscal year 2026, published 16 May 2026.
- Official plan list: https://www.joneps.gov.jo/ep/prpn/selectListPrcureAnnuPlanAL.do
- Third-party indexes show several Mafraq Municipality tender records in 2026, but those are discovery-only and should be resolved against the official JONEPS notice before ingestion. Example JONEPS reference surfaced by discovery: 2026004911-01 for rainwater drainage/box and pipe culverts; aggregator records indicate deadline 26 Nov 2026, which is past as of 20 Dec 2026.
- No independent Greater Mafraq Municipality tender portal was confirmed in this pass.

### Tafileh Governorate / Greater Tafileh Municipality
- No dedicated official Greater Tafileh Municipality tender list or verifiable municipality-specific JONEPS notice was confirmed in this search pass.
- Do not infer absence of procurement from missing indexed results. Keep as “coverage gap / research pending”; check the municipality's official channels and query JONEPS by buyer name in a later pass.

### Ministry of Local Administration (MOLA) cross-check
- Official MOLA current-tenders page:
  https://mola.gov.jo/AR/Modules/Tenders
- The page has a four-page listing and includes an item titled “اختيار مدربين” with date range 02/06/2026–14/07/2027, alongside older 2025, 2024 and 2023 entries. This demonstrates that the page is a mixed ministry/project tender listing, not a consolidated feed of all municipalities.
- Treat MOLA as an issuer/source for its own procurements and project-funded municipal support only; do not label its listing as complete municipal coverage.

### Coverage and ingestion rules
- Jerash, Ajloun and Mafraq have official procurement evidence through JONEPS (Ajloun's separate newspaper copy is only discovery evidence); Mafraq's 2026 annual plan is a plan, not a tender invitation.
- Tafileh remains an explicit unverified coverage gap.
- Never promote third-party aggregator deadlines/status to official data. Resolve against JONEPS detail and latest amendment/cancellation before display.
- Keep annual procurement plans, tender invitations, amendments, bid-opening records and awards as separate record types.
- No crawler, polling schedule, production source activation, merge, or deployment was performed.


## 2026-12-20 research update — Southern Jordan: Ma'an, Petra, Shobak and Aqaba

### Greater Ma'an Municipality — verified independent official tender page
- Official tender list: https://www.maan.gov.jo/ar/tenders
- Official notice example: https://maan.gov.jo/ar/node/500
- The list includes a municipal tender announcement dated 28 Apr 2026, tender 2/2026, for purchase and supply of 410 metal waste containers, 1,100 litres each. The notice gives tender-document sale dates and later bid submission/opening dates; these deadlines have passed, so classify as historical, not open.
- The same official list contains investment/auction announcements as well as procurement notices. Keep opportunity type distinct (tender vs investment opportunity vs auction); do not ingest all list entries as tender invitations.
- This is a direct municipal source and should be tracked independently from JONEPS, while linking matching records by exact buyer/reference when verified.

### Petra Development and Tourism Region Authority (PDTRA) — verified official authority source
- Current tenders: https://pdtra.gov.jo/AR/Modules/Tenders
- Expired tenders archive: https://pdtra.gov.jo/AR/Modules/ArchivedTenders
- Investment opportunities: https://pdtra.gov.jo/AR/List/الفرص_الاستثمارية
- The current page showed multiple notices with date ranges, including a five-a-side football pitch in Dalagha (M.A. 9/2026), a parking rehabilitation request, and studies/designs for rehabilitation of the authority directorates complex. Check detail page and latest addenda before determining status.
- Archive page includes tender records and dates, useful for lifecycle history. Preserve current and archive states separately; do not interpret aggregator badges such as “Open for Bidding” as authoritative where the official date range has expired.
- Official PDF example: local tender M.A. 4/2026 for first phase rehabilitation of Al-Buq'ah area; deadline 24 Feb 2026, therefore historical. The notice states that official documents and later appendices are on PDTRA website and gives the authority tender email.
- PDTRA is a regional authority, not Greater Ma'an Municipality or Greater Petra Municipality. Keep buyer identity exact.
- JONEPS annual plan listing includes PDTRA 2026 annual procurement plan A4202600025-00, published 02 Mar 2026. This is a plan record, not a tender invitation.

### Shobak Municipality / local area
- No standalone official Shobak Municipality tender portal or direct municipal tender feed was verified in this pass.
- Petra reporting documents projects in Shobak, including transfer station/recycling facility work, but those are project/news references rather than tender invitations.
- PDTRA notices for Dalagha and other Petra-region sites must remain attributed to PDTRA, not Shobak Municipality.
- Keep Shobak as a coverage gap pending direct municipal or JONEPS buyer-level confirmation.

### Aqaba — distinguish three separate public buyers
1. Aqaba Development Corporation (ADC)
   - Official procurement and tenders portal: https://www.adc.jo/procurement-tenders
   - Alternative language route: https://adc.jo/procurement-tenders
   - Portal exposes tender notices, results/announcements and procurement records. Example tender 93/A/2026 for supervision of Al-Yamaniyah Beach and Commercial Center works was published 21 Oct 2026 with deadline 18 Nov 2026; deadline passed, so it is historical despite a stale page badge reading “Open for Bidding”.
   - Portal also displayed later notices for pre-audit financial offer results (e.g. 87/A/2026 and 37/A/2026), showing that the feed mixes invitations and lifecycle announcements. Classify by record type and do not treat results as new invitations.
2. Aqaba Special Economic Zone Authority (ASEZA)
   - Official tenders page: https://aseza.jo/AR/Modules/Tenders
   - Separate authority and source from ADC and Greater Aqaba Municipality. Maintain the already documented ASEZA source independently.
3. Greater Aqaba Municipality
   - No independent municipal tender page verified in this pass. Search JONEPS by exact buyer name and municipality official channels before adding direct-source coverage.
- Never merge ADC, ASEZA and Greater Aqaba Municipality because all projects are geographically in Aqaba.

### Ma'an regional / central project examples — attribution safeguard
- JONEPS detail 2026000136-00 is a Government Tenders Department central tender for supervision of the Ma'an Heritage Market rehabilitation; the beneficiary is the Ministry of Tourism and Antiquities. It is not a Greater Ma'an Municipality-issued tender.
- JONEPS detail 2026002287-00 is a Government Tenders Department central tender for Petra Stadium structural rehabilitation; the beneficiary is the Ministry of Youth. It is not a Petra Authority or municipal tender.
- Petra news about projects or signed agreements is useful for discovery/context, not a substitute for the official procurement notice.

### Coverage status and ingestion rules
- Greater Ma'an Municipality: direct official tender page verified.
- PDTRA: direct official current and archived tender pages verified; also investment-opportunity page.
- Shobak Municipality: independent direct source not verified; coverage gap.
- Aqaba: ADC and ASEZA direct official procurement sources verified; Greater Aqaba Municipality direct source not verified.
- Store buyer/issuer, beneficiary, site/location and financier as separate fields. Preserve exact reference and original source URL.
- Distinguish tender invitation, investment opportunity, auction, request for quotation, result/award and archive record.
- Stale “Open for Bidding” labels must not override explicit expired deadlines or later lifecycle evidence.
- No crawler, polling schedule, production source activation, merge, or deployment was performed.


## 2026-12-20 research update — Jordan central ministries and government procurement bodies

### JONEPS — central ministry and public-entity invitation feed
- Official tender invitations/search: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- Official homepage: https://www.joneps.gov.jo/
- The public search interface exposes tender reference, title, purchasing entity, tender type, publication date and final bid deadline, plus filters for buyer, requesting entity, tender status, procurement method, fiscal year, funding source and stage.
- The indexed public snapshot observed 776 results / 78 pages. This is a changing search snapshot, not a stable API or a guarantee of full historical coverage.
- Example buyer entities appearing in the public feed include Ministry of Health, Government Procurement Department, Civil Aviation Regulatory Commission, public universities and municipalities. Treat buyer identity as the issuing/purchasing entity exactly as displayed.
- Snapshot examples on 09 Dec 2026 included Ministry of Health works/supplies notices, a Government Procurement Department medical supplies notice, and a Jordan University Hospital medical equipment notice. Their deadlines vary; always recheck the current official record and amendments.
- JONEPS is the first-choice central source for participating ministries and public entities. Do not create redundant ministry collectors where JONEPS is the canonical publication route unless a separate official channel is proven to publish additional notices.
- Public search metadata does not prove that tender documents or bid attachments are anonymously accessible. Record document access as a separate capability.

### Government Tenders Department (GTD) — official works and technical-services source
- Official English tender-opening/results route: https://www.gtd.gov.jo/EN/modules/tendersopening
- Official new tenders route: https://gtd.gov.jo/ar/tenders/new
- Official bid-opening results: https://gtd.gov.jo/ar/tenders/results
- Official preliminary referral notices: https://gtd.gov.jo/ar/tenders/assgined
- Official service guide states users can download materials from these three tender sections on the GTD website. Keep invitation, opening results and preliminary referrals as separate lifecycle event types.
- GTD tender-opening page includes historic and international prequalification/works records, including Wadi Arab II water supply system and Ramtha/Sahel Horan wastewater works. Beneficiary/requesting entity can differ from GTD as the central purchasing/issuing body; preserve both.
- GTD is a distinct official source for government works and technical services; it is not interchangeable with municipal pages or JONEPS. Check cross-posted matching references and link them without duplicating the procurement record.

### Government Procurement Department (GPD) — unified supplies and health procurement
- Official site: https://www.gpd.gov.jo/Default/EN/
- GPD explicitly states that its website's bid information is previous/archived, and directs users to JONEPS for current bid information.
- GPD site provides medicines tender ads, supplies tender ads, bid-opening minutes, live broadcasts, referrals, archived tenders, annual purchase plans and complaint-review decisions.
- GPD describes its remit as unified procurement of medicines and medical supplies for the public health sector, including Ministry of Health, Royal Medical Services and Jordan University Hospital.
- Integration rule: use JONEPS for current invitations where listed; use GPD pages for supporting lifecycle evidence, archive, opening minutes/referrals and unified health procurement context. Do not treat the GPD archive as a current tender feed.

### Ministry of Local Administration (MOLA) — ministry's own and municipal-support procurements
- Official tenders page: https://mola.gov.jo/AR/Modules/Tenders
- The page is a ministry/project tender list, not a complete feed for every municipality. Do not infer that a municipal tender is covered merely because MOLA is the supervising ministry.
- Keep MOLA-issued procurement distinct from municipal buyer notices on JONEPS and direct municipal websites.

### Ministry and public-entity buyer coverage — initial central-source map
- Ministry of Health: use JONEPS as the primary current invitation source; GPD may provide unified medicines/supplies archive and lifecycle records. Example buyer displayed in JONEPS public list.
- Ministry of Public Works and Housing / beneficiary agencies: use JONEPS and GTD according to the exact issuing body and procurement category; do not conflate ministry directorates with GTD central notices.
- Ministry of Education, Ministry of Water and Irrigation, Ministry of Energy and Mineral Resources, Ministry of Agriculture, Ministry of Finance, Ministry of Interior and other participating public bodies: search JONEPS by exact buyer/requesting-entity name first. Separate official ministry tender pages should be added only after verifying that they publish unique procurement notices beyond JONEPS.
- Public universities and teaching hospitals: query JONEPS by exact institution name, then separately verify their own official tender portal if one exists. Example University of Jordan Hospital record appeared in JONEPS public feed.
- This is an initial source-routing map, not a claim that every ministry's procurement is fully captured or every notice is currently live.

### Source governance and ingestion safeguards
- Use the purchasing/issuing entity as the primary buyer field; store requesting/beneficiary entity separately.
- Separate invitation, prequalification, clarification/addendum, deadline extension, bid opening, preliminary referral, final award, cancellation, annual plan, complaint decision and archive.
- Never treat an “open” label as authoritative if the deadline has passed or a cancellation/extension/award event supersedes it.
- Preserve official tender reference, exact title, original language, source URL, publication date, bid deadline, procurement category and attachment URLs.
- Check for cross-posting between JONEPS and GTD/GPD/direct issuer pages; deduplicate by buyer + exact tender reference, retain every verified official source URL.
- No ministry emails sent; no accounts created; no crawler or scheduled polling enabled; no production source activated; no merge or deployment performed.


## 2026-12-20 research update — Jordan utilities, universities and medical services

### National Electric Power Company (NEPCO) — verified independent official tender page
- Official Arabic tenders page: https://www.nepco.com.jo/Tenders.aspx
- Official English page: https://nepco.com.jo/en/Tenders.aspx
- The page exposes tender number, title, issue/reissue indication, closing date and document price.
- Current snapshot showed NEPCO tender 83/2026 (HVAC/ventilation filters) explicitly cross-posted through JONEPS as 2026005108, closing 28 Dec 2026; tender 82/2026 (power converters) cross-posted as JONEPS 2026005180, closing 31 Jan 2027. It also showed NEPCO 60/2026 for Marka/Abu Nseir substations closing 1 Feb 2027, and 72/2026 with close date 20 Dec 2026.
- Ingestion: NEPCO is an issuer-specific official source, useful for detailed notices and document access. When the same exact reference is on JONEPS, create one procurement record and attach both official source URLs; do not duplicate.
- Recheck date and amendments at fetch time. A deadline on 20 Dec 2026 is same-day and cannot be assumed open after local closing time.

### Ministry of Water and Irrigation (MWI) / Water Authority of Jordan (WAJ) — verified current-tenders page
- Official current tenders page: https://www.mwi.gov.jo/ar/modules/tenders
- The page reports 40 pages and mixes tender invitations, preliminary referrals and other lifecycle notices. Example titles include fuel supply for Water Authority, wells, dam-safety consultancy and Jordan Valley water-system planning.
- Do not ingest the page as invitations-only. Classify each item by its exact stage/type and follow detail pages for reference, date, attachments and amendments.
- The ministry is the source/issuer for its own notices; Water Authority of Jordan, Jordan Valley Authority and utility companies may appear as requesting/beneficiary entities. Keep issuer and beneficiary separate.
- Jordan's national water strategy identifies Miyahuna, Yarmouk Water Company and Aqaba Water Company as the three water utilities. That source is institutional context, not a procurement feed.
- Official MWI strategy PDF: https://www.mwi.gov.jo/EBV4.0/Root_Storage/AR/EB_Ticker/National_Water_Strategy_2023-2040_Summary-English_-ver2.pdf

### Yarmouk Water Company — direct notice evidence; dedicated full listing still to verify
- Official company domain: https://yw.com.jo/
- Officially hosted tender PDF example: https://yw.com.jo/ImageUpload/Invitation%20for%20Bid.pdf
- The PDF is an invitation for bids for contract YWC-FARA-IV-2.3.1/2026, supply of HDPE pipes, funded by the US Government. It states bid submission deadline 7 Dec 2026; this is historical as of 20 Dec 2026.
- The notice provides the Procurement Directorate route and company contact. Do not treat the single PDF as proof of a complete, paginated current tender feed.
- Verify current notice index and reuse/attachment access before implementing a dedicated collector.

### Public universities — verified institution-specific tender example
- Jordan University of Science and Technology (JUST) official tender announcement:
  https://www.just.edu.jo/News/Lists/New%20Tenders/display.aspx?ContentTypeId=0x010400CAA0184EDC00D749A0C4197BDCA6A47A00DE6F66DDAFDF50408B4BE2C367C4D1D5&ID=1537&List=cdfc7bf7-a587-4994-9758-1dd157eaab70
- The page publishes institution-issued tender announcements and attachments; example tender 26/2026 for design/development of an innovation platform, with document conditions and tender contact. Its exact deadline and latest status must be read from the attached official notice before display.
- This verifies a separate university channel worth tracking in addition to JONEPS. Check each university independently; do not assume one university portal covers all public universities.
- Ministry of Higher Education and Scientific Research current-tenders page:
  https://mohe.gov.jo/EN/Modules/Tenders
- The ministry page snapshot stated “There are no current tenders”; this is a page status snapshot, not proof that universities have no tenders.

### Royal Medical Services (RMS) — tender route visible; exact feed endpoint pending
- Official RMS homepage: https://jrms.jaf.mil.jo/Default.aspx
- The official homepage exposes a “Review Tenders” / “Tenders” navigation entry. This verifies an official tender route exists, but the exact destination, list completeness, anonymous attachment access and update behavior were not resolved in this pass.
- Keep RMS as a source-discovery task; do not invent or guess the destination URL. Check exact navigation target and any JONEPS cross-posts before ingestion.
- GPD's official remit includes unified medicines and medical supplies for the public health sector, including Ministry of Health and Royal Medical Services; use GPD for its unified procurement role and JONEPS for current invitations when published there.

### Utility coverage routing — initial map
- Electricity: NEPCO has a direct official tender page; cross-check exact references against JONEPS. Distribution companies (JEPCO, IDECO, EDCO) not independently verified in this pass.
- Water: MWI current-tenders page is verified; Yarmouk Water Company has an official hosted notice PDF, but a complete live listing is not yet verified. Dedicated procurement feeds for Miyahuna and Aqaba Water Company remain to be checked.
- Universities: JUST has an institution-specific tender announcements list; University of Jordan and other public universities still require official endpoint verification. Third-party buyer hubs are not canonical sources.
- Hospitals/medical services: RMS has an official tender navigation route but exact list URL remains unresolved. GPD and JONEPS are central procurement sources; do not infer they capture every hospital's independent purchases.

### Integration safeguards
- Exact buyer/issuer, requesting entity, beneficiary, funder and delivery/site must be separate fields.
- Cross-posted NEPCO/JONEPS notices should deduplicate by exact issuer + tender reference while retaining both source URLs and source-specific identifiers.
- Distinguish tender invitation, results, preliminary/final award, archive, annual plan and project notice.
- Never claim all utility companies or public universities are covered based on one example.
- No crawler, polling schedule, production source activation, merge, or deployment was performed.


## Follow-up verification — electricity utilities, water companies, and universities (20 Dec 2026)

### Electricity distribution utilities

#### Jordan Electric Power Company (JEPCO)
- Official tender invitation route: https://www.jepco.com.jo/ar/Home/Tender-Invitation
- The official page identifies itself as “Tender Invitation” and says amendments/clarifications are published on the same page. The visible indexed example is JEP 70/2021 with a January 2022 deadline. This verifies an official tender route, **not** a current, regularly refreshed 2026 feed.
- Intake rule: monitor page changes and linked documents; never treat the old indexed example as active. Capture addenda/clarifications as revisions to the same tender record.

#### Irbid District Electricity Distribution Company (IDECO) and Electricity Distribution Company (EDCO)
- Official corporate profiles:
  - EDCO: https://www.kec.jo/electricity-distribution-company-edco
  - IDECO: https://www.kec.jo/irbid-district-electricity-distribution-company-ideco
- These pages establish utility identity and service areas, but are **not procurement/tender feeds**. No dedicated official current tender listing was verified in this pass.
- Do not mark either as a source endpoint until an official procurement page or authoritative cross-posting route is located. Aggregators may be used only as discovery leads.

### Water utilities

#### Miyahuna (Jordan Water Company)
- Official corporate site: https://www.miyahuna.com.jo/
- A third-party tender index reports multiple indexed notices and describes a Miyahuna buyer portal, but this does not prove the canonical official listing URL or current status.
- An August 2026 newspaper-hosted notice references Miyahuna's website and electronic tender-registration system. This is historical process evidence, not a live source feed.
- Status: utility identity and historical procurement evidence established; canonical current tender listing still requires direct official-site verification. Do not use aggregators/newspaper copies as primary production sources.

#### Aqaba Water Company
- Official corporate website identified in institutional sector references: https://aw.jo/web/
- No direct current official tender list was verified in this pass. Third-party indexed results mentioning Aqaba Water Company are discovery leads only.
- Status: official website candidate; procurement endpoint unresolved. Do not ingest aggregator-only notices as official records.

### Universities

#### German Jordanian University (GJU)
- Official tender listing: https://www.gju.edu.jo/tenders-0
- Official 2026 filtered listing: https://www.gju.edu.jo/tenders-0?field_tender_date_value_1%5Bvalue%5D%5Byear%5D=2026
- The official page exposes tender number, purchase type, date and document links. The 2026 snapshot includes multiple tender invitations and repeated entries for the same procurement, including repeated cleaning-services notices and an initial notice plus extension for another requirement.
- This is a verified institution-specific tender source. Preserve each publication/revision date and attachment; deduplicate repeated postings by buyer + procurement reference, retain notice history, and distinguish extension/addendum from a new tender.
- Official tender inquiry contact page: https://www.gju.edu.jo/content/contact-information-tender-inquiries-11157 (contact information only; not a tender feed).

### Remaining coverage gaps
- JEPCO: official route found, but current-feed freshness not established.
- IDECO and EDCO: official utility profiles found; procurement endpoint not verified.
- Miyahuna and Aqaba Water Company: official corporate sites identified; canonical live tender listing not verified. Third-party notices remain discovery-only.
- GJU: official tender listing verified.
- University of Jordan, Hashemite University, Yarmouk University, Mutah University, Al-Balqa Applied University, and Al al-Bayt University: institution-specific current tender endpoints still require verification. Do not assume the Ministry of Higher Education's own “Currently Offered Tenders” page represents all university procurement.
- No crawler, polling schedule, production source activation, merge, or deployment was performed.


## University procurement source verification — 20 December 2026

### Hashemite University — official tender announcements and archives
- Official English tender announcements page: https://hu.edu.jo/en/tenders_anno.aspx?t=0
- The university page explicitly separates central tenders, sub-tenders, and their respective archives. Treat each category as a distinct notice stream, while preserving the institution as buyer.
- The page is a credible official discovery/listing endpoint. For each notice, capture its own notice detail and attachment, then independently verify deadline and lifecycle before calling it open.
- Evidence: official university page surfaced in web search on 20 December 2026.

### Mutah University — official structured list with notice details
- Official central tenders list: https://www.mutah.edu.jo/Lists/Tenders/Tenders.aspx
- Structured all-items list: https://mutah.edu.jo/Lists/Tenders/AllItems.aspx
- The official list exposes tender number, date, closing date, title, price, and attachment links. Individual detail pages expose the same fields and attachments.
- Example verified record: 75/ت/2026, “تشغيل وادارة النقل الداخلي بواسطة عربات الغولف (Golf Carts)/ اعادة طرح”, posted 15 December 2026, closing 30 December 2026. This is a direct university notice, not an aggregator record.
- Another listed item, 80/ل ف/2026, had a closing date of 20 December 2026; at the research date it is at its stated deadline, so do not label it open without a time-zone/time-of-day check.
- Treat the list as a strong candidate for a dedicated source adapter; retain original notice IDs and all amendments/attachments.
- Evidence: official university list and notice detail pages surfaced 20 December 2026.

### Al al-Bayt University — official Procurement Department announcements
- Official Procurement Department page: https://aabu.edu.jo/en/departments/tenders/pages/default.aspx
- Official all-announcements page: https://www.aabu.edu.jo/en/departments/tenders/pages/AllAnnouncements.aspx
- The official pages show dated tender announcements and an archive route. Individual notices include tender reference, closing date, and attached PDF documents.
- Example official notice 30/2026 (“توريد زيوت للسيارات والاليات ومركبات الجامعة”) states a submission deadline of 18 August 2026; this is historical and must not be shown as currently open.
- Example official PDF for tender 2026/13 gives buyer as Al al-Bayt University and a 30 June 2026 deadline; also historical.
- Use announcement detail pages and attached official PDFs as primary evidence; do not infer current status from the department landing page alone.
- Evidence: official university announcements and tender PDF surfaced 20 December 2026.

### Al-Balqa Applied University — official tender route, endpoint pending
- Official university homepage: https://www.bau.edu.jo/index.aspx
- The official homepage exposes an e-services item named “Tenders and Awards”. The exact destination URL and whether it provides a complete machine-readable/current listing were not resolved in this pass.
- Record as a verified navigation lead only; do not activate a source adapter until the destination and notice structure are inspected.

### University of Jordan — official-hosted tender document, complete listing not yet verified
- An official-hosted tender document was found under the university's tenders subdomain: https://tenders.ju.edu.jo/Tenders/21-2026.pdf
- This establishes that official tender documents are served from the university's own tender host. It does not, by itself, establish the canonical complete listing page or a reliable current-feed endpoint.
- Do not substitute third-party buyer hubs or aggregators for the university's official feed. Continue resolving the canonical listing route.

### Yarmouk University — tender portal currently unavailable
- Candidate tender portal: https://tendering.yu.edu.jo/
- The page returned “Under Construction” in the 20 December 2026 search snapshot. Mark unavailable/pending, not an active feed. Continue checking the university's official main site and JONEPS buyer notices for current procurement.
- Do not crawl the placeholder as a tender source.

### Source inventory update and adapter decision
- Verified institution-specific listing candidates: Hashemite University, Mutah University, and Al al-Bayt University.
- Verified official navigation/document leads only: Al-Balqa Applied University and University of Jordan.
- Unavailable candidate: Yarmouk University tender portal (under construction).
- This is research documentation only. No source adapter was implemented, no polling was scheduled, no production source was activated, and no merge or deployment was performed.


## Jordan public health procurement source verification — 20 December 2026

### Jordan Electronic Government Procurement System (JONEPS) — Ministry of Health and hospital buyers
- Official invitations list: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=EP03000000&noneMn=Y
- Official supplies/invitations view: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=EP03000000&noneMn=Y&subMenuId=EP03010100&upperMenuId=EP03010000
- The current listing snapshot exposes buyer, procurement reference, title, category, publication date, closing date, and lifecycle/status labels. It includes Ministry of Health and hospital-related purchases.
- Example: JONEPS reference 2026005084-00, Ministry of Health, works for a specialist dental centre at South Tawal Health Centre, published 9 December 2026, closing 22 December 2026.
- Example: JONEPS reference 2026005146-00, General Procurement Department, medical supplies for Prince Hamzah Government Hospital, closing 3 January 2027.
- Example: JONEPS reference 2026005120-00, Jordan University, medical equipment for the anaesthesia and intensive care department at Jordan University Hospital, closing 4 January 2027.
- These are individual invitations within the central procurement system. Store the buyer/beneficiary distinctly where the listing buyer is GPD but the hospital is the end user. Do not create duplicate tender records if the same notice is also cross-posted elsewhere.
- The result snapshot showed 776 records across 78 pages. This is a point-in-time UI result, not proof of an API or a stable machine interface.
- Evidence: official JONEPS search results and official listing pages surfaced 20 December 2026.

### Government Procurement Department (GPD) — medicine and medical supplies
- Official site: https://www.gpd.gov.jo/Default/EN/
- GPD states that its general bids information represents previous/archived bids and directs users to JONEPS for current bid information.
- It separately exposes medicines and supplies tender sections, opening minutes, referrals, archives, purchasing plans, and related procedures. Treat these as historical/procedural/result streams unless a particular page clearly identifies a live invitation.
- GPD's stated role includes unified procurement of medicines and medical supplies for the public health sector, including Ministry of Health and Royal Medical Services.
- Adapter decision: use JONEPS as the current invitation source for the relevant central procurement notices; ingest GPD pages as separate archive/opening/referral/plan evidence, not as a second current-invitation feed by default.
- Evidence: official GPD homepage surfaced 20 December 2026.

### Jordan University Hospital — direct Tenders and Supply Department documents
- Official hospital domain: https://hospital.ju.edu.jo/
- Official tender-document example: https://hospital.ju.edu.jo/tender_sub/226000002.pdf
- The official PDF identifies Jordan University Hospital's Tenders and Supply Department and a local purchase request reference 226000002. It includes a submission deadline of 25 January 2026 and states that local purchase announcements are available through the hospital's website.
- This proves the hospital has its own tender/supply documentation and local purchase notice route. The example is expired; do not display it as open. The exact current complete listing page remains to be mapped.
- Additional official-hosted 2025 award document: https://hospital.ju.edu.jo/tender_sub/97-0074-2025.pdf (historical award evidence only).
- Adapter decision: preserve the hospital as a distinct issuer/buyer entity from the University of Jordan; do not merge their notices solely because they share a domain family.
- Evidence: official hospital-hosted PDFs surfaced 20 December 2026.

### Royal Medical Services (RMS) — central procurement coverage
- The GPD official homepage identifies Royal Medical Services as part of the public health sector served by unified medicines and medical-supplies procurement.
- JONEPS current listing contains hospital-related procurement notices, but this pass did not establish a complete, separate RMS tender listing endpoint.
- Keep RMS as a buyer/beneficiary entity for correctly attributed JONEPS notices; do not mark an RMS standalone source active until its official endpoint and completeness are verified.

### King Hussein Cancer Center (KHCC) — endpoint not verified
- Official institutional website: https://www.khcc.jo/en/khcc1
- This pass verified the institution's official website but did not locate a canonical public tender listing or procurement notice feed.
- Do not infer procurement activity from its contact or institutional pages, and do not use third-party procurement aggregators as a primary source.
- Status: discovery lead only; further official-site navigation required.

### Health procurement source governance
- Distinguish Ministry of Health, GPD, Royal Medical Services, Jordan University Hospital, University of Jordan, and KHCC as separate legal/operational entities. A beneficiary hospital named in a GPD/JONEPS notice is not automatically the issuing buyer.
- Capture exact JONEPS reference, buyer, end-user/beneficiary, title, procurement category, publication/deadline dates, notice status, attachments, and amendments. Keep cancelled, awarded, expired, opening-minute, referral, and archived records out of the open-tender feed.
- A status label such as “open” is not sufficient by itself: compare deadline and latest amendments/cancellation/award evidence.
- Research only: no crawler, source adapter, polling schedule, production activation, merge, or deployment was performed.


## Jordan central authorities and PPP procurement source verification — 20 December 2026

### Public–Private Partnership Unit (PPPU), Ministry of Investment — direct RFQ/RFP notices
- Official current RFQ announcement: https://www.pppu.gov.jo/En/NewsDetails/Request_for_Qualification_RFQ_Announcement
- The official notice dated 15 October 2026 invites qualifications for the Al-Mujib 450 MW Pumped Hydro Energy Storage Project under a BOOT / PPP model. The stated qualification-submission deadline is 18 January 2027 at 12:00 noon Jordan time.
- The notice describes a two-stage process (RFQ followed by RFP for shortlisted applicants) and states that the RFQ package is obtained by email with applicant/company registration details and a non-refundable fee. Preserve the document-acquisition conditions as notice metadata; do not imply the documents are freely downloadable.
- Official PPPU archived tenders: https://www.moin.gov.jo/En/Modules/ArchivedTenders
- The archive lists historical PPP procurement, including Jaber Border Crossing RFQ and Amman Bridge prequalification. Treat RFQs, prequalification, RFP and PPP project announcements as a distinct opportunity type, not ordinary supply/works invitations.
- Example historical record: Jaber Border Crossing RFQ, published 18 June 2026, qualification deadline 3 August 2026. Keep archived/expired and current records separate.
- Adapter decision: PPPU is a credible direct source for PPP opportunity lifecycle notices. Capture project identifier, stage (RFQ/PQ/RFP), deadline, document-access requirements, issuing authority, partner ministries, and subsequent stage/extension/cancellation/award notices.
- Evidence: official PPPU and Ministry of Investment pages surfaced 20 December 2026.

### Civil Aviation Regulatory Commission (CARC) — JONEPS buyer example
- Official JONEPS invitation listing: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=EP03000000
- The listing includes CARC as purchasing entity for a works tender to maintain and insulate the Queen Alia International Airport air traffic control tower, reference 2026004658-01, published 9 December 2026, with listed closing date 13 December 2026.
- This is a confirmed buyer/entity record in JONEPS, but the example deadline has passed by the research date. Do not treat it as open. The listing is evidence of coverage through the central system, not proof of a separate CARC tender portal.
- Adapter decision: attribute CARC buyer notices from JONEPS to CARC; do not create a duplicate direct source until an official independent listing is verified.

### Energy and Mineral Resources — official-source lead, canonical feed pending
- Petra's 18 October 2026 report states that the Ministry of Energy and Mineral Resources reissued tender 11/M/WORKS/2026 and directed interested companies to the Ministry's official website under its tenders section.
- Official ministry domain: https://www.memr.gov.jo/
- This establishes a ministry tender route as a discovery lead, but the canonical tender-list URL and current notice feed were not independently resolved in this pass. Do not activate a dedicated crawler from the homepage alone.
- The cited tender inquiry deadline was 20 October 2026; it is historical by the research date. Preserve the tender reference and lifecycle if later discovered in the official archive.
- Status: official tender-section lead only; exact listing endpoint pending.

### Jordan Enterprise Development Corporation (JEDCO) — SMEHub is not a tender feed
- Petra reported on 15 December 2026 that JEDCO launched SMEHub with the Ministry of Industry, Trade and Supply and procurement-related partners to connect SMEs with government-contract access, support, financing, and business services.
- This is a business-support / access platform, not itself evidence of a public tender notice feed. Do not ingest SMEHub pages as tender invitations unless an individual official procurement notice is explicitly published there.
- Treat SMEHub as a possible future bidder-support resource, separate from tender discovery and notice ingestion.

### Central source governance update
- JONEPS remains the primary central invitation listing for participating public buyers; its search interface exposes buyer, procurement reference, title, category, publication date, deadline, and stage/status. A buyer record in JONEPS does not prove a separate agency portal exists.
- GPD explicitly says its general tender information is historical/archived and directs users to JONEPS for current invitations. Its medicine/supplies openings, referrals, archives and procurement plans must be ingested as separate lifecycle/document streams, not mislabeled as current invitations.
- Keep PPP RFQ/PQ/RFP opportunities distinct from ordinary tenders; preserve stage transitions and document access restrictions.
- Research only: no source adapter, polling schedule, production activation, merge, or deployment was performed.


## Jordan transport, communications, energy regulators and municipal smart-mobility source verification — 20 December 2026

### Ministry of Transport — official current/archive tender module
- Official current tenders page: https://www.mot.gov.jo/ar/modules/tenders
- The page separates currently offered tenders from expired tenders and provides notice titles, publication dates, and closing dates.
- Search snapshot showed 2026 maintenance invitations for radar station buildings in Zarqa, Shobak, Baqoura and Salt, and vehicle parking maintenance. The displayed closing dates were in November 2026; these examples are expired as of 20 December 2026 and must not appear as open.
- Adapter decision: credible direct source for Ministry of Transport-issued invitations and its expired archive. Parse individual detail pages and attachments; verify latest extensions and status before feed inclusion.
- Evidence: official Ministry of Transport tender module surfaced 20 December 2026.

### Land Transport Regulatory Commission (LTRC) — official tender PDF and JONEPS cross-post
- Official notice PDF: https://www.ltrc.gov.jo/EBV4.0/Root_Storage/AR/EB_News/الاعلان.pdf
- Notice: local tender 3/2026, legal consulting, legal audit and legislative-gap analysis services for the Land Transport Regulatory Commission.
- The notice states publication/availability from 28 October 2026, final submission deadline 12 November 2026 at 12:30, and bid opening at 13:00. It explicitly directs applicants to the Commission website or JONEPS.
- This proves LTRC publishes direct tender documents and cross-posts through JONEPS. The example is expired. The direct PDF is an announcement/document, not a demonstrated complete listing feed.
- Adapter decision: retain LTRC as a buyer and direct-document source lead; deduplicate against JONEPS using exact buyer + tender reference 3/2026; do not count the PDF and JONEPS copy as two tenders.
- Evidence: official LTRC PDF surfaced 20 December 2026.

### Government Tenders Department (GTD) — central transport infrastructure notice and beneficiary distinction
- Official GTD PDF example: https://www.gtd.gov.jo/ebv4.0/root_storage/ar/eb_tenders/e19bcd17-a400-4de3-951a-5dada3e87f97.pdf
- Central tender 2026/93 concerns construction of a new departure and arrival center in Zarqa Governorate. The notice identifies the Land Transport Regulatory Commission as the beneficiary and JONEPS invitation reference 2026003999-00.
- The issuer/procuring body is GTD, while LTRC is the beneficiary. Preserve these roles separately; do not attribute the tender as a direct LTRC-issued invitation.
- The notice's publication/availability began in October 2026 and is historical by this research date unless an official extension is found.
- Evidence: official GTD notice PDF surfaced 20 December 2026.

### Civil Aviation Regulatory Commission (CARC) — direct tender evidence
- Official CARC tender notice page: https://www.carc.gov.jo/en/node/1507
- The official page contains procurement instructions for CARC's Supplies and Procurement Directorate, including document collection, fees, bid submission and guarantees. This is direct evidence of an official CARC procurement notice route.
- A separate current JONEPS result identifies CARC as buyer for tender 2026004658-01, maintenance and insulation works for the Queen Alia International Airport air traffic control tower; its listed deadline was 13 December 2026, now passed.
- Adapter decision: use the official CARC notice route when a canonical current listing is resolved, and use JONEPS as a central discovery/notice source meanwhile. Deduplicate exact references.
- Evidence: official CARC page and JONEPS result surfaced 20 December 2026.

### Greater Amman Municipality — international smart mobility tender
- Official international tenders page: https://www.gamtenders.gov.jo/internationaltenders.aspx
- The page labels a tender for supply, installation and operation of smart cameras and a traffic-management/monitoring platform as current, with tender date 7 December 2026 and listed tender number 1/1/2027. The page states that documents displayed online are for viewing and that bidders must obtain the official copy from the Tenders Directorate.
- This is a current candidate at the snapshot date, but the page's stated date and tender number should be captured exactly as separate fields; do not infer an opening deadline from the tender date. Verify the detailed notice and document-access terms before displaying a submission deadline.
- Adapter decision: this is a distinct official international-tender listing, separate from GAM local tenders. Preserve tender class (international), reference, issue date, official document acquisition requirement and detail page.
- Evidence: official GAM tender portal surfaced 20 December 2026.

### Telecommunications Regulatory Commission (TRC) — regulator, tender feed not verified
- Official commission profile: https://www.trc.gov.jo/EN/Pages/About_the_Commission
- The official profile confirms TRC's regulatory role over telecommunications, ICT and postal services. This is not evidence of a procurement feed.
- This pass did not resolve a canonical official tenders listing. Keep TRC as an agency/source discovery lead only; do not activate a tender crawler from the institutional profile.
- Evidence: official TRC profile surfaced 20 December 2026.

### Energy and Minerals Regulatory Commission (EMRC) — regulator, tender feed not verified
- Official electricity-sector profile: https://www.emrc.gov.jo/EN/Pages/Electricity_Sector
- The official page describes electricity-sector regulation, generation, transmission and distribution responsibilities. It does not establish a tender notice listing.
- Keep EMRC distinct from the Ministry of Energy and Mineral Resources and from electricity utilities such as NEPCO and distribution companies. No standalone EMRC tender feed was verified in this pass.
- Evidence: official EMRC sector page surfaced 20 December 2026.

### Adapter and lifecycle decisions
- Verified direct listing candidate: Ministry of Transport.
- Verified official direct-document routes / notices: LTRC and CARC; their complete listing endpoints still require mapping.
- Verified central issuer/beneficiary distinction: GTD-issued central tender with LTRC as beneficiary.
- Verified separate current international listing candidate: Greater Amman Municipality.
- Not verified as tender feeds: TRC and EMRC official profiles.
- Do not infer tender availability from regulator mandates or institutional homepages. Deduplicate direct and JONEPS cross-posts by buyer + exact tender reference, preserve the original source URLs, and classify international tenders separately.
- Research only: no source adapter, polling schedule, production activation, merge, or deployment was performed.


## Jordan municipalities and public procurement portal refresh — 20 December 2026

### Greater Amman Municipality (GAM) — confirmed live local and international listings
- Official portal: https://www.gamtenders.gov.jo/
- Local tender list: https://www.gamtenders.gov.jo/adlocaltenders.aspx
- International tender list: https://www.gamtenders.gov.jo/internationaltenders.aspx
- Official portal explicitly warns that online documents are for viewing; bidders must obtain the official tender copy from the Tenders Directorate even where the copy is free. This is an important document-access condition to preserve in each notice.
- The local listing snapshot includes tender 2/1/2027 for supply and implementation of central smart-camera infrastructure, alongside local tenders 1337/2/2026 (server-room air conditioners), 1338/2/2026 (Hashemite Square large display), 1339/2/2026 (yellow corn), and 1335/2/2026 (street/park median lighting infrastructure).
- The local current-list page also shows several notices with last date for purchasing documents of 20 December 2026. That date is not necessarily the bid-submission deadline; store it under the correct field and do not substitute it for the submission deadline.
- International list includes smart-camera/traffic-management notice 1/1/2027 dated 7 December 2026, and older notices. The list's “current” label must be checked against detail pages and later lifecycle notices.
- Separate official pages expose bid-opening results and referred/awarded tenders. Ingest these as lifecycle events, not as new open tenders:
  - Opened bids: https://www.gamtenders.gov.jo/adopenlocentenders.aspx
  - Referred tenders: https://www.gamtenders.gov.jo/adlocalreferral.aspx
- Adapter decision: GAM is a high-confidence direct source with separate local, international, opening-result and referral streams. Preserve exact tender number, title, notice type, date fields, guarantee, document fee, official-copy requirement, detail link and attachments.
- Evidence: official GAM portal pages surfaced 20 December 2026.

### Greater Irbid Municipality — official RFP evidence, listing route still to map
- Official municipal domain: https://www.irbid.gov.jo/
- Official RFP document hosted by the Jordan Chamber of Commerce: https://www.jocc.org.jo/Docs/NIM.pdf
- The PDF identifies Greater Irbid Municipality as the contracting authority for a New Irbid Market opportunity and directs interested parties to obtain the official RFP from the municipality's Investment and Real Estate Directorate. It states a submission deadline of 6 December 2026, now past.
- The document is a PPP/investment-style RFP and expressly says the announcement is not a commitment to proceed to final tendering. Classify as a project/RFP opportunity, not a standard supply tender.
- Since the document is hosted by a chamber rather than the municipality's own domain, preserve the municipal issuer identity but mark the file host as an external distributor; continue locating the canonical municipal notice/list page.
- Evidence: RFP PDF surfaced 20 December 2026.

### JONEPS — current municipal buyer discovery and lifecycle handling
- Official invitations list: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- Current result snapshot includes municipalities such as Al-Basaliya, Hosha and Al-Husseiniya, with procurement references, publication dates, buyer names, categories, deadlines and status labels. The snapshot also shows expired and cancelled notices.
- Example: Al-Basaliya Municipality works tender 2026005164-00 was published 9 December 2026 with a displayed closing date of 17 December 2026; expired at the research date.
- Example: Hosha Municipality computer procurement 2026005147-00 was published 9 December 2026 with displayed closing date 15 December 2026; expired at the research date.
- Example: Al-Husseiniya Municipality roads tender 2026004623-00 is explicitly marked cancelled despite a displayed deadline of 17 November 2026. Cancellation must override the apparent date/status.
- JONEPS is a discovery source for municipal buyers without proven standalone portals. Do not invent municipal websites or treat a buyer's appearance in JONEPS as proof of a direct feed.
- Evidence: official JONEPS invitation list and search results surfaced 20 December 2026.

### Municipal source inventory rules
- Keep municipality legal identities separate from governorate directorates of central ministries, municipal investment/PPP opportunities, and national government procurement.
- A municipal portal can publish local tenders, international tenders, bid-opening minutes, referral/award results, auctions, and investment RFPs. These are separate event/opportunity classes.
- Distinguish “last date to purchase tender documents” from “last date to submit bids”; never map one into the other.
- Where a portal says documents are view-only and official copies must be obtained directly, preserve that restriction and do not imply the downloadable preview is the bid package.
- Research only: no adapter, polling schedule, production activation, merge, or deployment was performed.


## Jordan municipal source refresh — Salt and Rihab evidence — 20 December 2026

### Greater Salt Municipality — official bids page with mixed notice types
- Official bids page: https://www.salt.gov.jo/ar/bids
- The municipal page is an official notice feed but mixes procurement tenders with planning/regulatory announcements, auctions, investment notices, and other municipal publications. Classification is required before ingestion.
- The page snapshot includes a stormwater drainage tender for Salt and its areas, reference 48/2026, alongside tender notices 2026/12 and 2026/13. It also includes investment/lease announcements and planning notices; these must not be mislabeled as ordinary procurement tenders.
- Adapter decision: credible official municipal discovery/listing endpoint. For each notice, open the attached/detail document and extract the exact buyer, procurement type, reference, issue date, document-sale deadline, bid-submission deadline, and attachments. If the page does not expose a field, leave it unknown rather than infer it.
- Evidence: official Greater Salt Municipality bids page surfaced 20 December 2026.

### New Rihab Municipality — current JONEPS buyer record
- Official JONEPS invitations list: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=EP03000000&noneMn=Y
- JONEPS lists tender 13/2026, “تنفيذ قاعة متعددة الاغراض بلدة عين / بلدية رحاب / للمرة الثانية”, buyer New Rihab Municipality, procurement reference 2026005156-00, published 9 December 2026, with a displayed bid deadline of 30 December 2026.
- This is a current candidate at the 20 December 2026 snapshot. Recheck the detail page and any later addendum/cancellation before presenting it as open.
- This confirms a municipality-specific buyer and tender record in the central platform, not a separate municipal website or standalone feed.
- Evidence: official JONEPS listing surfaced 20 December 2026.

### Third-party municipal directories — discovery only
- A third-party procurement portal directory surfaced additional leads for Social Security Corporation, Ministry of Digital Economy and Entrepreneurship, Defence Procurement Directorate, Yarmouk Water, Jordanian mining companies, Customs, and municipalities.
- Treat those directory entries and indexed notice counts as leads only. They are not official evidence that a listed source has a complete, public, legally reusable, or currently functioning tender feed.
- Before adding any such source to the production inventory, independently verify the official issuer domain, canonical listing/detail URLs, notice documents, current lifecycle, and applicable website/API terms.
- No third-party indexed notice, source count, “open” badge, or portal description is to be copied as a verified official fact without primary-source confirmation.

### Municipal coverage and data-quality rules
- Greater Amman Municipality: verified separate local and international listing pages plus opening/referral result routes (documented above).
- Greater Salt Municipality: verified official bids/announcements page; mixed content requires classification.
- Greater Irbid Municipality: verified one municipal RFP document distributed via an external chamber site; canonical municipal listing route remains pending.
- Other municipalities: use JONEPS as central discovery where official buyer records are present; do not assume an independent portal exists.
- Distinguish municipality from similarly named central-government governorate directorates, and distinguish tender invitations from auctions, land/property leases, planning notices, investment/PPP RFPs, opening minutes, referrals and awards.
- Research only: no source adapter, polling schedule, production activation, merge, or deployment was performed.


## Jordan customs, Social Security and central procurement verification — 20 December 2026

### Jordan Customs Department — official direct tender announcements and JONEPS adoption
- Official tender announcement: https://www.customs.gov.jo/Ar/NewsDetails/إعلان_طرح_عطاءات
- The official announcement states that the Customs Department is inviting bids for rehabilitation of part of the escort section wall in Ma'an and re-tendering maintenance of its electric generators.
- Official procurement-system announcement: https://www.customs.gov.jo/Ar/NewsDetails/الجمارك_تعلن_عن_استخدام_نظام_الشراء_الإلكتروني__JONEPS__في_عمليات_الشراء_والخدمات
- Customs explicitly announced use of JONEPS for purchasing and services. This supports using JONEPS as the main current electronic procurement route, while the Customs news page is a supplementary direct announcement/discovery stream.
- A JONEPS expression-of-interest result includes a 2026 procurement for purchasing and supplying equipment for Customs, reference 2026001403-02, but lists Ministry of Digital Economy and Entrepreneurship as the purchasing entity. Preserve the buyer exactly as displayed; Customs may be the requesting/beneficiary department. Do not silently reattribute it.
- Adapter decision: monitor JONEPS for current Customs procurements and the official Customs news announcements for direct notices, then deduplicate using the exact reference and distinguish buyer/requesting entity/beneficiary.
- Evidence: official Customs pages and official JONEPS expression-of-interest listing surfaced 20 December 2026.

### Social Security Corporation (SSC) — standalone tender listing not verified
- Official corporation domain: https://www.ssc.gov.jo/
- This research pass did not establish a canonical public tender-listing page on the corporation's official site. Do not claim a dedicated live tender feed based on third-party directory entries or the corporation homepage.
- Treat SSC as an agency/buyer discovery lead. Search JONEPS buyer records and official SSC announcements for specific procurement notices; only promote to a direct source after locating a canonical official list/detail endpoint.
- Status: official institution verified; standalone public tender endpoint pending.

### Ministry of Digital Economy and Entrepreneurship — JONEPS buyer and requesting-entity distinctions
- Official JONEPS expression-of-interest list: https://www.joneps.gov.jo/ep/invt/selectListEOIAL.do?menuId=EP03000000&subMenuId=EP03020410&upperMenuId=EP03020000
- The official listing exposes invitation reference, title, purchasing entity, procurement type, publication date, and submission deadline.
- Snapshot examples include an AI-supported digital-government service quality-monitoring agent (reference 2026004663-01, published 22 November 2026) and Customs equipment procurement (reference 2026001403-02, published 6 May 2026) with Ministry of Digital Economy and Entrepreneurship shown as the purchasing entity.
- Treat the first as an expression-of-interest/technology-services opportunity, not a conventional goods tender. For the second, retain the Ministry as purchasing entity and Customs as the named requesting/beneficiary body only if the notice detail confirms it.
- Adapter decision: JONEPS is the verified listing source; a separate ministry tender portal was not established in this pass.

### Central procurement lifecycle clarification
- Official GPD page states its general tender information is previous/archived and directs users to JONEPS for current tender information: https://www.gpd.gov.jo/Default/Ar
- Keep JONEPS invitations, expressions of interest, prequalification, bid openings, referrals/awards, plans and archived notices as distinct event types.
- Do not use a third-party tender directory as evidence of an official standalone SSC source or to overwrite the buyer named by JONEPS.
- Research only: no adapter, polling schedule, production activation, merge, or deployment was performed.


## Jordan state-linked companies and SME procurement access — 20 December 2026

### Jordan Phosphate Mines Company (JPMC) — verified direct tender portal
- Official current tenders page: https://www.jpmc.com.jo/ar/tender
- The page separates current tenders from expired tenders and displays tender reference, title, start date and closing date.
- Snapshot examples include T2026/51 SH (phosphogypsum-to-sulfuric-acid BOOT investment opportunity; extended notice shown with dates 13–28 December 2026) and T2026/55 SH (open-pit mining and phosphate beneficiation plant BOOT opportunity; closing 31 January 2027).
- Classification: company procurement invitation / investment concession / BOOT opportunity as stated by each notice. Do not flatten all records into ordinary goods-and-services tenders.
- Adapter decision: strong candidate for a dedicated official-company source, preserving the page's current/expired distinction and opening each detail page for authoritative attachments and amendments.

### Arab Potash Company (APC) — verified active tenders portal
- Official active tenders page: https://www.arabpotash.com/EN/Modules/Tenders
- Page exposes IFB number, description, purchase date, closing date, copy price, bid bond and vendor qualifications, plus a separate awarded-tenders route and pagination.
- Snapshot examples include IFB 202604166/EB (digital-twin consultancy; closing 10 January 2027), IFB 202604128/ZM (600 radial tubeless tires; closing 10 January 2027), and IFB 202603994/NA (package substations; closing 27 December 2026).
- Important bidder-access metadata: notices show document-copy fees, bid bonds and qualification conditions. Capture these fields accurately; do not imply that every notice or attachment is free/publicly downloadable.
- Adapter decision: strong candidate for a dedicated official-company source. Preserve IFB exactly, dates, copy price, bond, qualification and award status.

### Social Security Corporation (SSC) — third-party feed is not accepted as official evidence
- A commercial aggregator claims a large SSC tender feed, but this pass did not verify the claimed notices or a canonical tender listing on the SSC official domain.
- Do not ingest the aggregator's claimed tender IDs, titles, deadlines or counts as official records. Treat it only as a discovery lead until every item is matched to JONEPS or an SSC-hosted notice.
- Petra's 19 July 2026 report about SSC requesting service-contract and procurement-tender copies from contracting entities is regulatory/compliance context, not an SSC invitation to bid: https://petra.gov.jo/utf-8/index.php/en/news/ssc-seeks-service-contracts-to-verify-compliance-with-social-security-law
- Status: direct SSC tender feed remains unverified.

### SMEHub / JEDCO — procurement participation support, not a tender source
- Petra reported launch of SMEHub by Jordan Enterprise Development Corporation on 15 December 2026, in partnership with the Ministry of Industry, Trade and Supply and with GPD/GTD cooperation: https://petra.gov.jo/ourwebftp/index.php/en/news/jedco-launches-smehub-to-expand-business-access-to-government-contracts
- Treat SMEHub as a business-support/classification/financing and government-contract access service, not as an issuer's tender notice feed. A separate verified tender listing endpoint was not established in this pass.
- This may later be a useful user-facing resource for SME onboarding, but should not be mixed into the tender ingestion pipeline unless it publishes canonical procurement opportunities.

### Source governance update
- Prioritize verified official direct company portals (JPMC, APC) alongside JONEPS; keep buyer identity and original reference intact.
- Distinguish ordinary tenders, investment opportunities, BOOT/PPP concessions, awarded notices and expired notices as separate types/states.
- Research only: no production adapter, polling schedule, source activation, merge or deployment was performed.


## Jordan electricity and water utility procurement portals — 20 December 2026

### National Electric Power Company (NEPCO) — verified official live tender page
- Official Arabic listing: https://nepco.com.jo/tenders.aspx
- Official English listing: https://www.nepco.com.jo/en/Tenders.aspx
- The official page exposes tender number, title/description, first/re-tender indication, closing date, document price and a detail link. It also links to closed tenders and the 2026 procurement plan.
- Snapshot examples: 88/2026 general safety materials, closing 28 December 2026, document price JOD 50, JONEPS reference 2026005116; 86/2026 transformer-oil testing devices, closing 31 January 2027, JOD 50; 84/2026 engineering and modification works on overhead transmission-line routes, closing 13 January 2027, JOD 1,080; 82/2026 power converters, closing 31 January 2027, JOD 125.
- Some NEPCO notices explicitly state that the procurement is through JONEPS and provide the JONEPS reference, while other notices have their own details. Store the NEPCO tender number and JONEPS reference as separate identifiers; do not duplicate them as unrelated opportunities.
- The listing also showed 87/2026 and 72/2026 closing 20 December 2026. Treat them as deadline-day records and recheck the official detail/JONEPS status before presenting as open.
- Adapter decision: strong dedicated official source; parse list and detail pages, preserve document cost, closing date, tender number, JONEPS reference, and closed/current status.

### Jordan Electric Power Company (JEPCO) — verified official current-tenders route, but stale snapshot
- Official current tenders page: https://www.jepco.com.jo/ar/Home/عرض-المناقصات-الحالية
- Official tender invitation route: https://www.jepco.com.jo/ar/Home/Tender-Invitation
- The official current page provides tender number, description, non-refundable document price and delivery deadline; it also provides links to specifications and previous tenders.
- Search snapshot showed 2026 items 42/2026, 72/2026, 73/2026 and 74/2026 with deadlines in November 2026. These are already past as of 20 December 2026; do not surface them as open without a fresh page/detail check.
- Older invitation pages show amendments and clarifications posted on the same tender route. Capture each amendment as a dated event and retain the original tender record.
- Adapter decision: official endpoint verified; freshness/pagination and archive behavior need testing before enabling alerts. Treat dates in stale cached pages as requiring detail-page revalidation.

### Yarmouk Water Company (YWC) — official-hosted notice PDF verified; canonical list still pending
- Official-hosted notice: https://yw.com.jo/ImageUpload/Invitation%20for%20Bid.pdf
- Notice contract YWC-FARA-IV-2.3.1/2026 concerns supply of HDPE pipes and states a JOD 200 non-refundable document fee, 3% bid security, US Government geographic-code eligibility, and a bid submission deadline of 7 December 2026.
- The stated deadline has passed as of 20 December 2026. This is a verified official notice, but it must be classified expired unless a later extension/re-tender is found.
- The PDF establishes the official document host and procurement contact, but this pass did not verify a stable public index of all current YWC notices. Do not infer a complete feed from a third-party aggregator.
- Adapter decision: retain direct official PDF notices discovered via the official site/JONEPS and seek a canonical listing route; do not build a full-feed scraper yet.

### Miyahuna (Jordan Water Company) — official portal route not yet independently confirmed
- The company's official domain is miyahuna.com.jo, but this pass did not confirm a stable public tender-listing endpoint or current official detail page.
- Third-party listings and newspaper-hosted tender advertisements may be used only as discovery leads. Do not ingest their aggregated live counts, status labels or IDs as verified company feed data without matching the original notice on Miyahuna's own domain or JONEPS.
- Status: official company identified; direct tender-list endpoint pending.

### Electricity Distribution Company (EDCO) and other distribution utilities — no tender feed verified in this pass
- EDCO official domain: https://www.edco.jo/
- This pass found official corporate/annual-report material but did not establish a canonical public tender listing. Do not infer a tender feed from the company's existence or from third-party portal directories.
- Status: source discovery pending; search official domain and JONEPS buyer records before onboarding.

### Water-sector PPP opportunity — distinguish from ordinary utility tenders
- Ministry of Investment/PPPU official archived notice for the Non-Revenue Water Reduction Project (performance-based contract) identifies cooperation with Water Authority of Jordan and Miyahuna and describes a two-stage RFQ/RFP process: https://www.moin.gov.jo/En/ArchivedTendersDetails/Water
- The qualification deadline shown in that notice is 23 April 2026 and is past. Classify as PPP/performance-based procurement and archived/expired, not as a current open tender.
- Preserve the Ministry of Investment/PPPU as the issuing procurement authority and WAJ/Miyahuna as cooperating entities; do not reassign issuer to the utility.

### Utility source integration rules
- Treat NEPCO as the strongest new dedicated official source in this pass; JEPCO is a verified but stale listing requiring freshness checks; YWC has an official notice but no complete index verified.
- Deduplicate utility notices cross-posted on JONEPS by matching issuer/buyer plus exact tender reference; keep both portal URLs and their separate IDs.
- Separate document-sale deadline from bid-submission deadline, and retain document price, bid security, eligibility/geographic code, delivery method, and amendment history.
- Research only: no production adapter, polling schedule, source activation, merge or deployment was performed.


## Jordan transport, ports, aviation and railway source refresh — 20 December 2026

### Aqaba Development Corporation (ADC) — official procurement portal
- Official procurement index: https://www.adc.jo/procurement-tenders?page=1
- The portal is a first-party source for ADC procurement notices and includes tender detail pages. It mixes invitations with bid-opening/financial-result announcements and other procurement lifecycle notices; classify by notice type rather than treating every listing as a live invitation.
- Tender 100/A/2026, “Execution of the Access Road Works Leading to the New Aqaba Port for Marine Services”, official detail: https://adc.jo/procurement-tenders/tender-no-100a2026. Published 22 Nov 2026; stated submission deadline 21 Dec 2026 at noon Jordan time. Snapshot as of 20 Dec 2026: deadline is upcoming, but the page's earlier document-purchase and site-visit windows have passed; do not infer eligibility or document availability. Recheck for amendments/cancellation before displaying as open.
- Tender 90/A/2026, New Oil Terminal marine works, official detail: https://adc.jo/procurement-tenders/tender-no-90a2026. Official page shows deadline 16 Dec 2026, although its status label still says “Open for Bidding” in the captured page. As of 20 Dec 2026 the displayed deadline has passed; treat the lifecycle as deadline-passed / status-conflict pending an official amendment or result, not as open.
- ADC index and individual pages should be monitored for amendments, extensions, opening results, awards and cancellations. The page snapshot also includes closed notices and results, confirming lifecycle mixing.

### Jordan Hejaz Railway Corporation — official tender archive
- Official tender archive: https://jhr.gov.jo/tenders-archive
- The page lists tender number, title and date range. Example: tender 8/2026 for maintenance of the engineers' building / Amman station, listed 18–25 Nov 2026; expired by the 20 Dec snapshot.
- Other 2026 records include locomotive spare parts, legal services, cleaning, investment/BOT, bridge works, and electrical/network lighting. Preserve the distinction between procurement invitations, investment/BOT opportunities and service requests; archive records must not be presented as open.
- No evidence in this pass of a live railway tender as of 20 Dec 2026.

### Aqaba Airports Company — King Hussein International Airport
- Official company profile: https://aac.jo/Page/about-us identifies Aqaba Airports Company as a wholly owned subsidiary of ADC responsible for management, operation and development of King Hussein International Airport.
- Official contact page: https://aac.jo/Page/contact-us lists a “Tenders” quick link, but a stable public tender listing/detail endpoint was not verified in this pass. Keep as a candidate source requiring endpoint validation; do not scrape the contact page as a tender feed.
- A third-party listing reported a CIP lounge management/investment opportunity with deadline 6 Jan 2027, but the underlying first-party notice was not verified in this pass. Discovery lead only; do not ingest as an official tender record until the original AAC/ADC notice is located.

### Civil Aviation Regulatory Commission (CARC) — current/archive separation
- Official tender landing page: https://carc.gov.jo/index.php/en/tenders exposes separate “Current Tenders” and “Tenders archived” sections.
- JONEPS search result for tender 2026004658-01, maintenance and waterproofing of the Queen Alia International Airport air traffic control tower roof, identifies CARC as the purchasing entity and shows a submission deadline of 13 Dec 2026. It is past as of this snapshot; preserve the JONEPS buyer identity and do not classify it as open.
- The CARC landing page itself was crawled from an older snapshot; verify live contents and detail links before relying on it for automated current status.

### Source governance / ingestion notes
- Keep ADC, Aqaba Airports Company, CARC and Jordan Hejaz Railway Corporation as distinct issuers/buyers; do not collapse airport owner/operator, regulator, infrastructure developer and railway corporation.
- For every record retain issuer/buyer, exact tender reference, original title, original URL, published date, document-purchase window, site-visit window, clarification deadline, bid-submission deadline, amendments, opening/result/award/cancellation notices and attachment metadata as separate fields.
- A portal badge such as “Open for Bidding” must not override a passed deadline or contradictory latest evidence. On conflict, flag for review and preserve both source status and derived lifecycle status.
- Third-party tender aggregators are discovery leads only and are not authoritative sources for production ingestion.
- Research only: no source was activated in production, no code deployment or branch merge was performed.


## Jordan procurement platform and SME access refresh — 20 December 2026

### JONEPS — current central invitation list recheck
- Official invitation search: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- The public search exposes fields for tender reference, title, purchasing entity, tender type, publication date, bid-submission deadline, lifecycle stage, funding source and procurement method. It also exposes buyer and requesting-entity fields separately; preserve both.
- Snapshot returned 776 results across 78 pages. Treat this as a dated page snapshot, not a stable API, complete national count, or guarantee of all public procurement outside JONEPS.
- Example records on the captured page include New Rihab Municipality tender 2026005156-00, reference 13/2026, deadline 30 Dec 2026; Jordan University tender 2026005120-00, medical equipment for the Anesthesia and Recovery Department, deadline 4 Jan 2027; and Government Procurement Department tender 2026005146-00 for cardiac/electrophysiology supplies for Prince Hamzah Hospital, deadline 3 Jan 2027. These examples are time-sensitive and must be rechecked against the live notice and any amendments before display.
- The page also shows cancelled records and stages such as inquiry, submission, preliminary award and final award. Store lifecycle transitions rather than flattening every record into “open”.

### Greater Amman Municipality — newly observed 2027-numbered notices
- Official local and international tender portal: https://www.gamtenders.gov.jo/
- The captured portal lists local tender 2/1/2027 for central surveillance-camera infrastructure and international tender 1/1/2027 for smart cameras / traffic management. The index provides tender identifiers and publication dates but the captured snippet does not establish bid-submission deadlines; do not infer that they are still open without opening the full official notice.
- The portal explicitly warns that posted documents are for viewing and bidders must obtain the official tender copy from the Tender Directorate, even when the online copy is free. Preserve this participation caveat on the source record.

### Jordan Enterprise Development Corporation (JEDCO) / SMEHub — procurement opportunity discovery, not a tender issuer
- JEDCO official announcement: https://jedco.gov.jo/En/NewsDetails/JEDCO_launches_the_National_Portal_for_SMEs_in_Jordan
- SMEHub official platform: https://www.smehub.jo/
- Petra news agency reported on 15 Dec 2026 that SMEHub was launched by JEDCO in partnership with the Ministry of Industry, Trade and Supply, with cooperation from the Government Procurement Department and Government Tenders Department. It is intended to improve SME access to government contracts, support services, financing and business-development opportunities.
- Classification: SMEHub is a business-support / opportunity-discovery and access platform, not itself a primary tender notice feed. Do not ingest its service listings or SME support programmes as procurement invitations. Use it as contextual information and a possible bidder-support link; retain JONEPS, GTD and the actual buying entity as the authoritative tender sources.
- The JEDCO announcement describes SME support services, provider information and account-based matching. The 15 Dec 2026 Petra report adds public-procurement access and coordination context. Verify any specific procurement notice at the issuing buyer's official portal.

### Third-party source directory — leads only
- A third-party directory claims to monitor many Jordanian procurement portals and displays indexed-notice counts by portal. These counts are not official government statistics and are not adopted as project coverage metrics.
- Use directories only to discover candidate official domains. Verify each candidate directly at the government entity, public corporation, utility or recognized procurement platform before adding it to the authoritative source inventory.

### Ingestion policy reaffirmed
- JONEPS is a central source for its covered public procurement, but it is not proof that every public corporation, utility, donor-funded procurement or independent authority publishes all notices there.
- Keep source type explicit: primary tender portal, official issuer announcement, archive/results portal, bidder-support platform, or third-party discovery directory.
- Never convert a portal's index date into a submission deadline. Extract deadline only from the official notice/detail page or its latest official amendment.
- No source was activated in production; this update is research documentation only.


## Jordan defense procurement and central procurement workflow verification — 20 December 2026

### Jordan Armed Forces — Defense Procurement Directorate (JAF-DOP)
- Official tender portal: https://jafdop.jaf.mil.jo/Home/Bidding
- Official directorate homepage: https://jafdop.jaf.mil.jo/
- Official Armed Forces announcement of the electronic procurement pilot: https://www.jaf.mil.jo/NewsView.aspx?NewsId=62102
- Official Armed Forces announcement on the first phase of the Jordan Armed Forces Military E-Procurement System (JAF-MEPS): https://www.jaf.mil.jo/NewsViewEn.aspx?NewsId=62156
- The Armed Forces announced on 8 June 2026 that the Defense Procurement Directorate had launched an electronic tender-purchase pilot on its own subdomain, and described suppliers viewing available tenders and downloading/purchasing tender documents there. The Armed Forces separately announced the first phase of JAF-MEPS on 23 June 2026.
- Captured official tender list at https://jafdop.jaf.mil.jo/Home/Bidding displayed:
  - Tender 1270 — sale of iron boxes and copper metal waste.
  - Tender 1269 — sale of electronic waste / electrical devices.
  - Tender 1265 — re-announcement of tender for network materials.
- Important classification: this is a separate defense procurement channel, not assumed to be covered fully by JONEPS. Its list includes disposals/sales of surplus or waste as well as purchasing tenders. Classify “sale/disposal” separately from procurement invitations. Some tender documents require electronic payment to purchase; public listing does not mean free access to full documents.
- The Armed Forces described the online service as a pilot and subject to technical updates in its June announcement. Record the source's pilot status and recheck portal operation before any production integration.

### JONEPS — notice families and annual plans
- Official invitation list: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- Official prequalification invitations: https://www.joneps.gov.jo/ep/invt/selectListPQAL.do?menuId=EP03000000
- The JONEPS navigation separately exposes annual procurement plans, prequalification invitations, tender invitations, and requests for expressions of interest. These are different notice families and must not be merged into one tender feed.
- JONEPS public invitation search includes tender reference, title, purchasing entity, tender type, publication date, submission deadline, status, procurement method, funding source, requesting entity and stage. Preserve buyer and requesting entity separately.
- Current page snapshot returned 776 results across 78 pages. This is a dated snapshot of the visible invitation list, not an official total of all procurement opportunities in Jordan and not a stable API guarantee.
- Example on the snapshot: Social Security Corporation process-reengineering competition 25/eGovt/2026 is listed on the Ministry of Digital Economy and Entrepreneurship's official tender detail page, with the page explicitly directing participation through JONEPS. It is marked “Bids Evaluation”; its 22 July 2026 submission date has passed. This supports classifying SSC as the beneficiary/client for this particular procurement while MoDEE is the purchasing entity shown on the detail page; do not invent a separate SSC tender feed from this example.

### Source governance update
- Defense Procurement Directorate is a distinct official source and should be inventoried separately from JONEPS, GTD and GPD.
- Do not rely on third-party claims that the Social Security Corporation has a large independent “live tender feed” unless a matching SSC-hosted notice or official procurement portal record can be verified. The MoDEE page above is an official buyer-side record for one SSC-related competition, routed to JONEPS.
- JONEPS annual plans, prequalification, EOI, invitations, opening results, preliminary/final awards and cancellations should be stored as separate record types.
- No source activated in production; research documentation only. No merge or deployment.


## Jordan source audit — central procurement, municipal and donor channels — 20 December 2026

### Government Procurement Department (GPD) — current vs archived records
- Official Arabic home: https://gpd.gov.jo/Default/Ar
- Official English home: https://www.gpd.gov.jo/Default/EN/
- The department's own pages explicitly state that the bids information on its legacy tender pages represents previous/archived bids and direct users to JONEPS for current bids.
- The site separately exposes medicines tenders, supplies tenders, bid-opening minutes, live broadcasts, referrals, archived tenders, annual purchase plans and purchase-complaint review decisions. These are useful lifecycle/history and procurement-governance sources, not a substitute for the current JONEPS invitation feed.
- GPD describes its remit as centralized medicines and medical supplies for the public health sector, including the Ministry of Health, Royal Medical Services and university hospitals. Preserve the distinction between central purchasing entity and beneficiary institution.
- This official clarification is stronger evidence than third-party directory claims that GPD's legacy pages are a current live tender portal.

### JONEPS — live central public invitation page
- Official public list: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- The captured list exposes reference, title, buyer, tender type, publication date, deadline, status stages and paging. Current snapshot: 776 results / 78 pages; this is only a dated view of this particular list.
- Example rows in the 20 Dec snapshot include New Rihab Municipality 13/2026 (deadline 30 Dec 2026), University of Jordan medical equipment 2026005120-00 (deadline 4 Jan 2027), and GPD cardiac/electrophysiology supplies for Prince Hamzah Hospital 2026005146-00 (deadline 3 Jan 2027).
- The same list includes cancelled records and already-passed deadlines. A status label alone is not enough; derive lifecycle from deadline plus later amendments, cancellation, opening and award evidence.
- Official homepage also links annual procurement plans and the Open Contracting Data Standard (OCDS) page. Treat these as separate structured datasets / notice families; do not assume a public link automatically means a supported API or permission for bulk reuse.

### Ministry of Local Administration (MoLA) — municipal source discovery
- Official ministry site: https://www.mola.gov.jo/
- Third-party directory pages list MoLA as a portal for municipal tenders, but this pass did not verify a stable official MoLA-hosted consolidated tender index or a usable municipal tender detail feed.
- Therefore MoLA remains a candidate discovery/coordination source only. For actual tender records, prefer each municipality's own official page or its exact JONEPS buyer record. Do not import the third-party directory's claimed counts as official data.
- Municipality-level sources already separately verified in this research file include Greater Amman, Greater Salt, Ma'an, Madaba announcements/works section, Irbid, and JONEPS buyer records for other municipalities; keep them distinct and do not infer all municipalities share one portal.

### UNGM — Jordan-related donor and UN procurement
- Official United Nations Global Marketplace public notices: https://www.ungm.org/Public/Notice
- UNGM is an official UN procurement notice platform and a valid discovery source for notices issued by UN organizations. Search/filter by country Jordan and issuing UN organization; retain the actual UN agency as issuer and UNGM as the publication platform.
- Do not classify UNGM as a Jordanian government tender portal. UNDP, UNOPS, UNICEF, UNHCR, WFP and other organizations are separate issuers; donor-funded work published by them is not automatically a Government of Jordan procurement.
- A Jordan-specific notice should be included only when its notice detail confirms Jordan as the delivery/location country or a Jordan-based procurement, not merely because a supplier or project mentions Jordan.

### Source governance conclusions
- Current central public invitations: JONEPS.
- Legacy GPD medicine/supplies pages: archive, opening, referral and governance records; current bids are routed to JONEPS.
- Independent official channels: JAF-DOP, ADC, company/utility and entity-specific portals where independently verified.
- International/UN procurement: UNGM, categorized separately from national government procurement.
- Municipal coverage: entity-by-entity verification; MoLA third-party directory counts are not authoritative.
- No source activated in production. This is a research update only; no merge or deployment.


## Jordan Royal Medical Services, Water Authority and Social Security verification — 20 December 2026

### Royal Medical Services (RMS) — official website tender feed
- Official RMS site: https://jorms.jaf.mil.jo/Website/
- The official homepage has a Posts section with a dedicated “Tenders” category and a rendered tender table with ID, tender name and detail action. In the captured page the table displayed ID 2006 for “Autopsy table with built in aspirator” and “Surgical light, ceiling mounted, single head”.
- This confirms an official RMS-hosted tender announcement surface distinct from the general JAF-DOP portal. The visible table is dynamically rendered and the current snapshot exposes only a limited row; pagination, stable detail URLs, attachments, and a complete feed endpoint remain to be tested before production ingestion.
- Keep RMS as a distinct source candidate and compare its notice IDs/references with JONEPS and JAF-DOP to avoid duplicates. Do not use third-party RMS tender directories as authoritative records.

### Royal Medical Services — UN procurement is separate
- UNGM notice ITB/2025/57065 was issued by UNOPS for supply of medical equipment for RMS hospitals in Jordan, published 16 Apr 2025 with deadline 27 May 2025; it is expired and is a UNOPS procurement, not an RMS-issued government tender.
- UNGM contract award RFQ/2026/62487 records UNOPS supply of medical equipment to RMS, award date 23 Jul 2026, value USD 134,000. This is an award record, not a current invitation.
- Store the actual issuer (UNOPS), beneficiary (RMS), platform (UNGM/eSourcing) and notice lifecycle separately.

### Water Authority of Jordan (WAJ) — official issuer identity confirmed, feed still pending
- Official entity domain referenced in the official procurement notice is http://www.waj.gov.jo; the authority is the buyer for donor-financed water and wastewater works.
- AFD-hosted notice for IFB 49/2026/SW-C1 identifies Water Authority of Jordan as buyer and names the Irbid water-distribution project. The notice's deadline fields conflict between its metadata and embedded original text (metadata shows 28 Oct 2026; original notice text says 28 Sep 2026). Both are past as of the 20 Dec 2026 snapshot. This is an explicit example of why TenderHub must retain source variants and flag conflicting dates instead of choosing one silently.
- The notice is hosted on an AFD procurement portal and relates to AFD/KfW/EU financing; it is not proof of a complete WAJ first-party tender feed. Add WAJ as an issuer/buyer entity, but keep the first-party public tender-feed endpoint unverified until confirmed on WAJ's own domain.
- Third-party buyer directories are discovery-only and must not be used as the canonical record source.

### Social Security Corporation (SSC) — no independent live feed verified
- SSC-related procurement example: Ministry of Digital Economy and Entrepreneurship official tender detail “Business Process Reengineering Social Security Corporation (SSC)”, tender 25/eGovt/2026. The page lists MoDEE as purchasing entity, SSC as the subject/beneficiary, status “Bids Evaluation”, and says participation is through JONEPS. The submission deadline shown is 22 Jul 2026, already passed.
- This single buyer-side record does not prove an independent SSC tender portal or support third-party claims of a large recurring SSC tender feed.
- A third-party directory currently claims 112 indexed SSC notices and shows multiple suspiciously uniform closing dates; none of these counts or individual notices is adopted as official data. Require an SSC-hosted source page or exact JONEPS/official buyer record for each item before ingestion.

### Verification and ingestion decisions
- RMS: official tender category verified; complete feed and machine-readable detail endpoint pending.
- WAJ: official buyer identity and donor-funded procurement notice verified; first-party tender feed pending; date conflict must be preserved.
- SSC: one official MoDEE/JONEPS-linked SSC-related competition verified; independent SSC live feed not verified.
- GPD: continues to identify JONEPS as current source and its own historical bid pages as archived; do not duplicate archive listings as current invitations.
- No source activated in production. This is research documentation only; no merge or deployment.


## Jordan utility-source refresh — Yarmouk Water and electricity — 20 December 2026

### Yarmouk Water Company (YWC) — first-party live tender index verified
- Official Arabic tender list: https://yw.com.jo/Tenders.aspx
- Official English tender list: https://www.yw.com.jo/EN/Tenders.aspx
- Official archive: https://yw.com.jo/ArchTenders.aspx
- Official notice changing publication practice: https://www.yw.com.jo/News.aspx?ID_Contant=6303
- YWC announced on 21 June 2026 that it would stop publishing tender invitations in local newspapers and would publish all tender announcements and related correspondence on its own website and the notice board of its Tenders and Procurement Directorate. This is strong first-party evidence that the company website is a primary notice channel.
- The live Arabic index exposes tender reference, title, document-sale start/end, inquiry deadline, response date, bid-submission deadline, document price, notice/document link, addenda and preliminary referral. It also has pagination and separate archive and “under referral” categories.
- Current snapshot includes tender O-T-S-2026-179, maintenance and treatment of Hakama Well 9, with submission deadline 21 Dec 2026; tender C-T-W-2026-092 for replacement of three pumps and rehabilitation of Hofa Pump Station, deadline 28 Dec 2026; and other notices. Refresh exact detail pages and amendments before showing as open.
- Official PDF invitation YWC-FARA-IV-2.3.1/2026 for HDPE pipes shows deadline 7 Dec 2026, already passed as of 20 Dec. This demonstrates why each record's own detail/PDF deadline must be retained rather than using the index's general “current” grouping.
- YWC's official index says it publishes opening/referral information and has separate archived tender list. Treat invitation, addendum, opening, preliminary referral, final award and archive as separate lifecycle records.
- A source page can contain inconsistent or malformed dates (for example a row with February 2026 dates among December 2026 notices); flag date anomalies for review instead of auto-correcting.

### National Electric Power Company (NEPCO) — first-party current index cross-check
- Official English tender page: https://www.nepco.com.jo/en/tenders.aspx
- Current captured page shows bidding 88/2026, linked to JONEPS reference 2026005116, closing 28 Dec 2026; bidding 86/2026, closing 31 Jan 2027; bidding 84/2026 for transmission-line modifications, closing 13 Jan 2027; and other notices.
- Some NEPCO entries explicitly state that the tender is issued through JONEPS and give the central JONEPS reference. Store NEPCO as issuer/notice publisher and JONEPS as the transaction platform, with both URLs and references; do not create duplicate tender records.
- NEPCO also lists document prices and payment/guarantee instructions; these are participation details, not a reason to infer that all documents are publicly downloadable.

### Jordan Electric Power Company (JEPCO) — official page found, currentness not established
- Official tender invitation page: https://www.jepco.com.jo/ar/Home/Tender-Invitation
- The publicly indexed page currently exposes a 2021 tender (JEP 70/2021) with multiple addenda and a bid deadline in January 2022. This confirms an official page exists, but does not establish a current 2026/2027 tender feed. Do not rely on third-party directory claims of current JEPCO tenders without verifying the exact notice on JEPCO's domain.
- Keep JEPCO status as “official page identified; current feed not verified”; monitor for newly published first-party records.

### Miyahuna and Aqaba Water Company — issuer identities vs feed verification
- Miyahuna official domain: https://www.miyahuna.com.jo/ (English route historically referenced as https://miyahuna.com.jo/en)
- Aqaba Water Company is a separate utility and buyer; its public first-party tender index/detail route was not verified in this pass.
- World Bank procurement notices identify Miyahuna as the employer/buyer for specific donor-financed projects, including “Design and Build of Water Networks in Al Hizam DZ02” (reference JO-MWC-107-1-CW-RFP; submission deadline 20 May 2026, expired) and Yarmouk Water Company as the buyer for separate project notices. Such donor notices are useful corroborating records, but retain the actual notice issuer/platform and do not treat an externally hosted notice as proof of a complete first-party corporate feed.
- A third-party tender directory currently advertises numerous “open” Miyahuna and Aqaba Water notices. Those counts and deadlines are discovery leads only and must not be ingested as authoritative records without matching first-party or official donor-platform evidence.

### Water and utility ingestion rules
- YWC: confirmed first-party current tender index; monitor index, detail PDFs, addenda, opening/referral and archive.
- NEPCO: confirmed first-party tender index; cross-reference JONEPS where the notice explicitly supplies a central reference.
- JEPCO: official page identified, but only old indexed notice surfaced in this audit; current feed remains unverified.
- Miyahuna / Aqaba Water: issuer identity and individual donor-funded records may be confirmed, but first-party current public feed endpoint remains unverified in this pass.
- Never promote a third-party aggregator's “open” badge or count into TenderHub's official feed. No source activated in production; research only, no merge/deployment.


## Jordan water companies, state-owned company and university source audit — 20 December 2026

### Aqaba Water Company — first-party notice publishing confirmed; index completeness not yet verified
- Official corporate website: https://aw.jo/
- The official site identifies Aqaba Water Company as an independent water and wastewater utility established in 2004, serving Aqaba and linked to the Aqaba Special Economic Zone Authority and Aqaba Development Corporation.
- A first-party tender PDF is hosted on the company's own domain: https://aw.jo/wp-content/uploads/2026/09/اعلان-المناقصة.pdf
- Example: tender 14/M/2026 for fixed equipment, laptops and printers. The notice states sale closes 24 Sep 2026, inquiries close 27 Sep 2026 and bid submission 6 Oct 2026. All are past as of this audit.
- This confirms official tender notices are published on aw.jo, but the audit did not identify a reliable, complete, paginated live tender index. Treat the corporate news/document library as a discovery surface until a stable listing endpoint is mapped.
- Keep notice PDF, dates, issuer and contact details exactly; do not infer that a current listing exists from third-party aggregators.

### Miyahuna (Jordan Water Company) — first-party feed endpoint still unresolved
- Official domain: https://www.miyahuna.com.jo/
- Search surfaced a third-party listing for tender C-T-26-0098-A/2026, with a claimed bid deadline 22 Dec 2026 and document purchase window ending 17 Dec 2026. This is a lead only; no matching first-party detail/PDF was independently verified in this pass.
- The third-party page's “official buyer portal” label is not proof of a first-party feed. Do not ingest its count, deadline or open status as authoritative until matched against Miyahuna's own domain or JONEPS/official donor platform.
- Status: buyer identity known; first-party live tender feed and stable endpoint not verified.

### Arab Potash Company — first-party active-tender listing verified
- Official active tenders page: https://arabpotash.com/en/modules/tenders
- The page is titled “Active Tenders” and provides tender references, descriptions, purchase dates, closing dates, document prices, bid-bond values and vendor qualifications; it also links to awarded tenders and paginates the listing.
- Example shown in the captured page: IFB 202603994/NA, package substations for township, purchase date 13 Dec 2026 and closing date 27 Dec 2026. Recheck the live page and any detail/addendum before presenting it as open.
- This is a company-issued procurement channel, not a government JONEPS invitation. Classify issuer as Arab Potash Company and preserve its native reference and source URL. Do not conflate the company with public-sector buyer records or duplicate any separately cross-posted notice without reference matching.

### Al-Balqa Applied University — official procurement entry point found; destination needs endpoint verification
- Official university homepage: https://www.bau.edu.jo/index.aspx
- The homepage exposes a dedicated “Tenders and Awards” e-services tile. The actual destination endpoint and whether it provides a complete current tender index were not resolved in this pass.
- JONEPS independently lists Al-Balqa-related procurement notices/plans; an annual procurement plan is a plan, not an invitation. Preserve the notice type and do not convert planned procurement into an open tender.
- Status: official entry point identified; detailed tender feed endpoint pending.

### University of Jordan — current notice confirmed through JONEPS; institutional list endpoint pending
- Official university tender document route previously identified: https://tenders.ju.edu.jo/Tenders/21-2026.pdf
- JONEPS currently shows notice 2026005120-00, supply/installation/operation/maintenance of medical equipment for the Department of Anesthesia and Resuscitation at Jordan University Hospital, closing 4 Jan 2027 in the captured listing.
- The central JONEPS record is the verified current notice in this pass. A complete first-party University of Jordan tender listing/index endpoint was not confirmed. Do not use third-party “open tender” counts as source coverage evidence.
- Distinguish University of Jordan as buyer where JONEPS says so, and Jordan University Hospital as beneficiary/site when applicable; preserve the platform's exact purchaser field.

### Ingestion and status controls reinforced
- A first-party PDF proves an issuer publishes at least that notice, not that a complete live feed exists.
- A homepage tile proves an official navigation entry point, not the destination's completeness.
- A third-party aggregator may be used to discover candidate references only; verify every record against the issuer domain, JONEPS, or the named official financier platform before ingestion.
- Plans, invitations, amendments, opening records, preliminary referrals, final awards and cancellations must remain distinct notice/event types.
- Research only: no source activated in production, no merge and no deployment.


## Jordan industrial companies — JPMC, Jordan Petroleum Refinery and NEPCO verification (20 Dec 2026)

### Jordan Phosphate Mines Company (JPMC)
- First-party tender listing verified: https://www.jpmc.com.jo/ar/tender
- Official tender detail T2026/55 SH: open-pit mining and BOOT phosphate beneficiation plant for Areas 1, 2 and 3 at Shidiya. Published start 13 Dec 2026; listed end date 31 Jan 2027. This is an industrial/BOOT opportunity and should retain its own procurement/opportunity type rather than be flattened into an ordinary goods tender.
- Official company contact page identifies Supply and Procurement and separate Local Procurement / International Procurement contacts: https://www.jpmc.com.jo/en/contact-us
- Page 2 of the official listing exposes completed/expired records, so active and completed sections must be distinguished. Do not infer full feed completeness from one page.
- Third-party tender aggregators were used only as discovery leads, not as data authority.

### Jordan Petroleum Refinery Company (JPRC)
- First-party current tender listing verified: https://www.jopetrol.com.jo/AR/Modules/Tenders
- Listing exposes tender number, subject, publication date, closing date, copy price, classification and attached summary/terms documents; pagination is present (page 1 of 9 in the observed snapshot).
- Example 72/2026: civil works at refinery sites; listed publication 15 Dec 2026, closing 29 Dec 2026; detail page provides a 22 Dec site-visit appointment and entry guarantee / contractor classification requirements.
- Example 36/2026: fire network upgrade phase 2, listed closing 5 Jan 2027. Example 73/2026: industrial UPS systems, listed closing 12 Jan 2027.
- Access to tender copies requires supplier portal registration and electronic payment where stated. Preserve attachment availability and access/payment conditions; do not attempt paid acquisition.
- Supplier portal information: https://www.jopetrol.jo/EN/Pages/Suppliers_Portal

### National Electric Power Company (NEPCO) — cross-listing and deduplication
- First-party tender listing verified: https://www.nepco.com.jo/en/tenders.aspx
- Listing explicitly links some NEPCO notices to JONEPS IDs, e.g. bidding 88/2026 ↔ JONEPS 2026005116; bidding 83/2026 ↔ 2026005108; bidding 82/2026 ↔ 2026005180.
- Preserve NEPCO's own bidding number and JONEPS procurement ID as cross-references on one canonical record when buyer/subject/notice evidence confirms identity; never create duplicate tenders solely because the same notice appears on both systems.
- Observed listing includes both direct NEPCO notices and JONEPS-hosted notices. Keep source URL provenance for each copy.

### Electricity distribution companies EDCO and IDECO — source gap
- Corporate profile evidence identifies EDCO and IDECO as distinct distribution utilities and describes their concession areas, but this does not establish an active first-party public tender feed.
- Do not ingest tender records from company ownership/profile pages. Continue targeted verification of each utility's own procurement portal and any supplier registration/login requirements.
- Discovery references: KEC company profiles for EDCO and IDECO; these are not tender-feed sources.

### Integration status and cautions
- These are research-verified official source surfaces, not technically integrated or production-active connectors.
- Recheck current tender status, amendments, deadlines, pagination, and attachment links at ingestion time. Never infer that a listing's "current" category means a deadline has not passed.
- Respect supplier login, document fees, and any access restrictions. Do not scrape behind authentication or bypass payment/access controls.


## Jordan electricity distributors — IDECO verified, EDCO portal lead (20 Dec 2026)

### Irbid District Electricity Company (IDECO)
- First-party tender listing verified: https://www.ideco.com.jo/ideconewsite/Tenders
- Listing displayed 10 available tender records in the observed snapshot and exposes tender title/number, status, closing date, and tender-copy download/detail route.
- Examples observed: Tender 104-2026 for 36kV pole-mounted automatic sectionlizer and Tender 105-2026 for 33kV voltage transformers, both listed closing 13 Jan 2027; call-off contracts 94-2026 (low-voltage copper cables) and 90-2026 (low-voltage aluminum cables), listed closing 30 Dec 2026.
- Detail route verified for tender 105-2026: https://www.ideco.com.jo/ideconewsite/Tenders/Details/3763?type=1
- IDECO states tender copies are purchased for a non-refundable fee; bidders must provide commercial registration, bid security where required, technical and financial offers, and submit sealed envelopes at the company tender department. Respect these access and submission conditions.
- The listing's publication dates are shown as unspecified for the examples; store null rather than inventing a date.

### Electricity Distribution Company (EDCO)
- An EDCO tender advertisement reproduced in Al-Ghad newspaper gives the company's own tender URL as https://edco.jo/BidsPages/BidsAndTenders and supplier registration at https://edco.jo/Identity/Account/Register?url=%2F.
- This confirms an official EDCO procurement/tender route exists, but the tender listing endpoint could not be independently opened in this research pass. Mark as first-party route identified / live listing content not yet verified; do not mark as fully validated feed.
- The advertisement for EDCO tender 2026/28 (power transformers) closed 3 Jun 2026 and is historical, not a live opportunity. Third-party current EDCO listings are discovery leads only and are not adopted as source data.
- A direct opening attempt for the tender URL returned inaccessible in the research browser; this is not proof that the site is down or that the portal is unavailable to normal users.
- Official company domain and identity are also corroborated by EDCO's published contact information and app listing, but those are not tender-feed evidence.

### University and central-system cross-check
- JONEPS's own invitation list currently identifies the University of Jordan as buyer on active notices, including medical equipment for Jordan University Hospital, notice 2026005120-00, with a listed deadline of 4 Jan 2027. Treat JONEPS as the authoritative route for that notice; separate university PDF files and hospital purchasing pages may be document copies or local purchases, not automatically duplicate opportunities.
- An official University of Jordan tender PDF hosted at https://tenders.ju.edu.jo/Tenders/21-2026.pdf is a dated historical example (tender 2026/21 closed 16 Feb 2026); it proves the university-hosted document route, not a current complete listing feed.
- Third-party directories claiming consolidated live feeds for multiple universities and utilities are not accepted as source-of-record evidence.

### Integration status
- IDECO: official listing research-verified; no technical connector or production ingestion activated.
- EDCO: official portal URL identified from a company tender advertisement; endpoint/list content still unverified.
- University of Jordan: JONEPS buyer records verified; direct tender document route exists, but a complete current first-party list endpoint remains unverified.
- Continue checking EDCO access and remaining university procurement pages before declaring Jordan coverage complete.


## Jordan public universities — JUST, GJU, University of Jordan and Ministry of Higher Education (20 Dec 2026)

### Jordan University of Science and Technology (JUST)
- Official first-party tender announcement list verified: https://www.just.edu.jo/News/Lists/New%20Tenders/AllItems.aspx (individual announcement pages are hosted under the same official JUST site).
- Example official notice 26/2026, re-tender for design/development of the ReTour-MED Innovation Hub platform, was published 28 Jun 2026 and closed 1 Jul 2026. It is expired and must not appear as open.
- JUST announcement pages expose tender number, subject, status, document price, deadlines, attachments, and bidder instructions; some document delivery requires email and payment. Do not infer a current opportunity from an old announcement.
- Contact address shown by the official notice: tenders@just.edu.jo. Treat the announcement page as a first-party source, but test pagination and current feed freshness before building an automated connector.

### German Jordanian University (GJU)
- Official tender document page route verified: https://www.gju.edu.jo/content/tenders-11022
- Official 2026 tender PDF example 1/ل/2026 concerns maintenance materials and supplies; listed document-sale period ended 27 Aug 2026 and submission deadline 9 Sep 2026. Historical/expired, not an active opportunity.
- Official tender inquiry contact page: https://www.gju.edu.jo/content/contact-information-tender-inquiries-11157
- GJU tender invitation documents state that bids for relevant public procurement are submitted through JONEPS and bidder registration is required; this supports JONEPS as a procurement channel, but does not prove every GJU procurement is exclusively on JONEPS.
- Preserve GJU's own document URL alongside JONEPS notice ID when a matching record is confirmed.

### University of Jordan (UJ) and Jordan University Hospital
- JONEPS invitation list currently shows UJ as purchasing entity on notice 2026005120-00 for medical equipment for the Anesthesia and Resuscitation Department at Jordan University Hospital, published 9 Dec 2026 with listed deadline 4 Jan 2027.
- JONEPS URL: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=EP03000000
- UJ-hosted tender document route exists at https://tenders.ju.edu.jo/Tenders/21-2026.pdf; that example is historical (2026/21, closed 16 Feb 2026), not evidence of a complete current feed.
- Use JONEPS as source of record for notices published there. Do not assume separate hospital requisitions and university procurement notices are duplicates unless their references and buyer details match.

### Ministry of Higher Education and Scientific Research
- Official current tenders page verified: https://mohe.gov.jo/EN/Modules/Tenders
- The observed page stated there were no current tenders. This is a valid zero-current-items snapshot, not proof that the ministry never publishes tenders or that the page is a complete historical archive.

### Hashemite University, Mutah University and Al al-Bayt University — existing verified routes
- Hashemite University official announcements route previously verified: https://hu.edu.jo/en/tenders_anno.aspx?t=0 ; keep central and sub-tenders/archives distinct.
- Mutah University official list previously verified: https://www.mutah.edu.jo/Lists/Tenders/Tenders.aspx ; individual items expose tender references, titles, dates and attachments.
- Al al-Bayt University official tenders department and announcements previously verified: https://aabu.edu.jo/en/departments/tenders/pages/default.aspx and https://www.aabu.edu.jo/en/departments/tenders/pages/AllAnnouncements.aspx

### Yarmouk University and Al-Balqa Applied University — gaps
- Yarmouk University's tender portal https://tendering.yu.edu.jo/ was observed under construction in the earlier 20 Dec 2026 check. Do not treat it as a working live feed until retested.
- Al-Balqa Applied University official website has a tenders/referrals route, but the exact stable listing endpoint and completeness remain unverified. Continue investigation; do not use third-party copies as source-of-record evidence.

### Integration and coverage status
- JUST and GJU: first-party announcement/document routes research-verified; examples captured above are historical/expired, and no connector is technically integrated.
- UJ: JONEPS current buyer listing verified; direct tender-document route exists, but full current UJ portal feed remains unverified.
- Ministry of Higher Education: official page currently reported no current tenders in the observed snapshot.
- Hashemite, Mutah and AABU: retain previously verified first-party routes, but recheck freshness and paging before integration.
- Yarmouk and Balqa: remain open research gaps.
- No university source has been activated in production. Preserve source provenance, dates, attachment access, and JONEPS cross-references; do not infer missing fields.


## Jordan universities and municipal coverage follow-up — Yarmouk, BAU and JONEPS live snapshot (20 Dec 2026)

### Yarmouk University (YU)
- The official Yarmouk Computer and Information Center page links directly to a dedicated Tenders portal at https://tendering.yu.edu.jo/ (official page: https://alecso.yu.edu.jo/index.php/en/).
- The existence of this official portal route is confirmed by the university's own quick-links navigation; the portal was observed under construction in an earlier check. Do not classify it as a functioning live tender feed until the portal itself is accessible and its list/detail pages are tested.
- An annual procurement plan for 2026/2027 appears in a third-party aggregator, but that is not a first-party tender invitation and is not accepted as source-of-record evidence. Seek the corresponding official JONEPS plan or Yarmouk-hosted publication before importing.
- University contact identity in the official page: Yarmouk University, Irbid, Jordan. The quick-link evidence establishes route ownership, not feed completeness.

### Al-Balqa Applied University (BAU)
- Official BAU news item under the site's procurement category titled "إعلان طرح عطاءات صادر عن جامعة البلقاء التطبيقية", dated 30 Aug 2026, confirms a first-party tender-announcement route and one attachment: https://www.bau.edu.jo/News/NewsDetail.aspx?newsSourceType=1&news_id=17976
- BAU official homepage exposes a "Tenders and Awards" e-service entry: https://www.bau.edu.jo/index.aspx
- The stable destination behind the homepage service tile and a complete paginated tender index have not yet been verified. Mark BAU as official announcements confirmed / consolidated feed endpoint pending, not fully integrated.
- Third-party records for BAU notices may be used only as discovery leads. Verify tender number, dates, and attachments against BAU or JONEPS before ingestion.

### JONEPS — current municipal examples and source-of-record rules
- Official JONEPS homepage and invitation list are live and show dated notices: https://www.joneps.gov.jo/ and https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- Observed invitation list snapshot includes notice 2026005164-00 for Balasliye Municipality street works, published 9 Dec 2026 with deadline 17 Dec 2026 (deadline passed by 20 Dec); do not show it as open.
- Another JONEPS listing snapshot shows notice 2026005156-00 for Rahab New Municipality, tender 13/2026 for a multi-purpose hall, published 9 Dec 2026 with deadline 30 Dec 2026. This was a second invitation; preserve the "second time" wording and link to the earlier notice if discoverable.
- JONEPS search fields support purchasing entity, requesting entity, procurement type, stage, publication dates, bid deadline, and tender number. Use these to map municipality and public-entity coverage systematically.
- The central JONEPS list is a key official source for municipal notices, but it does not eliminate the need to check separate municipal portals where they publish additional local tenders or documents.

### Coverage status and next research
- Yarmouk: official portal route confirmed; live feed inaccessible/unverified.
- BAU: official tender announcement and homepage service tile confirmed; stable consolidated endpoint pending.
- Municipalities: central JONEPS notices confirmed for Balasliye and Rahab; maintain expiry checks and separate municipal source coverage.
- Third-party portal directories and indexed tender counts are not accepted as proof of national completeness.
- No new source activated in production; this update is research only.


## Jordan central procurement, water ministry, GTD results and PPP archive — follow-up verification (20 Dec 2026)

### Ministry of Water and Irrigation (MWI)
- Official current tenders route verified: https://mwi.gov.jo/AR/Modules/tenders
- The page explicitly separates currently tendered items from ended tenders and exposes pagination (40 pages in the observed snapshot). It also contains preliminary referral notices among the results; classification must distinguish invitation, preliminary referral and completed/ended records.
- Observed entries include WAJ fuel supply tender 37-L/2026 with listed date 25 Oct 2026, and water-well / FARA-funded consultancy notices. These examples are historical by the 20 Dec 2026 snapshot unless a later extension/amendment is found. Do not label them open based only on the page section.
- MWI's listing is a first-party discovery source for ministry/WAJ procurement notices. Preserve individual notice detail URLs and verify the actual closing deadline and amendments.

### Government Tenders Department (GTD) — opening results
- Official tender opening results page verified: https://www.gtd.gov.jo/EN/modules/tendersopening
- It lists tender number, name, type, local/international status and links to technical/financial opening-result documents. Observed entries include historical 2024 items (e.g. 101/2024, 74/2024, 57/2024, 41/2024, 1/2024); these are lifecycle/result records, not current invitations.
- Model this as a separate lifecycle/event feed linked to the canonical tender, not as new tender invitations. Preserve result document links and event type (technical opening, financial opening, prequalification).

### Ministry of Investment / Public-Private Partnership Unit (PPPU)
- Official ended tenders archive verified: https://moin.gov.jo/En/Modules/ArchivedTenders
- Official PPPU detail confirms the Non-Revenue Water Reduction Project RFQ issued 12 Mar 2026, with qualification submission deadline 23 Apr 2026, in cooperation with WAJ and Miyahuna: https://www.pppu.gov.jo/En/ArchivedTendersDetails/Ministry_of_Investment_Announces_the_Tender_for_the_NonRevenue_Water_NRW_Reduction_Project_%E2%80%93_PerformanceBased_Contract_PBC
- The archive also lists the Jaber Border Crossing DBFOM/PPP RFQ, 18 Jun–3 Aug 2026, and other PPP procurement events. All these examples are ended by the current snapshot; do not present as open.
- PPPU RFQs, prequalification rounds, RFPs and investment opportunities must have distinct procurement types and lifecycle stages. A single project may generate multiple sequential procurement notices; link them by project identity without merging distinct rounds.

### Greater Amman Municipality (GAM) — independent procurement portal
- Official portal route confirmed through a GAM-issued tender announcement: https://www.gamtenders.gov.jo/
- GAM announcement references tender 1/1/2027 for an Intelligent Traffic Monitoring System and directs bidders to the dedicated portal for RFP and qualification details. The same announcement states document fee and bidder registration requirements. The social-media announcement is issuer-authored discovery evidence; the portal itself must be tested directly for live list/detail completeness before technical integration.
- GAM's separate portal is additional to JONEPS. Do not assume all GAM procurement is exclusively on either one platform; deduplicate only when exact references, buyer and notice details match.

### JONEPS current interface — source metadata and municipal example
- Official homepage: https://www.joneps.gov.jo/
- Official invitation list: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=EP03000000&noneMn=Y
- Search interface exposes tender number/name, procurement and sub-type, local/international, funding source, department, status, fiscal year, procurement method, purchasing entity, requesting entity, deadline range, publication date range, category and stage.
- Homepage observed dated examples on 7 Dec 2026, including road patching, asphalt mix for Ma'arad Municipality, medical syringes, drainage works, heritage signage in Mafraq, and maintenance of backup power supply systems.
- Invitation list observed Rahab New Municipality notice 2026005156-00, tender 13/2026, second invitation, with deadline 30 Dec 2026. Preserve second-invitation wording and find prior notice relation where available.
- JONEPS is a central source, but does not prove all municipal/company procurement is captured there. Maintain separate first-party source registry.

### Discovery-only third-party portal claims
- Third-party tender directory claims counts and consolidated coverage for SSC, municipalities, water companies, power distributors and multiple other buyers. These counts are not accepted as official completeness evidence; use only to generate a checklist of entities, then verify each entity's own site or JONEPS record.
- Do not ingest third-party aggregated tender rows as source-of-record records.

### Integration status
- MWI current/ended listing, GTD opening-results event page, PPPU archive/detail, and GAM portal route are research-verified official surfaces. Direct live pagination/detail extraction and connector tests remain outstanding.
- No source was activated in production and no deployment was performed.


## Jordan Customs, SMEHub and central procurement cross-check (20 Dec 2026)

### Jordan Customs Department (JCD)
- First-party tender announcement verified: https://www.customs.gov.jo/Ar/NewsDetails/إعلان_طرح_عطاءات
- The official announcement describes a tender to rehabilitate part of the escort section wall at Ma'an and a re-tender for maintenance of the department's electrical generators. The announcement is evidence of a direct JCD tender notice, but the visible search extract does not provide a reliable current closing date or full attachment details; fetch the original page and linked tender documents before treating either as an open opportunity.
- Official department structure page identifies a Supplies Section and states that purchasing a copy of an invitation (tender) is conducted under the electronic procurement system: https://www.customs.gov.jo/AR/ListDetails/مديريات_دائرة_الجمارك/1286/7
- JCD has an official domain and procurement function, but a complete independent, paginated tender feed was not established. Treat JCD announcements as a first-party discovery route and cross-check JONEPS for the canonical invitation/reference.
- Do not confuse the Jordan Trade Facilitation Portal hosted on a customs subdomain with a procurement tender portal; its procedure pages describe customs clearance workflows, not tender notices.

### Jordan Enterprise Development Corporation (JEDCO) / SMEHub
- Petra news dated 15 Dec 2026 reports JEDCO launched SMEHub with the Ministry of Industry, Trade and Supply, GIZ, GPD and GTD to connect SMEs with government contracts and procurement support: https://petra.gov.jo/SOPlanning/www/index.php/en/news/jedco-launches-smehub-to-expand-business-access-to-government-contracts
- JEDCO's own service guide directs companies to register on the National SME Portal at http://smehub.jo/Company/Login: https://www.jedco.gov.jo/EN/ListDetails/Services_Guide/39/3
- JEDCO's 2025 achievements presentation describes SMEHub integration with JONEPS and national data sources to improve SME classification and participation in government tenders.
- SMEHub is a supplier/SME registration and procurement-access support platform, not itself an issuer tender feed. Do not ingest SME profiles or support-program applications as tender opportunities. It may be useful later for supplier onboarding and eligibility guidance, subject to permission and data terms.

### JONEPS and Government Procurement Department (GPD) authority cross-check
- JONEPS official invitation list provides buyer/requesting entity, procurement type, publication date, bid deadline, status and stage filters; observed page snapshot listed 776 results across 78 pages. This is a dated interface snapshot, not a stable API count: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- JONEPS page examples include notices for Civil Aviation Regulatory Commission, municipalities, Ministry of Health, Government Procurement Department and University of Jordan. Preserve expired and cancelled status explicitly; an item remaining visible in the list is not proof it is open.
- GPD official homepage states its displayed bids are previous/archived and current bids should be followed on JONEPS. It also describes unified procurement for medicines and medical supplies for the public health sector including MoH, Royal Medical Services and Jordan University Hospital: https://www.gpd.gov.jo/Default/EN/
- GPD legacy medicines/supplies pages, opening minutes, referrals, broadcasts and archives are historical/event/document sources; do not duplicate current JONEPS invitations as separate tenders without an independently distinct reference.

### Third-party portal directory — limited use only
- A third-party portal directory lists possible monitoring targets including customs, utilities, universities, municipalities, and public entities. It is used only as a discovery checklist; its indexed notice counts and claims of "official" coverage are not independently validated and must not be imported as authoritative tender data.
- Verify every candidate source against the issuer's own website or JONEPS before registering it as a first-party source.

### Integration status
- JCD tender announcement route: first-party notice route verified; full feed and current deadlines pending.
- SMEHub: official supplier support/registration platform verified; not a tender source.
- JONEPS/GPD role and archive/current distinction reconfirmed.
- No production source activated; no deployment performed.


## Jordan transport, aviation and maritime entities — first-party source verification (20 Dec 2026)

### Jordan Maritime Commission (JMC)
- Official tenders route verified: https://www.jma.gov.jo/en/tenders/
- Official commission identity and remit confirmed by its own About page: https://www.jma.gov.jo/en/about-jmc/ (regulates, monitors and develops maritime transport in Jordan; Aqaba address).
- Search result exposed the official Tenders page but did not return the tender rows or details. Mark as first-party tender page confirmed / live list contents and completeness not yet verified. Reopen the page and test list/detail attachments before connector design.
- Do not confuse the regulator's procurement with port operator tenders or ADC project procurement; keep JMC, ACPOM, ADC and ASEZA as distinct issuing entities.

### Aqaba Company for Ports Operation and Management (ACPOM)
- Official Arabic tender listing verified: https://www.acpom.com.jo/AR/Modules/Tenders
- The listing separates currently tendered items from ended tenders and shows tender number, subject and date range. Observed entries include limited tender 35/2026 (stainless-steel oven), invitation 53/2026 (tablets for customs center / yard 4), and 50/2026 (environmental audit consultancy second invitation). Their displayed closing dates were 15 Dec 2026, all passed by the 20 Dec snapshot.
- The same page contains preliminary referral notices, which must be represented as lifecycle events/status updates linked to the invitation, not new invitations.
- One-page snapshot was observed; test archive and attachments and verify whether pagination is needed before claiming completeness.

### Civil Aviation Regulatory Commission (CARC)
- Official tender portal verified: https://carc.gov.jo/index.php/en/tenders
- The page exposes separate Current Tenders and Tenders archived sections.
- JONEPS notice 2026004658-01 for maintenance and waterproofing of the roof of Queen Alia International Airport air traffic control tower names CARC as purchasing entity, published 9 Dec 2026, deadline 13 Dec 2026; expired by the 20 Dec snapshot. JONEPS record: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- Keep CARC's own tender page and JONEPS as cross-references for the same notice where the exact reference/buyer match; do not duplicate.

### Aqaba Development Corporation (ADC) — lifecycle and stale status control
- Official procurement portal: https://www.adc.jo/procurement-tenders?lang=en
- The portal reports 53 results and exposes search/status/category/date filters. It includes invitations and separate announcement records for technical evaluation, financial bid opening, pre-audit results and preliminary awards. Store announcement/event types separately from invitations and link by tender reference.
- Tender 90/A/2026 for marine works at the New Oil Terminal lists a deadline of 16 Dec 2026, but its card still displayed "Open for Bidding" in the observed snapshot after that deadline. Official detail page confirms the actual submission deadline as 16 Dec 2026 before 12:00 PM Jordan time: https://adc.jo/procurement-tenders/tender-no-90a2026
- This is a concrete stale-label case: deadline and any later extension/cancellation/award evidence must override a stale "Open" badge. Mark closed after the deadline unless an official amendment proves otherwise.
- ADC procurement portal may include both ADC and Aqaba-area projects; preserve the actual issuer/buyer stated in each notice, rather than assuming all notices are ADC-issued.

### Government Tenders Department — transport procurement example
- Official GTD PDF for central tender 2026/93 (new Zarqa departure/arrival center) identifies GTD as purchasing entity and Land Transport Regulatory Commission (LTRC) as beneficiary. It instructs bidders to obtain documents via GTD/JONEPS and register in JONEPS.
- Official notice PDF: https://www.gtd.gov.jo/ebv4.0/root_storage/ar/eb_tenders/e19bcd17-a400-4de3-951a-5dada3e87f97.pdf
- Model issuer, buyer, beneficiary and procurement platform as separate fields. Do not misattribute this tender to LTRC simply because it is the beneficiary.

### Royal Jordanian and other transport operators — gap
- No sufficiently verified, stable first-party public tender-list endpoint for Royal Jordanian Airlines or a full Queen Alia Airport operator tender feed was established in this pass. Continue checking their official supplier/procurement pages; do not ingest job vacancies, route announcements or general news as tenders.
- JMA, ACPOM, CARC, ADC and GTD transport examples provide distinct verified sources, but they do not establish complete coverage of all aviation, port and transport operators.

### Integration status
- JMA: official tender route verified; list contents not yet tested.
- ACPOM: official listing verified; observed notices in the snapshot were already past deadline; event/invitation separation required.
- CARC: official current/archive portal verified; sample notice expired and cross-listed on JONEPS.
- ADC: official portal and detail verified; stale status badge documented; deadline must be authoritative unless amendment exists.
- GTD transport example: official PDF verified; buyer/beneficiary distinction recorded.
- No transport/aviation/maritime source activated in production; no deployment performed.


## Royal Jordanian, Queen Alia Airport and Hejaz Railway — verified source routes (20 December 2026)

### Royal Jordanian (RJ) — direct procurement portal
- Official portal: https://procurement.rj.com/Home.aspx
- The portal exposes a searchable request-announcements table with request subject, category/sector, type, enquiries deadline, closing date/time, extension and remaining-time fields. This is a strong direct source for RJ procurement opportunities, separate from JONEPS.
- Snapshot examples observed on 20 December 2026 include a refurbished ramp passenger bus (closing 24 Dec 2026), cloud contact-centre/agentic AI platform (22 Dec 2026), employee entrance construction (26 Dec 2026), facility tools (21 Dec 2026), and forklift 20 ton (23 Dec 2026). Treat these as dated snapshots and re-fetch each detail before display.
- Individual request detail pages expose description, purchase-before date, enquiry deadline, closing datetime, buyer and closed/open state. Example historical record: Alia Complex Solar System, tender 5/2026, explicitly marked closed; its description stated an 18 Aug 2026 closing and a JOD 100 document fee.
- Integration notes: retain request ID/number where available, exact subject, category, request type, enquiry deadline, purchase-before date, closing datetime, extension, remaining-time snapshot, detail URL, and current portal state. A published extension supersedes the original deadline; preserve both. Do not assume every request is a public tender; portal types and access rules differ.
- Access may involve registration or paid tender documents; discovery/display does not imply document access or permission to republish attachments.

### Airport International Group (AIG) — Queen Alia International Airport operator
- Official tender opportunities page: https://www.aig.aero/en/commercial-tenders-items/
- Official registration route: https://www.aig.aero/en/tenders-form/
- AIG states that interested proponents must register through its e-tender portal and that registration is mandatory to be considered for current or future tender opportunities. Commercial opportunities at QAIA are subject to a tender process; registrants are notified by email when a tender is called for their category.
- The public tender-items index showed one commercial opportunity in the 20 Dec 2026 snapshot: master concessionaires for commercial offerings at QAIA, covering Food & Beverage, Duty Free and Convenience, with a formal RFP expected in coming months. Treat it as an EOI / upcoming RFP lead, not an issued RFP until the formal request appears.
- Integration notes: index and detail-page monitoring can discover public notices, but the registration portal includes reCAPTCHA and may gate access. Do not automate account creation, CAPTCHA, or restricted content. Keep the official registration requirement visible to users.

### Jordan Hejaz Railway Corporation — consolidated official tender pages
- Current tenders route: https://jhr.gov.jo/ar/tenders
- Archive route: https://jhr.gov.jo/tenders-archive
- The current Arabic page displayed “no current tenders” in the observed snapshot; the archive exposes individual records with title, reference, dates and notice content.
- Examples in archive: tender 8/2026 for maintenance of the engineers' building / Amman station (18–25 Nov 2026); locomotive D398 spare parts tender (Oct 2026); legal consultancy/collection services tender (Oct 2026); and a land investment opportunity using BOT (Sep–Oct 2026).
- Classification is important: include procurement invitations, but classify BOT land investment separately from ordinary supply/works procurement. Preserve expired notices as archive/history, not as open opportunities.

### Aqaba Container Terminal (ACT / APM Terminals) — procurement route not yet verified
- Official ACT page: https://akamai.apmterminals.com/en/aqaba
- Official terminal overview confirms ACT is operated through the ADC/APM Terminals arrangement, but the pages reviewed did not expose a public tender/RFP listing.
- Status: operator identity and official website verified; tender-feed endpoint not verified. Do not ingest ACT as an active source until a first-party procurement route or JONEPS buyer records are independently confirmed.


## Aqaba Water, Greater Amman Municipality and remaining transport-regulator gaps — source verification (20 December 2026)

### Aqaba Water Company — first-party tender evidence confirmed
- Official domain: https://aw.jo/
- First-party tender notice PDF: https://aw.jo/wp-content/uploads/2026/09/اعلان-المناقصة.pdf
- The official PDF announces tender 14/M/2026 for fixed equipment, laptops and printers. It records document-sale deadline 24 Sep 2026, enquiries deadline 27 Sep, and bid submission deadline 6 Oct 2026 at noon. This is an expired notice in the 20 Dec 2026 snapshot.
- The notice provides procurement contact email procurement@aw.com.jo and identifies the company tender/supplies department. Tender documents cost JOD 25 and bidder eligibility/document requirements apply.
- Source status: an official first-party notice and document route are verified; a continuously updated consolidated tender index/feed is not yet verified. Monitor official site notices/PDFs only after checking pagination and stable URLs; do not infer a live feed from one PDF.

### Greater Amman Municipality — international tender portal and official-use warning
- Official portal: https://www.gamtenders.gov.jo/internationaltenders.aspx
- The page exposes a current international tender list with reference, issue date, bid guarantee and document price, plus pagination. Example: tender 1/1/2027 for supply, installation and operation of smart cameras and traffic monitoring/violation platform, dated 7 Dec 2026.
- Important official restriction displayed on the portal: online documents are for viewing only; companies wishing to participate must obtain the official version from the tender department even when the online copy is free.
- Integration notes: retain this notice as a first-party discovery source and preserve the official-document requirement. Validate each tender's deadline/status from its detail/official notice; do not rely on a generic “Current Tenders” section label. Separate international and local tender routes if both are monitored.

### Land Transport Regulatory Commission (LTRC) — contact and tender evidence, but no consolidated feed
- Official LTRC website: https://ltrc.gov.jo/
- An LTRC-hosted procurement/RFP PDF identifies the Tenders Committee, Amman office, tender@ltrc.gov.jo and the commission website. This confirms a first-party procurement contact and issuer identity, but the PDF is not itself proof of a current tender list.
- Separate central GTD/JONEPS notices can name LTRC as beneficiary rather than purchaser. Preserve purchaser, beneficiary and publishing platform as separate fields. Example already documented above: GTD central tender 2026/93 for Zarqa departure/arrival centre, with GTD as purchaser and LTRC as beneficiary.
- Status: no stable consolidated LTRC tender listing/feed verified in this pass. Do not activate a crawler against a guessed endpoint.

### National public-entity inventory — coverage checklist, not tender source
- Jordan General Budget Department entity/sector listing: https://www.gbd.gov.jo/en/releases/law-min/2025
- This official inventory enumerates additional public entities and companies across sectors, including Jordan Airports Company, Housing and Urban Development Corporation, Jordan Silos and Supply General Company, Samra Electric Power Company, Miyahuna, Aqaba Water, Jordan Food and Drug Administration, Jordan Atomic Energy Commission and others.
- Use the inventory as a completeness checklist to identify buyers whose tender channels still need first-party verification. It is not a tender notice feed and must never be ingested as tender content.
- Next research targets from this list: Jordan Airports Company, Housing and Urban Development Corporation, Jordan Silos and Supply General Company, Samra Electric Power Company, Jordan Atomic Energy Commission, Jordan Food and Drug Administration and Miyahuna.

### Verification and integration status
- Aqaba Water: official tender PDF verified; consolidated feed not verified; example notice expired.
- Greater Amman Municipality international portal: official list and viewing-only warning verified; each notice still needs detail/deadline validation.
- LTRC: official contact identity verified through its hosted RFP PDF; consolidated tender feed not verified.
- General Budget Department entity list: official coverage checklist only, not an opportunity source.
- None of these sources has been activated in production; no deployment or merge performed.


## Jordan public electricity generation and procurement notice families — 20 December 2026

### Samra Electric Power Company (SEPCO)
- Official open-tenders list: https://www.sepco.com.jo/en/tenders/1
- Official tender-news / lifecycle list: https://www.sepco.com.jo/ar/tenders-news
- The open-tenders page exposes tender number, title, guarantee value, document price, publication date, last date to purchase documents, closing date, status, extensions, details, and attachments. The Arabic tender-news page separately records publication and referral events. Treat these as distinct notice/lifecycle events and reconcile by exact tender reference; do not infer current availability from an old page snapshot.
- Snapshot checked 20 Dec 2026: visible entries include 108/2026 and 107/2026 with closing dates in November 2026 (already elapsed), and lifecycle records such as referral for 75/2026, 90/2026 and 89/2026. Do not show these as currently open without a fresh detail/amendment check.
- Source suitability: first-party source verified; public listing structure is suitable for a source adapter after pagination, detail pages, attachment links, date parsing, and update behavior are technically tested. No production activation.

### JONEPS prequalification invitation feed
- Official route: https://www.joneps.gov.jo/ep/invt/selectListPQAL.do?menuId=EP03000000
- Separate feed for prequalification invitations; observed 8 records in the 20 Dec 2026 snapshot. Examples include Customs Department prequalification for electronic systems and equipment (2026001336-01) and Ministry of Digital Economy SANAD AI interactive-chat platform prequalification (2026001574-04).
- Keep prequalification distinct from ordinary tender invitations, RFQs, EOI, annual procurement plans, and awards. Capture buyer, exact invitation number, title, publication date, deadline if present, source URL, and attachments; blank deadlines remain unknown rather than guessed.

### Social Security Corporation (SSC) — discovery evidence, not a verified independent source
- A Ministry of Digital Economy and Entrepreneurship official tender detail page records procurement 25/eGovt/2026 for business-process reengineering of SSC, with documents and a JONEPS participation route. The listed submission date was 22 July 2026 and has passed by this snapshot: https://www.modee.gov.jo/En/TendersAdvancedDetails/Business_Process_Reengineering_Social_Security_Corporation_SSC
- This confirms SSC can be the beneficiary / subject of procurement issued through another purchasing entity; it does not establish an independent SSC tender feed. Do not create a standalone SSC source until its own official procurement page is found and verified.

### Central procurement source boundaries
- GPD official homepage explicitly says its displayed bids are previous/archived and current bid information is on JONEPS: https://www.gpd.gov.jo/Default/EN/
- JONEPS remains the central current invitation source; preserve its separate invitation, prequalification, EOI, and annual-plan families rather than collapsing them into one undifferentiated tender stream.


## Jordan electricity distribution, NEPCO refresh and procurement platform boundaries — 20 December 2026

### Irbid District Electricity Company (IDECO)
- Official tenders page: https://www.ideco.com.jo/ideconewsite/Tenders
- The official listing exposes 10 available tenders in the snapshot and document-download links. Examples include 104/2026 and 105/2026 closing 13 Jan 2027, call-off contracts 94/2026 and 90/2026 closing 30 Dec 2026, and 103/2026 closing 6 Jan 2027.
- The page states publication dates are unspecified for these entries and bidder participation requires purchasing documents, guarantees, and physical submission requirements. Preserve publication_date as unknown; capture deadline and document link separately. Verify current details/attachments before declaring open.
- Source suitability: first-party listing verified; adapter candidate after pagination, details/downloads, and refresh tests. No production activation.

### Electricity Distribution Company (EDCO)
- A third-party company profile confirms EDCO is a Jordan electricity distribution utility and describes its operating area, but it is not a tender notice source: https://www.kec.jo/electricity-distribution-company-edco
- EDCO's alleged official bids route surfaced as https://edco.jo/BidsPages/BidsAndTenders, but current list content was not independently verified in this pass. Keep it as a pending verification lead, not an active source.

### National Electric Power Company (NEPCO) — refreshed direct/JONEPS cross-listing
- Official direct tender list: https://www.nepco.com.jo/Tenders.aspx
- Snapshot checked 20 Dec 2026 includes 83/2026 (filters; closing 28 Dec 2026; JONEPS 2026005108), 82/2026 (power converters; closing 31 Jan 2027; JONEPS 2026005180), and 60/2026 (Marka New and Abu Nuseir 132/33 kV substations; closing 1 Feb 2027). Other current entries include 88/2026 (safety materials; JONEPS 2026005116; closing 28 Dec 2026) and 84/2026 (transmission-line modifications at phosphate railway crossings; closing 13 Jan 2027).
- A second result page also showed 72/2026 with closing date 20 Dec 2026 and 87/2026 with closing date 20 Dec 2026; treat deadlines as day-sensitive and recheck live page before presenting availability.
- Dedup rule: where NEPCO direct notice explicitly gives JONEPS number, retain one procurement record with both official source URLs and exact NEPCO/JONEPS identifiers. Preserve direct-page and central-platform details as provenance, not duplicate opportunities.

### Jordan Ministry of Water and Irrigation — pagination and stale-current safeguards
- Official page: https://mwi.gov.jo/AR/Modules/tenders
- The page labels itself currently offered and links separately to ended tenders; the snapshot shows 40 pages and includes older notices dated Sep/Oct 2026 alongside preliminary referral notices. A “current” section label is not sufficient to mark every row open.
- Adapter must classify invitation vs preliminary referral, inspect detail/amendment/deadline, paginate all 40 pages, and mark expired records from deadlines unless an official extension/cancellation changes lifecycle. No production activation.

### JONEPS central current feed and SMEHub boundary
- JONEPS homepage snapshot shows notices dated 7 Dec 2026, including works, supplies and services, supporting continued use as the central current public procurement feed: https://www.joneps.gov.jo/
- Petra's 15 Dec 2026 report describes SMEHub as a JEDCO-led platform for SME classification, support, financing and connection to government-contract opportunities; it is a business-support/supplier-access platform, not itself a verified tender notice feed: https://petra.gov.jo/webftp/index.php/en/news/jedco-launches-smehub-to-expand-business-access-to-government-contracts
- Third-party directory counts for SSC, EDCO, JEPCO, Miyahuna and other portals are not primary evidence and must not be imported as verified live-source counts. Confirm each claimed portal on the issuer's own domain before adding an adapter.

 
## Jordan water utilities — Aqaba Water and Miyahuna official evidence; EDCO limitation — 20 December 2026

### Aqaba Water Company (AW)
- First-party tenders archive: https://aw.jo/العطاءات/ (English/Arabic URL encoding may be required by clients); category archive: https://aw.jo/category/العطاءات/
- The official archive has multiple pages (5 pages in the snapshot) and records original notices, re-tenders, extensions, and separate contract/project announcements. Latest visible items in the 20 Dec 2026 snapshot include extension of sale for tender 27/A/2026 (posted 2 Nov 2026), legal services tender 72/A/2026 (28 Oct 2026), re-tender 64/A/2026 (28 Oct 2026), and construction/water tenders 2026/4/66, 2026/4/64, 2026/4/63 (18 Oct 2026). Do not mark any as open without reading the linked notice PDF and checking deadline/amendments.
- Example first-party PDF for tender 114/M/2026 shows sale deadline 24 Sep 2026, clarification deadline 27 Sep, and submission deadline 6 Oct 2026; expired by the current snapshot. Preserve exact Arabic/Latin reference variants and distinguish extension/re-tender events.
- Source suitability: verified first-party archive with pagination and downloadable attachments; adapter candidate after testing article pagination, detail pages, PDF extraction and update behavior. No production activation.

### Jordan Water Company — Miyahuna
- Official domain: https://www.miyahuna.com.jo/
- Official-domain tender documents exist under /ebv4.0/root_storage/ar/eb_tenders/, e.g. historical tender documents from 2024/2025. A public procurement announcement dated Aug 2026 hosted by Al-Rai lists Miyahuna notices C-P-26-047-A, O-P-26-091-A, O-P-26-070-A and O-P-26-022-A, and directs bidders to the company's official site and electronic registration. This is discovery evidence only; the newspaper copy is not the issuer's canonical notice.
- World Bank procurement notice JO-MWC-107-1-CW-RFP identifies Miyahuna as employer for Al Hizam DZ02 water-network design/build, deadline 20 May 2026 (expired). This confirms a separate financier/project notice route, not a current general Miyahuna tender feed.
- Do not yet mark Miyahuna's official listing as a verified live feed: the exact first-party index/listing endpoint and current pagination have not been confirmed in this pass. Search first-party domain for each notice and retain the official PDF URL as canonical only when matched.

### Electricity Distribution Company (EDCO) — unresolved
- The previously identified route https://edco.jo/BidsPages/BidsAndTenders could not be independently inspected for current list rows in this pass. Search results surfaced third-party aggregator entries and blocked/denied EDCO pages; these are not sufficient to certify a first-party active tender feed.
- Status: research lead only, not a verified source adapter. Do not import third-party claimed live counts or tender rows as official.

### Verification boundary
- Aqaba Water is now a confirmed first-party tender archive. Miyahuna has first-party historical document evidence but its live index remains unverified. EDCO remains unresolved. Keep source states distinct: verified_official_archive, official_document_only, and unverified_lead; none of these labels means production-integrated or active.


## Jordan JEPCO official tender list and source-status correction — 20 December 2026

### Jordan Electric Power Company (JEPCO)
- Official current-tenders route: https://www.jepco.com.jo/ar/Home/عرض-المناقصات-الحالية
- First-party page exposes a structured tender table with reference, description, non-refundable document price and delivery deadline. Search snapshot surfaced tenders 42/2026, 72/2026, 73/2026 and 74/2026; all displayed deadlines were in November 2026 and had passed by 20 Dec 2026.
- This corrects the earlier conservative note that JEPCO's page only showed old tenders: it is an official tender-list route and should be classified as a verified official listing/archive candidate, but the current snapshot did not prove any open opportunity. Recheck live rows and linked specifications before publishing availability.
- No production integration or activation.

### JONEPS and GPD cross-check — central procurement baseline
- JONEPS invitation search: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- Search snapshot showed 776 results across 78 pages, with fields for tender number, title, purchasing entity, tender type, publication date and bid deadline. This is a snapshot only, not a stable API contract or permanent count.
- The feed includes a mix of statuses and expired/cancelled notices; one visible example was marked cancelled despite a displayed date. Adapter must preserve explicit status, deadline, buyer and exact reference, and must not assume every row is open.
- GPD's official site explicitly directs users to JONEPS for current tender information and identifies its own displayed bid information as previous/archived: https://www.gpd.gov.jo/Default/Ar
- Therefore, avoid creating a second “current GPD feed” from the GPD archive pages; ingest current invitations from JONEPS and use GPD pages for historical notices, openings, referrals, and lifecycle evidence.

### Current-source verification notes
- JEPCO: first-party tender-list page verified; visible snapshot entries expired.
- IDECO: first-party listing verified; current dates need live detail checks.
- NEPCO: first-party listing verified and cross-references JONEPS tender IDs; deduplicate by exact procurement identity.
- JONEPS: central invitation feed verified; 776/78 is snapshot metadata only.
- No source in this section is production-active.


## Jordan central procurement governance and live-feed recheck — 20 December 2026

### JONEPS current invitation feed — fresh homepage snapshot
- Official portal: https://www.joneps.gov.jo/
- The 20 Dec 2026 search snapshot showed current notice rows dated 7 Dec 2026, including road patching, asphalt works for Al-Maarad Municipality, medical syringes, drainage/road works, interpretive heritage signage for Mafraq, and a 2027–2030 backup power-supply maintenance agreement. The homepage also exposes category filters for works, supplies, services, technical services and medicines.
- This is evidence that the central feed is being refreshed and covers multiple procurement categories; the visible homepage is not the complete inventory. Use the invitation list and its pagination/detail records as the ingestion route, not homepage snippets alone.
- Capture source timestamp and retrieval time; do not treat a search-engine crawl date or homepage row as a stable API contract.

### Government Procurement Department (GPD) — scope and source boundary
- Official site: https://www.gpd.gov.jo/Default/EN/
- The department describes its centralized role for supplies and consultancy services for government entities/units and links current bids to JONEPS. Its own displayed bid information is explicitly previous/archived.
- Keep GPD archive, medicine/supplies opening minutes, referrals and annual plans as historical/lifecycle or planning sources. Do not duplicate current JONEPS invitations as a separate current GPD feed unless a distinct first-party notice/reference is evidenced.
- Official department history states it is the administrative/legal successor to the General Supplies Department and Unified Procurement Department, and describes the unified procurement framework and e-procurement rollout. This is institutional context, not a separate tender source.

### Government Tenders Department (GTD) — works and technical-services boundary
- Official site: https://www.gtd.gov.jo/Default/En
- GTD describes its remit as managing procurement procedures for works and technical services. The site also links JONEPS e-bidding activation support, referred central bids and yearbooks.
- Distinguish GTD's role as purchaser/procuring entity for central works/technical-service tenders from JONEPS as the publication/e-procurement platform. Preserve both GTD notice/reference and JONEPS reference where present; do not create duplicates.
- Older homepage news items from 2018/2019 and legacy central tender notices are historical, not evidence of current invitations.

### Source-family model reinforcement
- The Jordan ingestion model must preserve: (1) issuer/procuring entity, (2) publication/e-procurement platform, (3) notice family (invitation, prequalification, EOI, annual plan), and (4) lifecycle event (extension, opening, referral, cancellation, award).
- A platform row is not automatically a new tender when it is a referral/opening/cancellation event; match on buyer + exact original reference and link the event to the canonical procurement record.
- No new source in this section has been technically integrated or activated in production.


## Jordan Ministry of Energy and Mineral Resources and independent-regulator procurement verification — 20 December 2026

### Ministry of Energy and Mineral Resources (MEMR)
- First-party tender PDF verified: https://www.memr.gov.jo/EBV4.0/Root_Storage/AR/EB_Tenders/TN1-M-Works-2026-EA.pdf
- The document is a re-tender notice dated 22 Oct 2026 for tender 1/م/أشغال/2026: design, supply, installation, operation and maintenance of grid-connected solar systems and auxiliaries for 500 homes of families of martyrs across the Kingdom. The notice specifies document purchase window 25–29 Oct 2026; that window has passed in the 20 Dec snapshot.
- This confirms MEMR publishes first-party tender documents on its own domain. The exact current tender index and pagination were not established in this pass. Classify as official_document_only pending verification of a current listing page; do not infer that this specific tender remains open.
- Preserve tender number exactly in Arabic and normalized form, issuing ministry, PDF URL, re-tender event, eligibility requirements, document sale dates and any subsequent JONEPS cross-reference if found.

### Energy and Minerals Regulatory Commission (EMRC)
- Official portal: https://www.emrc.gov.jo/Default
- Government trade portal identifies EMRC as a regulatory authority and provides official contact and service information, but this is not procurement evidence: https://tradeportal.customs.gov.jo/Contacts/75?l=ar
- No independent EMRC tender listing or procurement notice was verified in this pass. Keep as unverified_lead; check JONEPS buyer records and EMRC first-party site before treating it as a separate source.

### Jordan public procurement system — current snapshot and record families
- Official invitation list: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- Snapshot crawled in this research pass showed records such as 2026004658-01 (CARC, deadline 13 Dec 2026) and 2026005164-00 (Balasliye Municipality, deadline 17 Dec 2026). Both deadlines had passed by 20 Dec 2026; do not show them as open.
- A separate JONEPS EOI list is publicly accessible: https://www.joneps.gov.jo/ep/invt/selectListEOIAL.do. It includes EOI 2026004663-01 for an AI-powered quality-monitoring agent for government digital services, published 22 Nov 2026, with no deadline shown in the snapshot. Missing deadline must remain unknown.
- JONEPS page snapshot counts fluctuate (774 vs 776 in different crawls); never hardcode a result count. Paginate and store retrieval timestamp, source status, notice family, buyer and exact identifier.
- Procurement governance note: WTO's Jordan trade policy review explains the 2022 government procurement regulation, GTD responsibility for works/technical services, GPD responsibility for goods/consultancy, and JONEPS publication role. Use this as institutional context only, not as tender-source data: https://www.wto.org/english/tratop_e/tpr_e/s446_e.pdf

### JEDCO SMEHub boundary
- Petra's 15 Dec 2026 report describes SMEHub as an enterprise classification, support, financing and networking platform developed by JEDCO, in cooperation with GPD/GTD; it is not itself a tender-notice feed: https://petra.gov.jo/torrenttrader/index.php/en/news/jedco-launches-smehub-to-expand-business-access-to-government-contracts
- Do not ingest SMEHub company registrations or support programs as tender opportunities. It may be a future supplier onboarding/discovery integration, separate from official procurement notices.

### Status summary
- MEMR: first-party tender PDF confirmed; live index unverified.
- EMRC: regulator identity/contact confirmed; tender feed unverified.
- JONEPS EOI: separate official notice family confirmed.
- SMEHub: supplier support/classification platform, not a tender feed.
- None of these items has been technically integrated or activated in production.


## Jordan Customs procurement records and JONEPS notice-family verification — 20 December 2026

### Jordan Customs Department — buyer evidence through JONEPS
- Official JONEPS prequalification list: https://www.joneps.gov.jo/ep/invt/selectListPQAL.do?menuId=EP03000000
- The list includes Customs Department prequalification invitation 2026001336-01 for electronic systems/equipment for a command-and-control centre, published 28 Apr 2026; and Customs-related prequalification / EOI records routed through the Ministry of Digital Economy as purchasing entity.
- JONEPS EOI list: https://www.joneps.gov.jo/ep/invt/selectListEOIAL.do
- A third-party discovery result identified Customs tender 2026004882-01 for maintenance and technical support of patrol surveillance, published 2 Dec 2026 and closed 15 Dec 2026. Treat this only as a discovery lead until the exact record is opened and matched in the official JONEPS invitation detail; do not use the aggregator as the source of truth or copy its translated summary.
- Current conclusion: Customs is a confirmed buying/requesting entity in JONEPS notice families, but this does not establish a separate independent live tender feed. Its own tender-announcement page previously identified in research remains a first-party route to verify item-by-item and cross-link to JONEPS.

### JONEPS notice families — directly verified list pages
- Ordinary tender invitations: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- Prequalification invitations: https://www.joneps.gov.jo/ep/invt/selectListPQAL.do?menuId=EP03000000
- Expressions of interest (EOI): https://www.joneps.gov.jo/ep/invt/selectListEOIAL.do
- The three pages expose separate search fields and distinct records. Snapshot examples: prequalification 2026001574-04 (SANAD AI, Ministry of Digital Economy, published 9 Jun 2026; no deadline shown) and 2026001336-01 (Customs systems/equipment, published 28 Apr 2026; no deadline shown); EOI 2026004663-01 (AI quality-monitoring agent for government digital services, published 22 Nov 2026; no deadline shown).
- Missing deadlines must remain null/unknown, not inferred. The ordinary invitation list displays both the bid deadline and lifecycle-stage labels (inquiry, submission/opening, preliminary referral, final referral); these are different states/events, not separate procurements.
- A current ordinary invitation snapshot included CARC 2026004658-01 with deadline 13 Dec 2026 and Balasliye Municipality 2026005164-00 with deadline 17 Dec 2026; both deadlines had elapsed by 20 Dec 2026. This is a concrete reason to compute expiry and check extensions rather than trust that a record is visible in the list.

### GTD official notice document and attachment handling
- A GTD-issued JONEPS attachment for re-tender 2026/74 (third re-tender) describes an exploratory well project in Wadi Araba / Aqaba and instructs bidders to monitor JONEPS for addenda: https://www.joneps.gov.jo/um/attachment/f211a389-43f7-4f7d-b445-121b22c0cfe8/download
- Another GTD attachment dated 18 Nov 2026 specifies online submission through JONEPS and original bid-security delivery requirements; its submission/opening deadline was 16 Dec 2026 and has passed: https://www.joneps.gov.jo/um/attachment/e4b60867-a4c1-405d-a8e7-bd6c440c683f/download
- Adapter requirements: retain the original attachment URL and file metadata; extract dates and amendments from PDFs; distinguish purchaser from beneficiary/contract signatory; never mark a tender open based solely on a downloadable document or search-engine snapshot.

### Source-state boundary
- Customs buyer presence in JONEPS: confirmed.
- Separate Customs independent live tender feed: not established by this research pass.
- JONEPS ordinary / prequalification / EOI list pages: confirmed as distinct official notice families.
- All records in this section are research evidence only; no technical adapter has been implemented or production source activated.


## Jordan Unified Government Advertising Platform and Ministry of Public Works tender route — 20 December 2026

### Unified Government Advertising Platform (ADVS)
- Official platform: https://www.advs.gov.jo/
- Official tenders section: https://www.advs.gov.jo/Announcement/Home/Tenders
- The platform is operated under the Ministry of Digital Economy and Entrepreneurship and describes itself as a unified advertising service for government institutions to publish news, tenders, jobs and other government updates. It supports browsing by announcement type, institution and sector; the platform's guest guide describes keyword/institution/sector search and optional email/SMS alerts for user-selected interests.
- The platform homepage lists sector filters relevant to procurement (IT, construction, education, tourism, environment/agriculture, administrative/financial services, industry, water/sewerage, roads, health/laboratory supplies, security, furniture, transport/logistics, energy and others).
- Search indexing exposes a distinct tenders page but did not return tender rows in this snapshot; therefore classify ADVS as a verified official government discovery/announcement platform, but its current tender-list completeness, pagination, item details, attachments and stable machine-readable interface remain unverified. Do not count it as a replacement for JONEPS or assume every government tender appears there.
- Architecture: ingest ADVS tender announcements as a complementary discovery feed; match each item to JONEPS or the issuer's first-party notice by exact reference and buyer; preserve ADVS URL as an additional provenance URL. If no canonical issuer/JONEPS match exists, label source confidence accordingly and do not infer a tender deadline from the platform listing.
- Official platform guide: https://www.advs.gov.jo/uploads/Guests.pdf

### Ministry of Public Works and Housing (MPWH)
- Official tender listing: https://www.mpwh.gov.jo/ar/modules/tenders
- The official listing separates current/local tenders, ended tenders, bid-opening results, preliminary referrals, live broadcasts and directorate tenders. In the 20 Dec 2026 indexed snapshot, visible items included local tender (ش/2026/63) for supervision of server-room expansion at the Ministry of Foreign Affairs (03–16 Nov 2026), tender (ش/2026/61) for a central traffic-signal control system (03–18 Nov 2026), tender (ش/2026/60) for server-room works (29 Oct–16 Nov 2026), and tender (ش/2026/62) for road-intersection works in Mafraq (21 Oct–11 Nov 2026). These deadlines had passed by the snapshot date.
- The listing is one page in the indexed snapshot and exposes separate lifecycle sections. The MPWH route is a verified first-party source for its own tender notices and directorate-level opportunities; do not merge these into GTD notices unless buyer/reference evidence proves the same procurement. Cross-link with JONEPS where exact identifiers match.
- The Government Tenders Department is institutionally associated with MPWH, but its central tender notices and MPWH's own ministry/directorate notices remain distinct issuing/buyer records.

### Current verification boundaries
- ADVS: official government announcement platform confirmed; tender data feed completeness and extraction remain unverified.
- MPWH: first-party tender listing confirmed; snapshot records found were expired by 20 Dec 2026; current live availability requires detail/amendment checks.
- JONEPS remains the central procurement invitation platform; ADVS and ministry pages are complementary discovery/provenance sources, not assumed substitutes.
- No source in this section has been technically integrated or activated in production.


## Jordan Ministry of Agriculture and Public Security Directorate procurement sources — 20 December 2026

### Ministry of Agriculture (MoA)
- Official current-tenders page: https://www.moa.gov.jo/ar/modules/tenders
- The first-party page separates current tenders from ended tenders and showed two notices in the 20 Dec 2026 search snapshot: laboratory equipment for the National Agricultural Research Center tissue laboratories (11 Oct–9 Nov 2026; expired), and a ministry announcement with a displayed period 10 Mar–16 Dec 2026 (expired at snapshot time).
- The ministry's official announcement explains that suppliers must register in JONEPS for supplies tenders and with GTD for works tenders. This is a useful procurement-routing rule: retain MoA as the requesting/beneficiary entity, but preserve the actual purchasing entity and platform (JONEPS/GTD) from each specific notice.
- Source status: first-party tender page verified; the visible snapshot rows were expired. Detail pages and linked documents should be parsed before classifying each opportunity. Do not assume the MoA page is a complete substitute for JONEPS/GTD.

### Public Security Directorate (PSD)
- Official tenders landing page: https://psd.gov.jo/ar-jo/المحتوى/العطاءات/
- The official page exposes separate procurement families: central purchasing committee tenders, miscellaneous tenders, unified purchasing committee tenders, and works/technical services tenders. This is strong evidence of a distinct first-party PSD procurement route in addition to JONEPS.
- A contemporaneous public notice copy in Al-Ghad newspaper dated 6 May 2026 records PSD tender 73/ع م/أنظمة/2026 for vehicle AVL tracking units, and directs bidders to PSD's own website under Purchasing Department / Tenders / Central Tenders / Current Tenders for technical specifications and standard documents. The newspaper is discovery/corroboration only; the PSD website remains canonical.
- The PSD page could not be opened by the browser in this pass, so current item rows, pagination, document links and update frequency remain unverified. Classify as a verified official tender landing page with unverified current listing extraction; do not import newspaper copies as primary notices.
- Adapter should separately crawl each of the four tender families and retain tender number, exact title, buyer, issue date, sale/submission deadlines, security amount, document price, attachments, and later amendments/cancellations/referrals.

### JONEPS current-feed recheck (snapshot only)
- Official invitation list: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- A search snapshot showed 774 results across 78 pages; counts vary across crawls and must never be hardcoded.
- Visible examples included Rahab New Municipality tender 2026005156-00 (deadline 30 Dec 2026), Jordan University Hospital medical equipment via University of Jordan 2026005120-00 (deadline 4 Jan 2027), Ministry of Health dental-center works 2026005084-00 (deadline 22 Dec 2026), and GPD medical supplies for Prince Hamzah Hospital 2026005146-00 (deadline 3 Jan 2027). These are snapshot values and must be checked against live detail pages/amendments at retrieval time.
- The same page showed expired and cancelled records among the visible rows. Use explicit cancellation state and deadlines; visibility in a list is not equivalent to an open opportunity.

### Status summary
- MoA: official tender listing confirmed; visible records in this snapshot expired.
- PSD: official procurement landing page and four tender families confirmed; current feed extraction remains unverified.
- JONEPS: central current invitation list confirmed; 774/78 is a variable snapshot count only.
- No source in this section has been technically integrated or activated in production.


## Energy sector follow-up — renewable energy, oil and gas (20 December 2026)

### Renewable-energy procurement ownership and discovery
- Ministry of Energy and Mineral Resources (MEMR) Renewable Energy & Energy Efficiency Directorate is a policy/coordination and tender-document preparation stakeholder. Its official mandate expressly includes participating in and supervising preparation of tender documents and/or direct proposals for renewable-energy projects. Official directorate page: https://www.memr.gov.jo/EN/ListDetails/Directorates_and_Units/51/15 . Treat MEMR as an issuer only when a specific notice identifies the Ministry as issuer; do not automatically attribute every renewable project to MEMR. (Web research: turn606689search11.)
- The Al-Mujib 450 MW pumped-hydro storage RFQ is a confirmed Ministry of Investment / PPP Unit procurement, not a generic MEMR tender. The official announcement dated 15 October 2026 states BOOT/PPP structure, two-stage RFQ then RFP, document fee JOD 1,000, and qualification submission deadline 18 January 2027 at 12:00 Jordan time. Documents are requested by email with company registration and transfer receipt. Keep this as a separate PPP/RFQ notice and preserve the access-fee and document-access constraints; do not imply the RFQ pack is freely downloadable. Official notice: https://www.pppu.gov.jo/En/NewsDetails/Request_for_Qualification_RFQ_Announcement . (Web research: turn606689search4.)
- EBRD project summary describes support for implementing wind, solar PV and battery-storage tenders in Jordan, disclosed 17 September 2025. This is useful programme/context evidence, not itself a Jordan tender invitation. (Web research: turn606689search10; https://www.ebrd.com/home/work-with-us/projects/tcpsd/22084.project-summary-document.html.)
- GOPA project summary refers to three competitively tendered wind, solar and battery-storage projects in Jordan. Treat as programme discovery/context only until each official procuring entity publishes an actual notice. (Web research: turn606689search0; https://www.gopa.eu/en/projects/flagship/jordan-wind-solar-storage-tenders/.)

### Petroleum and gas company first-party sources
- National Petroleum Company (NPC): official English homepage https://npc.com.jo/Default/EN/ exposes a Tenders navigation item and states that the Government Investment Management Company holds 99.9% of its capital. NPC's official fraud warning says its tenders are published in official newspapers and on its official website, and warns suppliers not to pay unofficial intermediaries for supplier-list inclusion. The current tender listing/detail endpoint and machine-readable pagination remain unverified; do not mark the source technically integrated. (Web research: turn606689search8 and turn606689search14.)
- Jordan Petroleum Products Marketing Company (JPPMC / Jopetrol): official bids page https://www.jppmc.jo/en/Bids exposes a dedicated list with 2026 entries including tender 3/2026, and bids 23/2026, 25/2026, 44/2026 and 49/2026. This is a distinct petroleum-products marketing company and must not be conflated with Jordan Petroleum Refinery Company. Listing detail, current status, deadlines and pagination need per-notice validation before ingestion. (Web research: turn606689search12.)
- Jordan Petroleum Refinery Company (JPRC): official current-tenders page https://jopetrol.com.jo/En/Modules/Tenders returned “There are no current tenders” in the 20 December 2026 search snapshot. This is a time-specific empty result, not evidence that the company never publishes tenders. Its official PDF archive/search results also show tender documents with submission rules; capture each tender's actual PDF and closing date. A separate August 2026 news report is only a discovery lead and must not replace the company's own listing. (Web research: turn606689search13, turn606689search18, turn606689search5.)
- JPRC's future-plans page describes its wholly owned LPG manufacturing/filling subsidiary and ongoing gas storage projects; this is corporate/project context, not a procurement notice. Track subsidiary-issued tenders separately only when an official notice confirms the issuer. (Web research: turn606689search15.)

### Electricity distribution / renewables ownership cautions
- EDCO and IDECO are related but distinct electricity distribution companies. The ownership history surfaced by KEC states EDCO acquired 55.4% of IDECO in 2009; do not treat the two tender feeds as one issuer. Their earlier official tender-listing routes remain candidates from the existing inventory, but this search did not establish a new current first-party listing or API for either. (Web research: turn606689search6 and turn606689search7.)
- Baynouna Solar is a project company established with Masdar (70%) and Taaleri Energia (30%); NEPCO is the electricity buyer under a 20-year PPA. This identifies project stakeholders but does not establish Baynouna as a public procurement issuer or confirm a tender feed. (Web research: turn606689search3.)

### Integration and lifecycle rules
- Keep separate source records for MEMR, Ministry of Investment/PPPU, NPC, JPPMC, JPRC, EDCO and IDECO; normalize cross-posted notices only when issuer/buyer plus exact tender reference establish identity.
- Distinguish procurement notices from policy pages, programme announcements, project profiles, supplier warnings, future plans, and media coverage. The latter are discovery/context sources, not ingestible tender notices.
- Current search evidence confirms official discovery routes for MEMR's remit, PPPU's Al-Mujib RFQ, JPPMC's bids list, NPC's tenders navigation, and JPRC's current-tenders page. It does not yet prove automated extraction, attachment retrieval, pagination, amendment tracking, or production activation for these sources.
- No production source was activated and no application deployment or branch merge was performed in this research update.


## Water utilities, National Electricity Company and renewed petroleum-source check (20 December 2026)

### Ministry of Water and Irrigation / Water Authority / Jordan Valley Authority
- The Ministry of Water and Irrigation's official Arabic currently-offered tenders page is a substantive first-party listing with 40 pages in the 20 December 2026 snapshot. It exposes notice titles, issue/publication dates, references, pagination, and separate expired-tender and preliminary-referral links. Examples visible in the snapshot include Water Authority fuel supply tender 37-Supplies-2026 (dated 25 October 2026), JO-JVA-064-CS-QCBS (dam-safety archiving and decision-support consultancy), and FARA-8-2026 / FARA-10-2026 (Jordan Valley water well / master-plan procurement). The English page returned no current tenders, while the Arabic page exposed the listings; use the Arabic route as the currently evidenced discovery path and do not interpret the English empty page as proof that the Ministry has no tenders. Official page: https://www.mwi.gov.jo/ar/modules/tenders . (Web research: turn579204search1 and turn579204search0.)
- Treat the Ministry, Water Authority of Jordan (WAJ), and Jordan Valley Authority (JVA) as distinct issuer/organizational identities inside the same ministry ecosystem. The examples above show notices whose titles identify WAJ or JVA; do not collapse them into one buyer merely because they appear on the Ministry portal. Store portal as discovery channel and the notice's named procuring entity as issuer/buyer where the document confirms it.
- Aqaba Water Company is an independent, financially and administratively autonomous water/wastewater company. Its first-party tender archive has a dedicated category and a multi-page sequence of dated posts with downloadable attachments; the 20 December snapshot shows 2026 tender notices and extensions/re-tenders, including 27/A/2026, 72/A/2026, 64/A/2026 and 2026/4/66. Preserve each re-tender and extension as a lifecycle event linked to the original notice, not as a duplicate new tender unless the reference/subject confirms a new procurement. Official archive: https://aw.jo/category/العطاءات/ . Company identity/mandate: https://aw.jo/ . (Web research: turn579204search2 and turn579204search8.)
- The archive also contains non-procurement or non-standard opportunities (e.g., scrap sale auction and service-operation concessions). Classify sale/disposal auctions and operating concessions separately from ordinary purchase/construction tenders, but retain them if TenderHub's opportunity scope includes them. (Web research: turn579204search2.)

### National Electricity Company (NEPCO) live listing — current examples and cross-post rules
- NEPCO's official tender listing is live and provides tender reference, title, issue/closing dates, copy fee, and in some cases explicit JONEPS reference. The 20 December 2026 snapshot shows 88/2026 closing 28 December 2026 (general safety supplies; JONEPS 2026005116), 86/2026 closing 31 January 2027 (transformer-oil testing equipment), 84/2026 closing 13 January 2027 (transmission-line engineering works), and 60/2026 closing 1 February 2027 (two 132/33 kV substations). It also shows 87/2026 and 72/2026 with closing dates 20 December 2026; at the snapshot date they are deadline-day records and must not be displayed as open after the deadline without an extension. Official page: https://nepco.com.jo/tenders.aspx . (Web research: turn579204search3.)
- Where NEPCO explicitly supplies a JONEPS number, preserve both source links and map to one canonical procurement record only after the matching issuer/reference/title has been confirmed. Do not drop NEPCO's additional closing details or document-fee information when JONEPS is the central transaction channel.

### JPRC and NPC updated first-party tender lists
- Jordan Petroleum Refinery Company (JPRC) does have current notices in the 20 December 2026 snapshot, contrary to an earlier empty search snapshot. Its official Arabic listing shows 72/2026 (civil works, closes 29 December), 252/2026 (sale of three used oil-distribution trucks, extension, closes 24 December), 36/2026 (fire-network upgrade, closes 5 January 2027), 75/2026 (sanitary-facility rehabilitation, closes 22 December), and 73/2026 (UPS systems, closes 12 January 2027), among others. It also requires supplier-portal registration and electronic payment for tender copies. The page mixes procurement with asset-disposal auctions; classify them separately. Official page: https://jopetrol.com.jo/ar/modules/tenders . (Web research: turn579204search4.)
- National Petroleum Company (NPC) official Arabic listing shows central and subsidiary tenders, including 2026 notices dated 13 December and 1 December. This confirms an actual first-party listing route, beyond merely a navigation label; details, deadlines, attachments, and pagination still require per-notice inspection. Official page: https://npc.com.jo/AR/Modules/Tenders . (Web research: turn579204search5.)

### Samra / CEGCO source status and integration gaps
- Samra Electric Power Company's official open-tenders page is a first-party listing with structured columns for tender number/name, guarantee, document price, publication date, purchase deadline, closing date, status, extensions, and details. The 20 December research snapshot's visible entries have November 2026 deadlines and are therefore historical/expired by 20 December unless a later extension exists. Do not trust the “Open Tenders” page label alone; compute status from deadline plus subsequent extension/cancellation/award evidence. Official page: https://www.sepco.com.jo/en/tenders/1 . (Web research: turn579204search6.)
- CEGCO's official corporate site exposes a Tenders navigation item, but this search did not retrieve a current tender listing or confirm its pagination/detail path. Record as a first-party discovery lead with extraction route pending, not a technically integrated feed. Official homepage: https://cegco.com.jo/ . (Web research: turn579204search7.)

### Technical status
- Confirmed first-party listing/discovery pages in this update: MWI Arabic tender listing; Aqaba Water tender archive; NEPCO live tender listing; JPRC Arabic current tenders; NPC Arabic tender listing; Samra open-tenders listing. CEGCO has an official tender navigation but its listing route remains unresolved.
- Not yet verified by this research alone: stable API/RSS, pagination crawl correctness, attachment download/retention, amendment/cancellation extraction, legal reuse rights, or automated daily update tests. These must be tested before labeling any source technically integrated or production-active.
- No production source was activated; no merge or deployment was performed.


## Jordan Customs, Social Security, JONEPS buyer coverage and national entity cross-check (20 December 2026)

### Jordan Customs Department (JCD)
- Official Arabic Customs announcement page confirms direct first-party tender announcements, including re-tendering maintenance of Customs generators and rehabilitation of part of the Ma'an escort-section wall. Official notice: https://www.customs.gov.jo/Ar/NewsDetails/إعلان_طرح_عطاءات . (Web research: turn341281search0.)
- Official English Customs page also publishes expressions of interest. One GIS market-sounding notice explicitly says it is exploratory and does not constitute a commitment to issue a tender or contract; classify it as EOI/market sounding, not an open tender. Official notice: https://www.customs.gov.jo/En/NewsDetails/Statement_of_Interest . (Web research: turn341281search7.)
- JONEPS EOI results also contain Customs-related notices, including customs equipment and a logistics/operations/maintenance project at the new Amman Customs Center. Preserve JONEPS transaction references separately from the Customs announcement URL; link only when exact issuer/reference/title establish the same notice. (Web research: turn609686search2.)
- Technical gap: no stable Customs tender index pagination, attachment crawl, or amendment history was verified in this pass. Mark first-party notice route discovered, extraction pending.

### Social Security Corporation (SSC)
- An official Ministry of Digital Economy and Entrepreneurship tender-detail page for SSC's “Business Process Reengineering” procurement identifies SSC as the procuring entity, gives reference 25/eGovt/2026, dates and status “Bids Evaluation”, and links the procurement to JONEPS for participation. Attachments include the signed tender invitation, RFP, sample agreement, and Q&A addendum. This is a confirmed official cross-agency notice page and confirms JONEPS as the transactional channel for this example. Official detail: https://www.modee.gov.jo/En/TendersAdvancedDetails/Business_Process_Reengineering_Social_Security_Corporation_SSC . (Web research: turn341281search2.)
- A third-party procurement index reports a dedicated SSC tender hub and lists multiple late-December 2026 closing dates, but that is not first-party evidence. Do not import its tender titles, dates, or “open” statuses as verified until matched against SSC's own site or JONEPS. (Web research: turn341281search3 and turn341281search4.)
- Technical gap: SSC's direct procurement listing URL and pagination were not confirmed in this pass. Record SSC as a buyer that can be found through JONEPS and official MoDEE notice detail, not as an independently integrated SSC feed.

### JONEPS notice families and procurement-law cross-check
- JONEPS homepage snapshot dated 7 December 2026 exposes current invitation examples across works, supplies, and services, including municipal works, medical supplies, road works, heritage interpretation signage, and multi-year maintenance of Eaton backup power equipment. This confirms that the national feed spans many buyer types and categories; do not use the homepage's short “latest notices” block as a complete inventory. Official portal: https://www.joneps.gov.jo/ . (Web research: turn609686search0.)
- JONEPS EOI list is a distinct notice family and currently displays seven results in the captured snapshot, including a 22 November 2026 government digital-services AI quality-monitoring EOI, 2026 Customs equipment procurements, and historical National Cybersecurity Center and Customs EOI notices. Keep EOI separate from ordinary invitations and preserve empty/missing deadlines rather than inferring them. Official list: https://www.joneps.gov.jo/ep/invt/selectListEOIAL.do . (Web research: turn609686search2.)
- The Government Procurement Department itself explicitly says its displayed bid information is previous/archived and directs users to JONEPS for current bid information. This supports the rule that GPD archive pages are historical evidence, not the live source of current bids. (Web research: turn609686search1 and turn341281search10.)
- WTO's Jordan trade-policy review describes the 2022 procurement regulation framework, roles of GTD (works and technical services) and GPD (goods and consultancy), and JONEPS as the transparency publication system. Treat this as legal/structural background; check the currently applicable Jordanian legislation and each notice for operational exceptions before encoding hard rules. (Web research: turn609686search13.)
- The General Budget Department's government-websites directory lists ministries, sub-entities, and other public bodies including Free Zones Corporation, Jordan Customs, JEDCO, Jordan Post, NEPCO, CEGCO, EDCO, TRC, Royal Medical Services, and others. The directory is dated 2016, so use it as a discovery seed only, not as a current complete entity register. (Web research: turn609686search4.)

### JEDCO / SMEHub classification
- Petra's 15 December 2026 report describes SMEHub as a national SME classification, business-support, and government-contract access platform launched by JEDCO with MoITS, GIZ, GPD, and GTD cooperation. This is not evidence that SMEHub itself publishes procurement invitations. Keep it as supplier onboarding / business-support context, not a tender feed. (Web research: turn609686search5.)

### Source maturity and next gaps
- First-party routes confirmed in this update: Customs tender announcement; Customs EOI notice; official MoDEE tender detail for SSC buyer; JONEPS invitation and EOI lists; GPD archive/current-source redirect.
- Not confirmed in this update: Jordan Post tender feed, Free Zones Corporation tender feed, independent SSC index, Customs structured pagination, and direct tender pages for all entities in the old GBD directory. Keep these in the unresolved gap register and continue only with official evidence.
- Do not use third-party portal counts as national totals or as proof of source completeness. Do not mark any source technically integrated until crawl, attachments, amendment tracking, deduplication, and repeat-update tests pass.
- No production source activation, merge, or deployment was performed.


## Jordan Post and Free & Development Zones Group follow-up — official evidence vs discovery leads (20 December 2026)

### Jordan Free and Development Zones Group (JFDZ)
- The official JFDZ website hosts a formal service card for applying to tenders issued by the Free Zones Company. It identifies service code JFDZ-010, the tender/supplies department, eligible business categories, online application channel, and the official contact email Tenders@jfdz.jo. It also lists tender-document fees by procurement value and electronic payment through e-Fawateercom. This is strong first-party evidence that the group has a formal tender process and a dedicated tenders function. Official service-card PDF: https://www.jfdz.jo/EBV4.0/Root_Storage/AR/1التقديم_على_العطاءات-المناطق_الحرة.pdf . (Web research: turn529141search11.)
- An older official JFDZ social post also announced an ERP tender, but because it is several years old it is historical evidence only, not a current open notice. (Web research: turn529141search2.)
- A 2026 General Budget Department chapter identifies the Free and Development Zones Group as a government-owned private shareholding company and describes planned infrastructure works and investment priorities. This is useful for mapping potential buying divisions/projects, but budget plans are not tender invitations. Official chapter: https://gbd.gov.jo/uploads/files/gbd/law-min/2026/en/8183.pdf . (Web research: turn966157search13.)
- Source classification: official tender-service/procedure verified; a current public tender index, notice pagination, attachment archive, and machine-readable feed were not found in this search. Do not mark JFDZ as a live tender feed or technically integrated. Keep as an official issuer/procurement contact lead and monitor JONEPS plus the group's own announcements.

### Jordan Post Company
- This pass found several 2026 Jordan Post tender descriptions only on third-party aggregator pages, including a buffet/e-commerce-center operation notice (14 October 2026), surveillance-system supply/modernization (26 October 2026), and postal-box bags (11 November 2026). These are discovery leads only: no official Jordan Post notice URL, original tender reference, attachment, or official current listing was confirmed. Do not ingest the aggregator's reference numbers, values, status badges, or deadlines as authoritative. (Web research: turn966157search4, turn529141search5, turn529141search6.)
- The official JONEPS tender search interface exposes buyer and requesting-entity filters, making buyer-name searches for “شركة البريد الأردني” / “Jordan Post Company” a practical verification step. The public snapshot retrieved here did not itself establish a matching Jordan Post row. Official search: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do . (Web research: turn966157search1.)
- Source classification: Jordan Post is a target buyer/entity with unverified direct tender feed; aggregator references remain unverified until matched to an official notice or JONEPS record.

### National discovery and coverage controls
- JONEPS' public invitation search includes filters for buyer, requesting entity, tender type, category, status, publication date, and bid deadline; this supports systematic entity-by-entity coverage checks rather than relying on the homepage's latest-notices panel. Official invitation search: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do . (Web research: turn966157search1.)
- JONEPS also exposes a distinct EOI list; keep it separate from invitation notices and do not infer missing deadlines. Official EOI list: https://www.joneps.gov.jo/ep/invt/selectListEOIAL.do . (Web research: turn966157search2.)
- The current GPD website explicitly says its displayed bids are previous/archived and directs users to JONEPS for current bids. Preserve GPD's medicines/supplies opening, referral and archive pages as lifecycle/history supplements, not the sole current tender source. (Web research: turn966157search3.)
- The official 2016 Government Websites directory is stale and cannot serve as a complete current entity register; use it only as a seed list. The 2026 budget chapter and recent official institutional material provide more current leads, but a current authoritative all-public-entities directory and a complete buyer-name crosswalk remain outstanding. (Web research: turn966157search12 and turn966157search13.)

### Resulting gap-register updates
- JFDZ: official tender procedure/contact verified; current listing and machine-readable notice feed not verified.
- Jordan Post: third-party notice leads found; official notice/listing and JONEPS buyer match not verified.
- National buyer coverage: JONEPS filter capability verified; exhaustive query of all known buyer aliases and requesting entities still required.
- No source in this section is technically integrated or production-active. No merge or deployment was performed.


## JONEPS buyer cross-check and public-procurement rollout coverage (20 December 2026)

### Jordan Post — buyer evidence strengthened, tender feed still not established
- JONEPS annual procurement-plan search now exposes a row for “شركة البريد الاردني” (Jordan Post Company), plan reference A4202500076-00, financial year 2026, published 26 February 2026. This confirms Jordan Post appears as a named planning entity in JONEPS; it does not by itself confirm an open tender invitation or a direct Jordan Post tender listing. Official annual-plan search: https://www.joneps.gov.jo/ep/prpn/selectListPrcureAnnuPlanAL.do . (Web research: turn692948search3.)
- Continue treating third-party Jordan Post tender descriptions as discovery-only until matched to a JONEPS invitation or original Jordan Post announcement. The previous gap is narrowed from “buyer not found” to “buyer present in annual plan; invitation-level match and direct feed unresolved.”

### JONEPS procurement categories and current public listings
- JONEPS current invitation search supports filtering by buyer and requesting entity, tender type, financial year, status, publication date, bid deadline, classification and stage. A 20 December snapshot of the homepage shows 776 invitations across 78 pages; this is a dated snapshot, not a stable total. (Web research: turn692948search5 and turn692948search7.)
- Example rows dated 9 December 2026 include Jordan University medical equipment tender 2026005120-00 (deadline 4 January 2027), Ministry of Health dental-centre works 2026005084-00 (deadline 22 December 2026), and Ministry of Health consumables tender 2026003555-10 (deadline 14 December 2026, expired by 20 December absent a later amendment). These illustrate why deadlines must be recomputed against current date and amendment events rather than trusting an “open” stage label. (Web research: turn692948search5.)
- JONEPS exposes a separate prequalification list (8 results in the captured view) and a separate EOI list (7 results in the captured view). Keep invitation, prequalification, EOI, and annual procurement plan as four distinct notice/resource families; a plan or EOI is not an ordinary tender invitation. (Web research: turn692948search1 and turn692948search4.)

### National procurement rollout and entity register implications
- A World Bank-supported government procurement assessment document states that JONEPS rollout was planned for 109 agencies (excluding public universities, hospitals and municipalities), with goods coverage for all 109 and works coverage for 81. This is useful as a dated implementation-planning reference, not proof that every agency is currently fully onboarded. It explains why public universities, hospitals and municipalities need separate coverage checks rather than assuming the central rollout includes them. (Web research: turn692948search14.)
- The Government Procurement Department (GPD) states that its displayed bids are previous/archived and directs users to JONEPS for current bids. Its medicines and supplies opening, referral, and archive sections remain lifecycle/history supplements. GPD describes its unified purchasing role for medicines and supplies for the public health sector, including Ministry of Health, Royal Medical Services and Jordan University Hospital; do not conflate the joint procurement department with each hospital/health institution as buyer. (Web research: turn692948search6.)
- JONEPS public pages include legal/procurement complaint decisions from 2026 and active category navigation (works, supplies, services, technical services and medicines). Keep official procurement legislation and complaint decisions available as policy/context records, but do not ingest them as tender invitations. (Web research: turn692948search0.)

### Coverage-control decision
- Add a buyer crosswalk table to the future source registry: canonical buyer name, Arabic aliases, English aliases, parent institution, procurement channel (JONEPS/GTD/GPD/direct portal), notice family, and verification level.
- Do not mark Jordan Post as a verified tender feed yet: annual plan entry is confirmed; tender invitation row and direct feed remain unresolved.
- Exclude no university, hospital, or municipality merely because it is outside the 109-agency rollout reference; audit each through JONEPS and its own official procurement page.
- No source in this section is technically integrated or production-active. No merge or deployment was performed.


## Universities, hospitals and municipalities — current JONEPS evidence and direct-source boundaries (20 December 2026)

### JONEPS confirms buyer coverage across the three excluded/independently audited groups
- The official invitation list snapshot includes Jordan University as buyer for medical equipment tender 2026005120-00, published 9 December 2026 with bid deadline 4 January 2027. This is a direct current example of a public university buyer on JONEPS. Official row/list: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do . (Web research: turn741219search1.)
- The same official list includes Ministry of Health tender 2026005084-00 for a dental specialty centre at Al-Tawal Al-Janoubi Health Centre, deadline 22 December 2026, and tender 2026005146-00 for cardiac/electrophysiology and paediatric interventional catheterization supplies for Prince Hamzah Hospital, deadline 3 January 2027, with Government Procurement Department shown as purchasing entity. Preserve the distinction between the end-user hospital and the central purchasing entity. (Web research: turn741219search1.)
- The official list also shows New Rehab Municipality tender 2026005156-00 for a multi-purpose hall, deadline 30 December 2026, and several other municipal buyer rows. This confirms that municipalities do appear in JONEPS; it does not establish that every municipality's full procurement is exclusively on JONEPS. (Web research: turn741219search1.)
- JONEPS search page explicitly supports separate “purchasing entity” and “requesting entity” fields, plus category, status, financial year, method, stage, publication date and bid-deadline filters. Use both buyer and requesting-entity fields when building entity crosswalks; the purchaser can differ from the beneficiary/end-user. (Web research: turn741219search2.)

### Jordan University Hospital (JUH) — direct local procurement channel
- Jordan University Hospital's official-hosted purchase-request PDFs explicitly direct suppliers to the hospital website for local purchase announcements and identify its Tenders and Supply Department. Example request 226000002 shows a 25 January 2026 deadline and official supplier submission/contact rules; an earlier request 225000124 shows the same department and an official purchasing email. These are historical examples and prove the local purchasing channel exists, not that either notice remains open. Official documents: https://hospital.ju.edu.jo/tender_sub/226000002.pdf and https://hospital.ju.edu.jo/tender_sub/225000124.pdf . (Web research: turn741219search13 and turn741219search11.)
- Current listing/index path on the hospital website remains unverified in this pass. For current opportunities, cross-check the hospital's local announcements and JONEPS using the exact buyer/requesting entity. Avoid importing third-party aggregator records as confirmed notices.
- GPD's own description states its joint purchasing remit covers medicines and medical supplies for the public health sector, including Ministry of Health, Royal Medical Services and Jordan University Hospital. Therefore classify central joint-procurement notices under GPD as purchaser when the official notice says so, and preserve the beneficiary institution as a separate field. (Web research: turn741219search3 and turn741219search12.)

### Royal Medical Services and UN procurement separation
- A UNOPS/UNGM notice for Royal Medical Services hospitals (ITB/2025/57065) is an international-organization procurement route, published in April 2025 with a May 2025 deadline. It is expired historical context, not a current Jordan-government invitation. Keep UNGM as a separate international procurement source and record RMS as beneficiary/end-user only when the notice identifies it. (Web research: turn741219search5.)
- This pass did not establish a current direct RMS tender index or a new live RMS invitation. Continue checking the official RMS website and JONEPS/GPD with the correct distinction between buyer, requesting entity and beneficiary.

### Municipal coverage: what can and cannot be concluded
- Current JONEPS evidence includes New Rehab Municipality with deadline 30 December 2026 and other municipalities, while the annual procurement-plan list includes Greater Mafraq Municipality plan A4202600030-00 and Mazar Municipality plan A4202600017-00. These prove presence in JONEPS records, but an annual plan is not an invitation and no single central portal result proves complete municipal coverage. (Web research: turn741219search1 and turn741219search6.)
- Keep existing municipality-specific direct portals (Greater Amman, Irbid, Ma'an, Petra/PDTRA, Aqaba-area entities, Salt, etc.) as separate source routes where independently verified. For each municipality, compare JONEPS buyer alias, direct municipal tender page, archive, and opening/referral notices; preserve cross-post links only after reference matching.

### Coverage and technical status
- Verified current official JONEPS examples now exist for public university, health-sector and municipal procurement. Direct local hospital notices are evidenced by official PDFs, but the live hospital listing route remains unresolved.
- Do not infer that all universities, hospitals, or municipalities are comprehensively covered from the examples. Maintain one row per legal buyer and separate requesting entity/beneficiary, plus direct portal and central-system routes.
- No automated crawling, attachment ingestion, pagination test, lifecycle reconciliation, or production activation was executed in this research pass. No merge or deployment was performed.


## Further university and municipal source verification — German Jordanian University and JONEPS snapshot (20 December 2026)

### German Jordanian University (GJU)
- GJU's official website has a dedicated Tender content section and published a 2026 tender entry for cleaning services for university buildings and facilities. The page identifies the Main Purchase Committee, date 4 November 2026, document attachment, and procurement reference 2026004558. This confirms a direct first-party university tender publication route, not merely a JONEPS buyer listing. Official detail: https://www.gju.edu.jo/content/tender-22911 . (Web research: turn942647search2.)
- GJU's official tender inquiry page identifies separate contacts for works tenders and gives the works.tenders@gju.edu.jo mailbox. This supports separate works-vs-supplies/cleaning notice channels and should be stored as contact metadata, not a tender notice. (Web research: turn942647search4.)
- A separate official GJU PDF for tender 1/ل/2026 (maintenance supplies) states a document purchase period ending 27 August 2026 and a bid deadline of 9 September 2026. This is historical by the 20 December 2026 review date; preserve as an archive record and do not show as open. (Web research: turn942647search14.)

### JONEPS municipal and university rows — lifecycle safeguards
- The current official JONEPS list snapshot contains Jordan University as purchasing entity for a food-service/supplies tender 2026004729-01, published 9 December 2026 with deadline 28 December 2026; it also shows a Jordan University medical-equipment row in the same page snapshot. These are direct university-buyer examples; confirm each detail page before presenting full title/attachments. (Web research: turn942647search0 and turn942647search1.)
- The same JONEPS snapshot contains New Rehab Municipality tender 2026005156-00 (multi-purpose hall, deadline 30 December 2026), and municipality records including Al-Basiliya and Hosha. A separate row for Al-Husseiniya Municipality tender 2026004623-00 is explicitly marked cancelled, despite its displayed deadline being earlier than the snapshot date. Status must be read from lifecycle events and not inferred solely from dates. (Web research: turn942647search0 and turn942647search1.)
- The JONEPS homepage snapshot reports 774 results / 78 pages while another official endpoint snapshot reports 776 / 78 pages. This discrepancy may reflect dynamic updates, differing query states, or crawl timing; do not hard-code a total or use it as a coverage metric. (Web research: turn942647search0 and turn942647search1.)

### Annual procurement plans — entity discovery, not invitations
- The official JONEPS annual-plan list shows 69 plans across 7 pages in the captured snapshot, including Greater Mafraq Municipality, Cities and Villages Development Bank, NEPCO, Ministry of Foreign Affairs, Ministry of Agriculture, National Agricultural Research Center, Mazar Municipality, Petra Development and Tourism Region Authority, Al-Balqa Applied University, and Jordan Post Company. These records are valuable to seed the buyer crosswalk and discover planned procurement entities, but an annual plan is not an invitation to bid and must not appear in the live tender feed. Official list: https://www.joneps.gov.jo/ep/prpn/selectListPrcureAnnuPlanAL.do . (Web research: turn942647search7.)

### Municipal rollout evidence and caution
- Petra News Agency reported on 25 April 2026 that the Minister of Local Administration directed municipalities to reactivate JONEPS to improve transparency and fairness in tendering. This is evidence of a policy/implementation push, not proof that every municipality is fully onboarded or that all municipal purchases are published there. (Web research: turn942647search5.)
- Keep the municipality source matrix split into (a) JONEPS buyer, (b) annual-plan entity only, (c) direct official municipal portal, (d) archived/opening/referral source, and (e) unverified. Do not merge municipalities and governorate directorates simply because names overlap.

### Technical status
- Newly confirmed direct first-party source: GJU tender detail page and tender inquiry contact route.
- JONEPS confirms live university and municipal invitations, but the result-count discrepancy and cancelled-row example require robust pagination snapshots and explicit lifecycle parsing.
- No crawler, attachment download, amendment watcher, automated refresh, or production activation was executed in this research update. No merge or deployment was performed.


## Direct-source university and municipal refresh; Ministry of Health channel reconciliation (20 December 2026)

### Al-Balqa Applied University (BAU) — direct active tender table verified
- BAU's official Procurement Department has a dedicated current-tenders table: https://www.bau.edu.jo/bauar/Units/Tenders/Tender_Main.aspx . The 20 December 2026 snapshot lists 99-2026 through 106-2026 and re-tenders 89-2026 and 97-2026. Examples with future deadlines at the snapshot: 101-2026 elevator maintenance closes 28 December 2026; 102-2026 and 103-2026 bookstore concessions close 6 January 2027; 104-2026 to 106-2026 bookstore concessions close 13 January 2027. Entries 99-2026 and 100-2026 have deadlines 15 and 16 December respectively and must not be displayed as open absent an extension. The page exposes price, deadline, opening date, guarantee and specifications columns. (Web research: turn566718search3.)
- BAU's procurement department explains its responsibility for goods and works for the university and its affiliated colleges, and publishes tender news separately. This is a direct source for BAU and college-level procurement; concessions/bookshop investment should be classified as operation/investment opportunity, not ordinary goods purchase. (Web research: turn566718search2.)

### Mutah University — direct tender list verified
- Mutah University's official central tenders page lists current-year tender references and titles, including 75/T/2026 for internal transport operation via golf carts (re-tender), supplies, construction/design work, and asset-sale auctions. Official list: https://www.mutah.edu.jo/Lists/Tenders/Tenders.aspx . (Web research: turn566718search4.)
- Preserve re-tender suffix/event and classify asset-sale auctions separately from procurement. Individual notice documents and current deadlines require opening each detail/attachment; the search snapshot itself is a list, not a complete lifecycle record.

### Al-Hussein Bin Talal University (AHU) — rich direct procurement lifecycle table
- AHU official tender search currently reports 167 results and exposes columns for tender reference, title, issue date, submission date, document-sale expiry, opening time, preliminary/final referral decision, objections, attachments, procurement method and committee. Official search: https://ahu.edu.jo/TenderAr.aspx?ID=0&Keyword=&Type=11 . (Web research: turn566718search7.)
- Example 10/2026 is a re-tender for maintenance/operation of the Innovation and Entrepreneurship Center elevator for two years, published 10 December 2026, with document sale ending 27 December 2026. Example 9/2026 had a November deadline and referral announced 8 December, so it is a completed lifecycle record, not an open opportunity. The university also exposes separate tabs for preliminary/final referrals, objections, general notices and archive. Official page: https://www.ahu.edu.jo/TenderAr.aspx . (Web research: turn566718search7 and turn566718search14.)
- Distinguish AHU's ordinary tenders from public auctions (e.g., olive harvest, restaurant lease) using the procurement-method field.

### Hashemite University — direct current tender announcements
- The Hashemite University official tender-announcements page shows current entries with detailed dates and downloadable documents. Snapshot examples: tender 53/2026 for HVAC chiller systems (re-tender), published 17 December with closing 13 January 2027; tender 83/2026 stationery closes 11 January 2027; tender 79/2026 computers/printers closes 11 January 2027. Official page: https://hu.edu.jo/unitcenter/tender_anno.aspx?t=0 . (Web research: turn566718search13.)
- These are direct first-party university announcements and should be reconciled with JONEPS only where exact references and buyer identity match.

### Ministry of Health — empty direct current page does not mean no health procurement
- The Ministry of Health's direct “currently offered tenders” page returned “no current tenders” in the 20 December 2026 snapshot. Official page: https://www.moh.gov.jo/ar/modules/tenders . (Web research: turn566718search5.)
- The Ministry's Supply and Procurement Directorate states it is the principal supplier of medicines and medical/non-medical supplies for Ministry hospitals and medical centers, and purchases them through tenders and local purchases. Official page: https://moh.gov.jo/ar/Subsite/supply . (Web research: turn566718search6.)
- A Ministry of Health tender document for maintenance of Al-Ramtha Government Hospital (ص/8/2026) instructs eligible contractors to obtain documents and submit through JONEPS, demonstrating why direct ministry page and JONEPS must both be monitored. (Web research: turn566718search19.)
- GPD states its statutory remit includes medicines and medical supplies/equipment for MoH, Royal Medical Services, Prince Hamzah Hospital and official university hospitals. Preserve GPD as purchaser when shown on the notice and hospital/health institution as requesting entity or beneficiary. (Web research: turn566718search10.)

### Greater Amman Municipality (GAM) — official live portal and participation caveat
- GAM's official tender portal page displays current tenders and warns that documents shown on the site are for viewing only; bidders must obtain the official copy from the Tenders Department to participate, even if the online copy is free. The 20 December snapshot shows multiple notices with copy-sale deadlines of 20 December 2026, which are deadline-day entries and should be rechecked for extension/closure before displaying as open. Official page: https://www.gamtenders.gov.jo/joinus.aspx . (Web research: turn566718search9.)
- Preserve this participation restriction as source metadata; a public attachment preview does not mean the bidder has completed official document acquisition.

### JONEPS and source reconciliation
- JONEPS current invitation results show a Hashemite University medical tender, a Jordan University medical tender, Ministry of Health works, GPD-purchased Prince Hamzah Hospital supplies, and municipal invitations. The same snapshot includes a municipality tender explicitly marked cancelled. Official results: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do . (Web research: turn566718search12.)
- GPD confirms its own displayed bids are archived and directs users to JONEPS for current bids. (Web research: turn566718search8.)
- This pass adds direct verified university feeds for BAU, Mutah, AHU and Hashemite University; reinforces Ministry of Health and GAM channels; it does not establish complete coverage of every public university, hospital or municipality.

### Technical status
- These are research-verified first-party pages and current snapshot evidence, not proof of a working automated connector. No pagination crawler, scheduled refresh, attachment archive, or amendment/cancellation watcher was executed in this pass. No production source was activated; no merge or deployment was performed.


## Research update — additional public universities and Royal Medical Services (20 December 2026)

### Royal Medical Services (JRMS) — direct first-party tender feed verified
- Official tender list: https://jrms.jaf.mil.jo/Tendersar.aspx
- The first-party page exposes tender reference, title, closing date and a detail link; detail pages expose start date, closing date, extension date, document price and tender files/conditions.
- Snapshot observed 20 December 2026 included future closing dates in January 2027, including P11-2027-4 (BONE ALLOGRAFT), hospital suction-system replacement at Al-Hussein Hospital, P36-2026-1 (BLOOD BAGS), P61-2027 (surgical soap), P11-2027-6 (intraoperative neurophysiological monitor), and P49-2026-A (EXAMINATION GLOVES).
- Detail page for P700-2026-2 shows original closing date 25 Nov 2026 and extension date 25 Nov 2026; do not assume extension beyond that date. Example P500-2026-87 also shows closing 18 Nov and extension 26 Nov 2026. Reconcile detail records and latest notice before lifecycle status.
- Important parser rule: list mixes procurement with disposal/sale notices (e.g. "بيع غير الصالح") and transport rentals; classify separately rather than treating every row as ordinary goods procurement.
- This is a direct JRMS source; keep separate from GPD central procurement and JONEPS listings. Do not infer that all JRMS procurement is present in JONEPS.
- Evidence: official listing and tender detail: https://jrms.jaf.mil.jo/Tendersar.aspx ; https://jrms.jaf.mil.jo/TendersView.aspx?Id=62526 ; https://jrms.jaf.mil.jo/TendersView.aspx?Id=62539

### Jordan University of Science and Technology (JUST) — direct source verified, freshness caveat
- Official Central Tenders Department list: https://www.just.edu.jo/Units_and_offices/Units/IndependentUnits/CentralTendersDepartment/Pages/Tenders.aspx
- Page separates "New Tenders" and "Awarding Tenders", useful for lifecycle tracking. Search snapshot exposes multiple subject titles, including laboratory PVC flooring, event/logistics services, university innovation platform, computer lab rehabilitation, dental chairs, medical/pharmaceutical lab equipment, software licences and cleaning supplies.
- An individual official notice for tender 26/2026 identifies it as a re-tender and links the tender PDF; the notice gives a 2026 submission date. Search index crawl is several months old, so this proves the direct publication route and page structure, not a complete live inventory as of 20 Dec 2026.
- Do not mark an entry open solely because it appears in a stale search index; revisit the live page and detail notice.
- Evidence: https://www.just.edu.jo/Units_and_offices/Units/IndependentUnits/CentralTendersDepartment/Pages/Tenders.aspx ; https://www.just.edu.jo/News/Lists/New%20Tenders/display.aspx?ContentTypeId=0x010400CAA0184EDC00D749A0C4197BDCA6A47A00DE6F66DDAFDF50408B4BE2C367C4D1D5&ID=1537&List=cdfc7bf7-a587-4994-9758-1dd157eaab70

### Al al-Bayt University — direct source verified
- Official Central Tenders Department: https://aabu.edu.jo/AR/Departments/tenders/pages/default.aspx
- The official page exposes announcement entries and a separate archive of awarded tenders. An official detail page for tender 53/2026 (maintenance materials: plumbing, electrical and paint supplies) records a submission deadline of 6 Dec 2026 and explicitly marks the announcement expired on 7 Dec 2026. This is a useful test case for lifecycle/status parsing.
- The notice describes electronic purchase of tender documents through eFAWATEERcom and email delivery; preserve document access instructions but do not automate payment or claim downloadable attachments are accessible until tested.
- Another official tender detail (50/2026, electric/hybrid vehicles) is also expired. Treat it as a procurement notice history, not current open opportunity.
- Evidence: https://aabu.edu.jo/AR/Departments/tenders/pages/default.aspx ; https://www.aabu.edu.jo/AR/Departments/tenders/Pages/AnnouncementsDetails.aspx?ItemId=417 ; https://www.aabu.edu.jo/ar/departments/tenders/pages/announcementsdetails.aspx?itemid=412

### Yarmouk University — direct portal verified; current snapshot says no tenders
- Official procurement portal: https://tendering.yu.edu.jo/tendering/
- The portal separates tenders, procurement decisions and requests/solicitations. Snapshot observed 20 Dec 2026 states "لا يوجد عطاءات حاليا" (no tenders currently).
- Portal warns that published specifications are for information only and may be amended; the purchased copy from the university procurement department is authoritative. Capture this warning and do not treat the public copy as binding tender documentation.
- This is a functioning first-party publication route, but the observed snapshot has no current tender rows. Recheck periodically rather than dropping the source.
- Evidence: https://tendering.yu.edu.jo/tendering/

### University of Jordan / Jordan University Hospital — JONEPS cross-listing and separate hospital channel
- JONEPS official invitation list snapshot contains tender 2026005120-00 for medical equipment for the Anesthesia and Resuscitation Department at Jordan University Hospital, issued 9 Dec 2026 with submission deadline 4 Jan 2027; buyer shown as University of Jordan. This confirms a current JONEPS publication for the university/hospital procurement relationship.
- Jordan University Hospital also publishes local purchase requests through its own hospital website; an official 2026 request document directs users to the hospital website for local purchase announcements. The surfaced PDF itself is an expired February 2026 RFQ, so it establishes the separate channel, not a current open opportunity.
- Keep the buyer and beneficiary distinction: JONEPS buyer may be University of Jordan while the requesting department/beneficiary is the hospital. Preserve both fields and deduplicate only when the exact buyer/reference/subject match.
- Official sources: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=EP03000000&noneMn=Y ; https://hospital.ju.edu.jo/tender_sub/226000040.pdf

### Coverage implications and implementation notes
- Newly confirmed first-party university channels: JUST, Al al-Bayt, Yarmouk. These supplement previously inventoried BAU, Mutah, AHU and Hashemite University sources.
- Newly confirmed direct public hospital procurement channel: JRMS tender listing/detail pages. Jordan University Hospital has a separate local-purchase announcement route in addition to JONEPS.
- JONEPS remains an essential central discovery source; do not infer that it replaces direct university/hospital feeds. Conversely, do not count duplicate cross-posts as separate tenders.
- Next unresolved coverage work: verify a complete live direct tender list for University of Jordan; inspect the remaining public universities and military/teaching hospitals; identify whether each municipality has a first-party portal or relies on JONEPS; then produce a Jordan coverage/gap matrix.
- No source in this research note has been activated in production. No scraper integration, scheduled update test, deployment, or national coverage-complete claim is made.


## Research update — 20 December 2026: German Jordanian University, Greater Amman international tenders, JONEPS municipal records and hospital feed notes

### German Jordanian University (GJU) — direct first-party tender evidence
- Official GJU-hosted tender PDF: https://www.gju.edu.jo/sites/default/files/jobvacancies/wthyq_mnqs_shr_khdmt_mdyr_dyr_lmwrd_lbshry.pdf
- The document is titled شروط المناقصة رقم (2/ل ر/2026), for procurement of HR Director services. It identifies the Main Supplies Procurement Committee, paper tender method, email submission and a deadline of 29 December 2026 at 12:00 noon. It is a direct official university procurement notice and should be tracked as a tender, not as a job vacancy merely because the PDF is stored under a jobvacancies path.
- GJU also publishes a tender inquiries contact page: https://www.gju.edu.jo/content/contact-information-tender-inquiries-11157. Works tenders use works.tenders@gju.edu.jo; supplies inquiries are directed through the university's procurement contacts. Do not infer a single unified feed from the contact page.
- Another official GJU PDF for tender 1/ل/2026 concerns supplies for maintenance and is explicitly an earlier 2026 notice; its deadlines have passed and it belongs in historical/closed records unless an amendment is found.
- Extraction should preserve Arabic tender number, committee, procurement method, issue date, deadline, delivery/submission method, attachment URL and any amendments. Verify each PDF's latest page/version before assigning an open status.

### Greater Amman Municipality (GAM) — international tender portal refresh
- Official portal: https://www.gamtenders.gov.jo/internationaltenders.aspx
- Snapshot retrieved 20 December 2026 lists current international tender 1/1/2027: supply, installation and operation of smart cameras and a traffic management/monitoring platform; announcement date 7 December 2026; entry guarantee JOD 150,000; document price JOD 800.
- The same page warns that online documents are for viewing only and interested bidders must obtain the official tender copy from the Tender Department, even if it is free. This is an important participation instruction, not merely a scraper limitation.
- Older records remain in the same table. Do not treat every listed row as current: classify by deadline and latest amendment/award/cancellation evidence. The portal's “Current Tenders” heading is not sufficient by itself to override a passed deadline.
- This is a direct municipal source distinct from GAM's local-tender portal and JONEPS cross-listings. Preserve the tender number and source URL to deduplicate cross-posted records.

### JONEPS — municipal buyer coverage and central discovery
- Official invitation list: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- Search snapshot includes municipal buyer records such as New Rehab Municipality tender 13/2026 for a multipurpose hall in Ain locality, published 9 December 2026 with a stated submission deadline 30 December 2026. The record is a second-call notice. This is central-platform evidence, not proof of a separate municipality-owned tender portal.
- JONEPS search fields explicitly distinguish purchasing entity and requesting entity, tender status, financial year, publication date, deadline, procurement type and stage. In ingestion, retain both buyer and requesting entity rather than collapsing them.
- The home page snapshot also shows several dated municipal and central-government notices. Treat home-page highlights as discovery only; fetch the canonical invitation record and all related amendments/opening/referral tabs before publishing a lifecycle state.
- Do not use third-party tender aggregators as primary evidence; they may help discover candidate JONEPS reference numbers, but canonical records must resolve to JONEPS or the issuer's official site.

### Ministry of Higher Education — no-current-tender message requires freshness check
- Official page: https://www.mohe.gov.jo/EN/Modules/Tenders
- The retrieved page states “There are no current tenders” but displays last update 29 July 2026. Because this timestamp is stale relative to this research snapshot (20 December 2026), it cannot support a claim that the Ministry has no tenders now. Keep the page as a monitored source and recheck its update timestamp/content on each collection run; supplement with JONEPS buyer/requesting-entity searches.

### Jordan University Hospital — direct purchasing evidence, consolidated index still unresolved
- Official hospital-hosted purchase request PDF: https://hospital.ju.edu.jo/tender_sub/226000002.pdf
- The document identifies the hospital's Tenders and Supply Department and purchase request 226000002, with a submission deadline of 25 January 2026. It confirms a first-party hospital purchasing route and points users to the hospital website for local purchase announcements.
- The PDF is historical by the 20 December 2026 snapshot. Do not present it as open. A current, complete, paginated official tender index and the exact canonical URL pattern for all notices remain to be established; keep this as a source-discovery lead, not a fully validated live feed.

### Source status and implementation cautions
- Research-verified direct sources in this update: GJU official PDF notice; GAM international tender page; JONEPS official invitation list; Ministry of Higher Education tender page; Jordan University Hospital official purchase-request PDF.
- Not established by this update: automated extraction reliability, pagination completeness, amendment detection, attachment download permissions, technical integration, scheduled refresh, or production activation.
- Source states must remain separate: discovered, first-party source verified, parser tested, integration tested, production active. This research update only advances source discovery/first-party verification for the items above.


## Research update — 20 December 2026: JONEPS buyer cross-check, Yarmouk live portal, GJU tender index and hospital source cautions

### JONEPS — fresh buyer-level cross-check (snapshot 20 December 2026)
- Canonical official invitation list: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- The live search form exposes separate fields for tender reference, buyer, requesting entity, procurement category, funding source, status, publication date, submission deadline and tender stage. Preserve buyer and requesting entity as separate structured fields.
- Snapshot examples from the official results:
  - University of Jordan: 2026005120-00, supply/install/commission/maintain medical equipment for the Anesthesia and Resuscitation Department at Jordan University Hospital; deadline displayed 4 January 2027.
  - Ministry of Health: 2026005084-00, works to establish a specialized dental centre at South Tawal Health Centre, Balqa; deadline displayed 22 December 2026.
  - Government Procurement Department: 2026005146-00, cardiac electrophysiology/ablation consumables and pediatric interventional catheterization supplies for Prince Hamzah Hospital; deadline displayed 3 January 2027.
  - New Rehab Municipality: 2026005156-00, tender 13/2026 for a multipurpose hall in Ain locality, second call; deadline displayed 30 December 2026.
  - Housha Municipality: 2026005147-00, purchase of computers; deadline displayed 15 December 2026 (expired at this snapshot unless amended).
  - Al-Basiliya Municipality: 2026005164-00, road paving and asphalt works; deadline displayed 17 December 2026 (expired at this snapshot unless amended).
  - Al-Husseiniya Municipality: 2026004623-00, road construction/maintenance, displayed as cancelled; do not label open.
- JONEPS result pages show 774–776 results in different crawls, so counts are volatile and must never be hardcoded. The result list is a central discovery surface; fetch each canonical notice and related lifecycle records before deciding current status.
- Official page text indicates tender stages include inquiry, deposit/submission, open, preliminary award and final award. Capture the stage as observed, but independently reconcile deadlines, amendments and cancellation notices.

### Yarmouk University — direct portal status
- Official tendering portal: https://tendering.yu.edu.jo/Tendering/
- Snapshot retrieved 20 December 2026 shows “لا يوجد عطاءات حاليا” (no current tenders) and provides separate tabs for purchases, purchase decisions, tenders and requests for quotations.
- The portal explicitly warns that specifications/conditions displayed online are for viewing and may be amended; the version purchased from the University's Procurement and Supplies Department is authoritative for bid submission.
- This confirms a direct first-party procurement portal and its current visible empty state only. It does not prove there are no university purchases through JONEPS or that the page has a complete archive/API. Monitor this portal and cross-check the university as buyer/requesting entity in JONEPS.

### German Jordanian University — official index refresh
- Official 2026 tender index: https://www.gju.edu.jo/ar/tenders-0?field_tender_date_value_1%5Bvalue%5D%5Byear%5D=2026
- The index snapshot includes tender invitation records such as 107/2026 for simulation devices and training supplies for the pediatric nursing laboratory (dated 6 December 2026), 558/2026 for cleaning services (initial notice dated 4 November and a later dated entry 15 November), 210/2026 for PC/notebook supply and installation (15 October), and 156/2026 for insurance services (13 October).
- Duplicate-looking reference 558/2026 appears with two dates; treat as possible amendment/republication, not two separate procurement opportunities, until individual documents are compared. Preserve each document URL/version and link them under one tender identity if the reference and buyer match.
- The university index is stronger evidence for ongoing monitoring than a standalone PDF stored under a generic file folder. Extract the detail document link and inspect amendments before assigning status.

### Hospital procurement — avoid aggregator-only claims
- Jordan University Hospital official sample procurement document: https://hospital.ju.edu.jo/tender_sub/224001107.pdf
- This official 2024 purchase request states that local purchase announcements are available via the hospital website and gives the Tenders and Supply Department email route. The example deadline is 13 November 2024, so it is historical evidence of the channel, not a current open opportunity.
- Search surfaced third-party aggregator pages claiming large live feeds for Jordan University Hospital, JUST, and Ministry of Health. These are not primary-source proof and must not be used to declare official feed coverage or live tender status. Resolve each listed reference to JONEPS or the buyer's own official page before ingestion.
- Government Procurement Department's official site states its displayed general bids are previous/archived and directs users to JONEPS for current bids; its remit includes unified medicines and medical supplies for public health institutions. Keep GPD archive and JONEPS current notices as distinct source channels.

### Current source-state conclusions
- Direct first-party portals/indexes confirmed in this update: JONEPS central invitations; Yarmouk University tendering portal; German Jordanian University tender index; Jordan University Hospital historical purchase-request document.
- Current central-system examples confirm municipal, university, Ministry of Health and GPD procurement records, but the individual municipality buyer names are not proof of separate direct municipal portals.
- Not verified by this update: full nationwide municipal source coverage, every hospital's independent live feed, complete pagination/history, automated parsers, attachment rights, amendment polling, integration tests, scheduled refresh, or production activation.
- Do not promote aggregator-derived listings into the platform as official records unless each notice resolves to a first-party source or JONEPS canonical notice.


## Research update — 20 December 2026: Ministry of Digital Economy direct tender index and fresh JONEPS central-feed evidence

### Ministry of Digital Economy and Entrepreneurship (MoDEE) — first-party tender pages
- Official advanced tender index: https://modee.gov.jo/AR/Modules/AdvancedTenders
- Official standard current-tenders page: https://www.modee.gov.jo/AR/Modules/Tenders
- The advanced index exposes a paginated table with tender number, title, status, last date to buy documents, bid submission deadline, opening date, detail link and subscription indicator. The standard page can show “no current tenders” while the advanced index still contains records; monitor both and do not treat either page's heading/status label as sufficient by itself.
- Example detail page: https://modee.gov.jo/Ar/TendersAdvancedDetails/وكيل_مراقبة_جودة_مدعوم_بالذكاء_الاصطناعي_للخدمات_الرقمية_الحكومية
  - Tender 58/ح ك/2026, AI-powered quality-monitoring agent for government digital services.
  - Dates shown: document purchase and bid submission 25 November 2026; opening 25 November 2026 at 12:30. The detail page labels it “open” despite the displayed deadlines having passed by 20 December 2026. Treat this as a stale/inconsistent status example: deadline has passed, so do not publish as open unless a later extension/re-tender is found.
  - Detail page links to the corresponding JONEPS notice and provides PDF attachments. Preserve both ministry and JONEPS canonical URLs as source references on one record when buyer/reference align.
- Another detail page, tender 52/ح ك/2026 for Nutanix licences/support, displays a 2 November 2026 deadline but status “open”; this is another confirmed stale-label test case, not a live opportunity.
- The ministry index includes the 2026 annual procurement plan. Classify it as a procurement plan, not a tender invitation.
- Ministry contact page lists a dedicated Tenders Unit email. Contact details are metadata only; do not send messages or request access without user approval.

### JONEPS — refreshed official home and invitation-list snapshots
- Official home: https://www.joneps.gov.jo/
- Official invitation list: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- The home snapshot retrieved 20 December 2026 displays newly published 7 December notices across works, supplies and services, including municipal roadworks, a municipality asphalt mix, medical supplies, a main-purchase road/culvert notice, heritage-site interpretive signage in Mafraq, and maintenance of backup power supply equipment for 2027–2030.
- Invitation-list snapshot includes Civil Aviation Regulatory Commission (CARC) tender 2026004658-01 for maintenance/insulation of the Queen Alia Airport air-traffic-control tower roof, published 9 December 2026 with a 13 December 2026 deadline. This is an expired notice at the snapshot date unless amended; keep its lifecycle status historical/closed rather than open.
- The same snapshot includes Al-Basiliya Municipality roadworks tender 2026005164-00, published 9 December with a 17 December deadline; expired by the 20 December snapshot absent an extension.
- JONEPS shows distinct stages such as inquiry, deposit/submission, open, preliminary award and final award. Store the stage exactly as observed, but independently check deadline and lifecycle notices before presenting a tender as open.
- A JONEPS-hosted GTD tender document says bidders must be registered on JONEPS and should monitor JONEPS for addenda. This supports monitoring both the issuer's document and the canonical electronic tender record for amendments; it does not grant permission to republish restricted attachments.

### Data-quality and integration implications
- MoDEE demonstrates why “status = open” cannot be trusted alone: the page can retain open status after the displayed purchase/submission/opening deadlines. Implement computed lifecycle checks using deadline, extension, cancellation, award and latest official notice, while retaining the raw source status.
- Cross-posted ministry/JONEPS notices should be deduplicated by buyer + exact tender reference, with multiple canonical source URLs preserved. A procurement plan, EOI, framework agreement, amendment and tender invitation must remain distinct record types.
- New source state: MoDEE direct first-party index/detail pages are research-verified; JONEPS remains a central first-party invitation channel. Parser reliability, complete pagination, automated amendment detection, attachment access rights, integration tests and production activation are not established by this research update.


## Research update — 20 December 2026: Jordan Customs direct tender notices, JONEPS lifecycle, GPD archive distinction and SMEHub classification

### Jordan Customs Department — direct first-party tender announcement channel
- Official customs news/tender announcement: https://www.customs.gov.jo/Ar/NewsDetails/إعلان_طرح_عطاءات
- The official announcement says the department is issuing a tender to rehabilitate part of the wall at Ma'an Escort Section and re-issuing a tender for maintenance of the department's electrical generators.
- The announcement page is a first-party source and confirms that Customs publishes procurement notices through its news/announcement system. The retrieved summary does not expose enough structured tender metadata to establish deadlines, exact tender references, attachments or current status. Treat it as a discovery notice and open the full article/attachments before ingestion; do not invent missing fields.
- Customs also appears as buyer in JONEPS prequalification records: invitation 2026001336-01 for electronic systems and equipment for a control/operations centre (published 28 April 2026), and an earlier RFID/camera prequalification record 2023001076-00 (published 8 August 2023). These are prequalification invitations, not necessarily live bid invitations. Preserve record type and follow the related tender invitation if/when published.
- Official JONEPS prequalification list: https://www.joneps.gov.jo/ep/invt/selectListPQAL.do?menuId=EP03000000
- Third-party tender aggregators surfaced recent Customs notices (e.g. camera/security equipment and maintenance support) but these are discovery leads only. Do not copy aggregator summaries as canonical source data; resolve every notice to the official JONEPS record or Customs page and verify dates/status there.

### Government Procurement Department (GPD) — current vs archived source handling
- Official GPD home: https://www.gpd.gov.jo/Default/EN/
- GPD explicitly says the bids information on its general tender area represents previous/archived bids and directs users to JONEPS for current bid information.
- The same official site provides distinct sections for medicines tenders, supplies tenders, opening minutes, live broadcasts, referrals, archived tenders, annual purchase plans and procedures. These are different lifecycle/document feeds and should not be flattened into one current-tender list.
- A page labelled “Currently Offered Tenders” was retrieved with legacy 2016 examples, despite its title. This is a concrete stale-content warning: validate the underlying record dates and linked official invitation before using the page as a current feed.
- GPD's stated remit includes unified medicines and medical supplies for public health institutions including Ministry of Health and Royal Medical Services. Model GPD as the purchasing/buyer entity where JONEPS says so, and retain the beneficiary/requesting hospital separately.

### JONEPS — current official buyer search and lifecycle
- Official invitation list: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- Official prequalification invitation list: https://www.joneps.gov.jo/ep/invt/selectListPQAL.do?menuId=EP03000000
- Official page snapshot shows filters for buyer, requesting entity, tender category/type, funding source, status, publication date, submission deadline and tender stage. The visible results snapshot is 776 results across 78 pages; this is volatile and must not be hardcoded.
- Visible result examples include Jordan Customs, Ministry of Health, Greater Amman/other municipalities, CARC, University of Jordan and GPD. Some visible deadlines had already passed by 20 December 2026; one municipal notice is explicitly cancelled. Always compare deadlines and amendments and preserve cancellation/referral stages instead of trusting a generic “open” label.
- The official JONEPS home shows procurement categories for works, supplies, services, technical services and medicines. Collect all categories and all pagination; do not limit Jordan coverage to works or the first page.

### SMEHub — classify as business-support platform, not tender publisher
- Petra/Jordan News Agency report dated 15 December 2026: https://petra.gov.jo/webftp/index.php/en/news/jedco-launches-smehub-to-expand-business-access-to-government-contracts
- JEDCO's SMEHub was launched with government procurement partners to support SME classification, business data, assistance and access to support/financing programmes. The report describes it as a business-support and coordination platform, not a primary tender-notice portal.
- Keep SMEHub outside the tender-source ingestion list unless it later exposes official tender invitations. It may be relevant as a future supplier/business-support resource, but must not be counted as additional tender coverage.

### Jordan source inventory status — changes from this update
- Newly confirmed first-party channel: Jordan Customs tender announcement/news page.
- Confirmed structured central channel: JONEPS invitations and prequalification invitations, including Customs buyer records.
- Reconfirmed: GPD general tender area is historical/archived; current bid notices are directed to JONEPS. Separate GPD medicines, supplies, opening, referral and archive pages remain useful for lifecycle and historical records.
- SMEHub is not a tender feed and must not be counted as a procurement source.
- Not established: full Customs news pagination/history, direct notice metadata completeness, every customs procurement's JONEPS cross-link, automated parser reliability, all JONEPS pagination/API behavior, scheduled refresh, attachment rights, integration testing or production activation.


## Research update — 20 December 2026: NEPCO live tender index, Yarmouk Water official notice, Aqaba Water notice and electricity-sector ownership

### National Electric Power Company (NEPCO) — direct official tender index refreshed
- Official Arabic tender list: https://nepco.com.jo/tenders.aspx
- Official English tender list: https://www.nepco.com.jo/en/tenders.aspx
- Snapshot retrieved 20 December 2026 shows:
  - 88/2026 general safety materials, closing 28 December 2026; the page says it is offered through JONEPS reference 2026005116 and the document is paid through eFAWATEERcom.
  - 87/2026 computer consumables/toners, closing 20 December 2026; deadline-day record, recheck amendments/status rather than assuming still open.
  - 86/2026 transformer-oil testing devices, closing 31 January 2027.
  - 84/2026 design, engineering, supply, installation and commissioning changes to overhead transmission-line routes at crossings with the new phosphate railway and Ma'an dry port, closing 13 January 2027.
  - 83/2026 HVAC filters, closing 28 December 2026, cross-listed on JONEPS as 2026005108.
  - 82/2026 power-conversion devices, closing 31 January 2027, cross-listed on JONEPS as 2026005180.
  - 60/2026 new Marka and Abu Nseir 132/33 kV substations, closing 1 February 2027.
- This confirms a direct first-party NEPCO listing with detail links and cross-reference clues. Deduplicate with JONEPS using buyer + exact NEPCO tender number/JONEPS ID; preserve both source URLs and payment/submission instructions.
- Do not infer that every NEPCO listing is outside JONEPS: the page explicitly identifies several e-procurement cross-listings.

### Yarmouk Water Company — official notice PDF and stale-date control
- Official Yarmouk Water-hosted invitation PDF: https://yw.com.jo/ImageUpload/Invitation%20for%20Bid.pdf
- Tender YWC-FARA-IV-2.3.1/2026: supply of HDPE pipes. The PDF states a document-purchase deadline of 29 November 2026 and a bid-submission deadline of 7 December 2026 at noon. Both had passed by the 20 December 2026 research snapshot.
- The notice states the procurement is funded by the US Government and specifies eligibility/geographic-code requirements. Preserve these as tender conditions and funding metadata, not as generalized requirements for other YWC bids.
- The company portal/source inventory already contains a Yarmouk Water tender page and examples such as Hakama Well 9. Continue to capture each original notice/PDF and extensions; do not use third-party aggregator “open” labels to override the issuer's dated PDF.

### Aqaba Water Company — direct notice with official attachments
- Official notice page: https://aw.jo/اعلان-عطاء-5-ع-2026/
- The page for tender 5/ع/2026 provides separate attachments: tender announcement, conditions, bill of quantities, technical specifications, standard documents and supplier information form.
- The page explicitly warns that the displayed copy is for viewing and is not official unless purchased through the proper process. Store this participation instruction with the notice; do not imply the public preview is the official bidding copy.
- The page itself is a direct source, but this snapshot alone does not establish the full tender deadline/status. Open the announcement attachment and reconcile amendments before assigning lifecycle state.

### Electricity-sector ownership and issuer classification
- NEPCO official sector structure: https://www.nepco.com.jo/en/SectorStructure.aspx
- NEPCO describes itself as a public shareholding company wholly owned by the Government of Jordan and the national transmission company.
- The same official sector page lists the distribution companies: Jordan Electricity Company (JEPCO), Irbid District Electricity Company (IDECO), and Electricity Distribution Company (EDCO), and states that these distribution companies are currently privately owned.
- A separate company profile confirms EDCO was acquired by Kingdom Electricity Company in 2008 and describes its concession area. Source: https://www.kec.jo/electricity-distribution-company-edco
- Therefore TenderHub must not classify JEPCO, IDECO or EDCO as government-owned entities merely because they are regulated utilities or appear in the electricity-sector structure. Keep ownership class separate from public-service role and procurement buyer type. Direct first-party live tender feeds for each distributor must be verified independently before treating them as official sources.

### Scope and verification limits
- Newly refreshed/confirmed direct sources: NEPCO Arabic/English tender listings; Yarmouk Water official notice PDF; Aqaba Water official tender notice page; NEPCO official sector ownership description.
- Not established by this update: complete feed coverage for all distribution companies, full Aqaba Water attachment extraction, complete Yarmouk Water pagination/history, amendment polling, parser tests, scheduled refresh, attachment reuse rights, technical integration or production activation.
- Aggregator-only claims about open tenders are not accepted as official source evidence unless resolved to a dated first-party notice or canonical JONEPS record.


## Research update — 20 December 2026: JEPCO tender-page freshness, Ministry of Water pagination and EDCO/IDECO follow-up

### JEPCO — first-party tender page exists, but retrieved content is stale
- Official tender invitation page: https://www.jepco.com.jo/ar/Home/Tender-Invitation
- The page is explicitly presented by JEPCO as its tender invitation page and says amendments/clarifications will be published at the same link.
- The retrieved content is a legacy notice for tender JEP 70/2021, with clarifications/addenda dated 2021–2022 and a bid due date of 19 January 2022. This confirms the first-party channel and its amendment pattern, but does not establish a current 2026 tender feed.
- JEPCO's official homepage links to “عرض المناقصات الحالية” (view current tenders), while the crawl of the tender invitation URL returned only the older notice. Treat this as a source freshness/access issue: monitor the current-tenders link and test whether it resolves to a separate dynamic page; do not count the old tender as current.
- Company website: https://www.jepco.com.jo/ar. JEPCO is a distribution utility; its ownership classification should follow the official electricity-sector ownership evidence already recorded, not be inferred from its public-service role.

### Ministry of Water and Irrigation — direct paginated tender archive/current list
- Official current tenders page: https://www.mwi.gov.jo/ar/modules/tenders
- The page snapshot exposes 40 pages of tender records and a separate route for ended tenders. It includes a mixture of invitations, preliminary referrals and other procurement notices, so record type and lifecycle stage must be parsed separately.
- Examples visible in the retrieved snapshot include fuel supply to the Water Authority (tender 37-supplies-2026; displayed date 25 October 2026), consultancy for dam-safety archiving and information management (JO-JVA-064-CS-QCBS; displayed date 16 September 2026), and well drilling/maintenance notices. Several older records have September dates and referral notices; do not label them open based only on their presence in the “current tenders” table.
- This page is a stronger first-party discovery source than isolated PDFs. Implementation should test pagination across all 40 pages, detail links, ended-tenders route, and cross-links to JONEPS/Water Authority/Valley Jordan Authority; do not assume every record is issued by the Ministry itself, because the page can surface notices for affiliated water entities.

### EDCO and IDECO — direct tender-source status
- EDCO official bids route surfaced: https://edco.jo/BidsPages/BidsAndTenders
- The URL is cited in a published tender notice as the company's website for additional information. This supports the existence of a first-party bids/tenders route, but the retrieved evidence in this pass did not expose the current page contents, pagination, tender references or live deadlines. Mark as “official route identified; feed content not yet verified”, not as a validated live feed.
- IDECO official tender listing was already identified in the inventory; this pass did not establish new current records or full pagination. Keep its status as “first-party listing identified; current feed and lifecycle behavior require direct recheck”.
- Distribution utilities should remain distinct from government-owned NEPCO. The official NEPCO sector-structure page states the three distribution companies (JEPCO, IDECO and EDCO) are privately owned; retain ownership and regulatory/public-service role as separate fields.

### Follow-up test priorities
1. JEPCO: resolve homepage “current tenders” control to its actual live endpoint and test if 2026 content is accessible.
2. EDCO: fetch the BidsAndTenders page and inspect whether it is an index, PDF archive, or dynamic route.
3. IDECO: enumerate listing pages and verify current entries against their original tender documents.
4. Ministry of Water: sample page 1, middle and last pages, then follow the ended-tenders route and distinguish Ministry, WAJ and JVA issuers.
5. For all three distribution companies, deduplicate any cross-posted JONEPS notices by buyer and exact reference while preserving their first-party pages as additional source URLs.

### Verification boundary
- First-party route confirmed: JEPCO tender invitation page and EDCO bids URL; direct paginated Ministry of Water list confirmed.
- Current JEPCO/EDCO/IDECO feed completeness, all Ministry of Water pages, parser reliability, attachment permissions, amendment polling, integration tests, scheduled refresh and production activation remain unverified.


## Research update — 20 December 2026: Petra Authority solar re-tender, JONEPS prequalification and donor-funded opportunities

### Petra Development and Tourism Region Authority (PDTRA) — re-issued 1 MW solar tender, secondary confirmation
- Jordan News Agency (Petra), official national news agency, published a report on 17 December 2026 confirming that PDTRA re-issued for a second time a tender for studies, design and implementation of a fixed photovoltaic renewable-energy plant with 1 MW capacity, using a wheeling arrangement for the Authority.
- Petra reports a bid deadline of 6 January 2027. The same report says the visitor-centre design/documentation tender had reached its submission deadline without an award announcement at the time of reporting.
- Petra article: https://petra.gov.jo/news/index.php/ar/news/البترا-مشاريع-للطاقة-والخدمات-والبنية-التحتية-واستثمارات-في-طريقها-للتنفيذ
- This is a credible official-news confirmation of the re-tender and deadline, but it is not the issuing authority's tender notice. Keep it as a secondary evidence URL only. The primary PDTRA tender page/document and official procurement reference must be resolved before creating or updating the canonical tender record.
- A third-party tender index currently displays candidate reference PDTRA-2026-17787 and a 6 January 2027 deadline, but this is not accepted as canonical evidence. Use it only as a discovery lead; do not publish its reference/fee/status as verified until matched to a PDTRA/JONEPS first-party record.
- PDTRA official tender and archive routes are already recorded elsewhere in this inventory; revisit the primary route and retrieve the actual notice and attachments before marking the parser-ready state.

### JONEPS — prequalification is a separate procurement stage
- Official prequalification invitation list: https://www.joneps.gov.jo/ep/invt/selectListPQAL.do?menuId=EP03000000
- Snapshot retrieved 20 December 2026 lists eight records across one page, including:
  - 2026001574-04 — SANAD AI interactive-chat platform development, buyer Ministry of Digital Economy and Entrepreneurship, published 9 June 2026.
  - 2026001336-01 — electronic systems and equipment for Customs control/operations centre, buyer Jordan Customs Department, published 28 April 2026.
  - 2024003084-03 — operation and maintenance of Wadi Al-Arab (2), buyer Government Tenders Department, published 28 November 2024.
  - 2024002444-01 — contractors' prequalification for the Transforming Schools Program, buyer Government Tenders Department, published 12 September 2024.
  - 2024001909-01 — prequalification for Ramtha and Sahil Houran networks, buyer Government Tenders Department, published 1 August 2024.
- These are prequalification invitations, not ordinary open bid invitations. Store them as their own record type and link subsequent tender invitations by project/reference where evidence supports the relationship. Do not merge a prequalification stage into a later bid notice or show it as an open contract bid.
- The official JONEPS homepage snapshot displays six notices published 7 December 2026 across works, supplies and services, including municipal roadworks, health supplies, heritage signage and multi-year backup-power maintenance. This supports the homepage as a discovery surface, but canonical record details and deadline/lifecycle still require individual invitation retrieval.

### Donor-funded procurement — include as a separate source class
- A third-party daily Jordan tender page lists World Bank-funded RFQs for the Ministry of Social Development with deadlines of 21 December 2026, and an EBRD prequalification for Water Authority of Jordan's Shallala wastewater treatment plant with a deadline of 12 January 2027. These are discovery leads only in this pass; the original World Bank/EBRD notice pages were not verified here.
- Donor-funded opportunities can be relevant to Jordanian suppliers, but must be classified separately from Jordan-government-issued tenders. Capture financier, implementing agency, buyer, project, source portal and governing procurement rules independently.
- Do not ingest aggregator-derived dates or IDs as official records. Resolve each notice to the World Bank, EBRD, UNGM, TED or the named implementing agency's primary document before creating a record. Distinguish tenders from grants/calls for proposals, consultant vacancies, expressions of interest and prequalification.

### Data-quality rules reinforced by this update
- Evidence hierarchy: issuing authority's original notice/document or canonical JONEPS record > official national news agency confirmation > other media > third-party aggregator.
- A media report can corroborate a tender's existence/deadline but cannot substitute for the issuing authority's official document or prove attachment availability and bidding instructions.
- A third-party tender ID is a discovery key only until matched to an issuer/JONEPS reference.
- JONEPS prequalification, EOI, tender invitation, amendment, opening, preliminary award and final award are distinct event/record types.
- No parser, source polling, attachment permissions, integration tests or production activation were established by this research update.


## Research update — 20 December 2026: primary PDTRA solar notice and IDECO live tender pages

### Petra Development and Tourism Region Authority (PDTRA) — primary notice located
- First-party archived tender detail page located:
  https://pdtra.gov.jo/Ar/ArchivedTendersDetails/إعداد_الدراسات_والتصاميم_وتنفيذ_مشروع_محطة_طاقة_متجددة_كهروضوئية_ثابتة_بقدرة_1_ميجا_واط_–_على_اساس_نقل_الطاقة_بالعبور__لصالح_سلطة_إقليم_البترا_التنموي_السياحي
- Official page labels the item as an invitation and exposes distinct links for the tender announcement, tender document, technical specifications, addenda 1–7, including extensions and responses to inquiries.
- This upgrades the evidence from news-only to a first-party tender record with a document/addendum family. Preserve every attachment as a separate versioned source object and link all addenda to the same tender. Do not infer final closing date solely from the page title; resolve the original invitation and latest extension documents before setting the effective deadline.
- Page was indexed by search but direct page opening failed in this research pass. Therefore the URL and visible attachment labels are confirmed, but PDF contents, exact tender reference, fees, final deadline and download permissions remain to be extracted/verified.
- Related official projects page separately identifies the 1 MW solar project: https://pdtra.gov.jo/Ar/List/مشاريــع_السلطة

### Irbid District Electricity Distribution Company (IDECO) — live first-party listing inspected
- Official listing: https://www.ideco.com.jo/ideconewsite/Tenders
- Listing explicitly reports 10 available tenders and pagination across two pages. Page 1 and page 2 were both opened and inspected.
- Page 1 examples:
  - Tender 104-2026, automatic sectionlizer supply, closing 13 January 2027.
  - Tender 105-2026, outdoor voltage transformers, closing 13 January 2027.
  - Call-off contract 94-2026, low-voltage copper cables, closing 30 December 2026.
  - Call-off contract 90-2026, low-voltage aluminium cables, closing 30 December 2026.
  - Tender 103-2026, overhead-line air-break switch, closing 6 January 2027.
  - Call-off contract 97-2026, automatic circuit reclosers, closing 6 January 2027.
- Page 2 examples:
  - RFI 107-2026, sovereign enterprise AI platform, closing 7 January 2027. Keep record type RFI, not invitation for bids.
  - Two-year call-off contract 88-2026, low-voltage aluminium cables, closing 23 December 2026.
  - Tender 96-2026, galvanized steel bolts/anchors, closing 23 December 2026.
  - Tender 110-2026, integrated governance (GRC) platform, closing 23 December 2026.
- Detail page for call-off 88-2026 confirms the displayed closing date but has no publication date and requires supplier registration plus CAPTCHA before the tender file can be viewed. Treat attachment access as gated; do not attempt to bypass CAPTCHA or claim public document-download support.
- The listing reports “10 results” on each page and has two pages. Search result detail pages and listing page may update independently; crawl all pages and compare exact tender numbers, not just visible count.
- Official page says vendors must buy the tender copy and submit sealed offers with bid security as stated in the tender document. This is an important participation constraint; do not imply free online submission.
- Evidence: listing https://www.ideco.com.jo/ideconewsite/Tenders ; page 2 https://www.ideco.com.jo/ideconewsite/Tenders?page=2&sort=latest&status=all&type=1 ; detail example https://ideco.com.jo/ideconewsite/Tenders/Details/3756?type=1

### Ministry of Water and Irrigation — pagination and event classification
- First-party listing remains https://www.mwi.gov.jo/AR/Modules/Tenders and currently reports 40 pages, with a separate ended-tenders route.
- First-page sample includes invitation notices alongside preliminary referral notices. Example FARA-10-2026 appears in an official bid-opening document under the Jordan Valley Authority / Ministry of Water and Irrigation, demonstrating that a tender may progress to a later opening-results event while the listing page still surfaces it among “current tenders”.
- Official opening-result PDF: https://mwi.gov.jo/EBV4.0/Root_Storage/AR/FARA-10-2026.pdf
- Therefore the MWI crawler must classify event type and lifecycle from detail documents: invitation, amendment, bid opening, preliminary referral, final award, cancellation. Do not treat every row on the “current” list as currently open.
- The full 40-page crawl, ended-list crawl, attachment extraction, and issuing-body split between Ministry, Water Authority and Jordan Valley Authority remain outstanding. The web page itself was not directly openable in this pass; indexed first-page text and the official PDF are the evidence available.

### EDCO — keep status as unresolved
- A third-party listing surfaced EDCO tender 124/2026 for automation of main distribution stations, with a reported 30 December 2026 deadline. The official EDCO Bids route was identified earlier, but this notice was not matched to a first-party EDCO page or document in this pass.
- Do not ingest the third-party ID, deadline or fee as verified canonical fields. Keep as a discovery lead pending first-party confirmation.

### Implementation readiness
- IDECO: official paginated list confirmed (two pages), examples and detail route inspected; attachment retrieval is gated by supplier registration/CAPTCHA. This is suitable for a metadata-first connector prototype, not a fully open-document crawler.
- PDTRA: official tender detail route and attachment family identified; exact deadline and PDF content need extraction.
- MWI: official list route and separate opening-results evidence identified; full pagination and lifecycle reconciliation remain untested.
- EDCO: current first-party feed still unverified.
- No parser implementation, automated polling, integration tests, production activation or deployment were performed by this research update.


## Research update — 20 December 2026: NEPCO deadline conflict, current IDECO records, EDCO evidence boundary

### NEPCO — tender 84/2026 deadline conflict (high-priority lifecycle test)
- NEPCO official tender index currently lists tender 84/2026 (OHTL route modifications for the new phosphate railway and Ma'an dry port) with a closing date of 13 January 2027.
- The official tender-document PDF indexed on NEPCO's own domain states in clause 17.1 that offers must be received no later than 23 December 2026 at 14:00 Amman local time, and says a later deadline is only effective if NEPCO issues an amendment under clause 8.
- Official index: https://nepco.com.jo/tenders.aspx
- Official document: https://nepco.com.jo/store/DOCS/finance/Tender%2084-2026%20.pdf
- This is a material source conflict, not a harmless formatting difference. Store both raw values with their source timestamps and document versions; do not silently choose the later index date. Search for an official extension/addendum or contact the issuer before publishing an effective deadline. Mark as “deadline conflict — verify amendment”.
- The same NEPCO index links JONEPS references for some records (e.g. 88/2026 → 2026005116, 83/2026 → 2026005108, 82/2026 → 2026005180). Preserve the NEPCO tender number and JONEPS number as cross-source identifiers of one procurement where the subject/buyer matches.

### NEPCO — snapshot records requiring state calculation
- Official index snapshot shows:
  - 88/2026 general safety materials, close 28 December 2026, JONEPS 2026005116.
  - 87/2026 computer consumables, close 20 December 2026.
  - 86/2026 transformer-oil test devices, close 31 January 2027.
  - 84/2026 OHTL modifications, conflicting index/document dates noted above.
  - 83/2026 HVAC filters, close 28 December 2026, JONEPS 2026005108.
  - 82/2026 power-conversion devices, close 31 January 2027, JONEPS 2026005180.
  - 60/2026 Markaa Al-Jadida and Abu Nsair 132/33 kV substations, close 1 February 2027.
- Listing snapshot: https://www.nepco.com.jo/Tenders.aspx
- A closing date equal to the snapshot date (87/2026) must not be represented as open without checking the exact closing time and local timezone.

### IDECO — refreshed first-party listing and participation conditions
- Official current listing: https://ideco.com.jo/ideconewsite/Tenders?type=1
- Search-indexed snapshot retrieved 20 December 2026 shows 10 available results and confirms:
  - 104-2026 automatic sectionlizer, close 13 January 2027.
  - 105-2026 outdoor voltage transformers, close 13 January 2027.
  - Call-off 94-2026 low-voltage copper cables, close 30 December 2026.
  - Call-off 90-2026 low-voltage aluminium cables, close 30 December 2026.
  - 103-2026 overhead-line air-break switch, close 6 January 2027.
  - Call-off 97-2026 automatic circuit reclosers, close 6 January 2027.
- IDECO's own participation instructions require vendors to purchase the non-refundable tender copy, provide current commercial registration, submit sealed envelopes, and include the stated bank guarantee or certified cheque. Do not describe these as free online bids.
- A second indexed page shows RFI 107-2026 (sovereign enterprise AI platform, close 7 January 2027), plus call-off 88-2026, tender 96-2026 and tender 110-2026 (the latter three close 23 December 2026). Keep RFI as a request for information, not an invitation to bid.
- Official list: https://ideco.com.jo/ideconewsite/Tenders?type=1
- Secondary page query: https://ideco.com.jo/ideconewsite/Tenders?page=4&sort=latest&status=all&type=1
- IDECO says “10 results” while indexed pagination parameters and page contents can vary. Treat the live first-party pagination as dynamic and discover page count/records at crawl time; never hardcode a count or assume page=2 based on stale snapshots.

### EDCO — official portal path and supplier access
- EDCO's official Bids and Tenders route is https://edco.jo/BidsPages/BidsAndTender (singular “Tender” in the URL).
- A published newspaper tender notice hosted in a newspaper archive explicitly directs bidders to this exact EDCO domain route and to supplier registration before obtaining specifications and payment instructions. This corroborates the route as an issuer-designated portal, but it is not evidence that the route currently exposes a public unauthenticated tender index.
- The newspaper notice is historical (June 2026) and cannot validate any December 2026 EDCO tender or deadline.
- Third-party indexes currently show EDCO records, including candidate 124/2026 (automation of main distribution stations; reported deadline 30 December 2026) and a separate synthetic-looking identifier EDCO-2026-856216. Neither was matched to a current first-party EDCO notice/document in this pass. Do not ingest these IDs/deadlines as verified official records.
- Classification: official portal route corroborated; current live feed and present tender records not verified; supplier-document access may be registration-gated.

### JONEPS — live list snapshot
- Official invitation list: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- Snapshot indexed 20 December 2026 reports 776 results across 78 pages (volatile; do not hardcode). The first page mixes open, cancelled and deadline-passed records, including records with inconsistent/stale status labels. One row has an end date earlier than its publication date, and a separate cancelled record is explicitly labelled “ملغي”.
- This reinforces that the crawler must retain raw portal status but compute a separate derived lifecycle from publication, deadline, amendments, cancellation and award events. A row's presence in the invitation list is not proof that it remains open.
- Sample page also includes a Jordan University procurement notice with a 4 January 2027 deadline, and GPD medical supplies with a 3 January 2027 deadline; retrieve individual details before treating them as current or extracting attachments.

### Implementation readiness and explicit limits
- NEPCO: first-party index and official PDF can be cross-checked; deadline-conflict handling is a required test case.
- IDECO: first-party list is readable and gives tender metadata; bidder instructions and gated document access must be reflected in source capability metadata.
- EDCO: first-party route is corroborated but current records remain unverified.
- JONEPS: large paginated list is discoverable; status labels are not sufficient for lifecycle.
- No parser code, scheduled polling, integration tests, production activation or deployment were performed in this research update.


## Jordan energy sector — renewable energy, petroleum and generation companies (20 December 2026)

### Ministry of Energy and Mineral Resources (MEMR) — tender lifecycle and renewable project context
- First-party ended-tenders route: https://www.memr.gov.jo/En/Modules/ArchivedTenders . The page exposes five pages and explicitly mixes invitations, re-tender notices, extensions, initial referrals and cancellations. Example: tender 11/M/WORKS/2026 for technical services to optimize oil and petroleum-product storage capacities appears as an invitation (21 July–21 August 2026), an extension (20–31 August 2026), and a re-tender invitation (15–25 October 2026). Treat these as events for one tender lineage, not three unrelated currently-open opportunities. The archive is historical/ended, not an active feed. [Source: https://www.memr.gov.jo/En/Modules/ArchivedTenders]
- Petra's report dated 18 October 2026 independently confirms re-issuance of 11/M/WORKS/2026 and identifies the technical scope and inquiry deadline of 20 October 2026. It does not establish a later bid-submission deadline; do not infer one. [Source: https://petra.gov.jo/eduTrac/index.php/en/news/energy-ministry-reissues-tender-to-expand-jordans-oil-storage-capacity]
- MEMR's 2025 renewable-project PDF is a project/operator inventory, not a tender feed. It lists operational wind projects in Tafileh (Jordan Wind Farm 117 MW; Mass Energy 100 MW; Abour 51.75 MW; Daehan/KOSPO 51.75 MW). Use it for entity/project crosswalk and sector context only, never as evidence of an open procurement. [Source: https://www.memr.gov.jo/EBV4.0/Root_Storage/EN/Project/Renewable_projectsEN2025.pdf]
- MEMR sector overview identifies EMRC as independent regulator; NEPCO as state-owned transmission company; Samra as state-owned generation company; CEGCO as 51% ACWA Power / 49% government owned in the cited overview; and several privately owned generators/distributors. Ownership is time-sensitive and must be sourced separately from tender status. [Source: https://www.memr.gov.jo/ebv4.0/root_storage/ar/eb_list_page/sofcgdnj.pdf]

### Public-Private Partnership Unit — Al-Mujib pumped hydro storage
- Official RFQ announcement: https://www.pppu.gov.jo/En/NewsDetails/Request_for_Qualification_RFQ_Announcement
- Project: Al-Mujib 450 MW pumped hydro energy storage, BOOT/PPP, adjacent to Al-Mujib Dam. The official announcement states RFQ applications deadline 18 January 2027 at 12:00 noon Jordan time. It is a two-stage procurement (RFQ shortlist then RFP to shortlisted applicants), not an ordinary supply tender.
- Important access/cost condition: RFQ documents are obtained by email and require company registration evidence plus a non-refundable JOD 1,000 (or USD 1,410 equivalent) fee. Record document access as paid/controlled; do not imply the full tender pack is freely downloadable. [Source: official PPPU RFQ announcement above]

### National Petroleum Company (NPC) — direct tender index
- Official current-tenders index: https://npc.com.jo/EN/Modules/Tenders
- Search snapshot crawled 20 December 2026 exposes multiple first-party notices dated 13 December 2026, including 67-2026-S (Elmago brake unit overhaul), 66-2026-S (DC traction motor overhaul), 65-2026-S (electrical instruments/hand tools), 17-2026-C (handling tools), 16-2026-C (Amra drilling rig spares), 15-2026-C (drill collars), and 14-2026-C (Jerash drilling rig spares). The same index also shows 63-2026-S and 62-2026-S dated 1 December 2026.
- Index visibility is verified; submission deadlines, amendments, attachments, and whether each record remains open must be extracted from its detail page/document. Do not label these current/open solely because the index heading says “Currently Offered Tenders”. [Source: official NPC index above]

### Jordan Petroleum Products Marketing Company (JPPMC / Jopetrol)
- Official bids route: https://www.jppmc.jo/en/Bids
- First-party listing exposes bid/tender references including 3/2026 (electrical installation supplies), 23/2026 (CCTV systems), 25/2026 (lighting), 44/2026 (metalwork/materials), and 49/2026 (actuators and ball valves).
- Listing route and examples are identified, but dates, status, amendments and document access were not exposed in the indexed snapshot. Keep as a source candidate requiring direct page/detail extraction; do not infer that the examples are still open. [Source: official JPPMC bids route above]

### Renewable-energy market directory — discovery only
- The 2026 Who's Who in Jordan's Energy, Water & Environment directory names developers/EPC contractors including Jordan Wind Project Company, Fujeij Wind Power Company, Kawar Energy, Philadelphia Solar, Yellow Door Energy and others. This is a company directory, not an official procurement source. Use names only to enrich buyer/supplier/project entity resolution; never ingest directory entries as tender notices or proof of current activity. [Source: https://whoswhoinewe.com/sites/default/files/2026-01/pdf_whos_who_jordan_energy_water_environment_ewe_2026.pdf]
- A secondary project update reports a 25 MW wind project in Ma'an under Samra Electric Power Generation Co. and an EPC contractor, but this is a signed-project/contract development rather than an invitation to tender. It should be represented, if needed, as project/award context, not an open opportunity. [Source: https://www.arabnews.com/energy/jordan-uae-sign-epc-contract-for-25mw-wind-power-project-in-maan-2653215]

### Sector-source status and next checks
- Verified first-party route with visible tender rows: NPC.
- Verified first-party bids route with visible references but incomplete dates/status: JPPMC.
- Verified MEMR ended-tenders archive with lifecycle event families; it is not the current-invitations feed.
- Verified PPPU RFQ with explicit deadline, two-stage process and paid document-access condition.
- MEMR renewable-project PDF and 2026 industry directory are context/entity-resolution datasets only, not procurement feeds.
- Still to inspect directly: detail pages and PDFs for NPC/JPPMC samples; current (not archived) MEMR tenders route and pagination; Samra, CEGCO, AES Jordan, Al-Qatrana, Oman Asia and Zarqa Power Plant official procurement routes; renewables developers' own procurement pages where they publish buyer-side opportunities. Distinguish independent power producers from government buyers and private EPC/vendor opportunities.
- No source parser, scheduled refresh, integration test, production activation, merge or deployment was performed in this research update.


## Jordan power generation companies — Samra and CEGCO direct tender pages (20 December 2026)

### Samra Electric Power Generation Company (SEPCO)
- Official open/archived tender landing page: https://www.sepco.com.jo/en/tenders . The company also exposes a separate tender-news lifecycle table: https://www.sepco.com.jo/ar/tenders-news . The landing page confirms distinct Open Tenders and Archived Tenders areas; the news table is useful for tracking publication and award events.
- The official news table snapshot contains 2026 references including 108/2026 (mobile inventory management system), 107/2026 (computer equipment), 104/2026 (boiler steam outlet silencer fabrication), 103/2026 (Risha employee transport 2026/2027), 102/2026 (electrical control and low-voltage components), 106/2026 (valve spare parts), and 105/2026 (STG bypass spare parts). These are candidate notices from the first-party list, not proof that they are still open; retrieve each detail record and deadline.
- Crucially, the same table mixes “Tender has been published”, “preliminary referral”, and “awarded” events, plus re-tender notices and malformed/inconsistent reference formatting (e.g. 752026 vs 75/2026; 1052026 vs 105/2026). Normalize reference cautiously while retaining exact raw reference and event history. Do not collapse re-tenders into the prior notice unless the detail page confirms the lineage.
- The web crawler could read the tender-news table but could not open its page directly in this pass; record it as first-party route + indexed listing visible, while detail-page/PDF access, deadlines, attachments, and pagination remain to be tested. [Sources: official SEPCO routes above]

### Central Electricity Generating Company (CEGCO)
- Official site exposes three separate tender lifecycle routes: Advertised Tenders, Tenders under Evaluation, and Awarded Tenders, linked from its homepage. This is a useful first-party lifecycle structure and should map to separate event states rather than a single undifferentiated “tenders” feed. [Source: https://cegco.com.jo/]
- Advertised Tenders route: https://cegco.com.jo/Advertised-Tenders . Current indexed first page shows four records, all old sale/disposal notices with closing dates in 2021–2023; pagination indicates pages 1–4. No currently open procurement was visible in the indexed snapshot. A sale/disposal notice must be typed separately from a procurement opportunity. [Source: official Advertised Tenders route]
- Tenders under evaluation route: https://cegco.com.jo/Tenders-under-evaluation . Indexed sample contains legacy records from 2016/2018. Awarded Tenders route: https://cegco.com.jo/Awarded-tenders , with legacy records and pagination. The displayed date 01-01-2018 appears as a default/legacy value on multiple records; validate detail pages before treating it as a genuine event date.
- The CEGCO homepage states its role as generator and describes operating stations at Aqaba and Risha; NEPCO's official sector-structure page lists CEGCO, Samra, East Amman, Al-Qatrana, Oman Asia and AES Levant as generation companies. This sector map supports entity coverage, not ownership or current tender status. [Sources: https://cegco.com.jo/ ; https://www.nepco.com.jo/SectorStructure.aspx]
- Classification: CEGCO first-party tender portal and three lifecycle sections verified; indexed advertised list appears historical in this snapshot; current live procurement feed not established. Need inspect all four pages and detail/download links, and distinguish sale/disposal from purchases.

### Ma'an 25 MW wind project — contract, not open tender
- MEMR's official news states the EPC contract for the UAE-grant-funded 25 MW Batn Al-Ghoul wind project was signed on 2 August 2026 between Samra Electric Power Generation Company and the EPC contractor; the UAE/Masdar grant funds the project and Samra will operate/maintain it after commissioning. Represent as signed EPC/implementation project context, not a new open invitation. [Source: https://memr.gov.jo/EN//NewsDetails/2026080201]

### Updated energy-sector coverage boundary
- Samra: official open/archived route and a substantial official tender-news table identified; record-level deadlines and attachments still need extraction.
- CEGCO: official advertised/evaluation/awarded lifecycle routes verified; indexed current advertised page is historical in the visible sample; no live open tender confirmed.
- NEPCO's official generation-sector map identifies the remaining generation-company coverage targets: East Amman, Al-Qatrana, Oman Asia Energy (IPP3), and AES Levant (IPP4). Their individual procurement feeds are not verified yet.
- Renewable developers such as Kawar Energy and project companies such as Fujeij Wind Power Company are private-sector/project entities. Their corporate profiles and project descriptions are discovery/entity-resolution context only; do not present them as official public tender feeds without a first-party procurement page and an actual invitation.
- No parser code, polling schedule, integration tests, production source activation, merge, or deployment was performed in this research update.


## Jordan generation-sector entity crosswalk — East Amman, Qatrana, Amman Asia, Nebras/AES and Mafraq (20 December 2026)

### Sector roster and regulator cross-check
- NEPCO's official sector structure lists six generation companies: CEGCO, Samra, East Amman, Qatrana, Amman Asia Power (IPP3), and AES Levant (IPP4). Its same page states NEPCO is wholly government-owned and distribution companies are private-sector-owned; this is a sector roster, not a procurement directory. [Source: https://www.nepco.com.jo/en/SectorStructure.aspx]
- EMRC's official operations page additionally lists generation licences for AES Levant IPP4 (241 MW), Zarqa Generation Company (485 MW), and Attarat (470 MW oil shale). This shows NEPCO's sector roster and EMRC's licensed-generation roster are not identical; TenderHub must maintain separate “sector membership” and “licensed operator” entity relationships rather than assume one list is exhaustive. [Source: https://emrc.gov.jo/AR/ListDetails/العمليات_الرئيسية_لتوليد_الكهربائي/1327/1]
- EMRC's 2024 annual report gives plant availability indicators for East Amman, Qatrana, Amman Asia, AES Levant, CEGCO, Samra and Zarqa. This is operational context, not evidence of procurement activity. [Source: https://emrc.gov.jo/ebv4.0/root_storage/ar/eb_list_page/التقرير_السنوي_للعام_2024_.pdf]

### East Amman and AES Levant — current brand/operator name requires entity aliasing
- Nebras Power Jordan's official “About Us” page identifies the business formerly known as AES Jordan and describes IPP1 (formerly AES Jordan PSC) and IPP4 (formerly AES Levant Power Plant), with IPP4 operating a 241 MW tri-fuel plant. The official IPP4 project page repeats the former AES Levant name and current Nebras Power Jordan ownership/operation. [Sources: https://nebras-power.com.jo/en/about-us ; https://nebras-power.com.jo/en/projects/levant-tri-fuel-power-plant]
- NEPCO's roster still uses the historical AES Levant label for IPP4. Preserve “AES Levant” as an alias/historical legal-project name and connect it to Nebras Power Jordan only with a dated, sourced relationship; do not silently rewrite historical notices. [Source: NEPCO sector structure + Nebras official pages]
- Nebras' Amman East asset page states a 381 MW gas-fired plant, with NEPCO purchasing output under a long-term PPA until 2034; this conflicts with other secondary/older descriptions using 400/472 MW. Store capacity with source/date and do not treat capacity as a stable identity key. [Source: https://nebras-power.com/assets/listing/amman-east]
- EBRD's IPP4 project page says business opportunities/procurement should be directed to the client company and references historical project procurement. This is a project-level route to the sponsor, not a live public tender list. [Source: https://www.ebrd.com/home/work-with-us/projects/psd/44284.procurement.html]
- No public current procurement/tender feed for East Amman or Nebras IPP4 was verified in this pass. Treat as private IPP buyer candidates; do not claim official live tender coverage.

### Qatrana Electric Power Company (QEPC)
- Xenel's official company page describes Qatrana as a 373 MW combined-cycle gas turbine plant, joint venture between Xenel and Korea Electric Power Corporation, with a 25-year offtake from NEPCO. This is corporate/project information, not a procurement feed. [Source: https://xenelgroup.com/companies/qatrana-electric-power-company-qepc/]
- No first-party Qatrana procurement/tender index was found in this pass. The third-party TenderDaleel result labelled “Al-Qatrana Power” points to a World Bank project, not a Qatrana company-issued tender; discovery-only, do not ingest as a tender record. [Source: https://www.tenderdaleel.com/tender/4718?lang=en]

### Amman Asia Power Company (IPP3)
- NEPCO confirms IPP3 in the generation-sector roster. A Jordan industry directory gives a company contact and describes a 600 MW plant, while ASTRACO's project portfolio references Jordan IPP3 as a project with Amman Asia Electric Power Company as owner. These are entity-resolution clues, not authoritative tender feeds. [Sources: NEPCO roster; https://grc-jordan.org/info_card/amman-asia-east-generation-company/ ; https://www.astraco.com.jo/water--power/]
- No official company tender/procurement page or live invitation feed was located in this pass. Treat procurement access as not publicly verified; do not invent a website or tender endpoint from a contact listing.

### New Mafraq Power Plant — project procurement watch, not yet a tender
- AIIB's project page says financing of USD 325 million was approved on 16 December 2026 for a proposed 698.9 MW combined-cycle gas-fired plant in Mafraq. Sponsor: Etihad Development Company; implementing project company: Sharikat Al Khanasri Lil Taqa PSC; a 25-year PPA with NEPCO is stated. The project is marked “Approved”; this is project-finance approval, not an invitation to bid or proof construction procurement is open. [Source: https://www.aiib.org/en/projects/details/2026/approved/jordan-mafraq-power-plant.html]
- Monitor AIIB project disclosures, sponsor/project-company announcements and any lender procurement notices as separate potential procurement channels; never convert project approval into a tender notice.

### Sector coverage decision
- First-party public tender feeds found for Samra and CEGCO (with lifecycle/age limitations); no public live feed verified for East Amman/Nebras IPP1, Nebras IPP4/AES Levant, Qatrana QEPC or Amman Asia IPP3.
- Expand entity registry beyond NEPCO's six-company roster to include EMRC-licensed generators (including Zarqa and Attarat) and newly approved projects (Mafraq) with explicit entity types and dated relationships.
- Next: inspect official Attarat and Zarqa project-company procurement channels; check whether NEPCO, AIIB, EBRD, or sponsor pages publish project procurement notices; then continue renewable developer and solar/wind operator coverage. Keep government-issued tenders, private IPP procurement, lender procurement and project-finance announcements as distinct source/event classes.
- No source parser, automated polling, integration test, production activation, merge, or deployment was performed in this update.


## Jordan — Attarat, Zarqa generation and renewable-energy tender validation (20 December 2026)

### Attarat Power Company (APCO) / Attarat Mining Company / O&M company
- APCO's current official website identifies Attarat Power Company as developer, owner and operator of the 470 MW-net oil-shale station, with two 235 MW units; it separately identifies Attarat Mining Company and an operations-and-maintenance entity. Keep these as related but distinct legal/operating entities for buyer and issuer matching. [Sources: https://attaratpower.com.jo/ ; https://attaratpower.com.jo/about-us/]
- The company history says the EPC and mining tender process began in 2012 and EPC contract was signed in 2014–2015. This is historical project procurement, not a current tender. No current public tender/procurement index was identified on APCO's official pages in this pass. Record APCO as an important private power-sector buyer candidate, but source status “corporate site verified; public procurement feed not found”.

### Zarqa Power Generation Company / ACWA Power
- Jordan's 2025 statistical yearbook lists ACWA / Zarqa as a generation company and records 3,405.7 GWh electricity production (table 8.6). This is official sector evidence, not procurement evidence. [Source: https://dosweb.dos.gov.jo/databank/yearbook/YearBook_2025.pdf#page=116]
- An EBRD project disclosure identifies the Zarqa Power Plant project, ACWA Power as project contact, and a project company contact in Jordan. This is project-level evidence, not an official company tender portal. [Source: https://www.ebrd.com/home/work-with-us/projects/psd/47412.html]
- No first-party current tender/procurement listing for Zarqa Power Generation Company was verified in this pass. Treat any aggregator notices as discovery leads only until matched to ACWA/project-company official notice or a lender procurement notice.

### MEMR — 500 rooftop solar systems for families of martyrs (re-tender; expired)
- Official PDF re-tender notice: https://www.memr.gov.jo/EBV4.0/Root_Storage/AR/EB_Tenders/TN1-M-Works-2026-EA.pdf
- Tender ref 1/M/Works/2026: design, supply, installation, operation and maintenance of grid-connected solar systems and inverters for 500 homes across governorates, under the licences of the three electricity distribution companies. Eligibility requires specified government-contractor classification or EMRC renewable-energy licence. The official notice states document-sale period 25–29 October 2026. This window is past as of 20 December 2026; do not display as open. Extract the final bid-submission deadline only from the complete original PDF/addenda before calculating its lifecycle. The document confirms a re-tender event and must be linked to its prior notice if exact reference lineage is confirmed.
- This is a Ministry-issued public procurement for distributed solar installations, not a private developer tender. The three distribution companies are implementation/licence context, not necessarily the contracting issuer. Preserve MEMR as issuer and the named programme/beneficiary separately. [Source: official MEMR PDF above]

### Official generation-sector cross-check — 2025 output table
- Jordan Department of Statistics 2025 Statistical Yearbook, table 8.6, attributes generation to ACWA/Zarqa, CEGCO, AES/Attarat Power, SEPGCO/Samra, IPP1 and IPP4 (Nebras Power), IPP2/Qatrana, IPP3/Amman Asia, and renewable-energy companies connected to the transmission network. It records 4,337.5 GWh for renewable-energy companies in the transmission network. This is a valuable entity/sector crosswalk, but it is output statistics—not a tender feed, live capacity register, or ownership source. [Source: https://dosweb.dos.gov.jo/databank/yearbook/YearBook_2025.pdf#page=116]
- Note naming variation: NEPCO/EMRC may use historical plant/operator labels (e.g. AES/Attarat, IPP1/IPP4), while current corporate groups use newer brands (e.g. Nebras). Store source-specific names and dated aliases; never overwrite raw names.

### Renewable energy — procurement coverage decision
- MEMR's official re-tender for 500 solar systems is a concrete first-party example of renewable-energy procurement and demonstrates eligibility/licensing fields that should be captured.
- No direct current public procurement feed was confirmed for APCO or Zarqa/ACWA in this pass. The official sector statistics establish operators but do not prove that those companies publish tenders publicly.
- Continue next with official tender portals of solar/wind project companies and EPC buyers, and distinguish: government solar programmes; private IPP maintenance/supply; land/investment announcements; lender procurement; and completed EPC contracts. Never classify a signed project or generation statistic as a tender.
- No parser, scheduler, automated refresh, integration tests, production activation, merge, or deployment was performed in this research update.


## Jordan renewables — wind/solar operators, EPC firms and sector opportunity discovery (20 December 2026)

### Jordan Wind Project Company (JWPC) — Tafila Wind Farm
- First-party company site: https://jordanwind.com/who-we-are/ . JWPC describes itself as developer/owner of the 117 MW Tafila wind farm, operational since September 2015. Masdar's current project page states JWPC ownership as Masdar 50%, Tamasuk 30%, APICORP 20%; retain this dated ownership snapshot separately from older IFC project disclosures that show earlier shareholder structure. [Sources: JWPC official site; https://masdar.ae/en/renewables/our-projects/tafila-wind-farm ; IFC historical disclosure https://disclosures.ifc.org/project-detail/SII/31627/tafila-wind]
- The official site exposes corporate/project/news/contact information but no public tender or supplier-procurement listing was found in this pass. Classification: first-party operator identity confirmed; public procurement feed not found. [Source: JWPC official site]

### Mass Jordan Renewable Energy Company — Tafila 100 MW wind project
- Mass Group Holding official project page: https://massgroupholding.com/English/Newsdetail-unit_2.aspx?cor=7&jimare=14&title=Wind+Power+Project+%2F+100+MW+%2F+Jordan . It states the 100 MW Tafila wind project reached commercial operation in second half of 2020, with PPA signed in 2016 and EPC turnkey contracts signed in 2018. This is completed project/contract history, not an open tender.
- Official contact page lists Mass Jordan Renewable Energy Company and a project contact in Amman. No public current tender/procurement index was located. Keep as a private operator/buyer candidate, not a live feed. [Source: https://massgroupholding.com/English/Contactus.aspx]

### Abour Energy Company PSC (Xenel) and Daehan/KOSPO wind projects
- MEMR's 2025 renewable-project inventory lists Abour Energy Company PSC (Xenel), 51.75 MW, operational since July 2021, and Daehan/KOSPO, 51.75 MW, operational since July 2021. The inventory is an official operator/project crosswalk only; it does not expose tender announcements. [Source: https://www.memr.gov.jo/EBV4.0/Root_Storage/EN/Project/Renewable_projectsEN2025.pdf]
- Xenel corporate page identifies its Qatrana generation investment but no Abour/Daehan procurement feed was confirmed in this pass. Do not assume the project sponsor's general corporate site is a tender portal.

### Philadelphia Solar — manufacturer and EPC contractor, not a public tender authority
- Official company contact page: https://philadelphia-solar.com/contact/ . It provides direct commercial/technical enquiry routes and describes solar manufacturing, utility-scale/commercial solar, storage and steel structures. It is a supplier/EPC commercial contact page, not a public procurement notice feed.
- Official project news reports Philadelphia Solar as EPC contractor for a 3.513 MWp UNRWA project in Amman financed by KfW. The project record demonstrates the correct entity roles: UNRWA = owner/buyer; KfW = financier; Philadelphia Solar = EPC contractor; consultant separate. Do not attribute the UNRWA procurement to Philadelphia Solar as issuer. [Source: https://philadelphia-solar.com/news/news-unrwa-3-513-mwp-solar-project-jordan/]

### Green Sources Investment (GSI) — EPC/project portfolio
- Official portfolio: https://www.gsi.jo/our-projects/ . It lists operating Jordan PV projects including Al Haq 60 MWp (Ma'an), Noor Aqaba 5.4 MWp, Shams Al Safi 3.5 MWp, KASOTIC 3.3 MWp and numerous smaller commercial/industrial installations. This is an EPC/project portfolio, not a tender feed. Use for project/contractor entity resolution only; no public tender listing was verified.

### Kingdom for Energy Investments (KEC) — investor/project-company crosswalk
- Official generation portfolio: https://www.kec.jo/investment-portfolio/power-generation . It describes investments in four PV projects totalling 50 MW, Hosha for Energy Generation, Al Zanbaq (10 MW), Al Ward Al Joury (10 MW), Zahrat Al Salam (20-year direct-proposal contract with MEMR), and Zarqa conventional generation. This is an investor portfolio, not an active procurement feed. Keep investor, project company, operator and contracting authority as distinct entities.

### EDAMA — sector RFP/RFQ discovery page (not an official government portal)
- EDAMA Association tender/opportunity page: https://edama.jo/tenders/ . The page explicitly describes a list of RFP/RFQ opportunities provided by EDAMA or related to Jordan's energy/environment sector. Snapshot includes “IS Implementation Expert” dated 15 December 2026, “Stakeholders Zoning Expert” 27 October 2026, “Employment Impact Assessment and Labour Market Research for Renewable Energy in Jordan” 15 September 2026, and waste/electrical equipment calls earlier in 2026.
- Classification: industry-association opportunity discovery source, not a government tender platform and not necessarily a renewable-energy buyer. Individual RFP detail, issuer, submission deadline and attachments must be checked before ingestion. Keep EDAMA-hosted opportunities separate from official government notices and private buyer procurements. [Source: EDAMA tenders page]

### EMRC — regulatory context, not a tender feed
- EMRC's official renewable-energy overview explains the licensing/regulatory framework and that MEMR may issue competitive bids for approved sites. This supports source discovery and issuer classification; it does not itself establish a live tender listing. [Source: https://www.emrc.gov.jo/EN/Pages/Renewable_Energy]

### Renewables-source coverage assessment
- First-party operator/company/project pages identified: JWPC, Mass Jordan Renewable Energy, Philadelphia Solar, Green Sources Investment, and KEC; official MEMR inventory confirms Abour/Xenel and Daehan/KOSPO projects.
- Public procurement feed status: none of the above private operator/EPC pages was confirmed as a current public tender index in this pass. EDAMA provides sector RFP/RFQ discovery but is an association listing and needs per-notice verification.
- Important entity-role rule: project owner/buyer, developer, investor, operator, EPC contractor, financier, consultant, and regulator must be separate roles. Example: UNRWA / KfW / Philadelphia Solar are owner / financier / EPC respectively.
- Next: inspect official MEMR and PPPU active renewable/energy-storage procurement routes and document detail pages; then cross-check UNGM/World Bank/EBRD/AIIB project procurement notices for Jordan solar/wind projects without mixing lender opportunities with government or private-company tenders.
- No parser, automated polling, integration tests, production activation, merge, or deployment was performed in this update.


## Jordan — official PPP renewable/storage pipeline and development-bank procurement cross-check (20 December 2026)

### PPPU national project registry — wind and solar+BESS pipeline
- Official PPPU national registry: https://www.pppu.gov.jo/EN/List/Projects_
- Registry lists a proposed 100 MW wind power generation project to be developed/financed/constructed/operated/maintained under PPP, and a Solar PV Power Generation and Battery Energy Storage Project comprising 200 MW PV plus 100 MW / 4-hour (400 MWh) BESS connected to the national grid.
- These entries are registered/planned PPP projects, not by themselves open RFQs/RFPs. Store as pipeline/opportunity records with procurement_stage=project_registered and no submission deadline until a separate official solicitation appears. The page is dynamically loaded; full project details, sponsor, status, and downloadable documents need follow-up. [Source: official PPPU registry above]

### Al-Mujib 450 MW pumped hydro — corroborated official RFQ and subsequent information session
- PPPU RFQ announcement, dated 15 October 2026: https://www.pppu.gov.jo/En/NewsDetails/Request_for_Qualification_RFQ_Announcement . It confirms 450 MW, seven-hour full-load storage, BOOT/PPP, two-stage RFQ then RFP, and submission deadline Monday 18 January 2027 at 12:00 noon Jordan time. [Source: official PPPU RFQ]
- Ministry of Investment independently republishes the same RFQ and deadline: https://www.moin.gov.jo/EN//NewsDetails/Request_for_Qualification_RFQ_Announcement__AlMujib_Pumped_Hydro_Energy_Storage_Project_%E2%80%93_PPP_Project . Treat this as a second first-party source URL for the same procurement notice, not a duplicate tender. [Source: official MoIN republication]
- PPPU later announced a virtual information session scheduled for 11 November 2026 at 2:00 PM Jordan time: https://pppu.gov.jo/En/NewsDetails/Ministry_of_Investment_to_Host_Virtual_Information_Session_on_AlMujib_Pumped_Hydro_Energy_Storage_Project_%E2%80%93_PPP_Project . This is an event/update attached to the same RFQ lineage, not a separate tender. [Source: official PPPU information-session notice]
- RFQ documents are not freely downloadable through the public notice: applicant must email the PPPU, provide company registration evidence and proof of non-refundable JOD 1,000 / USD 1,410 fee. Capture document_access=paid_and_request_by_email; do not suggest that the full pack is public. The official deadline remains future-dated relative to this research snapshot; check amendments before any user acts. [Source: official PPPU RFQ]

### EBRD — national programme support for renewables and BESS tenders
- EBRD disclosed a technical-cooperation project titled “Support for the implementation of wind, solar PV and battery energy storage system tenders in Jordan”, project TCRS 22084, status “TC Com approved”, disclosed 17 September 2025: https://www.ebrd.com/home/work-with-us/projects/tcpsd/22084.overview.html . This is implementation support/technical assistance, not a live tender invitation.
- EBRD's 2026 announcement on cooperation with Jordan says the bank will support preparation and implementation of tenders for renewables and BESS, alongside electricity-sector reforms and transmission modernisation: https://www.ebrd.com/home/news-and-events/news/2026/ebrd-and-jordan-join-forces-to-enhance-energy-security-and-green.html . This indicates future procurement pipeline; it does not identify a currently open bidder solicitation. Monitor MEMR/NEPCO/PPPU/EBRD notices for actual RFQs/RFPs.

### AIIB / EBRD — Aqaba-Amman Water Desalination and Conveyance Project with 281 MW solar component
- AIIB project page: https://www.aiib.org/en/projects/details/2025/approved/jordan-aqaba-amman-water-desalination-and-conveyance-project-aawdcp.html . It identifies a 281 MW solar plant as one component of the approved water infrastructure project; financing approval dated 25 March 2026. This is a project description, not an open solar tender.
- EBRD project page: https://www.ebrd.com/home/work-with-us/projects/psd/53620.html . Project status “Signed”; National Carrier Project Company (SPV owned by Meridiam and Suez) is the project company; 30-year PPP concession with MWI; includes 281 MWp renewable energy system. This confirms role separation: MWI = public contracting/concession authority; NCPC = SPV/project company; Meridiam/Suez = owners; EBRD/AIIB = financiers; solar EPC/supplier role must be sourced from actual procurement notice.
- EBRD's public-sector signed-contract report for November 2026 shows a Jordan MR3 Water Pumping Stations Project contract for E&M installation awarded to JV Philadelphia Solar-Chain, signed 15 January 2026, and a battery-storage supervision engineer contract. These are signed contract/award records, not current tenders; they also demonstrate that a solar company can appear as an EPC contractor on a water-sector project without being the tender issuer. [Source: https://www.ebrd.com/content/dam/ebrd_dxp/assets/pdfs/project-procurement/reports/Public%20Sector%20Signed%20Contracts%20as%20of%20November2026.pdf#page=1]

### Procurement data model and coverage implications
- Add distinct record types: PPP_pipeline_project, RFQ, RFP, information_session, lender_technical_assistance, financing_approval, signed_contract, award, project_update.
- For a project with multiple sources, deduplicate on issuing authority + exact procurement reference; attach multiple first-party URLs and event notices to one procurement lineage. Do not deduplicate project pipeline announcements into RFQs.
- PPPU registry pipeline is a high-value monitoring source for planned 100 MW wind and 200 MW PV + 400 MWh BESS, but no public solicitation/deadline verified for those two entries in this pass.
- Al-Mujib is the only directly confirmed live RFQ in this subset, with future deadline and paid/requested document access; recheck for addenda before showing it as open.
- EBRD/AIIB pages provide pipeline and award context; they are not tender notices. Lender procurement must be separately captured only where a specific procurement notice exists.
- No parser, polling schedule, integration tests, production activation, merge, or deployment was performed in this update.


## International-financier procurement cross-check and correction of Jordan energy pipeline statuses (20 December 2026)

### EBRD / Water Authority of Jordan — Shallala wastewater treatment plant
- First-party EBRD Client E-Procurement Portal notice: https://ecepp.ebrd.com/delta/viewNotice.html?accessCode=NDE97GG5HH&locale=ru
- Project: Jordan: Shallala Wastewater Treatment Plant Rehabilitation and Expansion; EBRD Project ID 56399; client/procuring entity: Water Authority of Jordan (WAJ); ECEPP exercise ID 45743808.
- Notice type: Invitation for Prequalification; procurement: works; method: Open Tender Two Stage with PQQ; publication 28 September 2026; issue 28 September 2026; closing 12 January 2027 at 10:00 UK time (retain source timezone, do not silently convert).
- Scope: design-and-build rehabilitation/expansion of Shallala WWTP, new treatment train, and operation/maintenance. Financing: EBRD sovereign loan, EU grant in favour of Jordan for WAJ, and Jordanian financing for O&M.
- ECEPP response link: https://ecepp.ebrd.com/respond/NDE97GG5HH . Documentation is free in ECEPP; registration is required to access/participate.
- Separate consultancy procurement under same project: PIU support and construction supervision, ECEPP ID 45744314, published 19 August 2026, closed 12 October 2026. Keep as a separate procurement exercise under the same project, and classify closed, not current.
- General Procurement Notice (GPN) for project 56399, published 31 July 2026, is informational only and cannot be responded to. It describes a USD 55m EBRD loan, USD 13m EU investment grant and USD 2m technical-cooperation grant; estimated total project value USD 69m. Do not ingest GPN as an open tender.
- Data model: project parent = Shallala WWTP; separate child exercises = works prequalification 45743808 (open at snapshot) and consultancy 45744314 (closed). Client = WAJ; financier = EBRD/EU/Jordan; portal = ECEPP.
- Evidence: ECEPP live notice https://ecepp.ebrd.com/delta/viewNotice.html?accessCode=NDE97GG5HH&locale=ru ; ECEPP GPN https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=45743554 ; consultancy notice https://ecepp.ebrd.com/delta/viewNotice.html?accessCode=36RE2839AN .

### World Bank — Jordan SRSSP procurement notice
- World Bank procurement detail: https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00486196?lang=en
- Project ID P512635, Support to Resilient and Sustainable Social Protection in Jordan; notice OP00486196; published 8 December 2026; status Published at the captured snapshot.
- Borrower reference JO-SRSSP-GO-RFQ-005; Invitation for Bids / Request for Quotations; procuring entity = Ministry of Planning and International Cooperation (MoPIC); beneficiary = Ministry of Social Development / SRSSP; financier = World Bank.
- Scope: supply, installation and furnishing of custom office furniture for a meeting room. This is a real procurement notice, but not an energy/water procurement.
- Deadline: 21 December 2026 at 11:00 (notice timezone/context should be retained as shown by World Bank; notice text specifies 11:00 AM Jordan local time).
- Bid security: 3% of total bid value; tender documents described as free through the MoPIC official site link embedded in the notice. Submission is a sealed envelope to MoPIC, not an online ECEPP response.
- Keep reference exactly as JO-SRSSP-GO-RFQ-005 and preserve World Bank notice number OP00486196. Do not treat aggregator-reported RFQ-006 as verified until its first-party World Bank notice is located.
- Evidence: https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00486196?lang=en .

### Jordan energy pipeline — important deadline correction and lifecycle separation
- Official Jordan News Agency (Petra) report dated 19 November 2026: https://petra.gov.jo/service/index.php/ar/news/وزارة-الطاقة-تطرح-حزمة-من-الفرص-الاستثمارية-في-قطاع-الطاقة-خلال-مؤتمر-الاستثمار-الأردني-الأوروبي
- The Petra report clarifies the 100 MW / 400 MWh battery energy storage system is a planned BOO investment opportunity, with prequalification expected in March 2027. It is NOT the project whose RFQ deadline is 18 January 2027. Do not create an active battery RFQ from this report.
- The 18 January 2027, 12:00 PM Jordan-time RFQ deadline belongs to the Al-Mujib 450 MW / 7-hour pumped-hydro storage PPP project, announced by PPPU/MoIN on 15 October 2026. RFQ documents require company registration evidence and a non-refundable JOD 1,000 (or USD 1,410) fee; this is a live RFQ but document access is conditional/paid. Official notice: https://www.pppu.gov.jo/En/NewsDetails/Request_for_Qualification_RFQ_Announcement .
- The planned 200 MW solar BOO project: Petra says investor prequalification is expected February 2027; no open RFQ confirmed in this research snapshot.
- The planned 100 MW wind BOO project: Petra says investor prequalification is expected March 2028; no open RFQ confirmed in this research snapshot.
- The 100 MW / 400 MWh battery BOO project: Petra says investor prequalification is expected March 2027; no open RFQ confirmed in this research snapshot.
- Green hydrogen/ammonia shared infrastructure: Petra reports the DBO tender process is already underway and RFPs were issued to prequalified competitors on 25 October 2026, with award targeted for Q1 2027. This is a restricted second-stage competition, not an open public invitation to all suppliers. Issuer/responsible project entity is National Gas Transmission Company, fully owned by National Petroleum Company, per Petra report. Preserve as a procurement exercise with restricted eligibility only if an official first-party tender notice/document is located; until then mark source evidence as Petra government news report, not direct tender feed.
- Petra's report also describes investment opportunities in gas distribution networks and Risha gas processing/transmission. Treat as project/opportunity pipeline unless a formal procurement notice with reference, deadline, issuer and submission channel is found.
- The separate PPPU 100 MW wind and 200 MW PV + BESS registry entries are project pipeline records, not proof of a published RFQ/RFP.
- Do not merge the battery BESS with Al-Mujib pumped hydro. They are distinct assets, procurement paths, dates and project owners/offtakers.
- Evidence: Petra 19 Nov 2026 report above; PPPU Al-Mujib RFQ above; EBRD technical-assistance document describing the planned three separate 200 MW solar, 100 MW wind and 100 MW/4-hour BESS BOO tenders: https://ewsdata.rightsindevelopment.org/temp/tmpzItVdX/EBRD-22084.pdf#page=3 .

### Classification and ingestion rules reinforced by this cross-check
- Distinguish project parent, financier, borrower, procuring entity/client, beneficiary, off-taker, project company, procurement portal and contractor.
- Treat GPNs, financing approvals, technical-assistance assignments, investment announcements and PPP pipeline entries as project/procurement-planning events, not bid invitations.
- Preserve every separate ECEPP exercise ID under a project parent; a works prequalification and a consultancy procurement are not duplicates.
- Preserve original portal timezone and original source URL. For any display-time conversion, retain source timestamp and timezone as canonical fields.
- Third-party tender aggregators may provide discovery clues, but do not create a record from an aggregator-only notice (e.g., alleged World Bank RFQ-006) until a first-party source confirms the notice number, buyer, scope and deadline.


## Jordan UNGM / UNRWA / FAO / UN-Women / TED cross-check (20 December 2026)

### UNRWA solar PV renewable-energy certificates — active EOI
- First-party UNGM notice: https://www.ungm.org/Public/Notice/325762
- Issuer: UNRWA; notice type Request for EOI; reference UNRWA/CSSD/AK/001/2026; published 15 December 2026; beneficiary countries/territories field says Jordan; deadline 10 January 2027 09:00 GMT+3 (Amman local time).
- Scope: prequalify and shortlist suppliers to register, issue, commercialize and broker International Renewable Energy Certificates (I-REC(E)) for UNRWA's existing and planned solar PV systems in one or more of its fields of operation.
- Important scope caveat: beneficiary country is listed as Jordan, but description says one or more UNRWA fields; do not assert the resulting service is exclusively Jordan-only without reviewing full documents.
- Classify as EOI/prequalification for professional/market services linked to solar PV environmental attributes, not a solar plant EPC/construction tender.
- UNRWA states on its own procurement page that it publishes ITBs, RFPs, RFIs and EOIs on UNGM, and that some opportunities use In-Tend integrated with UNGM; vendors must register and submit through the portal where specified. Official guidance: https://www.unrwa.org/procurement/tenders .

### FAO Jordan laboratory equipment and kits — active ITB
- First-party UNGM notice: https://www.ungm.org/Public/Notice/325388
- Reference 2026/FNJOR/FNJOR/139290; issuer FAO; notice type Invitation to Bid; published 10 December 2026; beneficiary country Jordan.
- Scope: laboratory equipment and kits delivered to Amman, Karak and Irbid.
- Deadline 16 January 2027 23:59 GMT+3.
- FAO requires at least UNGM Basic Registration; bids are accepted only through the UNGM portal, not by email or paper.
- Documents are accessed under the UNGM Documents tab following the attached bidder instructions; contact FAO-JO@fao.org.
- Classify as active international-organization procurement in Jordan, not a Jordan government buyer notice.

### UN Women Jordan market assessment — active RFP
- First-party UNGM notice: https://www.ungm.org/Public/Notice/325639
- Reference UNW-JOR-2026-00092; issuer UN Women; notice type Request for Proposal; published 14 December 2026; beneficiary Jordan; basic registration level.
- Deadline displayed by UNGM as 10 January 2027 04:00 GMT-5. Retain this original timezone exactly; the corresponding Jordan time is 10 January 2027 12:00 noon GMT+3 (8-hour difference).
- Solicitation documents are accessed through the UNDP/UN Women Quantum supplier workflow; new suppliers register in the Quantum supplier portal, existing suppliers log in. Notice contact: jordan.procurement@unwomen.org.
- Scope is market assessment/product selection; do not infer the specific market/product without reading the restricted solicitation package.

### UNRWA Jordan medical consumables and information requests
- First-party UNGM ITB: https://www.ungm.org/Public/Notice/325900
  - Reference ITB#3426000057; reusable/disinfectable nebulizer sets for adult and pediatric patients, Jordan Field, local suppliers in Jordan only.
  - Published 16 December 2026; deadline 11 January 2027 13:00 GMT+3 / Amman time.
  - ITB; vendors register on UNGM, select UNRWA and express interest to access documents; bids submitted online through the portal.
- First-party UNGM RFI: https://www.ungm.org/Public/Notice/325584
  - Reference RFI/UNRWA/CSSD/(SH)/165/2026; request for information on pharmaceutical items for Jordan Field, local suppliers only.
  - Published 13 December 2026; deadline 12 January 2027 15:00 GMT+3.
  - This is market research/RFI, not a bid invitation or awardable tender; store as RFI and do not mix into active bid counts.

### UNRWA construction prequalification roster
- First-party UNGM notice: https://www.ungm.org/Public/Notice/325990
- Reference EOIW-26-001; Request for EOI; published 17 December 2026; deadline 31 December 2027 13:00 GMT+3.
- UNRWA HQ Amman seeks eligible construction, renovation, maintenance and civil-works contractors for a roster for future Jordan operations projects.
- This is a long-lived vendor roster / prequalification, not a specific works contract. Preserve its roster validity/deadline and future-procurement relationship separately from later project tenders.

### UNRWA official procurement page — direct feed and lifecycle
- First-party page: https://www.unrwa.org/procurement/tenders
- The page states UNRWA publishes opportunities on UNGM and some use In-Tend integrated with UNGM; vendors must register and submit via the relevant portal.
- Snapshot examples on the official page:
  - TBW-3526000035-(MI), construction of a new co-ed school at Marka Camp; publish date 3 December 2026; close 30 December 2026 13:00 Amman time. The official page links the tender PDF.
  - ITBS-3326000008-(BR), printer/multifunction device maintenance and genuine spare parts; close 21 December 2026 13:00 Amman time; linked to UNGM RFI 324583, with clarification deadline 10 December 2026. Preserve RFI/ITB linkage and the distinct clarification/submission dates.
- Treat the UNRWA page as an official discovery/index source, and UNGM/In-Tend as the response and amendment channel. Poll both; do not assume the HTML page contains all attachments or latest addenda.

### UNOPS / Royal Medical Services — medical equipment tender with unresolved amendment deadline
- First-party UNGM notice: https://www.ungm.org/Public/Notice/323860
- Reference ITB/2026/65229; issuer UNOPS; beneficiary King Hussein Medical Center / Royal Medical Services, Jordan; scope supply, installation and commissioning of medical equipment for Princess Muna Al-Hussein Maternity Hospital.
- Published 26 November 2026; notice header shows 5 January 2027 09:00 GMT+0, but amendment #1 dated 10 December says bid and clarification deadlines were extended by two additional weeks and directs bidders to UNOPS eSourcing for revised schedule and documents. Another clarification on 14 December says new deadline will be published shortly.
- Therefore do NOT treat 5 January as confirmed current deadline. Mark deadline_conflict/amendment_pending; fetch current UNOPS eSourcing package or a later amendment before computing lifecycle. This is a useful test case for detecting change-notice text that supersedes the headline deadline.
- Portal requirement: UNOPS eSourcing via UNGM; supplier must be registered with UNOPS and logged in. Technical amendment includes revised Schedule of Requirements REV 1 for Lot 4 item 23; preserve document version and amendment history.

### UNDP Amman regional hub building maintenance — active RFQ
- First-party UNGM notice: https://www.ungm.org/Public/Notice/326011
- Reference UNDP-R47-00370; issuer UNDP Regional Bureau for Arab States; Request for Quotation; published 17 December 2026; beneficiary Jordan.
- Deadline 4 January 2027 03:00 GMT-5, equivalent to 4 January 2027 11:00 GMT+3 Jordan time; retain source timezone as canonical.
- Scope: long-term agreement for general building maintenance at UNDP RBAS Hub in Amman, including aluminum/windows, carpentry/glass, boilers/heating, sanitary/pest control, minor construction, electrical, air conditioning, decontamination and solar panel maintenance.
- Submission via UNDP procurement system as instructed in solicitation documents. This is an international-organization procurement, not a Jordan government tender.

### WHO Jordan hotel framework agreement — active RFP
- First-party UNGM notice: https://www.ungm.org/Public/Notice/324869
- Reference EM/ACO/JOR/P/0009869; issuer WHO; published 16 December 2026; deadline 4 January 2027 12:00 GMT+3.
- Scope: long-term agreement with hotels; notice explicitly says deadline was extended to 4 January and offers must be submitted through e-tendering portal.
- Preserve amendment/extension as a lifecycle event and not just a static date.

### GPD / TED ambulance notice — discovery candidate pending direct TED verification
- Third-party index reports TED publication 877189-2026, buyer General Procurement Department (GPD), Jordan, “Purchase of equipped ambulances”, supplies, CPV 34114121, publication 17 December 2026, deadline 16 February 2027 12:00, estimated value EUR 990,000 excluding VAT.
- Candidate direct TED URL based on TED's documented notice URL pattern: https://ted.europa.eu/en/notice/-/detail/877189-2026 . It was not retrievable in this check, so keep this record as unverified discovery lead until TED itself or the signed notice XML/PDF is accessible.
- Do not promote third-party-only metadata to a verified active government tender. The TED help explains latest change notices supersede earlier versions; store notice version/publication number and related notice chain: https://ted.europa.eu/en/help/notice-view .

### Data-model implications from these notices
- Add source_family values for UNGM, UNRWA first-party procurement index, UNOPS eSourcing, UNDP Quantum/Jaggaer, WHO e-tendering, TED and EBRD ECEPP.
- Add notice_type distinctions: ITB, RFP, RFQ, RFI, EOI, prequalification roster, GPN and award; only ITB/RFP/RFQ and live competitive prequalification should count as open bid opportunities, with explicit rules for EOI/RFI.
- Add fields: original_deadline, original_timezone, normalized_deadline_utc, displayed_local_deadline, amendment_id/version, deadline_conflict, access_registration_level, submission_portal, submission_method, geographic_scope_text, beneficiary_countries, and source_verification_level.
- A Jordan beneficiary tag is not necessarily an exclusive Jordan delivery footprint: retain the notice's stated geographic scope text, especially for UNRWA multi-field or regional solicitations.
- Use official UNGM notice IDs as stable identifiers; link issuer-specific portal exercises (In-Tend, Quantum, UNOPS eSourcing) as child submission records rather than creating duplicate tenders.


## JONEPS live-list snapshot, GPD source routing, MWI page limitations, and World Bank notice verification (20 December 2026)

### JONEPS central invitation list — direct first-party snapshot
- Official live invitation search: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- A crawl of the official JONEPS list (snapshot observed 20 December 2026) showed 776 results over 78 pages. This count is volatile and must never be hardcoded as a permanent total.
- Search form exposes tender number/name, local/international type, subtype, funding source, sections, status, fiscal year, procedure method, purchasing/requesting entity, submission-deadline range, publication-date range, classification and tender stage. This is useful for building a structured discovery adapter, but the form does not by itself prove an open/closed status.
- Visible first-page examples (all showed publication date 9 December 2026; retain Arabic title and exact reference):
  - 2026005156-00 — New Rehab Municipality, works: “13/2026 تنفيذ قاعة متعددة الاغراض بلدة عين / بلدية رحاب / للمرة الثانية”; deadline 30 December 2026. This is a second-call works invitation; preserve “second time” in title/event lineage.
  - 2026005084-00 — Ministry of Health, works: dental specialist centre at Al-Tawal Al-Janoubi health centre, Balqa; JONEPS reference title includes local tender ص/2026/88; deadline 22 December 2026.
  - 2026005120-00 — University of Jordan, supplies: supply, install, operate and maintain anaesthesia/recovery medical equipment for University of Jordan Hospital; deadline 4 January 2027.
  - 2026005146-00 — Government Procurement Department, supplies: cardiac electrophysiology/ablation consumables, pacemakers and paediatric interventional catheterization supplies for Prince Hamzah Government Hospital; deadline 3 January 2027.
  - 2026005164-00 — Al-Basiliya Municipality, works: roads paving/asphalt and culverts; deadline 17 December 2026 (past at 20 Dec snapshot; do not count as open absent extension).
  - 2026004658-01 — Civil Aviation Regulatory Commission, works: maintenance and roof insulation for Queen Alia Airport control tower; deadline 13 December 2026 (past at snapshot).
  - 2026004623-00 — Al-Husseiniya Municipality road construction/maintenance listing displayed deadline 17 November 2026 and status “cancelled”; preserve cancellation and original deadline as separate lifecycle fields.
  - 2026005147-00 — Hosha Municipality computers; deadline 15 December 2026 (past at snapshot).
  - 2026003555-10 — Ministry of Health plain male latex condoms; deadline 14 December 2026 (past at snapshot).
- The list renders generic lifecycle labels such as inquiry, submission, open, preliminary award, final award; labels must be captured from each record/detail and not inferred from the presence of the word “open” in a shared status legend.
- Adapter design: poll the official invitation list and follow tender detail pages to obtain exact attachments, addenda, submission channel, status and timestamps. Store snapshot retrieval time, page number, raw HTML/text, source URL and per-record change hash. Pagination should continue until the current last page; do not assume 78 pages remains stable.
- Evidence: first-party JONEPS list https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do (search-engine crawl snapshot; direct page opening was not available in this check).

### World Bank RFQ-005 — first-party confirmation
- World Bank notice OP00486196 is first-party verified: https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00486196?lang=en
- Project P512635, Support to Resilient and Sustainable Social Protection in Jordan; status Published; notice type Invitation for Bids; procurement method RFQ; borrower reference JO-SRSSP-GO-RFQ-005; published 8 December 2026; deadline 21 December 2026 11:00.
- Procuring entity = Ministry of Planning and International Cooperation; beneficiary = Ministry of Social Development / SRSSP; World Bank = financier.
- Scope: supply, installation and furnishing of custom office furniture for a meeting room. Submission by signed/stamped sealed envelope at MoPIC, Amman; bid security 3% of total bid value; documents free via official MoPIC link https://goto.jo/9a8f4fb9-8 . This is not an online World Bank portal submission.
- Use the World Bank notice as the canonical source for the tender and its deadline; the World Bank notice contains the full scope, submission instructions, bid security and contact details.

### World Bank RFQ-006 — aggregator discovery lead, not yet first-party verified
- A third-party listing reports borrower reference JO-SRSSP-GO-RFQ-006, supply and installation of IT equipment for the meeting room at MoSD, publication 8 December 2026, deadline 21 December 2026, financed by World Bank, with an official MoPIC short link https://goto.jo/220d9198-c .
- The short link and World Bank procurement-detail record could not be independently retrieved/confirmed as a first-party notice in this check. Keep RFQ-006 as discovery_candidate / verification_pending; do not add it to verified active notices or present it as confirmed until the World Bank or MoPIC page is accessible and confirms the reference, scope and deadline.
- Distinguish from verified RFQ-005: RFQ-005 is office furniture, while RFQ-006 is reported as IT equipment. Never merge them because both relate to the same meeting room/program.
- Discovery source only: https://www.humanitariantenders.org/en/notice/supply-and-installation-of-it-equipment-for-the-meeting-room-at-mosd-8080492/ .

### Government Procurement Department (GPD) — explicit current/archived split
- Official GPD page: https://www.gpd.gov.jo/Default/En
- GPD explicitly says its website's general “Bids” information represents previous and archived bids, and directs users to JONEPS for current bid information.
- GPD still exposes separate medicines tender ads, supplies tender ads, bid-opening minutes, live broadcast, referrals, archived tenders, annual purchase plans and complaint-review decisions.
- Ingestion rule: use JONEPS as the current invitation source for GPD buyer records; use GPD medicines/supplies pages for historical evidence, openings, referrals, award and archive lifecycle events. Do not ingest the GPD homepage archive as a current tender feed.
- The official GPD page identifies its role in joint procurement of medicines and medical supplies for the public health sector, including Ministry of Health and Royal Medical Services. Buyer/beneficiary must be retained separately when the JONEPS record identifies a hospital or end-user.
- Evidence: https://www.gpd.gov.jo/Default/En .

### Ministry of Water and Irrigation (MWI) — live page is dynamic and its crawl is stale
- Official page: https://mwi.gov.jo/AR/Modules/tenders
- The page itself offers a selector for MWI tenders, Water Authority tenders and Jordan Valley Authority tenders, plus a separate ended-tenders route. It also exposes pagination; the opened page snapshot displayed 23 pages.
- Search-engine indexed content recently showed page-one items such as fuel supply to Water Authority, Tender 37-Supplies-2026 (listed 25 October 2026); JVA consultancy JO-JVA-064-CS-QCBS; FARA-8-2026 and FARA-10-2026; well drilling and wastewater operation/supply tenders. However, the actual opened HTML snapshot exposed older page-one records dated January/February 2026 and the site's “last modified” stamp was 12 February 2026.
- Therefore the indexed October 2026 list and the rendered page are inconsistent snapshots. Do not treat the MWI page-one indexed list as a reliable real-time open-tender register without selecting the authority, checking each notice, deadline, amendment and ended-tender counterpart.
- The page's selector and separate ended route suggest at least three distinct buyer streams (MWI, WAJ, JVA); store each issuing entity separately even though they share a portal.
- Adapter requirement: inspect the page's dynamic network-backed list and selected authority state; crawl every page and preserve the ended list and event links. Until that is tested, source status = official_index_found / dynamic_feed_unverified, not production-ready.
- Evidence: https://mwi.gov.jo/AR/Modules/tenders .

### Other World Bank/JVA consultant notices — discovery only
- A third-party Jordan opportunities page lists World Bank-financed Jordan Valley Authority individual-consultant EOIs JO-JVA-113-CS-INDV (Dam Safety expert, reported deadline 11 January 2027) and JO-JVA-114-CS-INDV (Hydrologist, reported deadline 18 January 2027).
- First-party World Bank procurement detail pages for these exact references were not located in this verification pass. Retain as discovery leads only; do not count them as verified current opportunities until World Bank or JVA first-party notice records are found.
- Do not classify individual consultant EOI as a company tender; it is an individual consultant recruitment opportunity and should have its own eligibility/audience category.

### Source-quality and dashboard implications
- Distinguish source feed freshness from notice freshness: a recently crawled page can expose stale content; record page-level last-modified time and each notice's publication/update time separately.
- Distinguish official index found, official notice verified, attachments verified, amendments checked, and automated polling tested. Do not collapse these into a single “verified” boolean.
- Keep an opportunity visible with a warning when a portal is official but its current data cannot be independently refreshed; never infer current/open from a stale “current tenders” page label.
- For World Bank-funded procurements, borrower reference and World Bank notice ID are separate identifiers; retain both and link the public agency as procuring entity and the World Bank as financier.


## Jordan procurement refresh — JONEPS, UNGM and EBRD snapshot (20 December 2026)

### First-party JONEPS snapshot
- Official invitation list: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- Search-engine snapshot exposed 776 results / 78 pages (volatile; never hardcode this count).
- Visible examples in the 20 Dec snapshot:
  - 2026005156-00, New Rehab Municipality, second call for multipurpose hall in Ain, closing 30 Dec 2026.
  - 2026005084-00, Ministry of Health, specialist dental centre at Al-Tawal Al-Janoubi health centre, closing 22 Dec 2026.
  - 2026005120-00, University of Jordan, supply/install/operate/maintain anaesthesia and ICU medical equipment, closing 4 Jan 2027.
  - 2026005146-00, Government Tenders Department, cardiac electrophysiology/ablation and paediatric interventional catheterization supplies for Prince Hamzah Government Hospital, closing 3 Jan 2027.
  - 2026005164-00, Al-Basiliya Municipality roads/culverts works, closing 17 Dec 2026 (expired in this snapshot).
  - 2026005147-00, Hosha Municipality computers, closing 15 Dec 2026 (expired).
- These are snapshot-derived leads; re-fetch the official notice and amendments before presenting live status. Preserve exact buyer, title, reference and deadline. JONEPS listing itself is first-party; no assumption that search result snippets are complete.

### NEPCO direct listing cross-check
- Official index: https://nepco.com.jo/en/Tenders.aspx
- 88/2026 general safety materials, JONEPS 2026005116, close 28 Dec 2026; NEPCO explicitly says electronic unified procurement.
- 87/2026 computer consumables/toners, close 20 Dec 2026; deadline date is current-day in snapshot and should be treated as closing/possibly expired pending exact cut-off confirmation.
- 86/2026 transformer-oil testing devices, close 31 Jan 2027.
- 84/2026 OHTL route modifications at crossings with new phosphate railway and Ma'an land port, close 13 Jan 2027; prior research found discrepancy with a PDF date, so keep conflict flag until original tender document/addenda resolve it.
- 83/2026 HVAC filters, JONEPS 2026005108, close 28 Dec 2026.
- 82/2026 power conversion devices, JONEPS 2026005180, close 31 Jan 2027.
- NEPCO direct index and JONEPS cross-posts must be deduplicated to one procurement record where buyer/reference match, retaining both source URLs.

### UNGM — Jordan beneficiary opportunities
- FAO, reference 2026/FNJOR/FNJOR/139290, procurement of laboratory equipment and kits for delivery to Amman, Karak and Irbid; published 10 Dec 2026; deadline 16 Jan 2027 23:59 Jordan time. Offers only through UNGM portal; Basic registration required. Official notice: https://www.ungm.org/Public/Notice/325388
- UN Women, reference UNW-JOR-2026-00092, market assessment/product selection RFP; published 14 Dec 2026; displayed deadline 26 Dec 2026 03:47 GMT-5. Preserve the portal's timezone as displayed and normalize only after confirming the notice's actual submission instructions. Official notice: https://www.ungm.org/Public/Notice/325639
- UNDP RBAS Hub, reference UNDP-R47-00370, long-term agreement for general building maintenance in Amman; published 17 Dec 2026; displayed deadline 4 Jan 2027 03:00 GMT-5. Treat as regional hub procurement with Jordan beneficiary/location, not a Jordan government tender. Official notice: https://www.ungm.org/Public/Notice/326011
- UNRWA, reference RFI/UNRWA/CSSD/(SH)/165/2026, request for information on pharmaceutical items for Jordan Field; published 13 Dec 2026; deadline 12 Jan 2027 15:00 Jordan time. This is market research / supplier identification (RFI), not a bid invitation or awardable tender; keep separate type. Official notice: https://www.ungm.org/Public/Notice/325584
- UNICEF, reference LITB 9207825, printers and desktops; published 13 Dec 2026; deadline 20 Dec 2026 12:00 Amman time. Deadline has passed at the 20 Dec evening snapshot; preserve as recently closed, not open. Official notice: https://www.ungm.org/Public/Notice/325591
- UNGM's general opportunity search page supports beneficiary-country and opportunity-type filtering: https://www.ungm.org/public/notice. Search result snapshots are not a complete or stable feed; query Jordan and inspect each notice.

### EBRD ECEPP — confirmed active prequalification snapshot
- Water Authority of Jordan client, EBRD project 56399, ECEPP exercise 45743808: Shallala Wastewater Treatment Plant Rehabilitation and Expansion Works including Operation and Maintenance.
- Notice type: Invitation for Prequalification; design-and-build works with O&M; open two-stage tender with PQQ.
- Published 28 Sep 2026; closing 12 Jan 2027 10:00 (portal time as displayed).
- EBRD sovereign loan plus EU grant and borrower financing. Procurement is conducted in ECEPP; registration and portal submission are required.
- Official notice: https://ecepp.ebrd.com/delta/viewNotice.html?accessCode=NDE97GG5HH&locale=fr
- Treat as one WAJ procurement opportunity, not multiple notices for its financing sources. Recheck ECEPP for addenda and closing-date changes.

### Classification and ingestion controls
- Distinguish procurement invitation (JONEPS / NEPCO / ECEPP), RFP, RFI, regional UN LTA, and closed notice.
- A Jordan beneficiary-country filter on UNGM does not imply the issuer is a Jordanian public authority.
- Keep portal timezone text, normalized timestamp, and normalization confidence as separate fields; never silently reinterpret a displayed GMT offset.
- Keep expired and deadline-day records in lifecycle history; do not show as open without current official evidence.
- No new production connector was implemented or activated by this research update.


## Jordan deadline-sensitive JONEPS leads and cross-source validation limits (20 December 2026)

### New discovery leads from third-party indexes — NOT yet first-party verified
The following records were surfaced by independent tender aggregators on 20 Dec 2026. The official JONEPS invitation list URL was tested in this research session but was not accessible to the web retrieval tool. Therefore these entries are discovery leads only: do not label them verified/open or publish normalized deadlines until the exact JONEPS notice, amendments and submission instructions are retrieved.

- JONEPS 2026005103-00, Sahab Municipality, maintenance/sustainability of lighting lines and installation of floodlights; aggregator snapshot shows 20 Dec 2026.
- JONEPS 2026005041-00, National Electric Power Company (NEPCO), purchase of computer consumables/toner; snapshot shows 20 Dec 2026.
- JONEPS 2026005100-00, Muath Bin Jabal Municipality, computers/servers/printers (third call); snapshot shows 20 Dec 2026.
- JONEPS 2026005104-00, Umm Al-Basateen Municipality, cleaning works/land parcel-related request; snapshot shows 20 Dec 2026.
- JONEPS 2026005085-00, Al-Quweira Municipality, cleaning workers and street/public-area cleaning; snapshot shows 20 Dec 2026.
- JONEPS 2026004695-00, Ministry of Local Administration, supply of two 11–14 passenger buses; snapshot shows 21 Dec 2026.
- JONEPS 2026004818-00, Ministry of Transport, preparation/equipment of a meteorology studio at South Marka; snapshot shows 21 Dec 2026.
- JONEPS 2026004137-02, University of Jordan, cleaning services for an academy building; snapshot shows 21 Dec 2026.
- JONEPS 2026004914-01, Mafraq Works Directorate, rural/secondary/main road construction and improvement; aggregator gives 22 Dec 2026 13:00 Amman time and clarification deadline 8 Dec. Third-party detail page reproduces notice fields but the official notice/PDF and amendments remain to be checked.
- Additional aggregator leads include GTD central tenders 120/2026, 121/2026, 130/2026 and 131/2026, and Ministry of Health laboratory/diagnostic supply notices; capture exact JONEPS IDs and official documents before ingestion.

### International procurement notices and classification leads
- World Bank / Support to Resilient and Sustainable Social Protection in Jordan:
  - JO-SRSSP-GO-RFQ-005, supply and installation of furniture for MOSD meeting room; aggregator indicates closing 21 Dec 2026.
  - JO-SRSSP-GO-RFQ-006, supply and installation of IT equipment for MOSD meeting room; aggregator indicates closing 21 Dec 2026.
  - These are distinct RFQs under a World Bank-supported project, not JONEPS records. Retrieve the official World Bank procurement notice and RFQ documents before presenting as confirmed.
- TED notice 827204-2026, Expertise France, supply/conversion/delivery/testing/commissioning/training/after-sales support for four CASEVAC and two MEDEVAC 4x4 ambulances; aggregator indicates deadline 31 Dec 2026 16:30 UTC. Confirm the notice's place of performance and eligibility before associating with Jordan.
- TED notice 877189-2026, General Procurement Department, purchase of equipped ambulances; aggregator indicates deadline 16 Feb 2027 10:00 UTC. Retrieve TED/official JONEPS record and check whether it is cross-posted; avoid duplicate records.
- UNOPS medical-equipment opportunity at Princess Muna Al-Hussein Maternity Hospital was surfaced by an aggregator; verify original UNOPS notice, closing date and amendment before ingesting.
- Arab Potash Company two-calendar-year blanket purchase agreement for ready-mixed concrete is a company procurement lead, not a government tender; keep in a separate buyer class and verify the company's own procurement notice.

### Data quality / source-access result
- Official JONEPS invitation list URL: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do — direct retrieval attempt returned an access/internal error in this research session. This is a limitation of the retrieval route, not evidence that the portal is down.
- Third-party indexes disagree on whether some records close on 20 Dec or 21 Dec; keep raw date, source, timezone and retrieval timestamp separately.
- On 20 Dec 2026 evening Jordan time, any deadline shown as 20 Dec must be treated as deadline-day/possibly closed until the official notice specifies the exact hour.
- Never use aggregator labels such as “Open” as proof of current availability. Reconcile original tender reference, buyer, amendment number, official portal and deadline.
- No connector, scraper, scheduler or production source was activated by this research update.


## Jordan official JONEPS re-check and amendment candidates (20 December 2026)

### First-party JONEPS evidence now directly retrievable
- Official JONEPS tender-list page: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=CM10000000
- Search result rendered the official table and reported 776 results / 78 pages. Treat count as a volatile snapshot, never a configured constant.
- First-party rows visible in the retrieved snapshot:
  - 2026005120-00, University of Jordan, supply, installation, operation and maintenance of medical equipment for its Anaesthesia and Resuscitation Department; published 09 Dec 2026; submission deadline 04 Jan 2027.
  - 2026005146-00, Government Tenders Department, cardiac electrophysiology/ablation, pacemaker and paediatric interventional catheterization consumables for Prince Hamzah Government Hospital; published 09 Dec 2026; deadline 03 Jan 2027.
  - 2026005147-00, Hosha Municipality, computers; published 09 Dec 2026; deadline 15 Dec 2026 (expired by 20 Dec).
  - 2026004658-01, Civil Aviation Regulatory Commission, maintenance and waterproofing of Queen Alia International Airport air-traffic-control tower roof; published 09 Dec 2026; deadline 13 Dec 2026 (expired).
  - A Ministry of Health works row appears with deadline 22 Dec 2026, but the retrieved table excerpt did not expose its exact reference/title; do not create a record until detail is fetched.
  - 2026004704-02, Government Tenders Department, disinfectants; published 09 Dec 2026; deadline 13 Dec 2026 (expired).
  - 2026004623-00, Al-Husseiniya Municipality roads construction/maintenance; row marked cancelled and its displayed deadline 17 Nov 2026; preserve cancellation event, not open status.
- Important correction: the official JONEPS page is reachable via search-indexed rendering even though a prior direct retrieval route returned an internal/access error. Record the retrieval-method limitation precisely; do not say JONEPS itself is down.
- JONEPS home page: https://www.joneps.gov.jo/ surfaced latest notice titles dated 07 Dec 2026, including asphalt patching, asphalt mix for Al-Ma'arad Municipality, 10ml syringe disposable with needle, road opening/paving/drainage culverts, archaeological-site interpretation signs in Mafraq, and 2027–2030 Eaton backup power supply maintenance agreement. These homepage teasers are leads; fetch each full notice for exact ID, buyer, deadline and attachments.

### High-priority amendment candidates from third-party detail pages — verify on JONEPS
- Government Tenders Department central tender 116/2026, JONEPS 2026004886-00 (amended invitation): third-party page reports two amendments extending submission to 23 Dec 2026 12:00 Amman and bid opening to 23 Dec 13:00; previous date reportedly 21 Dec. Official amended notice and original document still required before using new date as authoritative.
- Government Tenders Department central tender 127/2026, JONEPS 2026004955-00 (amended invitation): third-party page reports two amendments extending submission to 30 Dec 2026 12:00 Amman and opening to 30 Dec 13:00; previous date reportedly 21 Dec. Official amended notice and original document still required.
- University of Jordan, 2026005096-00, processed meat supplies for Food and Nutrition Services Department: third-party page reports publication 06 Dec 2026, submission 28 Dec 2026 11:00 Amman, opening 12:00; exact original JONEPS record still to be checked.
- Do not overwrite original dates. Store each amendment as a dated event with source, old value, new value, timezone and verification state. If the official JONEPS event history conflicts with the aggregator, official notice and signed addendum take precedence.

### Further JONEPS discovery leads (aggregator only)
- The following 20–21 Dec closing-date entries were found on aggregator snapshots: Sahab Municipality lighting maintenance (2026005103-00); NEPCO computer consumables (2026005041-00); Muath Bin Jabal Municipality computers/servers/printers (2026005100-00); Umm Al-Basateen Municipality cleaning request (2026005104-00); Al-Quweira Municipality cleaning services (2026005085-00); Ministry of Local Administration two 11–14 passenger buses (2026004695-00); Ministry of Transport meteorology studio preparation (2026004818-00); University of Jordan academy-building cleaning contract (2026004137-02).
- Treat as leads only; do not set active/open status until the JONEPS notice and any amendments are fetched.
- Aggregator pages also surfaced multiple central tenders, medical diagnostics supplies and a Princess Muna hospital UNOPS equipment opportunity. These require exact original issuer/notice verification and must not be merged across unrelated buyer entities.

### Integration acceptance criteria reinforced
- Ingest from official JONEPS notice and retain original notice/document URLs, exact ID, buyer, publication time, original deadline and every amendment/cancellation/opening/referral/award event.
- Current lifecycle status is derived from latest authoritative event plus deadline; preserve raw portal status separately.
- Duplicate matching must use buyer/issuer + exact procurement reference, with cross-posted portal URLs stored as aliases. Never merge solely by similar translated titles.
- A record with missing exact title/reference or an unresolved amendment remains “needs verification”, not “open”.
- This update is research documentation only. No scraper, connector, scheduler, production source activation, deployment or merge was performed.


## Jordan JONEPS first-party live snapshot and NEPCO refresh (20 December 2026)

### Official JONEPS first-party listing — newly retrieved
- Official invitation listing: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- The search-rendered official listing is now directly readable in this retrieval session. This supersedes the earlier note that the list could not be read by the retrieval route; it does not mean the portal had been down.
- Snapshot counts differed by page rendering: 776 results / 78 pages on one view and 774 / 78 on another. Treat counts as volatile/cache-dependent; never hardcode them.
- First-party records visible:
  - 2026005156-00, New Rehab Municipality, 13/2026 works: multipurpose hall in Ain town, second call; published 09 Dec 2026; deadline 30 Dec 2026.
  - 2026005084-00, Ministry of Health, works to establish specialist dental centre at Al-Tawal Al-Janoubi Health Centre, Balqa; published 09 Dec 2026; deadline 22 Dec 2026.
  - 2026005120-00, University of Jordan, supply/install/operate/maintain medical equipment for Anaesthesia and Resuscitation Department; published 09 Dec 2026; deadline 04 Jan 2027.
  - 2026005146-00, Government Tenders Department, cardiac electrophysiology/ablation, pacemaker and paediatric interventional catheterization consumables for Prince Hamzah Government Hospital; published 09 Dec 2026; deadline 03 Jan 2027.
  - 2026004729-01, University of Jordan, food-service requirements (sweets and flour); published 09 Dec 2026; deadline 28 Dec 2026.
  - 2026004728-02, Government Tenders Department, maintenance of Companies Control Department records warehouse in Zarqa; published 09 Dec 2026; deadline 21 Dec 2026.
  - 2026005147-00, Hosha Municipality computers; deadline 15 Dec 2026 (expired).
  - 2026004658-01, Civil Aviation Regulatory Commission, Queen Alia Airport air-traffic-control tower roof maintenance/waterproofing; deadline 13 Dec 2026 (expired).
  - 2026004704-02, Government Tenders Department, disinfectants; deadline 13 Dec 2026 (expired).
  - 2026004623-00, Al-Husseiniya Municipality roads; explicitly marked cancelled, despite a stale displayed deadline 17 Nov 2026. Lifecycle must be cancelled, not open.
- JONEPS homepage also surfaced notices dated 08 Dec 2026: Wadi Al-Arab Dam access-road paving; Wala Dam sediment removal/road opening; Digital Skills Academy workshop rehabilitation; Al-Bashir Hospital monitoring equipment and dialysis equipment; and Irbid Works Directorate building maintenance. These are teaser titles only; fetch full notice for IDs/deadlines before creating records.
- The official JONEPS page's status row contains workflow labels (inquiry, deposit, open, preliminary award, final award). Do not interpret the presence of a workflow label as proof that each tender is currently open; derive lifecycle from the notice's actual events and dates.

### NEPCO first-party deadline refresh
- Official tender index: https://www.nepco.com.jo/Tenders.aspx
- 88/2026, general safety materials, JONEPS 2026005116, deadline 28 Dec 2026; document price JOD 50; electronic procurement via JONEPS.
- 87/2026, computer consumables/toners, deadline 20 Dec 2026; deadline-day snapshot, treat as closing/possibly closed unless exact time and extension are checked.
- 86/2026, transformer-oil testing devices, deadline 31 Jan 2027; document price JOD 50.
- 84/2026, engineering/procurement/installation/commissioning for modifications to existing overhead transmission line routes at crossings with new phosphate railway and Ma'an land port, deadline 13 Jan 2027; document price JOD 1,080. Earlier research recorded a conflicting date in a PDF; resolve from official tender detail/addenda before final ingestion.
- 83/2026, HVAC filters, JONEPS 2026005108, deadline 28 Dec 2026; document price JOD 25.
- 82/2026, power conversion devices, JONEPS 2026005180, deadline 31 Jan 2027; document price JOD 125.
- 72/2026, replacement/addition of 132kV busbar insulators at Ishtafina substation, deadline 20 Dec 2026; deadline-day status requires exact cut-off check.
- 60/2026, design/supply/installation/testing/commissioning of Marka Al-Jadida and Abu Nsair 132/33kV substations, deadline 01 Feb 2027; document price JOD 5,000.
- NEPCO's own notice confirms JONEPS as the electronic submission channel for several records. Retain NEPCO notice as issuer-side source and JONEPS URL as procurement-platform alias.

### Ingestion rules / corrections
- Treat 20 Dec 2026 deadline records as deadline-day, not safely open; exact time or formal extension is needed.
- Record explicit cancelled state for JONEPS 2026004623-00.
- Distinguish JONEPS official rows from third-party aggregator leads. Aggregator-only records in previous sections remain unverified until the corresponding first-party notice is matched.
- This is a research refresh only; no source connector, scraper, scheduler, production activation, deployment or merge was performed.


## Jordan procurement document-level deadline audit — NEPCO 84/2026 and GTD amendments (20 December 2026)

### NEPCO tender 84/2026 — explicit unresolved document conflict
- NEPCO official tender detail page states closing date 13 Jan 2027 at 14:00 Amman time, with document fee JOD 1,080 and bid security JOD 158,000:
  https://www.nepco.com.jo/en/TenderPage.aspx?q=JWSZLdEZ%2Bl6VLKpBsDmTq1mvL3JDAiFtLFBM%2Buj52NcMser2cr1qHd2NpCCEJ8Xc2H%2B3PdnMI5TY5qGeg6ncGA%3D%3D&sig=T5hvVRsIosAg8axQGcH8AkZZTaug5yniwtG026xz%2FSE%3D
- The same official tender's 277-page PDF, page 30, states a submission deadline of 23 Dec 2026 at 14:00 Amman local time:
  https://www.nepco.com.jo/store/DOCS/finance/Tender%2084-2026%20.pdf#page=30
- NEPCO's listing page currently displays 13 Jan 2027; the official detail page repeats 13 Jan 2027. However, the official PDF clause remains contradictory. The PDF says the employer may extend the deadline by addendum, but the retrieved excerpt does not expose an addendum explicitly replacing 23 Dec with 13 Jan.
- Data-quality decision: do not silently choose either date. Preserve listing/detail value 13 Jan 2027 14:00 (official web page), PDF value 23 Dec 2026 14:00 (official tender document), conflict state unresolved, and action to locate a formal addendum or confirm directly with NEPCO before presenting as a safe live opportunity.
- The official PDF also describes whole-scope EPC procurement and permits JV/consortium subject to local contractor requirements; retain as eligibility metadata only after checking full tender data and applicable addenda.

### NEPCO 87/2026 — deadline-day exact time
- Official detail page states 20 Dec 2026 at 14:00 for computer consumables/toners; the tender listing displays date only.
- At the 20 Dec evening research snapshot, classify as deadline passed/closed unless an official extension exists. Do not show as currently open merely because listing still contains the record.
- Official detail: https://www.nepco.com.jo/en/TenderPage.aspx?q=t6i5rzdnbF8i021QbOyvp0JEFSvYg2KbmdZE6dBmBx619jjZSK0D4mr55ZHgU26JUFdWQHqChpXpIVDOUJy2gA%3D&sig=4DPzktrBWeL%2FRyNQb6ac0c4L9Mhw7tDym4S%2BAK%2Fr2%2Bc%3D

### JONEPS official listing revalidated
- Official list: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- Search-rendered current page continues to show 776 results / 78 pages (snapshot only).
- First-page examples revalidated: 2026005156-00 New Rehab Municipality hall (30 Dec); 2026005084-00 Ministry of Health dental centre (22 Dec); 2026005120-00 University of Jordan medical equipment (4 Jan); 2026005146-00 Prince Hamzah medical consumables (3 Jan); 2026004623-00 Al-Husseiniya roads explicitly cancelled.
- The portal row displays workflow stages (inquiry, deposit, open, preliminary award, final award). Do not mistake the generic stage labels for the current status of every listed record.

### Government Tenders Department amendments — corroboration still incomplete
- Central tender 116/2026, JONEPS 2026004886-00: FreeTender reports amended invitation and two amendments; submission deadline changed from 21 Dec to 23 Dec 2026 09:00 UTC (12:00 Amman), opening changed to 23 Dec 10:00 UTC (13:00 Amman). This is third-party amendment history, not yet matched to an official JONEPS addendum. Official JONEPS notice remains required.
- Central tender 127/2026, JONEPS 2026004955-00: aggregator snapshots conflict: one lists 21 Dec, another buyer feed lists 30 Dec. Prior note reporting 30 Dec as amended remains unconfirmed by official addendum. Preserve both raw observations and mark deadline unresolved pending official record.
- Third-party buyer feed also surfaces GTD central tenders 117/2026, 118/2026, 120/2026, 121/2026, and 128/2026. They remain discovery leads until exact official notice and documents are matched.

### Implementation implications
- Store each source assertion independently: source class (official listing, official detail, official PDF, aggregator), captured_at, raw date/time/timezone, normalized timestamp, and confidence.
- If official listing and official PDF conflict, set deadline_status to conflict; do not display an unqualified countdown or open badge.
- If a third-party source reports an amendment but no official addendum is retrievable, store as unverified amendment candidate; never overwrite the original official date.
- This update is research documentation only. No code integration, scraper, scheduler, connector, production activation, deployment or merge was performed.


## NEPCO 84/2026 deeper document audit — submission method, eligibility and date conflict (20 December 2026)

### Evidence read directly from the official 277-page tender document
- Tender 84/2026 is an EPC/design-build procurement for modification of existing 132 kV overhead transmission lines at crossings with the phosphate railway and Ma'an land port, in two lots. The invitation requires bids for the whole project scope; partial-scope bids are not accepted.
- Tender document price: JOD 1,080 (non-refundable).
- Bid security: JOD 158,000.
- Eligibility: invitation states open to tenderers from all countries; requires at least four completed 132 kV OHTL (or above) double-circuit contracts, at least two outside the bidder's home country (with stated local-tenderer/manufacturer exception), and evidence that projects have been in successful commercial operation for at least one year within the last ten years.
- JV/consortium is allowed, subject to partner assessment and a signed agreement. After award, the bidder must partner with a local contractor and satisfy the stated Jordanian registrations/association requirements.
- Submission instructions in the PDF specify four separately sealed envelopes (technical, financial, tender security, qualification/eligibility) delivered to NEPCO's procurement committee in Amman. This is a physical/sealed-envelope method in the document, not an assumption of JONEPS electronic submission.
- Primary PDF sections: invitation pages 7–11; eligibility pages 14–15; deadline and envelope procedure pages 29–30; tender data/modified clauses pages 49–51.
- Official PDF: https://www.nepco.com.jo/store/DOCS/finance/Tender%2084-2026%20.pdf
- Official listing/detail page currently displays close date 13 Jan 2027. The PDF invitation and its tender-data replacement clause both explicitly retain 23 Dec 2026 at 14:00 Amman time. Search within the 277-page PDF did not find 13 Jan 2027 or a specific addendum title that explicitly replaces the deadline. The PDF contains amended/replaced contract clauses, but the retrieved amendment text does not resolve the deadline conflict.
- Data-quality outcome remains deadline conflict: keep the official web listing/detail assertion (13 Jan 2027) and official PDF assertion (23 Dec 2026 14:00) side by side. Do not mark this notice as a safely open opportunity or calculate a definitive countdown until NEPCO publishes a clear corrigendum/addendum or confirms in writing.
- Official sources: listing https://nepco.com.jo/en/Tenders.aspx ; detail page reachable from the listing; PDF above.

### Other NEPCO notices — official detail pages should be fetched individually
- NEPCO 88/2026 general safety materials: listing deadline 28 Dec 2026; official detail page states submission by 14:00 on 28 Dec 2026, document fee JOD 50 and bid security JOD 840. JONEPS reference 2026005116; online submission via JONEPS is stated for this notice.
- NEPCO 87/2026 computer consumables/toners: official detail page gives 20 Dec 2026 at 14:00; at the 20 Dec evening snapshot, classify as closed unless a formal extension appears.
- NEPCO 83/2026 HVAC filters: listing close 28 Dec 2026, JONEPS 2026005108, document fee JOD 25; fetch its own detail/addenda for exact time and bid security before full ingestion.
- NEPCO 82/2026 power conversion devices: listing close 31 Jan 2027, JONEPS 2026005180, document fee JOD 125; fetch its own detail/addenda for exact time and bid security before full ingestion.
- NEPCO 86/2026 transformer-oil testing devices: listing close 31 Jan 2027, document fee JOD 50; fetch detail for exact time, bid security and submission channel.
- NEPCO 72/2026 132 kV busbar disconnectors at Ishtafina substation: listing close 20 Dec 2026; treat as deadline-day/closed at evening snapshot unless an official extension exists.

### Product/data model implications
- Submission channel is a per-notice field; do not infer JONEPS electronic submission for every NEPCO tender merely because some NEPCO notices use JONEPS.
- Capture document fee and bid security separately; these are bidder participation costs/requirements, not contract value.
- Eligibility criteria and whole-scope/lot constraints must be extracted from the primary document, not generated from a translated title.
- A listing/detail deadline and a PDF deadline can both be first-party evidence yet conflict; keep both assertions and raise a human verification task rather than automatically choosing the newest crawl.
- This is research documentation only; no production connector, scraper, scheduler, activation, deployment or merge was performed.


## Jordan NEPCO official-document confirmation and fresh JONEPS deadline leads (20 December 2026)

### NEPCO 83/2026 — primary PDF confirms submission instructions
- Official PDF: https://www.nepco.com.jo/store/DOCS/finance/%D8%B9%D8%B7%D8%A7%D8%A1%2083-2026%D9%81%D9%84%D8%A7%D8%AA%D8%B1%20%D8%A7%D9%84%D8%AA%D9%83%D9%8A%D9%8A%D9%81.pdf
- Supply of filters for central air-conditioning and ventilation systems.
- The invitation page states electronic submission through JONEPS by Monday 28 Dec 2026 at 14:00 Amman time.
- NEPCO listing maps this tender to JONEPS reference 2026005108; copy price JOD 25.
- This is an official document-level confirmation, not merely the listing date. Retrieve remaining clauses/addenda for bid security and technical eligibility before full record completion.

### NEPCO 88/2026 — primary PDF confirms submission instructions
- Official PDF: https://www.nepco.com.jo/store/DOCS/finance/Tender%2088-2026%20%D9%85%D9%88%D8%A7%D8%AF%20%D8%B3%D9%84%D8%A7%D9%85%D8%A9.pdf
- General safety materials; electronic submission through JONEPS by Monday 28 Dec 2026 at 14:00 Amman time.
- NEPCO listing maps to JONEPS reference 2026005116; copy price JOD 50.
- Primary PDF is direct evidence of the exact deadline and channel. Remaining document clauses and amendments still need extraction before full ingestion.

### NEPCO 82/2026 — official detail-page fields
- Power conversion devices; JONEPS reference 2026005180.
- Official detail states deadline 31 Jan 2027 at 14:00, copy price JOD 125, bid security JOD 3,300 (bank guarantee).
- Detail page: https://www.nepco.com.jo/en/TenderPage.aspx?q=FOK7eeYTThMjrPvXyQQtkoA9QN9ze2bFRCI4mK%2B3HvGHFq9%2Bp4DnFfsrQCeR77ZzIvP6SRpHWGof2UpiK5fjKg%3D%3D&sig=s0Fl%2FJSd%2FvR0brmKVPs9laBaP4nZBnkfo5ikGgLovrQ%3D
- The detail says offers should be submitted to the secretary of NEPCO purchasing committee at the company address, while the listing also says the tender is launched through JONEPS. Treat submission channel as needing reconciliation with the full notice/JONEPS record; do not infer online submission solely from the listing note.

### Fresh Jordan tender leads — third-party aggregator snapshot, not yet primary-verified
The 20 Dec snapshot from tender aggregators surfaced additional candidate records. They are discovery leads only until the exact JONEPS notice, document and amendments are retrieved:
- Ministry of Health: viral-test materials and reagents, including PCR, genetic and serum/virus reagents for Prince Hamzah Hospital; several entries show 20–21 Dec deadlines.
- University of Jordan: original printer toner for computer labs, CBC device for a research project, GC system for scientific research, 2027 packaging materials, and cleaning services for an academy building; displayed deadlines 20–21 Dec.
- Ministry of Health: maintenance agreement for addiction rehabilitation centre / sera and vaccines building, reference shown by aggregator as S/2026/82; displayed 22 Dec.
- Jordan Customs: Dell EMC XC Core server support/maintenance; displayed 22 Dec.
- Aqaba Works Directorate: construction of pedestrian bridges, central procurement references 130/2026 and 131/2026 (integrity commission expansion design and Al-Hussein district health centre design); displayed 21 Dec.
- Government Tenders Department: central tender 120/2026 for rehabilitation/maintenance of Desert Highway; displayed 27 Dec.
- Government Tenders Department: central tender 127/2026 for asphalt mix rehabilitation/maintenance in southern region; displayed 30 Dec.
- Municipal opportunities include hot asphalt mix (Rabiyat Al-Koura), fuel supply (Basiliya), concrete pipes (Greater Irbid), metal waste containers (Central Shouneh), and fuel for Kafr Anja municipal vehicles; deadlines displayed 21–27 Dec.
- A separate UNOPS medical-equipment opportunity for Princess Muna Al-Hussein Maternity Hospital appears in aggregator results. Keep it as UNOPS procurement, not a Jordan government buyer, pending the official UNOPS notice.

### Data quality and next actions
- For NEPCO 82/2026, reconcile the listing's JONEPS reference with detail-page submission address and the actual JONEPS tender notice; retain both source assertions.
- For NEPCO 83/2026 and 88/2026, store exact 14:00 deadline and JONEPS electronic submission from their primary PDFs.
- All aggregator leads above remain unverified and must not be shown as active/open in TenderHub until matched to the primary notice.
- This update is research documentation only. No scraping code, source connector, scheduler, production activation, deployment or merge was performed.


## GTD amendment reconciliation leads and NEPCO 86/2026 channel conflict (20 December 2026)

### GTD central tender 127/2026 — amendment evidence is secondary, not yet primary-confirmed
- JONEPS reference surfaced by aggregators: 2026004955-00, amended invitation.
- A third-party mirror reports two amendments and changes both submission deadline and bid-opening time from 21 Dec to 30 Dec 2026; its displayed Amman deadline is 12:00 and opening is 13:00.
- Another aggregator's live list also displays 30 Dec 2026.
- Official JONEPS landing page is accessible in search indexing, but direct page opening was not available in this research pass; the exact official amended record and amendment documents were not independently retrieved.
- Data handling: preserve the mirror's amendment history as an unverified lead. Do not label the 30 Dec date as officially confirmed or set a production countdown until the amended JONEPS record/PDF is checked.

### GTD central tender 116/2026 — deadline mismatch remains unresolved
- Reference surfaced as 2026004886-00.
- One aggregator reports 21 Dec 2026; another list displays 23 Dec 2026. No official corrigendum/addendum was retrieved in this pass.
- Do not choose either date. Mark as deadline conflict / manual verification required; do not calculate an open/closed status from the disputed date.

### NEPCO 86/2026 — official listing/detail channel mismatch
- Official NEPCO tender listing: https://www.nepco.com.jo/Tenders.aspx
- Tender: transformer-oil testing devices; JONEPS reference 202600? (listing must be cross-checked for exact full reference); closing date 31 Jan 2027; document price JOD 50.
- Official detail page: https://nepco.com.jo/en/TenderPage.aspx?q=w5D0OuxpR06mti%2B4AquaQQ6Z3uEEjAYcOakwKVkcl0y1BIikKBjrgLqzHn7WmyvayAaahuCvjXXHQgwffA7%2B5g%3D%3D&sig=yyiEa3TB3WfiEaDP7cHLlSD1lPCWIwnQYNokXOZ%2Fu1w%3D
- The detail states offers should be submitted to the secretary of the purchasing committee at NEPCO's Zahran Street address, and that bid security of JOD 1,500 is a bank guarantee. The same notice text says tender documents/specifications and payment are handled through JONEPS and that the offers are submitted electronically, while also requiring physical delivery of the bid bond.
- This is not necessarily a contradiction: electronic offer submission may coexist with physical bid-security delivery. Record the two channels separately: offer = JONEPS electronic; original bid guarantee = physical delivery to NEPCO. Confirm exact JONEPS tender reference and PDF wording before final source mapping.
- Closing time in official detail: 31 Jan 2027 at 14:00 Amman time.

### NEPCO 83/2026 and 88/2026 — bid-security details surfaced in third-party mirrors
- NEPCO 83/2026 / JONEPS 2026005108: document fee JOD 25; mirror reports bid security JOD 370, validity 90 days ending 28 Mar 2027; official NEPCO listing confirms the JONEPS reference and 28 Dec closing date. Treat security amount as a mirror-derived lead until the original NEPCO PDF is inspected.
- NEPCO 88/2026 / JONEPS 2026005116: document fee JOD 50; mirror reports bid security JOD 840, validity 90 days ending 28 Mar 2027; official NEPCO listing confirms the JONEPS reference and 28 Dec closing date. Treat security amount as a mirror-derived lead until the original NEPCO PDF is inspected.
- Never promote third-party security values to verified official fields without checking the source document.

### Evidence discipline
- NEPCO official listing confirms 83/2026, 82/2026, 88/2026 and 86/2026 records and displayed close dates; official detail page for 86/2026 confirms the JOD 1,500 security and 14:00 close.
- JONEPS is the authoritative procurement system for its own notices, but a search-indexed homepage or aggregator copy does not prove a particular amendment. Capture the official notice ID, amendment sequence, timestamp, and attachment hashes/URLs when available.
- This is research documentation only; no scraper, scheduler, production source activation, deployment or merge was performed.


## Official Yarmouk Water live tender register correction; GTD 116/127 amendment conflicts (20 December 2026)

### Yarmouk Water — O-T-S-2026-179, Hakama Well 9
- Official Yarmouk Water tender register: https://yw.com.jo/Tenders.aspx
- Current register row identifies O-T-S-2026-179, "صيانة ومعالجة بئر حكما 9", document-sale start 8 Dec 2026, document-sale end 20 Dec 2026, last deposit deadline 21 Dec 2026, document price JOD 25, and links for notice, appendices and preliminary award.
- This resolves the apparent 30 Nov vs 21 Dec discrepancy: the earlier official PDF was the original/previous version, while the current official tender register lists the later re-issued/updated procurement window. Keep both versions in history; current listing is primary evidence for the 21 Dec deadline. Fetch the linked "ملاحق" item and notice PDF at ingestion time and record the version/date.
- The same company register has separate "Under Assignment" listing; do not confuse a tender's active listing with later assignment/award lifecycle. A Yarmouk register snapshot should ingest current tender table and under-assignment table separately.
- Third-party buyer page lists other YWC notices (e.g. YWC-SI-Binder-File-4-5, YWC-2026-27389, YWC-C-T-W-2026-092), but those should remain discovery leads until matched to YWC's official table and linked notice files.

### GTD 127/2026 — 2026004955-00: unresolved conflicting amendment status
- FreeTender currently reports two amendments and a 30 Dec 2026 12:00 Amman submission deadline / 13:00 opening, while its own reproduced original notice text shows 21 Dec 2026 12:00 / 13:00.
- MunaqasatAI's tender page still displays 21 Dec 2026 and offers an "ملحق 1" PDF among its linked official-document copies, but the indexed summary does not expose the amendment's content or prove whether it changes the deadline.
- Therefore do not mark 30 Dec as officially confirmed. Preserve both date candidates, the two reported amendments, and the source/version discrepancy. Resolve only by retrieving and reading the actual amendment PDF from the issuer/JONEPS, checking its tender number and issue date.
- MunaqasatAI's displayed bid bond JOD 65,000 and booklet fee JOD 500 are third-party extracted values, not yet verified directly from issuer-hosted documents in this pass.

### GTD 116/2026 — 2026004886-00: unresolved deadline
- FreeTender reports two amendments and a 23 Dec 2026 12:00 Amman deadline / 13:00 opening; MunaqasatAI continues to display 21 Dec 2026.
- No issuer-hosted addendum or JONEPS tender-detail record was retrieved in this pass. Keep deadline as conflict / manual verification; do not choose 21 or 23 Dec based solely on aggregators.

### JONEPS amendment rule and data model
- JONEPS bidder instructions state the buyer may issue an amended invitation and/or addendum to modify tender documents; each addendum becomes part of the tender documents and is binding on bidders, and the buyer must publish an announcement of the amendment through the same or another suitable announcement channel.
- Source: https://www.joneps.gov.jo/pt/plm/moveSinglePageSBDInstructionsBidders.do?menuId=PT01000000&subMenuId=PT01071020&upperMenuId=PT01070000
- Data model: store original notice version, amended invitation versions, each addendum as a separate immutable document/version with source URL, issuer, issue/publication date, affected fields, and extracted before/after values. The latest date is only authoritative when the linked issuer amendment actually changes that date. Never overwrite the original date; retain history and evidence.
- Research only: no production connector, crawler, automatic deadline updater, source activation, deployment, or merge performed.


## Jordan GTD amended-notice cross-check: tenders 116/2026 and 127/2026 (20 December 2026)

Scope: re-check of the two previously unresolved Government Tenders Department (GTD) road-works notices, using JONEPS discovery plus multiple secondary indexes. This is a research/status record, not production ingestion.

### Tender 116/2026 — Central Region
- JONEPS notice reference: `2026004886-00`; title concerns asphalt-mix maintenance, traffic-safety works, and protection of water installations in the Central Region.
- Original deadline is reported as 21 Dec 2026.
- FreeTender's notice page explicitly labels the record `دعوة معدلة`, reports two amendments, and records the submission deadline moving from 21 Dec 2026 09:00 UTC to 23 Dec 2026 09:00 UTC (12:00 Amman), with bid opening moving from 21 Dec 10:00 UTC to 23 Dec 10:00 UTC. This is strong corroboration of the 23 Dec date, but remains secondary evidence until the JONEPS amendment PDF/record is retrieved.
- TenderDaleel and askTender also list 23 Dec 2026; MunaqasatAI's current detail page still displays 21 Dec 2026, showing that aggregator pages can be stale/internally inconsistent.
- JONEPS invitation-list page was reachable in search, but its rendered result set contained only the search form and no tender rows. This is not evidence that the tender is absent or closed; exact notice retrieval was not achieved in this pass.
- Status: **probable amended deadline 23 Dec 2026, not yet first-party-confirmed**. Do not present as officially verified/active without obtaining the JONEPS notice or amendment itself.

### Tender 127/2026 — South Region
- JONEPS notice reference: `2026004955-00`; title concerns rehabilitation/maintenance of asphalt mixes, traffic-safety works, and water-installation protections in the South Region.
- Original deadline is reported as 21 Dec 2026.
- FreeTender's page labels the notice `دعوة معدلة`, reports two amendments, and records the submission deadline moving from 21 Dec 2026 09:00 UTC to 30 Dec 2026 09:00 UTC (12:00 Amman), with bid opening moving from 21 Dec 10:00 UTC to 30 Dec 10:00 UTC.
- TenderDaleel also lists 30 Dec 2026. MunaqasatAI's detail page still displays 21 Dec 2026. The attached item titled `ملحق 1.PDF` is linked by the secondary page, but its content has not been inspected as a first-party JONEPS addendum in this pass.
- Status: **probable amended deadline 30 Dec 2026, corroborated by two secondary indexes but not yet first-party-confirmed**. Preserve the 21 Dec original and the 30 Dec reported amended date separately; do not silently overwrite.

### Data-quality / implementation rules reinforced
- Preserve notice identity using the JONEPS reference, issuer, and title; keep source URLs and each amendment as separate evidence events.
- Record original deadline, amended deadline, bid-opening time, source observation time, timezone, and verification grade independently.
- A secondary aggregator's `amended` label is a discovery lead, not a first-party proof. A conflicting/stale aggregator must not override the newest official addendum.
- The JONEPS invitation-list search rendering with zero displayed rows is a retrieval limitation in this pass, not proof of no record.
- Neither notice is marked production-active or officially verified from its amendment in this update. Next research step: retrieve the exact JONEPS notice pages and original amendment attachments for both references, then compare the dated PDF text against the platform's current structured deadline.

### Evidence checked (20 Dec 2026)
- JONEPS invitation-list search page: `https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=0000000000` (search form rendered; no result rows in search snapshot).
- FreeTender 116/2026: `https://freetender.net/tender/1162026-jo-2026004886-00` (reports two amendments and 23 Dec deadline).
- FreeTender 127/2026: `https://freetender.net/tender/tender-jo-2026004955-00` (reports two amendments and 30 Dec deadline).
- TenderDaleel GTD buyer list: `https://tenderdaleel.com/app?buyer=%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9+%D8%A7%D9%84%D8%B9%D8%B7%D8%A7%D8%A1%D8%A7%D8%AA+%D8%A7%D9%84%D8%AD%D9%83%D9%88%D9%85%D9%8A%D8%A9` (lists 116 on 23 Dec and 127 on 30 Dec).
- MunaqasatAI details for 116 and 127 continue to show 21 Dec, retained as conflicting secondary observations rather than accepted deadline data.


## Jordan source recheck: JONEPS amendment retrieval and NEPCO 84/2026 deadline conflict (20 December 2026)

### GTD 116/2026 and 127/2026 — JONEPS retrieval attempt
- Exact JONEPS references remain `2026004886-00` (GTD 116/2026) and `2026004955-00` (GTD 127/2026).
- The JONEPS invitation-list search page was indexed, but the returned rendered snapshot contained only the search form and empty result table. The generic JONEPS tender-detail comparison page exposes fields for amendment-related dates, submission method, buyer, tender security, and attached documents, but the search result did not resolve either exact tender record.
- No first-party JONEPS addendum file for either reference was retrieved in this pass. Therefore the previously recorded secondary-source dates (23 Dec for 116; 30 Dec for 127) remain **probable, not first-party-confirmed**.
- Keep both notices out of any “officially verified live deadline” count until the exact JONEPS record or issuer-signed addendum is obtained.

### NEPCO 84/2026 — new first-party listing vs tender-document conflict
- Current NEPCO Arabic and English tender-detail pages state the submission deadline is **13 Jan 2027 at 14:00 Amman time**, with tender security JOD 158,000 and document price JOD 1,080. The current NEPCO tender index also lists 13 Jan 2027.
- The downloadable 277-page tender document still states **23 Dec 2026 at 14:00 Amman time** in its original instructions (PDF page 9 and page 30); page 51 repeats 23 Dec in the tender-document text. The document permits NEPCO to extend the deadline by issuing addenda, but the actual addendum that changes 23 Dec to 13 Jan was not located in this pass.
- This is stronger evidence than the prior aggregator-only comparison because the 13 Jan date is now visible on NEPCO's own current tender-detail/index pages. However, the discrepancy between the issuer's current listing and the downloadable document remains unresolved at the document level.
- Safe record state: `issuer_listing_deadline=2027-01-13T14:00+03:00`; `document_deadline=2026-12-23T14:00+03:00`; `deadline_conflict=true`; `official_addendum_retrieved=false`. Do not collapse the two values or claim the PDF itself confirms the extension.
- Tender channel in the current NEPCO detail page is physical delivery to the secretary of the purchasing committee at NEPCO's Zahran Street address, with a JOD 158,000 bank guarantee. This differs from the JONEPS/electronic pattern on some other NEPCO tenders and must remain tender-specific.

### First-party evidence and source URLs checked
- JONEPS invitation search: `https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=0000000000` (indexed form, no tender rows in rendered snapshot).
- JONEPS tender-detail comparison form: `https://www.joneps.gov.jo/ep/invt/compareTendInvitPopup.do` (field schema visible; exact record not resolved).
- NEPCO 84/2026 Arabic current detail: `https://www.nepco.com.jo/TenderPage.aspx` (current page states 13 Jan 2027).
- NEPCO current tender index: `https://nepco.com.jo/tenders.aspx` (84/2026 listed with close date 2027-01-13).
- NEPCO 84/2026 PDF: `https://www.nepco.com.jo/store/DOCS/finance/Tender%2084-2026%20.pdf` (PDF pp. 9, 30, and 51 state 23 Dec 2026).
- Conclusion: do not mark the 84/2026 discrepancy resolved until the formal addendum itself is retrieved and archived.


## Jordan first-party follow-up: Yarmouk Water deadline and NEPCO 84 current issuer detail (20 December 2026)

### Yarmouk Water — O-T-S-2026-179, Hakama Well 9
- The company's current official Arabic tenders table lists last deposit date **21 Dec 2026**, document-sale end date **20 Dec 2026**, and a dedicated `ملاحق` (addenda) link for the notice.
- The company's official English tenders-under-assignment table repeats the same deadline and has a separate addenda link. This is first-party evidence for the current listed deadline of 21 Dec, not merely an aggregator report.
- The originally published tender PDF still states document sale ends 29 Nov and bid submission ends 30 Nov 2026. That PDF is the original version and does not itself establish the later date.
- Current official table plus the visible addenda link strongly indicate a revised procurement schedule, but the actual linked addendum PDF has not yet been opened/compared in this pass. Store both values: original PDF deadline 30 Nov; current issuer-table deadline 21 Dec; addendum retrieval pending.
- Official sources: `https://www.yw.com.jo/Tenders.aspx`; `https://www.yw.com.jo/en/Tenders.aspx/water.aspx`; original PDF `https://www.yw.com.jo/ImageUpload/O-T-S-2026-179%20%D9%85%D8%B9%D8%AF%D9%84%201%20%2810-11-2026%29.pdf`.

### NEPCO — 84/2026, OHTL route modifications
- NEPCO's current official English tender-detail page now explicitly states submission by **13 Jan 2027 at 14:00**, tender document fee JOD 1,080, and bank-guarantee security JOD 158,000; offers are to be physically submitted to the purchasing committee secretary at NEPCO's Zahran Street address.
- NEPCO's current Arabic tender index and English index also list 13 Jan 2027. This confirms the issuer's currently published deadline as 13 Jan, rather than an aggregator-only claim.
- The original 277-page PDF still states 23 Dec 2026 at 14:00 and authorizes extensions by amendment. The specific amendment attachment was not inspected/retrieved in this pass. Keep the record as: current issuer listing = 13 Jan; original tender PDF = 23 Dec; amendment document = pending. The deadline conflict is not fully document-resolved.
- Official sources: `https://www.nepco.com.jo/tenders.aspx`; `https://www.nepco.com.jo/en/Tenders.aspx`; official detail page surfaced at `https://www.nepco.com.jo/en/TenderPage.aspx`; original PDF `https://nepco.com.jo/store/DOCS/finance/Tender%2084-2026%20.pdf`.

### GTD 116/2026 and 127/2026 — caution
- Fresh search results still show 21 Dec on TenderDaleel for both notices, while FreeTender continues to report 23 Dec for 116 and 30 Dec for 127 with an amended-notice label. This reinforces the need to retrieve the JONEPS amendments themselves.
- No first-party amendment PDF was retrieved for either GTD notice in this pass. Keep their amended deadlines provisional and do not auto-mark them live based on secondary indexes alone.

### System rules
- Prefer the issuer's current structured table as the best available current-deadline evidence, but retain the original PDF value and a pending-addendum flag whenever the two disagree.
- A visible addenda link must be captured as an attachment relation, not treated as proof of its contents until downloaded and parsed.
- For each deadline, store `source_type`, `source_observed_at`, `document_version`, `deadline_value`, `timezone`, and `verification_status`.


## Jordan latest issuer-page recheck: Yarmouk Water addenda link and NEPCO 84/2026 attachment gap (20 December 2026)

### Yarmouk Water O-T-S-2026-179 — addendum still not extracted
- Rechecked the official Yarmouk Water current tenders table on 20 Dec 2026. It still lists O-T-S-2026-179 (Hakama Well 9 maintenance/treatment) with last deposit date 21/12/2026 and document-sale end date 20/12/2026. The row exposes separate “Copy of Declaration” and “Addenda” (“ملاحق”) links.
- The same values appear on the official English “Tenders Under Assignment” table. This is first-party evidence of the issuer's currently displayed deadline.
- The accessible indexed PDF is still the original tender document version (filename includes “معدل 1” and date 10-11-2026); its search-indexed text does not provide a later extension addendum changing the original 30 Nov deadline. The dedicated “ملاحق” link is visible in the table, but its target URL/content could not be extracted by the web retrieval in this pass.
- Record state: issuer table deadline 21 Dec 2026; original tender-PDF deadline 30 Nov 2026; addendum link visible but actual addendum file not retrieved. The date is current-issuer-listed, but do not label the addendum content inspected/confirmed.
- Official sources: `https://www.yw.com.jo/Tenders.aspx`; `https://www.yw.com.jo/en/Tenders.aspx/Price.aspx`; indexed original document `https://www.yw.com.jo/ImageUpload/O-T-S-2026-179%20%D9%85%D8%B9%D8%AF%D9%84%201%20%2810-11-2026%29.pdf`.

### NEPCO 84/2026 — current listing consistently shows 13 Jan
- Rechecked NEPCO's official English tender index and tender detail on 20 Dec 2026. Both continue to display 13 Jan 2027 as the deadline; the detail gives 14:00, JOD 1,080 document fee, JOD 158,000 bank-guarantee security, and physical delivery to the purchasing committee secretary at the Zahran Street address.
- The tender index/detail do not expose a readable addendum in the indexed content. The original 277-page PDF continues to carry 23 Dec 2026 in its original instructions and authorizes deadline changes by addendum. No specific extension addendum was retrieved here.
- Record state remains: issuer's current listed deadline 13 Jan 2027 14:00; original PDF deadline 23 Dec 2026 14:00; formal addendum retrieval pending. Do not rewrite the original PDF's date or claim the addendum was inspected.
- Official sources: `https://www.nepco.com.jo/en/Tenders.aspx`; `https://www.nepco.com.jo/en/TenderPage.aspx` (signed detail URL in search evidence); original PDF `https://nepco.com.jo/store/DOCS/finance/Tender%2084-2026%20.pdf`.

### GTD 116/2026 and 127/2026 — latest cross-index evidence
- FreeTender currently reports two amendments and 23 Dec 2026 for 116/2026 (JONEPS `2026004886-00`) and two amendments and 30 Dec 2026 for 127/2026 (JONEPS `2026004955-00`).
- A separate TenderDaleel JONEPS-source listing currently shows 116/2026 on 23 Dec. This corroborates the 116 date across secondary indexes but is not a substitute for the official JONEPS addendum.
- No first-party JONEPS addendum PDF was retrieved in this pass. Keep both revised dates provisional pending original attachments.
- Sources: `https://freetender.net/tender/1162026-jo-2026004886-00`; `https://freetender.net/tender/tender-jo-2026004955-00`; `https://tenderdaleel.com/app?active=0&country=JO&lang=en&page=305&sort=deadline_asc&source=joneps`.

### Evidence grading update
- “Issuer table currently lists” is distinct from “issuer addendum inspected.”
- A visible attachment/addenda link is evidence of an attachment relationship only; its contents remain unknown until the actual file is retrieved and parsed.
- Preserve original document deadline, current issuer-table deadline, and amendment-document status as separate fields. Never silently overwrite dates.


## Jordan official tender table snapshot: Yarmouk Water 179 and NEPCO 84 recheck (20 December 2026)

### Yarmouk Water O-T-S-2026-179 — current issuer table rechecked
- The official Yarmouk Water Arabic tenders table indexed on 20 Dec 2026 lists O-T-S-2026-179, “صيانة ومعالجة بئر حكما 9”, with document-sale end date 20 Dec 2026 and last deposit date 21 Dec 2026. The same official table visibly includes separate links/columns for the announcement copy, addenda (“ملاحق”), and preliminary referral (“الاحالة الاولية”).
- The official English table repeats the same row and dates. This confirms what the issuer currently publishes in its table; it does not prove the content of the addendum because the page's link target was not retrievable by the web reader (opening the official page returned an access error).
- The indexed PDF remains the original tender document (filename includes “معدل 1” dated 10-11-2026) and is not itself evidence of any later extension to 21 Dec.
- Safe status: current issuer-table deadline = 21 Dec 2026; original tender document deadline = 30 Nov 2026; addenda link visible but attachment contents not retrieved. Preserve both deadlines and the unresolved attachment status. Given the current date of this snapshot, treat the 21 Dec deadline as imminent and do not state the tender is still open after the deadline without a further issuer check.
- Official sources: `https://www.yw.com.jo/Tenders.aspx`; `https://www.yw.com.jo/en/Tenders.aspx/Price.aspx`; original PDF `https://www.yw.com.jo/ImageUpload/O-T-S-2026-179%20%D9%85%D8%B9%D8%AF%D9%84%201%20%2810-11-2026%29.pdf`.

### NEPCO 84/2026 — current issuer listing persists
- NEPCO's official Arabic and English tender indexes crawled 20 Dec 2026 continue to list 84/2026 with close date 13 Jan 2027 and copy price JOD 1,080.
- The original 277-page tender PDF remains indexed with the earlier 23 Dec 2026 date in its instructions. No formal extension addendum was retrieved. Current issuer index and original PDF must remain separate evidence records.
- Official indexes: `https://nepco.com.jo/tenders.aspx`; `https://www.nepco.com.jo/en/Tenders.aspx`. Original PDF: `https://nepco.com.jo/store/DOCS/finance/Tender%2084-2026%20.pdf`.

### New Yarmouk Water opportunity discovered in same official table
- C-T-W-2026-092: “Replacement of Three Pumps and Rehabilitation of Hofa Pump Station”; official issuer table shows document-sale end date 21 Dec 2026 and last deposit date 28 Dec 2026; document price JOD 125. This is a separate Yarmouk Water procurement notice, not an amendment to O-T-S-2026-179.
- Capture it as a new candidate notice from the first-party Yarmouk Water table; retrieve the announcement and addenda documents before claiming scope details beyond the title or confirming its live lifecycle.
- Source: `https://www.yw.com.jo/Tenders.aspx` and English table `https://www.yw.com.jo/en/Tenders.aspx/Price.aspx`.

### Retrieval and implementation notes
- Search indexing can expose table rows and column labels even when direct page opening fails. Mark evidence as “issuer page indexed/crawled” and separately record “direct retrieval failed”; do not pretend attachment links were opened.
- For tables with announcement, addenda, and preliminary-referral links, preserve each as a distinct attachment relation with retrieval state (visible, URL resolved, downloaded, parsed).
- Do not infer “amended” from the existence of an addenda column; inspect the specific attachment.


## Jordan fresh official-source snapshot: NEPCO live index and JONEPS lifecycle leads (20 December 2026)

### NEPCO official tender index — fresh snapshot
The official NEPCO tender index was crawled on 20 Dec 2026 and currently displays:
- 88/2026 general safety materials — close 28 Dec 2026; JONEPS ref 2026005116; document fee JOD 50.
- 87/2026 computer consumables/toners — close 20 Dec 2026; JONEPS electronic submission and physical delivery of bid security are stated in the notice. Treat as deadline-day and re-check any extension before marking closed.
- 86/2026 transformer-oil testing devices — close 31 Jan 2027; JONEPS ref/link and electronic offer submission, with original bid guarantee delivered at NEPCO.
- 84/2026 OHTL route modifications at phosphate railway / Ma'an land-port crossings — current index close 13 Jan 2027; original 277-page tender document still records 23 Dec 2026. Keep conflict and pending-addendum flag.
- 83/2026 central HVAC/ventilation filters — close 28 Dec 2026; JONEPS ref 2026005108; document fee JOD 25.
- 82/2026 power conversion devices — close 31 Jan 2027; JONEPS ref 2026005180; document fee JOD 125. Submission channel must be read from the exact detail/document, not inferred from cross-listed JONEPS label.
- 72/2026 132kV busbar disconnectors at Ishtafina — close 20 Dec 2026; deadline-day, re-check extension.
- 60/2026 Marka Al-Jadida and Abu Nseir substations — close 1 Feb 2027; document fee JOD 5,000.
Official index: `https://www.nepco.com.jo/Tenders.aspx`. Search snapshot ref: `turn521683search0`.

### JONEPS lifecycle / award data — discovery lead
- A secondary results index currently exposes JONEPS award/opening events for many buyers, including GTD, Ministry of Health, Ministry of Tourism, Ministry of Transport, Ministry of Digital Economy, MPWH, universities and municipalities.
- Examples in the snapshot include preliminary award events dated 8 Dec 2026 and 7 Dec 2026, such as GTD central tender 78/2026 (JONEPS 2026003699-05), MoH boiler-room maintenance (2026004894-01), MoH medical supplies (2026005069-01), and Yarmouk University gypsum-board supplies (2026004967-01).
- These are lifecycle/award records, not new open invitations. They demonstrate that the data model must support opening, preliminary award, final award, cancellation, and invitation as separate event types.
- Treat this secondary results index as a discovery lead only; retrieve the corresponding official JONEPS award/opening notice before marking an award as first-party verified.
Sources: `https://munaqasatai.com/ar/results`; search snapshot ref `turn521683search2`.

### Additional near-deadline discovery leads (not yet first-party-confirmed)
- Secondary open-tender listing shows GTD central 121/2026 (Kethraba/Al-Aghwar road completion) with 21 Dec deadline; 116/2026 with 23 Dec; 127/2026 with 30 Dec.
- It also lists Aqaba Works Directorate pedestrian bridges tender `ش ع ق/2027/03` with 21 Dec deadline, and several Ministry of Health / Works Directorate notices due 22 Dec.
- Keep these as discovery candidates until exact JONEPS notice pages and attachments are matched. Do not add aggregator-only dates to the verified-live feed.
Source: `https://alion.io/open-tenders/jordan/construction`; snapshot ref `turn521683search4`.

### Yarmouk Water access limitation
- The official Yarmouk Water tender page URL was attempted directly but returned an internal retrieval error in this web session. This is a retrieval limitation, not proof that the issuer website is down or that the tender is absent.
- The prior official table evidence for O-T-S-2026-179 showing 21 Dec remains in the research file; its addendum link target/content is still not inspected.
- Do not claim the addendum was downloaded or read.

### Data rules
- Separate invitation, deadline amendment, opening, preliminary award, final award, cancellation, and archive as event types tied to one canonical tender record.
- Retain official issuer index snapshots with observed timestamp; retain source-specific current dates and original document dates separately.
- Treat deadline-day records as “needs immediate recheck” rather than automatically closed; local time zone and addendum status matter.
- A secondary lifecycle listing can guide discovery but cannot certify an official award or deadline.


## Jordan water-sector next-deadline discovery leads and NEPCO official index refresh (20 December 2026)

### Yarmouk Water — additional notices discovered
The official Yarmouk Water tender table is the primary target for record retrieval. A fresh sector index refreshed 19 Dec 2026 lists these Yarmouk Water notices and deadlines; treat this index as discovery evidence until each issuer row and attachment is checked:
- `C-T-W-2026-095`: water connection to New Deir Al-Sa'neh School and Jajjin Mixed Basic School, Irbid Governorate; listed deadline 23 Dec 2026.
- `O-T-S-2026-192`: withdrawal and lowering of operating wells at Yarmouk Water Company; listed deadline 23 Dec 2026.
- `C-T-W-2026-083`: replacement water well, Wadi Al-Arab A10, third call; listed deadline 28 Dec 2026.
- Previously captured `C-T-W-2026-092`: replacement of three pumps and rehabilitation of Hofa Pump Station; listed deadline 28 Dec 2026, document fee JOD 125.
- `O-T-S-2026-179` Hakama Well 9 remains listed with 21 Dec 2026 deadline; preserve the earlier original-PDF vs current issuer-table discrepancy and pending addendum extraction.
- Sector-index source: `https://menawaterreview.com/data/tenders/jordan` (refreshed 19 Dec 2026; discovery index, not issuer).
- Additional secondary detail page for 092: `https://munaqasatai.com/en/tender/YWC-C-T-W-2026-092`. Its expanded scope/classification claims must be checked against the actual official BOQ and notice before ingestion.

### Water Authority of Jordan — external discovery leads
The same 19 Dec sector index lists:
- `44/2026`: rehabilitation of water supply networks in Al-Naseem Municipality, Jerash Governorate; listed deadline 23 Dec 2026; index attributes notice to Ministry of Water and Irrigation / Water Authority of Jordan.
- `6/SW/2026`: engineering consultancy for design of water primary systems for Amman Governorate; listed deadline 23 Dec 2026.
- These are third-party index leads only. Retrieve the original MWI/WAJ notice and attachments to confirm issuer, deadline, submission channel, bid security, and any addenda.

### NEPCO official index refresh
- Official NEPCO tender index rechecked 20 Dec 2026 continues to list 88/2026 general safety materials, JONEPS reference `2026005116`, closing 28 Dec 2026, document price JOD 50.
- Same official index lists 86/2026 transformer-oil testing devices, closing 31 Jan 2027, document price JOD 50; it says offers are submitted electronically through JONEPS and original bid security is delivered to NEPCO.
- 84/2026 remains listed by NEPCO with 13 Jan 2027 close and JOD 1,080 document price; original 277-page PDF still contains 23 Dec 2026. Formal addendum not retrieved; retain conflict.
- Official source: `https://www.nepco.com.jo/Tenders.aspx`.

### JONEPS feed snapshot
- A fresh secondary TenderDaleel snapshot reports 779 indexed notices across 298 buyers and 71 JONEPS items in its current-filter view. It shows several closing 20–21 Dec, including Ministry of Local Administration, Ministry of Transport, University of Jordan, GTD, and municipalities.
- This is not an official JONEPS count and must not be hardcoded or used as proof of completeness. Counts are volatile and the index is a discovery layer only.
- Source: `https://tenderdaleel.com/app?active=1&country=JO&lang=en&page=1&sort=deadline_asc&source=joneps`.

### Ingestion rules
- Create separate candidate records for each tender reference; do not merge 095, 192, 083, and 092 because they share a buyer.
- Mark third-party sector-index dates as `secondary_discovery`; only the issuer's current notice/addendum can promote deadline verification.
- Preserve exact Arabic source title and link, plus translated title as a separate field.
- Never infer a bid bond, value, eligibility, or technical scope from an aggregator summary; require the official notice/BOQ.


## Jordan JONEPS indexed live-snapshot and NEPCO deadline-day recheck (20 December 2026 evening)

### JONEPS official invitation list — indexed first-party snapshot now surfaced
- The official JONEPS invitation list URL is now indexed with a rendered table snapshot (the direct open tool still returns an internal retrieval error, so this is indexed first-party content rather than a fully navigable page session).
- The result snapshot includes:
  - `2026004658-01`, Civil Aviation Regulatory Commission, airport control-tower roof maintenance/insulation; published 9 Dec 2026; deadline 13 Dec 2026 (expired by 20 Dec snapshot).
  - `2026005164-00`, Al-Basiliya Municipality street paving/asphalt/culverts; published 9 Dec; deadline 17 Dec (expired).
  - `2026004572-02`, Government Procurement Department, Oracle database technical support renewal; published 9 Dec; deadline 23 Dec 2026 (upcoming).
  - Ministry of Health medicine notices `2026005155-00`, `2026005056-02`, `2026005059-02`, `2026005070-02`, each displayed with deadline 14 Dec 2026 (past by snapshot; do not present as open).
- The JONEPS list page exposes lifecycle controls/labels for clarification, submission, open, preliminary award, and final award. Treat these as workflow states, not separate tender opportunities.
- Source: official JONEPS invitation list `https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?currentPageNo=1&recordCountPerPage=50`; indexed snapshot ref `turn716328search0`. Direct page open attempt returned an internal retrieval error; do not interpret that as portal outage.

### NEPCO — exact official index recheck
- The official NEPCO index confirms 88/2026 safety materials closes 28 Dec 2026 (JONEPS 2026005116, document fee JOD 50).
- 87/2026 computer consumables/toners closes 20 Dec 2026 (JOD 25); the page says offers are submitted electronically through JONEPS and bid guarantees physically delivered to NEPCO. As of the evening snapshot, this is deadline-day; no closing hour or extension was established by the index snippet, so do not mark closed solely from date.
- 86/2026 transformer-oil testing devices closes 31 Jan 2027 (JOD 50); electronic JONEPS offer with original guarantee delivered at NEPCO.
- 84/2026 remains listed at 13 Jan 2027 (JOD 1,080), while the original 277-page tender PDF says 23 Dec 2026 at 14:00. Conflict remains pending formal addendum.
- 83/2026 central HVAC filters closes 28 Dec (JONEPS 2026005108, JOD 25).
- 82/2026 power conversion devices closes 31 Jan 2027 (JONEPS 2026005180, JOD 125).
- 72/2026 132kV busbar disconnectors at Ishtafina closes 20 Dec 2026 (JOD 125); deadline-day, exact hour/extension not confirmed in index.
- 60/2026 new Marka/Abu Nseir substations closes 1 Feb 2027 (JOD 5,000).
- Sources: NEPCO official index `https://nepco.com.jo/tenders.aspx` and `https://www.nepco.com.jo/en/Tenders.aspx`; snapshot refs `turn487726view2`, `turn716328search1`, `turn716328search2`, `turn716328search6`.

### NEPCO detail-page retrieval caution
- Clicking the index's “Details” link for 84/2026 produced an archived/generic historical page in the rendered extraction, not the expected current 84/2026 detail body. Do not cite that generic page as current 84/2026 tender details.
- The current index row is reliable evidence of the issuer's currently displayed close date; the original PDF remains evidence of its original deadline. The formal extension attachment remains uninspected.

### Yarmouk Water — next-day closing
- The official Yarmouk Water table currently lists `O-T-S-2026-179` (Hakama Well 9 maintenance/treatment) with final submission date **21 Dec 2026**, document sale ending 20 Dec, and separate “Addenda” link.
- The official table also lists `C-T-W-2026-092` (replacement of three pumps and rehabilitation of Hofa pumping station) with final submission date **28 Dec 2026**; document-sale end date 21 Dec 2026; price JOD 125.
- The current official table is first-party evidence of issuer-displayed dates. The addenda files themselves were not extracted in this pass.
- Source: `https://yw.com.jo/Tenders.aspx`; indexed first-party snapshot ref `turn716328search4`. Direct open attempt failed in the retrieval tool; not evidence of issuer outage.

### GTD regional asphalt tenders — secondary discovery only
- FreeTender detail pages report 116/2026 (`2026004886-00`) amended to 23 Dec 2026 12:00 Amman, bid opening 13:00, two amendments; and 127/2026 (`2026004955-00`) amended to 30 Dec 2026 12:00 Amman, bid opening 13:00, two amendments.
- The same pages preserve conflicting original text in parts of the extracted record. These are detailed secondary-source records, not first-party addendum PDFs. Keep both revised dates as provisional until exact JONEPS amendments are retrieved.
- Sources: `https://freetender.net/tender/1162026-jo-2026004886-00` and `https://freetender.net/tender/tender-jo-2026004955-00`; refs `turn120176view0`, `turn120176view1`.

### New GTD leads
- FreeTender lists GTD 117/2026 North Region asphalt rehabilitation/maintenance closing 28 Dec 2026, and Desert Highway maintenance from Al-Ittihad area to Wadi Al-Yutum customs and scattered sections closing 27 Dec 2026. These remain secondary discovery leads until matched to exact JONEPS invitation and documents.
- Source: FreeTender 116/2026 detail page “More from this buyer” section, ref `turn120176view0`.

### Data handling
- Distinguish “issuer index displayed date” from “deadline confirmed by signed addendum”.
- For deadline-day tenders with no displayed hour, status must be “deadline date today — exact cutoff/extension needs recheck”, not automatically open or closed.
- For JONEPS indexed results, preserve the retrieval method (indexed snapshot) and avoid claiming full pagination or all 50 rows were parsed from this one snapshot.


## Jordan new GPD Oracle notice evidence and NEPCO 84/2026 official detail recheck (20 December 2026)

### Government Procurement Department — Oracle database support renewal
- JONEPS reference: `2026004572-02`; buyer: Government Procurement Department; title: renewal of technical support agreement and licenses for Oracle databases and operating systems; procurement type: services / maintenance.
- Search-indexed current notice detail from a secondary portal reports publication 9 Dec 2026, clarification deadline 9 Dec 2026, submission deadline **23 Dec 2026 at 10:59 Amman**, bid opening 23 Dec at 11:00, online submission through JONEPS, bid validity 120 days, and document fee JOD 25.
- The same indexed record describes a one-year contract with possible extension up to six months by mutual agreement, payments split 50% after six months and 50% after final acceptance, and eligibility for specialized IT companies / locally authorized Oracle partners with current commercial registration, tax clearance, and national e-invoicing registration.
- Reported bid security: 3% of bid amount, valid 120 days through 22 Apr 2027; performance security 10%; sales tax 16%; stamp duty 0.6%. These detailed commercial terms are secondary-index transcriptions and must be checked against the actual JONEPS attachments before being treated as binding.
- The indexed secondary notice lists three PDFs: latest Oracle technical-support agreement, standard JONEPS general conditions, and terms of reference. Their content was not retrieved directly from the official portal in this pass.
- Official JONEPS invitation list direct-open attempt returned a retrieval error. This is a tool access limitation, not evidence the tender is absent or JONEPS is down.
- Status: strong discovery lead and exact reference; deadline and detail currently corroborated by two secondary tender indexes, but primary JONEPS record/attachments still need retrieval. Do not mark “first-party verified”.
- Sources: `https://munaqasatai.com/ar/tender/2026004572-02`; `https://freetender.net/tender/tender-jo-2026004572-02`; official JONEPS list `https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?currentPageNo=1&recordCountPerPage=50`.

### NEPCO 84/2026 — formal issuer detail page confirms current deadline
- The exact current NEPCO tender detail page, rather than only the index, explicitly states: tender announced 25 Nov 2026; submission deadline Wednesday **13 Jan 2027 at 14:00 Amman**; tender-document fee JOD 1,080; bid security JOD 158,000; physical delivery to the secretary of the purchasing committee at NEPCO, Zahran Street, Sweifieh.
- This current issuer detail page is first-party confirmation of the currently advertised 13 Jan deadline and submission channel.
- The original 277-page tender document still states 23 Dec 2026 at 14:00 and says NEPCO may extend by amending the tender documents. No actual extension addendum was retrieved. Therefore record the current issuer detail date as authoritative current listing while retaining the original PDF date and the missing-addendum flag. Do not say the original PDF itself confirms 13 Jan.
- Sources: official detail `https://nepco.com.jo/TenderPage.aspx?q=orwXgS%2FIPZJ8vPkbCWxfkFr7gk6czZ5yp7dWElehOUVRB75LA3VM9hO5ll19vpVljGioaAO71RzLWcbBSB35GQ%3D%3D&sig=x0ogZ0oR1Ik%2BegkB74dmHGW9HlttdRyPT08ayW0vskA%3D`; official index `https://nepco.com.jo/tenders.aspx`; original PDF `https://nepco.com.jo/store/DOCS/finance/Tender%2084-2026%20.pdf`.

### Yarmouk Water O-T-S-2026-179 — attachment retrieval remains blocked
- The original tender PDF for Hakama Well 9 remains indexed and includes the original tender conditions. The current issuer table previously displayed a 21 Dec 2026 submission deadline and a separate addenda link.
- Direct opening of the current issuer tenders page returned an internal retrieval error in this pass. No addendum target URL or addendum content was obtained. Keep the issuer-table deadline as previously observed, with addendum retrieval pending; do not claim the addendum was inspected.
- Sources: `https://www.yw.com.jo/Tenders.aspx`; original PDF `https://www.yw.com.jo/ImageUpload/O-T-S-2026-179%20%D9%85%D8%B9%D8%AF%D9%84%201%20%2810-11-2026%29.pdf`.

### Operational rules reinforced
- Keep issuer current-detail values separate from original tender-document values and from secondary transcriptions.
- Capture attachments only when their actual URLs and contents are retrieved; a secondary portal's PDF label is not equivalent to an official JONEPS download.
- Exact tender reference plus issuer and title form the discovery identity; preserve amendments and opening events as separate records, not duplicate opportunities.


## Jordan JONEPS official indexed invitation snapshot: additional late-December notices and Oracle re-tender identity (20 December 2026)

### First-party JONEPS list snapshot — 20 Dec 2026
The official JONEPS invitation list is indexed with a rendered Arabic table. This is first-party portal content in an indexed snapshot; direct interactive page retrieval remains unavailable in this tool session. Snapshot URL:
`https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?currentPageNo=1&recordCountPerPage=50`
Search ref: `turn559106search0`.

Selected notices whose displayed deadlines are still upcoming on the 20 Dec snapshot:
- `2026004572-02` — Government Procurement Department, renewal of Oracle database support agreement; services; published 9 Dec; deadline 23 Dec 2026. Official JONEPS row confirms exact reference, buyer, title, type, publication date, and deadline. The official row resolves the identity of the -02 re-tender, but the technical/financial terms and attachments remain sourced from secondary transcriptions until the official PDFs are fetched.
- `2026005084-00` — Ministry of Health, specialist dental centre at Al-Tuwal Al-Janoubi health centre, Balqa; works; deadline 22 Dec.
- `2026004728-02` — Government Tenders Department, maintenance of Companies Control Department records warehouse in Zarqa; works; deadline 21 Dec.
- `2026005144-00` — Al-Basiliya Municipality, second request for quotations for stray-dog capture equipment; supplies; deadline 23 Dec.
- `2026005149-00` — Greater Jerash Municipality, “hot spots” 24-2026; works; deadline 23 Dec.
- `2026005106-00` — Greater Ma'an Municipality, street opening/paving; works; deadline 23 Dec.
- `2026005121-00` — Wadi Araba Municipality, reconstruction/paving/asphalt works for streets, tender Sh/2026/8; works; deadline 29 Dec.
- `2026005148-00` — Irbid Governorate Works Directorate, maintenance of maintenance-station buildings, Sh A/2027/4; works; deadline 22 Dec.
- `2026005132-00` — Ministry of Health, intermittent pneumatic compression device; supplies; deadline 21 Dec.
- `2026001989-07` — German Jordanian University, Lab-Scale Compositing Unit under project plat-we/1/2024; supplies; deadline 21 Dec.
- `2026005134-00` — Ministry of Health, anesthesia tools/equipment; supplies; deadline 21 Dec.
- `2026005094-00` — Government Procurement Department, glucose-test strips in exchange for free devices; supplies; deadline 27 Dec.
- `2026005136-00` — Greater Irbid Municipality, hot asphalt mix supply; supplies; deadline 23 Dec.
- `2026004729-01` — University of Jordan, food-service and nutrition department sweets/flour supplies; supplies; deadline 28 Dec.
- `2026005156-00` — New Rehab Municipality, second call for multipurpose hall in Ain locality; works; deadline 30 Dec.
- `2026005120-00` — University of Jordan, supply/install/operate/maintain anesthesia and resuscitation medical equipment; supplies; deadline 4 Jan 2027.
- `2026005146-00` — Government Procurement Department, cardiac electrophysiology/ablation and pediatric interventional catheterization supplies for Prince Hamzah Hospital; supplies; deadline 3 Jan 2027.
- `2026005139-00` and `2026005137-00` — Ministry of Health / Al-Bashir Hospital, general monitoring devices and dialysis devices; supplies; each deadline 7 Jan 2027.
- `2026005131-00` — Ministry of Health / Prince Hamzah Hospital, Ultrasonic Aspirator device; supplies; deadline 7 Jan 2027.
- `2026005121-00` (Wadi Araba) and `2026005106-00` (Greater Ma'an) are separate buyers/notices despite both being municipal road works. Do not merge based on similar subject.
- `2026005147-00` Hosha Municipality computers, `2026005164-00` Basiliya paving, and several MoH medicine notices show deadlines already passed; do not treat the “open” workflow label in the generic table header as proof they remain open. Use each row's deadline and lifecycle events.

### Oracle notice identity and re-tender distinction
- The official JONEPS row confirms `2026004572-02` is the 9 Dec 2026 published re-tender with 23 Dec 2026 deadline. This should be stored as its own JONEPS revision/reference, not merged into the prior `2026004572-01` record.
- A secondary askTender page for the prior `2026004572-01` shows it closed 9 Dec 2026. This is consistent with a re-tender cycle, but the prior -01 detail is secondary and should not be treated as a JONEPS award/cancellation record.
- Secondary MunaqasatAI and FreeTender pages for `2026004572-02` list three attachments (latest Oracle support agreement, JONEPS general conditions, terms of reference), online JONEPS submission, bid validity 120 days, clarification deadline 9 Dec 12:00, closing 23 Dec 10:59 and opening 11:00 Amman, document fee JOD 25, bid security 3%, performance security 10%, stamp duty 0.6%, and local Oracle partner/IT vendor eligibility. Treat these as transcribed terms until the actual JONEPS attachments are retrieved.
- Sources: official JONEPS row ref `turn559106search0`; MunaqasatAI `https://munaqasatai.com/ar/tender/2026004572-02`; FreeTender `https://freetender.net/tender/tender-jo-2026004572-02`; prior -01 secondary page `https://asktender.org/jo/tenders/2380793/tender`.

### Yarmouk Water — official table vs original PDF
- The current official Yarmouk Water Arabic and English tables list O-T-S-2026-179 with last deposit date 21 Dec 2026, document-sale end date 20 Dec 2026, and a visible “Addenda” link.
- The original PDF itself states sale end 29 Nov and submission 30 Nov 2026. It is the earlier document version and does not establish the later date.
- The official table's current date is first-party evidence of what the issuer currently displays; the linked addendum file was not extracted/read. Preserve both values and addendum retrieval status = pending.
- Sources: official Arabic table `https://www.yw.com.jo/Tenders.aspx` ref `turn534054search4`; official English table `https://www.yw.com.jo/en/Tenders.aspx/water.aspx` ref `turn559106search6`; original PDF ref `turn534054search10`.

### NEPCO 84/2026 addendum — document inspection note
- Search-indexed portions of the original PDF show a section of contract amendments (e.g., page 98), but these are contract-conditions amendments and do not by themselves prove the bid-submission deadline was extended.
- Current NEPCO official index still lists 13 Jan 2027; original tender instructions state 23 Dec 2026. Do not mislabel contract-condition amendments as the deadline-extension addendum.
- Sources: official index ref `turn534054search2`; PDF excerpt ref `turn534054search9`; original instructions ref `turn534054search11`.

### Quality and ingestion notes
- This JONEPS search result is a rendered indexed snapshot, not a complete extraction of all 78 pages or a live API feed. Store observation time and pagination metadata; do not assume the first page represents the entire national market.
- The table's generic workflow header lists stages (clarification, submission, open, preliminary award, final award); per-row statuses and dates must be parsed individually.
- Preserve revision suffixes such as `-00`, `-01`, `-02` as part of the notice identifier. Re-tenders and revisions are not duplicate copies unless the official portal explicitly links them as the same procurement event.


## Jordan official-source status and lifecycle snapshot (20 December 2026)

### JONEPS: preserve issuer lifecycle state, not just dates
- The official JONEPS invitation-list snapshot at `https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?currentPageNo=1&recordCountPerPage=50` exposes both the invitation fields and lifecycle labels (including cancelled and award-stage labels). This supports a separate normalized `source_status` field alongside the raw source label; do not derive status solely from deadline.
- Example: `2026004623-00`, Husseiniyeh Municipality road construction/maintenance, is explicitly labelled `ملغي` (cancelled) in the official indexed list even though the displayed publication/deadline values appear inconsistent. Preserve the raw values and flag the date anomaly; do not present as open.
- Same snapshot confirms `2026004572-02` Oracle support renewal: GPD, services, published 09/12/2026, deadline 23/12/2026, with the standard JONEPS lifecycle labels visible. Its previous `-01` revision is a separate record; never merge the two IDs.
- The indexed snapshot is a first-party discovery snapshot, not a complete live export or evidence of every page. Recheck the individual notice before treating any record as currently open.

### Oracle 2026004572-02: attachment gap remains
- JONEPS official list confirms the tender identity and date, but the accessible official attachment bundle has not yet been independently fetched and read in this research pass.
- MunaqasatAI currently displays three purported PDFs (latest Oracle support agreement, JONEPS general conditions, terms of reference) and transcribes one-year support with a possible six-month extension, 3% bid security, 10% performance security, and eligibility requirements. These remain secondary-source leads only until the actual JONEPS PDFs are retrieved and checked. Do not treat the transcription as authoritative procurement terms.
- Previous record `2026004572-01` is shown by the same secondary service as closed on 09/12/2026; use the official JONEPS `-02` row as the current identity, while retaining the distinction between revision IDs.

### NEPCO 84/2026: conflicting dates unresolved
- NEPCO's current official English and Arabic tender indexes display close date 13/01/2027 and copy price JOD 1,080.
- The original 277-page tender PDF remains evidence of an earlier date in its tender instructions. The PDF's general clause allowing extensions of tender validity is not itself an addendum changing the bid-submission deadline.
- No formal issuer-issued deadline-extension addendum was retrieved in this pass. Store both the current index date and the original-document date, mark `date_conflict_pending_addendum`, and do not infer the amendment's terms or effective date.

### Yarmouk Water O-T-S-2026-179: revised document found, addendum still unverified
- An issuer-hosted PDF titled as the amended version 1 of tender `O-T-S-2026-179` (Hakama Well 9 treatment-plant maintenance), dated 10/11/2026, is discoverable on the Yarmouk Water website.
- This confirms an amended tender document exists, but the extracted landing text alone does not establish the later 21/12/2026 submission date or which clauses were changed. The full PDF and its date clauses still need direct inspection before status normalization.
- Keep the original tender PDF's earlier date, the official issuer-list currently displayed date, and the amended PDF identity as distinct source observations until clause-level comparison is complete.

### Implementation notes for TenderHub
- Store `raw_status_label`, `normalized_status`, `source_status_checked_at`, `raw_publication_date`, `raw_deadline`, and `date_conflict_flag` independently.
- Keep every observation with its source URL and retrieval timestamp; do not overwrite earlier values when a notice changes.
- Treat aggregator attachment descriptions and commercial summaries as discovery hints only. Official issuer PDFs or JONEPS documents are required before promoting detailed terms into verified tender fields.
- Research only; no scraper integration, production activation, merge, or deployment was performed.


## Jordan electricity generation companies: official tender portals and supplier channels (20 December 2026)

### Sector entity map and duplicate control
- NEPCO's official sector-structure page identifies the generation companies as Central Electricity Generating Company (CEGCO), Samra Electricity Power Company, East Amman Generating Company, Qatranah Generating Company, Amman Asia Power Company (IPP3), and AES Levant Holding B.V. Jordan (IPP4). This is a useful authoritative entity inventory, but it is a sector map, not proof that each entity publishes all procurement notices there. Source: https://nepco.com.jo/en/SectorStructure.aspx
- Nebras Power Jordan's current official website states that it was formerly AES Jordan and that it operates the IPP1/Amman East plant and IPP4 (formerly AES Levant), plus AM Solar B.V. Jordan. Treat former AES Jordan / AES Levant names as aliases and link the relevant IPP/project entities to Nebras Power Jordan without creating duplicate companies. Source: https://nebras-power.com.jo/en/about-us
- Do not assume that the company label “East Amman Generating Company” in NEPCO's sector map is identical in legal identity to every Amman East IPP project record without checking the legal entity and contract context.

### CEGCO: first-party procurement pages located
- Official company website exposes separate pages for Advertised Tenders, Tenders under Evaluation, and Awarded Tenders. This is strong evidence of a lifecycle-oriented first-party source worth monitoring, rather than a single undifferentiated tender list.
- Advertised tenders page: https://cegco.com.jo/View_Article.aspx?type=1&ID=287&ttype=0&Ic=0&name=Advertised%20Tenders
- Under evaluation page: https://cegco.com.jo/View_Article.aspx?type=1&ID=287&ttype=1&Ic=0&name=Tenders%20Under%20Evaluation
- Awarded tenders page: https://cegco.com.jo/View_Article.aspx?type=1&ID=287&ttype=2&Ic=0&name=Awarded%20Tenders
- The currently rendered advertised page shows old examples (including 2023 and 2021 records), while evaluation/award pages also render historical records. Do not treat the first page's presence or the site-wide tender navigation as evidence of a currently open CEGCO opportunity. Pagination and detail/download links must be crawled and each row's date/status retained.
- Capture tender ID, Arabic/English subject, launch date, closing date, lifecycle category (advertised/evaluation/awarded), attachment links, and detail-page content. A record moving between lifecycle pages should be linked as the same tender, not duplicated.
- CEGCO homepage says it operates plants in Aqaba and Risha; do not infer that procurement is geographically limited to those sites.

### Nebras Power Jordan (former AES Jordan / AES Levant): supplier channel
- Official supply-chain page describes procurement of equipment, spare parts, and services; it outlines vendor evaluation and supplier/contractor requirements. It identifies documents used in supplier management, including contractor selection/appointment/management procedure, bid questionnaire, environmental risk assessment, hazard assessment, bid evaluation form, contractor safety rules, and contract monitoring procedure.
- Official page: https://nebras-power.com.jo/en/sustainability/supply-chain-management
- This page describes supplier governance but is not itself a public tender notice feed. No publicly accessible, dated current tender list was verified in this pass. Treat it as a supplier-registration/procurement-process information source, not as an active opportunity source.
- Preserve company aliases: Nebras Power Jordan; AES Jordan PSC / IPP1; AES Levant / IPP4; AM Solar B.V. Jordan. Keep project-level buyer/issuer separate from the parent operating company where a notice identifies a different legal contracting party.

### East Amman, Qatranah, Amman Asia and Samra: unresolved public tender feeds
- NEPCO's official generation-sector list confirms these entities belong in the Jordan generation-sector source inventory. In this pass, a current, first-party public tender listing with dated opportunities was not verified for East Amman Generating Company, Qatranah Generating Company, Amman Asia Power Company, or Samra Electricity Power Company.
- Do not substitute NEPCO's own tenders for these generators' procurement notices. NEPCO is the national transmission company and a separate procuring entity.
- Continue research using each company's current legal name, project/IPP aliases, supplier-registration pages, and financing-institution procurement notices. For EBRD/World Bank/DFC/JBIC-funded projects, record the financier as a discovery channel only; identify the actual contracting entity and retain the official procurement portal/notice URL.
- No company in this section is marked “production active” for TenderHub. The evidence supports source discovery and monitoring design only; public accessibility is not permission to scrape or republish.

### Implementation notes
- Model company aliases and project entities separately from issuer/buyer.
- Store lifecycle state and state source URL separately from calculated deadline status.
- For CEGCO, implement three lifecycle views and link records by tender ID; do not infer “open” solely from presence in Advertised Tenders without checking closing date and amendments.
- For Nebras, create a supplier-channel record distinct from public notice feed until a public notice listing is found.


## Jordan generation companies: Samra live-feed structure and East Amman/Qatrana source status (20 December 2026)

### Samra Electric Power Company (SEPCO): verified first-party procurement feed
- Official Samra site exposes an Open Tenders page and an Archived Tenders section, plus a separate Tender News/results page and supplier-registration form.
- Open tenders: https://sepco.com.jo/en/tenders/1
- Tender landing page: https://sepco.com.jo/en/tenders
- Tender news / opening-results records: https://www.sepco.com.jo/en/tenders-news
- Supplier registration: https://www.sepco.com.jo/en/suppliersreg
- The official open-tenders page currently returns a list labelled “Open Tenders”, but the indexed rows surfaced in this pass have closing dates from 26 October through 15 November 2026 (including 107/2026, 108/2026, 101–106/2026, and earlier items). As of 20 December 2026 these dates are past. Therefore the page label is not sufficient evidence of a currently open opportunity; mark these records “deadline passed / current lifecycle unconfirmed” pending detail-page, extension, award, or archive checks.
- The page schema is especially useful: tender number, name, guarantee, copy fee, publication date, last date to purchase, closing date, status, extensions, details, and attachments. Preserve each field and capture attachment/detail links.
- Supplier registration classifies vendors by electrical/mechanical/control spare parts, chemicals, works, supplies, IT, and other specialties. This is a supplier onboarding channel, not a tender feed.
- The Tender News page surfaces historical notices and bid-opening-results files; treat it as a lifecycle/result channel and join records by tender number, not as a second tender opportunity.
- A March 2026 newspaper notice for SEPCO tenders 2026/19–21 is historical and not current; it corroborates that notices may also be advertised in print, but the company website directs applicants to its electronic tender system. Source: https://legacy.alghad.com/static/newspaper/2026/2026-03/2026-03-09.pdf#page=13

### East Amman IPP: project/owner identity clarified, public notice feed not verified
- Nebras Power's official portfolio page says it owns a 23.4% equity stake in Amman East IPP; other partners include AES Corp and Mitsui & Co. The 381 MW facility began commercial operation in 2009, and NEPCO purchases its electricity under a long-term PPA through 2034.
- Official portfolio page: https://nebras-power.com/assets/listing/amman-east
- This helps disambiguate Amman East IPP from the generic sector-map label “East Amman Generating Company”; retain project company, shareholder, operator, and buyer (NEPCO) as separate roles.
- No public dated tender notice feed for Amman East was verified in this pass. Nebras supplier-management pages remain supplier governance information, not evidence of an active public tender feed.

### Qatrana Electric Power Company (QEPC): identity evidence, procurement channel unresolved
- NEPCO's official sector map includes Qatrana Generating Company in the Jordan generation sector. Official sector map: https://nepco.com.jo/en/SectorStructure.aspx
- Xenel's company page describes QEPC as a 373 MW combined-cycle plant in Al Qatrana and a joint venture between Xenel and Korea Electric Power Corporation. Proparco's project page independently identifies QEPC as the customer/borrower for the financed plant project.
- Xenel: https://xenelgroup.com/companies/qatrana-electric-power-company-qepc/
- Proparco: https://www.proparco.fr/en/carte-des-projets/qepc-al-qatrana
- These are identity/project sources, not procurement portals. No first-party public dated QEPC tender feed or supplier registration page was verified in this pass. Do not use Xenel/Proparco project pages as tender sources.
- Next discovery route: official QEPC corporate contact/supplier channel, KEPCO international procurement only where the contracting entity is explicitly QEPC, and lender procurement notices only where the actual buyer/contracting entity is named.

### Monitoring and status rules
- Treat Samra's “Open Tenders” page as a source bucket, not a guaranteed live/open state. Reconcile closing date, extensions, details, award/results and archived records before displaying a live badge.
- Distinguish opportunity feed, supplier registration, bid-opening results, archived records, project/ownership pages, and financier notices as separate source types.
- No East Amman or Qatrana public tender feed is marked integrated or production active. Samra is identified as a first-party feed candidate only; no scraper/API integration or deployment has been performed.


## Jordan electricity distribution utilities: first-party tender portals and current leads (20 December 2026)

### Sector scope and company separation
- NEPCO's official sector-structure page lists exactly three distribution companies: Jordan Electricity Company (JEPCO) for central Jordan, Irbid District Electricity Company (IDECO) for the north, and Electricity Distribution Company (EDCO) for the south/east. These are separate legal buyers and should not be merged with NEPCO or generation companies. Source: https://www.nepco.com.jo/en/SectorStructure.aspx
- KEC's company profiles describe IDECO's northern concession and EDCO's southern/eastern concession, and explain that EDCO acquired 55.4% of IDECO in 2009. Record ownership separately from the contracting entity; do not merge the two utility profiles. Sources: https://www.kec.jo/irbid-district-electricity-distribution-company-ideco and https://www.kec.jo/electricity-distribution-company-edco

### JEPCO: first-party current-tenders page located
- Official Arabic current-tenders page: https://www.jepco.com.jo/ar/Home/عرض-المناقصات-الحالية
- The indexed official page currently shows tender numbers 42/2026, 72/2026, 73/2026 and 74/2026, with delivery dates 12–17 November 2026. As of 20 December 2026 those displayed dates have passed. Do not label them open merely because the page is named “current tenders”; check detail/specification links, extensions, award results and archive state.
- The page says bids are delivered in sealed envelopes to JEPCO's tender department by 2:00 p.m. on the specified date, and electronic copies of specifications are available from the company's website. Preserve submission method and cutoff time as first-class fields.
- Implementation candidate: monitor the official current-tenders page and its “conditions/specifications” links; retain tender number, subject, document fee, closing date/time, delivery address, and attachments. No live scraper/API integration has been tested.

### IDECO: first-party tender portal with multiple current rows
- Official tenders page: https://www.ideco.com.jo/ideconewsite/Tenders
- The page currently reports 10 available results and displays, among others:
  - 104/2026: 36 kV, 630 A, three-phase pole-mounted automatic sectionalizer; closing 13 January 2027.
  - 105/2026: 33 kV outdoor voltage transformers; closing 13 January 2027.
  - Call-off 94/2026: low-voltage copper cables; closing 30 December 2026.
  - Call-off 90/2026: low-voltage aluminium cables; closing 30 December 2026.
  - 103/2026: 36 kV overhead-line air-break switch; closing 6 January 2027.
  - Call-off 97/2026: 36 kV pole-mounted automatic circuit reclosers; closing 6 January 2027.
- The page itself states that tender copies are purchased from IDECO's offices in Irbid and submissions are sealed; it specifies a 2:00 p.m. cutoff on the closing date, bank guarantee/certified cheque, current commercial registration, and technical/financial envelopes.
- Important: the page states publication date is unspecified for these rows. Do not invent a publication date. Capture the linked tender document for each row and check for amendments before displaying “open”.
- Third-party MunaqasatAI lists IDECO 110/2026 and Call-off 94/2026, but its extra descriptions/financial/eligibility terms are not authoritative until confirmed in the official tender booklet. Use the official IDECO page and linked PDF as primary. Sources: https://munaqasatai.com/en/tender/IDECO-110-2026 and https://munaqasatai.com/en/tender/IDECO-94-2026

### EDCO: first-party procurement feed still not verified
- KEC's official profile confirms EDCO's identity and concession geography, but is not a tender feed: https://www.kec.jo/electricity-distribution-company-edco
- Third-party DGMarket indexes EDCO 124/2026, “Automation of main distribution stations (supply and installation)”, publication 8 December 2026, deadline 30 December 2026, document fee JOD 100, buyer Electricity Distribution Company. This is a discovery lead only; it has not been matched to an EDCO first-party notice or official JONEPS record in this pass. Source: https://www.hr.dgmarketbd.com/Notice/118938503
- Third-party MunaqasatAI indexes historical EDCO notices but is not a substitute for the buyer's original tender document. Source: https://munaqasatai.com/entity/edco-electricity-distribution
- Search did not verify an official public EDCO tender listing or current public procurement portal. Continue via EDCO's official website/contact and JONEPS buyer records; do not mark EDCO as having no tenders merely because its public page was not located.

### Data model and source quality
- JEPCO and IDECO are verified first-party portal candidates. EDCO remains a buyer entity with an unresolved first-party tender-feed URL.
- Keep tender portal source, legal buyer, geographic concession, owner/shareholder, and submission venue as separate fields.
- A page titled “current tenders” may contain expired records. Status must be derived from tender detail, amendments, closing time, cancellation, award, and archive evidence—not the page title.
- Third-party listings are discovery leads only; their deadlines, document fees, bidder eligibility, and technical scope require confirmation against the original issuer notice/BOQ.
- No distribution-company source has been integrated into TenderHub or marked production active. This update is research only; no deployment or source activation occurred.


## Jordan EDCO official tender portal confirmation and water utility procurement-source map (20 December 2026)

### EDCO: official tender portal and supplier registration identified
- An EDCO tender advertisement reproduced in Al-Ghad on 2 June 2026 explicitly directs bidders to the company's own tender page: https://edco.jo/BidsPages/BidsAndTender and registration portal: https://edco.jo/Identity/Account/Register?returnUrl=%2F.
- The same company advertisement states that tender documents/specifications are obtained after registering on EDCO's website, payment is electronic, and bids are submitted in sealed envelopes to the company's head office by 3:00 p.m. on the stated deadline. This establishes the official portal URL and procurement workflow, although the EDCO page itself was inaccessible to the web reader in this research pass.
- The June advertisement listed tenders 2026/42 (single-phase plastic meter boards), 2026/48 (network detection and response system), and 2026/50 (4x4 pickup trucks), all with June/July 2026 dates. These are historical examples only, not live opportunities. Source: https://legacy.alghad.com/static/newspaper/2026/2026-06/2026-06-02.pdf#page=12
- DGMarket's 8 December 2026 index lists EDCO 124/2026 for supply and installation of automation at main distribution stations, deadline 30 December 2026, document fee JOD 100. This remains a third-party lead until the EDCO portal page/document is retrieved and matched. Source: https://www.dgmarket.co.za/Notice/118938503
- DGMarket also lists EDCO 123/2026 (annular cutters), deadline 13 January 2027, fee JOD 250, and EDCO 94/2026 (voltage regulators), deadline 16 December 2026. Treat the details as secondary; 94/2026 is past its listed date and must not be presented as open. Sources: https://www2.dgmarket.com/Notice/118938504 and https://www2.dgmarket.com/Notice/118643687
- Status: EDCO's official tender page and registration endpoint are identified by an issuer-published/reproduced advertisement; direct retrieval and current notice validation remain pending. Do not mark the source technically integrated or production active.

### Water sector institutional separation
- Jordan's National Water Strategy 2023–2040 identifies MWI as the policy/sector oversight body, WAJ as the authority responsible for water and wastewater infrastructure and utility services, and three regional service companies: Aqaba Water (south), Miyahuna (central), and Yarmouk Water (north). The strategy notes WAJ ownership of infrastructure and delegated service functions to the companies. Source: https://www.mwi.gov.jo/EBV4.0/Root_Storage/AR/EB_List_Page/national_water_strategy_2023-2040.pdf#page=97
- Model MWI, WAJ, JVA, Miyahuna, Yarmouk Water, Aqaba Water, and As-Samra wastewater treatment plant/BOT separately. A financier, project operator, and procuring authority are not interchangeable. Do not merge the three regional utility buyers.

### Miyahuna: company tender notices evidenced; primary portal still needs direct inspection
- An August 2026 tender advertisement reproduced by Al-Rai identifies Miyahuna as issuer and lists a range of tender IDs (C-P-26-047-A, O-P-26-091-A through O-P-26-094-A, C-P-26-049-A, C-P-26-050-A, O-P-26-050-D), plus an extension and re-tender. It instructs bidders to use the company's electronic tender/procurement registration system and references the official website https://www.miyahuna.com.jo.
- This confirms a recurring issuer notice channel and e-registration workflow, but the newspaper reproduction is not a live official feed. The official domain could not be directly opened by the web reader in this pass. Source: https://alrai.com/alraijordan/uploads/images/2026/08/12/762017.pdf#page=1
- MunaqasatAI currently indexes Miyahuna notices including a claimed 21 December 2026 deadline for field survey and water leak detection services (Tender C-T-26-0093-FARA/2026), and later December items. These are discovery leads only; retrieve the original Miyahuna notice/extension before assigning live status. Source: https://munaqasatai.com/entity/miyahuna-water-amman
- Do not assume every MunaqasatAI item is accurate or that a listed deadline is the final deadline. Preserve source date, version, and conflict flag.

### Yarmouk Water and Aqaba Water: official sources and unresolved current feed coverage
- Yarmouk Water's official tender table previously surfaced a first-party entry for O-T-S-2026-179 (Hakama Well 9) and an addendum link, with the currently displayed closing date 21 December 2026. The original PDF contained an earlier date; the addendum file itself remained uninspected in the earlier research. Treat this as a pending primary-document retrieval, not a fully reconciled live tender.
- Official Yarmouk site: https://www.yw.com.jo/ (English site historically referenced at http://www.yw.com.jo/EN/); direct access failed in this pass.
- Aqaba Water official site: https://aw.jo/web/; direct access failed in this pass. A 2023 sector report lists procurement@aw.com.jo as a contact, but this is dated contact information and not a tender feed. Source: https://export.flandersinvestmentandtrade.com/sites/fit_domains/files/media/report/2023-Wastewater%2520and%2520Water%2520management%2520in%2520Jordan_2.pdf#page=11
- MunaqasatAI currently indexes multiple Aqaba Water notices with late-December 2026 dates, including management/operation contracts for Ma'an and Tafilah and network/infrastructure tenders. These remain discovery leads pending direct Aqaba Water notices and original attachments. Source: https://munaqasatai.com/tenders/water-wastewater-dams-jordan
- The official Aqaba Water site and Yarmouk site could not be opened by the web reader in this pass. Do not claim either portal is absent; direct inspection is still required.

### Source classification and next checks
- EDCO: official tender portal URL identified via company notice; direct page retrieval and live row verification pending.
- Miyahuna: issuer tender notices and electronic registration workflow evidenced by company advertisement reproduced in newspaper; official portal direct retrieval pending.
- Yarmouk Water: first-party table previously verified; one amendment attachment remains uninspected.
- Aqaba Water: official domain identified; live first-party tender list not directly retrieved in this pass.
- For all utilities, store tender number, issuer, publication date, closing date/time, document-sale cutoff, amendment version, attachment URLs, submission channel, and lifecycle state separately. Third-party index deadlines must never overwrite primary issuer dates automatically.
- No source in this update is integrated into TenderHub or marked production active. Research-only change; no deployment or public release.


## Jordan water procurement: first-party Yarmouk, Aqaba Water and MWI/WAJ evidence (20 December 2026)

### Yarmouk Water: official live table and material date conflict for Hakama Well 9
- Current official Arabic tender table: https://yw.com.jo/Tenders.aspx
- It currently displays O-T-S-2026-179, maintenance/treatment of Hakama Well 9, document sale through 20 December 2026 and final submission 21 December 2026. It also displays C-T-W-2026-092, replacement of three pumps and rehabilitation of Hofa pumping station, final submission 28 December 2026; document sale through 21 December; fee JOD 125.
- The official table is a primary issuer source. However, the official linked/located PDF titled O-T-S-2026-179 amended 1 (10-11-2026) still prints original document-sale deadline 29 November and submission deadline 30 November 2026. The current table and PDF therefore conflict; the actual addendum that would explain the new 21 December date has not yet been retrieved/inspected. Do not label the revised date fully document-verified. Preserve both dates, their source URLs, and an unresolved-amendment flag.
- Original/amended PDF source: https://www.yw.com.jo/ImageUpload/O-T-S-2026-179%20%D9%85%D8%B9%D8%AF%D9%84%201%20%2810-11-2026%29.pdf
- Current official table source: https://yw.com.jo/Tenders.aspx
- The same official table includes numerous December tenders, but several have past submission dates; use each row's closing date, not the page heading or current listing position, to calculate status.
- English tender page has older rows and may be stale relative to the Arabic page. Do not combine its dates with the current Arabic table without version tracking.

### Aqaba Water: first-party tender archive and downloadable addenda verified
- Official tender index: https://aw.jo/العطاءات/ (resolved URL may be percent-encoded)
- The official page lists dated notices, including a 2 November 2026 extension notice for tender 27/ع/2026, a 28 October 2026 legal-services tender 72/ع/2026, and several October construction/water/sewer tenders. The newest displayed notice in this indexed list is 2 November 2026; these entries alone do not establish a live opportunity on 20 December.
- Official example detail page for tender 20/ع/2026 (sludge-to-energy / pyrolysis unit at North Aqaba wastewater treatment plant) contains downloadable “tender information” and Arabic and English addenda links. This confirms that the site can expose the original notice and amendment documents as structured links.
- Detail page: https://aw.jo/اعلان-عطاء-20-ع-2026/
- The indexed PDF for tender 64/ع/2026 shows detailed submission mechanics and historical deadline 9 November 2026. It is an example of source-document depth, not a current tender. Source: https://aw.jo/wp-content/uploads/2026/10/اعلان-العطاء-9.pdf
- Recommended collector: crawl the official tender index and each detail page; collect attachment URLs and language/version labels; parse addenda as separate linked documents; preserve original notice and amendments. No source integration has been tested.

### Ministry of Water and Irrigation / Water Authority / Jordan Valley Authority
- Official MWI “Currently Offered Tenders” page: https://www.mwi.gov.jo/ar/modules/tenders
- The official indexed page states that expired tenders are available through a separate link and shows 40 pages. Page one includes Water Authority fuel supply tender 37-Supplies-2026, date 25 October 2026; JVA dam-safety archiving consultancy JO-JVA-064-CS-QCBS; deep exploratory well at Mukhayba FARA-8-2026; and Jordan Valley water-systems master-plan consultancy FARA-10-2026. These are historical/index leads; check each detail page and current status before treating as open.
- An official WAJ invitation PDF confirms procuring authority Water Authority for exploratory well Hakama 12, tender M/60/2026/Main Purchase, and describes eligibility/classification. This proves WAJ is a distinct buyer/source within the MWI ecosystem; do not attribute all ministry-page records to MWI itself.
- WAJ PDF: https://mwi.gov.jo/EBV4.0/Root_Storage/AR/حكما.pdf
- Treat MWI, WAJ, and JVA as separate issuer entities even when their tender pages are grouped under the ministry website. Capture the named employer/beneficiary and exact procurement reference from each notice.

### Miyahuna: latest opportunities remain secondary leads, official documents still needed
- MunaqasatAI indexes Miyahuna tenders O-P-26-133-A/2026 (chlorine test tablets), O-P-26-134-A/2026 (Zara-Ma'een air-conditioning maintenance), and O-P-26-132-A/2026 (ManageEngine system development), with reported 27 December 2026 closing dates and document-sale cutoff 23 December. These are third-party records and must not be promoted as confirmed live issuer notices until the original Miyahuna portal documents or JONEPS entries are retrieved.
- Example secondary listing: https://munaqasatai.com/ar/tender/MIYAH-2026-16164
- A secondary file listing identifies an “O-P-26-134-A تمديد 1.pdf” but the primary attachment itself was not verified in this pass. Do not rely on the secondary page's “open” label or its inferred conditions.
- Official Miyahuna domain and supplier-registration/e-tender process were identified in prior research via company notices reproduced in local press; direct current tender page/attachments remain unverified. Continue to search official site and JONEPS buyer records.

### Water-source status summary
- Yarmouk Water: first-party table verified; Hakama Well 9 current table date conflicts with official PDF's original date; Hofa pumping station 092 row currently displays 28 December 2026.
- Aqaba Water: first-party tender index and detail/attachment structure verified; latest displayed notices in the inspected index are October/November, so no current open notice confirmed from this snapshot.
- MWI/WAJ/JVA: official ministry tender index and official WAJ invitation PDF identified; issuer roles must be separated.
- Miyahuna: recurring tender channel evidenced, but latest detailed notices remain secondary until issuer originals are fetched.
- Do not mark any water-sector source production active. This is research only; no scraper/API integration, deployment, or public activation was performed.


## Jordan water sector: JVA dam-safety EOI, 2026 procurement plans and project lifecycle records (20 December 2026)

### Jordan Valley Authority: new dam-safety individual consultant EOI
- A current discovery lead is JO-JVA-113-CS-INDV, “Individual technical support for JVA, Dam Safety expert”, published 8 December 2026 with a stated submission deadline of 11 January 2027 at 12:00 Jordan time. The notice is associated with the World Bank-financed water-sector project and identifies Jordan Valley Authority as buyer.
- A specialist tender index reproduces the notice text and submission details, but the official ministry tender-detail page/document should be retrieved and stored before the record is considered primary-source verified. Third-party notice: https://www.humanitariantenders.org/en/notice/individual-technical-support-for-jva-dam-safety-expert-326f3e8/
- The same listing says the terms of reference are available from the MWI tender page; treat this as a pointer to the issuer, not a substitute for the official TOR. Do not infer eligibility beyond the actual official REOI/TOR.
- MWI official tender index: https://mwi.gov.jo/AR/Modules/tenders

### MWI tender detail pages expose lifecycle artifacts
- Official MWI detail page for “New deep exploratory well at Mukhayba”, FARA-8-2026, exposes both the invitation and an extension link. This is a strong source pattern: store the invitation and every addendum/corrigendum as separate linked artifacts under one tender record.
- Official detail page: https://mwi.gov.jo/Ar/TendersDetails/حفر_بئر_في_المخيبة
- Official MWI detail page for “Rehabilitation of Irrigation Systems in Jordan Valley” exposes invitation, prequalification, notice, Addenda 1–4, bid-opening results, shortlisted consultant list, and shortlisted firms. This is a lifecycle-rich record, not a single notice. Preserve each event/document and its event date rather than flattening it into one tender row.
- Official detail page: https://www.mwi.gov.jo/Ar/TendersDetails/Rehabilitation_of_Irrigation__Systems_in_Jordan_Valley

### Official 2026 procurement plans: JVA and WAJ
- MWI official “Procurement Plans” page lists separate 2026 plans for Jordan Valley Authority and Water Authority of Jordan, as well as older plans. This confirms that planning records can be collected separately from live tender invitations and tied to the named implementing agency.
- Official plans page: https://www.mwi.gov.jo/AR/List/خطط_الشراء?View=129
- The existence of a plan item does not establish that a specific planned procurement has been advertised, funded, or remains scheduled. Treat plan entries as “planned” and link them to later notices only when exact reference/title/buyer match.
- The World Bank procurement plan for Jordan Water Sector Efficiency Project P176619 identifies JVA as executing agency in the retrieved version. A later restructuring paper states the implementing agencies include WAJ, JVA, MWI and the three water companies. Record project/financier and actual contracting entity as separate fields; do not label every financed package a World Bank-issued tender.
- World Bank plan: https://documents1.worldbank.org/curated/en/099022125161031106/pdf/P176619-821097f3-ab7a-44b0-acd0-936c6ada7c53.pdf
- World Bank restructuring paper: https://documents1.worldbank.org/curated/en/099032726042556066/pdf/P176619-571b6c70-055a-418f-a03b-dc64477e960f.pdf

### Water-sector pipeline context (not a tender notice)
- Petra reported on 26 November 2026 that WAJ approved an 11-project infrastructure portfolio associated with transporting/distributing desalinated water, with designs and tender documents at different completion stages and further tendering expected during 2026–2027. This is pipeline context only; it is not evidence that those packages are currently advertised or open.
- Petra report: https://petra.gov.jo/account/index.php/en/news/jordan-cuts-water-energy-costs-expands-rainwater-harvesting-national-carrier-prep-over-two-years
- A World Bank/GCFF project page states the Water Sector Efficiency Project remains under implementation and describes design-supervision contracts and procurement of design-build works. This is useful to discover upcoming packages, but each procurement must be traced to its actual implementing agency and official notice.
- Project context: https://www.globalcff.org/gcff_project_cpt/jordan-water-sector-efficiency-project/

### New Yarmouk Water discovery leads: preserve as unconfirmed until issuer attachments checked
- A current third-party water-sector index reports Yarmouk Water C-T-G-2026-176 / C-T-G-2026-50 (polyethylene pipes) with a 21 December 2026 deadline, and YWC-FARA-IV-2.3.1/2026 (HDPE pipes) published 13 December 2026, deadline not fully established in the retrieved official PDF excerpt.
- The official Yarmouk PDF for YWC-FARA-IV-2.3.1/2026 confirms the employer is Yarmouk Water Company, the subject is supply of HDPE pipes, bidders need valid Jordanian commercial registration and professional licence, and the document fee is JOD 200. It does not, in the retrieved excerpt, establish a closing date. Preserve the official PDF as primary and the third-party deadline separately.
- Official PDF: https://yw.com.jo/ImageUpload/Invitation%20for%20Bid.pdf
- Third-party index: https://menawaterreview.com/data/tenders/jordan
- Do not merge this HDPE pipe tender with the polyethylene-pipe tender merely because both concern pipes; their references differ.

### Source/data handling conclusions
- Add a distinct “procurement plan” record type, separate from tender invitation, addendum, prequalification, EOI, opening result, shortlist, award, and archive.
- Use the named contracting authority on each official notice as issuer/buyer; use financier and project implementing agency as linked roles, not substitutes.
- Treat JO-JVA-113-CS-INDV and the new Yarmouk pipe references as leads pending full official source documents and date checks.
- No source in this section has been integrated into TenderHub or marked production active. Research-only update; no deployment or public activation.


## Jordan water procurement: WAJ KfW/EBRD notices and updated World Bank plan evidence (20 December 2026)

### WAJ / KfW: Al-Naseem water network rehabilitation, Tender 44/2026
- A WAJ invitation published in the 23 November 2026 Al-Ghad tender pages identifies Water Authority of Jordan as the buyer and KOICA as grant financier for rehabilitation of water supply networks in Al-Naseem Municipality, Jerash Governorate.
- Scope in the notice includes rehabilitation/upgrading/restructuring of the distribution system, with labour, materials, equipment, testing, commissioning and training.
- Document purchase deadline shown: 30 November 2026, 09:00–12:00; site visit: 1 December 2026; questions by 8 December 2026. These dates have passed as of 20 December 2026. The retrieved notice excerpt did not include the final bid submission deadline, so do not invent one or mark the procurement as awarded/closed without a later issuer record.
- Source reproduction: https://legacy.alghad.com/static/newspaper/2026/2026-11/2026-11-23.pdf#page=11
- Treat as an official WAJ notice reproduced by a newspaper; seek the original WAJ tender document and any later corrigenda/results.

### WAJ / KfW: sludge mono-landfill clusters, Tender 72/2026
- WAJ notice for “Environmental and Climate-Friendly Sewage Sludge Disposal in Jordan” / construction of five semi-regional sludge mono-landfill clusters (Al Ekaider, East Amman/Ghabawi, Lajoun, Ma'an and Aqaba), BMZ 202267235, Tender 72/2026 / KfW procurement 514007.
- Procurement stage is prequalification, not an invitation for final priced bids. The notice asks for sealed prequalification applications, hard copy plus USB, with submission by 16 December 2026 at 12:00 Jordan time. That date has passed; do not display as open.
- Official WAJ is the named procuring authority; KfW is the financier. The project covers multiple sites, but should remain one procurement record with five geographic work clusters/lots unless the original documents specify separate tender IDs.
- Notice reproduced in Al-Ghad: https://legacy.alghad.com/static/newspaper/2026/2026-11/2026-11-09.pdf#page=13
- The notice says prequalification documents are downloadable from WAJ website at no charge; direct original document and any extension/results should be retrieved before lifecycle closure.

### WAJ / EBRD: Shallala wastewater treatment plant rehabilitation and expansion
- EBRD ECEPP notice identifies WAJ as client and the project as Shallala Wastewater Treatment Plant Rehabilitation and Expansion, EBRD Project ID 56399.
- Works procurement exercise “Shallala Wastewater Treatment Plant Rehabilitation and Expansion Works including Operation and Maintenance”, ECEPP ID 45743808, is an invitation for prequalification, published 28 September 2026, with closing date 12 January 2027 at 10:00 (portal local time).
- Scope is design-and-build works including a new treatment train and O&M. The notice states ECEPP is the official communication/response channel and provides an opportunity response URL.
- ECEPP notice: https://ecepp.ebrd.com/delta/viewNotice.html?accessCode=NDE97GG5HH
- Separate PIU support/construction-supervision consultancy notice ECEPP ID 45744314 closed 12 October 2026. Keep it separate from the works PQQ; do not merge because both belong to the same project.
- Closed consultancy notice: https://ecepp.ebrd.com/delta/viewNotice.html?accessCode=36RE2839AN

### World Bank P176619: procurement plan updated 7 October 2026
- World Bank document page identifies a final procurement plan for Jordan Water Sector Efficiency Project P176619, document date and disclosure date 7 October 2026.
- Official World Bank document page: https://documents.worldbank.org/en/publication/documents-reports/documentdetail/099100726095540606
- This is a planning document, not a list of live tenders. Extract planned packages and compare them with MWI/WAJ/JVA/company notices by exact buyer, package title, project ID and STEP reference. A plan entry must not be promoted to “advertised” until a notice is found.
- The project restructuring paper states implementing agencies are WAJ, JVA, MWI and the three water companies, and describes the procurement sequence of design/supervision services followed by works packages. Source: https://documents1.worldbank.org/curated/en/099032726042556066/pdf/P176619-571b6c70-055a-418f-a03b-dc64477e960f.pdf

### MWI / JVA individual Dam Safety expert EOI: details and status
- JO-JVA-113-CS-INDV is an individual-consultant EOI for a Dam Safety expert / Chair of the Panel of Experts for Nukheila and Tlal Al-Dahab dams, under Jordan Water Sector Efficiency Program P176619. It is not a works contract or generic consulting firm tender.
- A specialist index reproduces the TOR criteria: master's degree or higher in civil/hydraulic engineering or closely related discipline, and at least 20 years of relevant experience in hydraulic infrastructure/large dams. The submission deadline is reported as 11 January 2027. Until the official MWI detail page/TOR is fetched, keep those details as secondary transcription and link the MWI tender index as issuer source.
- Secondary notice: https://go.laise.app/tenders/jo/consulting/individual-technical-support-for-jva-dam-safety-expert-b7dfbd2/
- Official MWI tender index: https://mwi.gov.jo/AR/Modules/tenders

### Miyahuna direct-source status
- No new first-party Miyahuna tender detail or original attachment was retrieved in this pass. Keep recent third-party notices as discovery leads only. The earlier newspaper-reproduced company notice supports existence of an electronic procurement/registration workflow, but not current live status.
- Do not infer that the lack of a retrieved page means Miyahuna has no tenders.

### Data and lifecycle rules
- Keep buyer (WAJ/JVA/MWI), financier (KOICA/KfW/EBRD/World Bank/AFD/EU), implementing agency, project, and portal (WAJ/MWI/ECEPP) as distinct linked entities.
- Model prequalification (PQQ), EOI, works IFB, consultancy, procurement plan, and award as separate procurement-stage/event types.
- Do not use newspaper publication date as the bid deadline. Capture document-sale cutoff, clarification cutoff, site visit, PQQ/bid submission deadline, and opening time as separate fields.
- No source in this section has been integrated into TenderHub or marked production active. Research-only update; no deployment or public activation.


## Jordan Water Sector Efficiency Project P176619: extracted JVA procurement-plan references and planned 2027 milestones (20 December 2026)

### Primary-source plan version and executing agency
- Retrieved the World Bank procurement-plan PDF with revision date 13 October 2026 (the World Bank document page is dated/disclosed 7 October 2026). Project P176619, loan IBRD/95600; the table names Jordan Valley Authority as executing agency for this plan version. Do not confuse the document-page disclosure date with the internal revised-plan date.
- Official PDF: https://documents1.worldbank.org/curated/en/099101326024536852/pdf/P176619-2a42290e-44a6-41a3-994f-69d79ef4e4da.pdf
- Official World Bank document page: https://documents.worldbank.org/en/publication/documents-reports/documentdetail/099100726095540606
- The plan's textual preamble names MWI, WAJ, JVA, Miyahuna, Yarmouk Water, and Aqaba Water as project implementation agencies; the structured plan page identifies JVA as executing agency for this plan table. Store both roles and scope; do not flatten them into one agency field.

### JVA consultant procurement references explicitly listed in the plan
- JO-JVA-071-CS-QCBS — Consultancy contract for Sediment Management Plans. Status in plan: Pending Implementation. Estimated amount USD 450,000. Planned TOR date 1 November 2026; planned EOI 3 December 2026; planned shortlist/draft RFP 29 January 2027; planned technical proposal opening 8 April 2027; evaluation 21 May 2027; combined evaluation/negotiated contract 20 July 2027; signed contract 10 September 2027; completion 1 March 2029.
- JO-JVA-112-CS-QCBS — Feasibility study and concept design, environmental/social assessment, detailed design and tender documents for “II Al-Dahab Multipurpose Dam” (title truncated in PDF table). Status: Pending Implementation. Estimated USD 1,000,000. Planned TOR 1 November 2026; planned EOI 3 December 2026; shortlist/draft RFP 11 February 2027; technical proposal opening 8 April 2027; evaluation 6 April 2027; combined evaluation 27 May 2027; signed contract 23 July 2027; completion 28 January 2029. Note the schedule sequence as printed appears to place the technical proposal opening after an evaluation date; preserve source values and flag schedule-order anomaly rather than silently correcting.
- JO-JVA-113-CS-INDV — Individual technical support for JVA, Dam Safety expert. Status: Pending Implementation; estimated USD 200,000; international market approach. Planned TOR 1 October 2026; invitation to identify/select consultant 7 January 2027; draft negotiated contract 8 February 2027; signed contract 2 April 2027; completion 19 October 2028.
- JO-JVA-115-CS-INDV — Individual technical support for JVA, Geotechnical Expert. Status: Pending Implementation; estimated USD 150,000; international market approach. Same plan dates as 113: invitation 7 January 2027, draft negotiated contract 8 February 2027, signed contract 2 April 2027, completion 19 October 2028.
- JO-JVA-114-CS-INDV — Individual technical support for JVA, hydrologist. Status: Pending Implementation; estimated USD 150,000; international market approach. Planned invitation 7 January 2027, draft negotiated contract 8 February 2027, signed contract 2 April 2027, completion 11 January 2028.
- These are procurement-plan entries, not proof that an EOI/invitation has already been published. In particular, the third-party listing of JO-JVA-113-CS-INDV reports a 11 January 2027 submission deadline, while the World Bank plan shows a planned invitation milestone on 7 January 2027. Keep the two facts separate until the official EOI notice/TOR is retrieved.

### JVA earlier plan items and lifecycle status
- JO-JVA-085-CS-QCBS — High-priority dam safety assessment/performance improvement: status Signed in the plan; do not display as an open tender.
- JO-JVA-47940-CS-QCBS — King Talal Dam Safety Assessment & Sediment Management: status Under Implementation; planned/actual milestones show shortlist, technical opening, and evaluation activity through 2026. This is contract implementation, not a fresh opportunity.
- JO-JVA-064-CS-QCBS — Dam Safety Archiving, Information Management and Decision Support System: status Under Implementation; planned contract completion 7 December 2027. Not a new open tender.
- JO-JVA-062-CS-INDV — Selection of technical expert for JVA: status Signed; not open.
- Keep these existing contract lifecycle records distinct from the new planned procurements 071, 112, 113, 114, 115.

### Important limits of this plan snapshot
- The retrieved PDF text exposes the detailed consultant rows; the works, goods, and non-consulting service tables in the same PDF appear as column headers without readable rows in this extraction. Do not infer that no such packages exist; inspect the PDF page images and STEP records if needed.
- The plan is a schedule baseline, not a live invitation feed. Planned dates may shift. Actual notice, amendments, cancellation, award and signed-contract records supersede planned milestones when retrieved.
- Petra's 26 November 2026 report describes an 11-project WAJ infrastructure portfolio for the National Water Carrier distribution network, with designs/tender documents at different completion percentages and tendering expected in 2026–2027. This is a separate project pipeline and must not be mislabelled as P176619 packages without an exact reference match.
- No plan item in this section has been integrated into TenderHub or marked production active. Research-only update; no deployment or public activation.


## Jordan P176619 individual JVA EOI leads and National Water Carrier readiness procurement pipeline (20 December 2026)

### P176619: EOI notice leads discovered after the procurement-plan review
- JO-JVA-113-CS-INDV — “Dams Expert / Chair of the Panel Nukheila and Tlal Al-Dahab Dams.” A full EOI transcription is discoverable on a third-party tender page and identifies P176619, STEP reference, individual consulting services, and the MWI/IBRD/GCFF/AFD financing context. This is a discovery lead, not the official MWI/STEP record. Third-party page: https://go.laise.app/tenders/jo/consulting/individual-technical-support-for-jva-dam-safety-expert-b7dfbd2/
- The third-party transcription and tender indexes conflict on JO-JVA-113 closing date: an earlier index reports 11 January 2027, while a separate index/search result reports publication 8 December 2026 and other planned milestones. Do not display a definitive closing date until the official EOI and any corrigendum are retrieved.
- JO-JVA-114-CS-INDV — Hydrologist. Third-party indexes report publication 8 December 2026 and closing 18 January 2027. Lead only; original official notice/attachment not retrieved. Example discovery page: https://www.biddetail.com/latest-tenders/121533223%24d4109d1e-7992-4ab1-bbf6-fae1b24d9026
- JO-JVA-115-CS-INDV — Geotechnical Expert. Third-party indexes report publication 8 December 2026 and closing 25 January 2027. Lead only; original official notice/attachment not retrieved. Example discovery page: https://www.biddetail.com/latest-tenders/121533224%2414618c90-137f-432d-8bf9-10581337b8e1
- The procurement plan's planned invitation milestone (7 January 2027 for individual experts) is not the same thing as an actual EOI publication date. Store separately as planned milestone, third-party reported notice date, and primary-source-confirmed notice date.
- MWI's public tenders index remains a useful official navigation source but the visible first-page snapshot does not surface these new STEP-reference EOIs. It currently shows older water-sector items and pagination (40 pages); absence from the first page is not proof of no official detail page.

### National Water Carrier network-readiness program: pipeline, not yet package-level tender records
- Petra report dated 26 November 2026 says WAJ approved an 11-project portfolio of transmission lines, reservoirs and pumping stations, estimated around USD 850 million. Design/tender-document progress reported: 90% for packages 1–2, 50% for packages 3–4, and 30% for packages 10–11; remaining packages were still in consultancy-contracting phase. Reported tendering horizon was 2026–2027. This is project-pipeline context, not 11 independently verified tender notices.
- Petra report dated 15 December 2026 says a wider USD 1.5bn+ readiness investment program comprises 26 projects in three broad packages: drinking-water infrastructure; wastewater collection/treatment; and treated-water reuse. The drinking-water portion is approximately USD 850m for conveyance lines, reservoirs and pumping stations. The National Water Carrier Readiness Unit under MWI's project management unit coordinates implementation. Carrier supply target stated as end-2030 and 300 million cubic metres/year.
- Jordan Times report 4 December 2026 says three initial packages had already been tendered, with additional wastewater/treatment works and network packages being prepared; it reports tender issuance expected by year-end 2026 or early 2027. The report does not provide tender identifiers, buyer notice URLs, or full package scopes. Treat as secondary evidence of tendering activity only; do not create three synthetic tender records.
- Government Executive Program 2026–2029 identifies “Program for preparing networks to receive water from the National Carrier (package 1)” with MWI as owner and 2027–2029 implementation period. This is an official program/project entry, not a bid invitation.
- Primary/official discovery links:
  - Petra 26 Nov portfolio report: https://petra.gov.jo/zabbix/index.php/en/news/jordan-cuts-water-energy-costs-expands-rainwater-harvesting-national-carrier-prep-over-two-years
  - Petra 15 Dec 26-project readiness program: https://petra.gov.jo/dlg/cent/index.php/en/news/jordan-launches-15-billion-plus-investment-program-for-national-water-carrier
  - Government Executive Program PDF: https://www.mop.gov.jo/EBV4.0/Root_Storage/AR/EB_HomePage/EMV_Executive_Program_2026-2029_-_English_version_updated_26_10_2026.pdf#page=90
  - Jordan Times 4 Dec report: https://jordantimes.com/jordantimes/uploads/pdf/2026/12/04/-20261204-1.pdf#page=3
- Next package-level retrieval task: obtain MWI/WAJ tender IDs and original invitation PDFs for the three reported initial packages; map each to the 11-project portfolio and 26-project program without assuming they are the same package taxonomy. Record buyer, project, financing, procurement method, official notice, STEP/contract reference, deadline and addenda separately.

### Classification and publication rules
- P176619 individual consultant EOIs are opportunities only when the official EOI is obtained and lifecycle/closing date confirmed; third-party listings remain unverified leads.
- The National Water Carrier's BOT concession procurement and the WAJ distribution-network readiness packages are distinct procurements and must never be merged.
- No records in this section are integrated into TenderHub's live feed or production-active. This is a research-only append; no deployment, merge or source activation.


## National Water Carrier readiness infrastructure — procurement leads and verification status (20 December 2026)

### Confirmed programme context
- Petra's official 15 December 2026 report says the readiness programme covers 26 infrastructure projects in three investment packages: drinking-water infrastructure; wastewater collection/treatment; and treated-water reuse. The drinking-water package is estimated at about USD 850 million and includes transmission pipelines, reservoirs and pumping stations. This is programme-level context, not a list of three procurement contracts.
- Petra's 26 November 2026 report separately describes an 11-project WAJ portfolio for transmission lines, reservoirs and pumping stations, estimated at about USD 850 million. It says designs/tender documents were 90% complete for packages 1 and 2, 50% for packages 3 and 4, and 30% for packages 10 and 11; remaining packages were still in consultancy contracting. Do not conflate the 11-project portfolio with the 26-project, three-investment-package programme.
- EIB project 20240850, “National Conveyance Readiness Infrastructure,” identifies MWI and WAJ as promoters and an approved EIB finance reference of EUR 200 million (approved 18 November 2026); retain as financing/project context, not a tender notice.

### Tender notices discovered — secondary-index leads, official originals not yet retrieved
1. Notice described as “Construction of the National Conveyor Project Readiness Infrastructure” covering Bulk 1 Abu Alanda–Tareq Water Transmission System, Bulk 2 Muntazah–Dabouq Water Transmission System and Bulk 6 Aqaba Water Transmission System. Secondary index reports publication 15 September 2026 and deadline 30 September 2026. Its displayed tender number is malformed/ambiguous (“MWI-GOV-JO-TCotNCPRIfB1A-TWTSB2(-DWTSaB6(WTS”). Do not normalize or present this as an official tender ID until the source notice is recovered.
2. A second secondary index record describes the same three bulk scopes under “Tender No. 2/SW/2026”, reports publication 27 October 2026 and deadline 10 November 2026. This may be a re-advertisement, revised notice, or separate procurement; relationship to the September notice is unresolved. Treat as a separate lead pending official documents, not a confirmed amendment.
3. Both reported deadlines had passed as of 20 December 2026. No current open opportunity is established by these records.

### Cross-checks and cautions
- The official MWI tender index is available at https://www.mwi.gov.jo/ar/modules/tenders, but the retrieved first-page snapshot does not expose either readiness-infrastructure notice. This absence from page 1 is not proof the notices were never published; the index has multiple pages and archived-tender navigation.
- JICA's published readiness-program implementation schedule identifies Bulk 1 as Abu Alanda–Tareq, Bulk 2 as Muntazah–Dabouq, and Bulk 6 as Transmission & Delivery Point–Aqaba. This supports the geographic/package naming only; it does not verify the two tender notices or their dates.
- Petra's 15 December report confirms 26 projects and three investment packages, while the November report confirms an 11-project water portfolio. Preserve these as different programme taxonomies until WAJ's package-to-contract mapping is obtained.
- Next evidence required: official MWI/WAJ notice PDFs and addenda for both September and October records; JONEPS listing or official procurement reference; buyer/implementing entity; bid opening/award/cancellation status; exact scope and package boundaries. Until then label as “secondary-source lead — official notice pending.”
- No source activated in TenderHub; no production integration, deployment, or merge performed.

### Sources
- Petra, 15 December 2026: https://petra.gov.jo/dlg/cent/index.php/en/news/jordan-launches-15-billion-plus-investment-program-for-national-water-carrier
- Petra, 26 November 2026: https://petra.gov.jo/en/index.php/en/news/jordan-cuts-water-energy-costs-expands-rainwater-harvesting-national-carrier-prep-over-two-years
- EIB project 20240850: https://www.eib.org/en/projects/all/20240850
- Secondary tender lead, September notice: https://tenderimpulse.com/government-tenders/jordan/the-construction-of-the-national-conveyor-project-readiness-infrastructure-for-b-14823085
- Secondary tender lead, October notice: https://tenderimpulse.com/government-tenders/jordan/the-construction-of-the-national-conveyor-project-readiness-infrastructure-for-b-15904700
- JICA readiness implementation schedule: https://openjicareport.jica.go.jp/pdf/1000056446.pdf


## National Water Carrier readiness procurement chronology correction — 20 December 2026

### Important chronology correction: Bulk 1 / Bulk 2 / Bulk 6
- Secondary record TendersPedia lists document reference 2/SW/2026 as a Water Authority of Jordan prequalification for contractors for construction of the National Conveyor Project Readiness Infrastructure, Bulk 1, Bulk 2 and Bulk 6. It reports publication 16 July 2026 and deadline 26 August 2026. This is a secondary-source lead, not an original notice.
- A separate Tender Impulse record lists a notice dated 27 October 2026 with notice number rendered as “MWI-GOV-JO-Tender No. 2/SW/2026” and deadline 10 November 2026, for the same Bulk 1/2/6 scope. This creates a material chronology/type conflict: possible later invitation following prequalification, re-advertisement, data correction, or duplicate aggregation record. Do not assume either relation without original MWI/WAJ procurement documents.
- Earlier Tender Impulse listing for 15 September 2026 has an apparently malformed notice number and deadline 30 September 2026, but same three bulk scope. Preserve as a separate unresolved secondary record; do not normalize its ID or merge it.
- By 20 December 2026 all three secondary-reported deadlines have passed. No currently open bid is established by these records.
- Another distinct notice appears in a Jordan Times newspaper PDF dated 11 November 2026: Request for Proposals for Engineering Consultancy Services for the Design of the Water Primary Systems for Amman Governorate, Tender No. 6/SW/2026. This is a separate consultancy procurement, not the Bulk 1/2/6 construction works. Original advertisement reproduction: https://jordantimes.com/jordantimes/uploads/pdf/2026/11/11/-20261111-1.pdf#page=4
- JICA readiness schedule states procurement windows: Bulk 1 Jan 2026–Jan 2027; Bulk 2 Dec 2025–Feb 2027; Bulk 6 Dec 2026–Jan 2027. These are programme schedule windows, not tender deadlines or evidence of live notices. Source: https://openjicareport.jica.go.jp/pdf/1000056446.pdf#page=34
- EIB project 2024-0850 identifies the readiness programme as 11 bulk packages and states that its financing covers Bulks 4, 5.1, 5.2, 10 and 11; MWI is line ministry and WAJ is expected implementation agency. Do not infer that EIB finances Bulks 1/2/6. Source: https://www.eib.org/attachments/registers/286609837.pdf#page=1
- Official MWI tender index currently shows page 1 of 40 and historical water notices, but the retrieved snapshot does not show these readiness notices. Search remaining pages, archived tenders and WAJ procurement channels before treating this as an official absence.
- Verification status: secondary leads only for 2/SW/2026 and September notice; newspaper reproduction for 6/SW/2026; official original MWI/WAJ attachments, addenda, award/closing status and JONEPS references still outstanding.
- Do not activate any source or display these records as open tenders in the app. No integration, deployment, merge or activation performed.


## WAJ Amman primary systems consultancy 6/SW/2026 — deadline conflict and current watch (20 December 2026)

- Primary-source advertisement reproduction: Jordan Times, 11 November 2026, page 4, carries a Water Authority of Jordan / National Conveyance Project Readiness Request for Proposals, Tender No. 6/SW/2026, “Provision of Engineering Consultancy Services for the Design of the Water Primary Systems for Amman Governorate.” The ad confirms buyer, exact reference, title and project context; the newspaper transcription does not expose a reliably readable closing date. PDF: https://jordantimes.com/jordantimes/uploads/pdf/2026/11/11/-20261111-1.pdf#page=4
- Two secondary indexes (MENA Water Review and TenderJO) currently list 23 December 2026 as the closing date and show the opportunity as open as of 20 December 2026. Treat 23 Dec as a strong current lead, but still pending confirmation against the complete official notice / amendment. Sources: https://menawaterreview.com/data/tenders/jordan and https://www.tenderjo.com/tender/1423840/provision-of-engineering-consultancy-services-for-the-design-of-the-water-primary-systems-for-amman
- A conflicting Tender Impulse record identifies the same title/reference but publication 19 November and deadline 26 November 2026 (already passed). This may be stale, a separate procurement event, or an indexing error. Do not silently overwrite the 23 Dec date or assume extension/re-advertisement; retain explicit date conflict until official document or WAJ confirmation resolves it. Source: https://tenderimpulse.com/government-tenders/jordan/provision-of-engineering-consultancy-services-for-the-design-of-the-water-primar-16628649
- The Ministry's public tender index snapshot does not display 6/SW/2026 on page 1 of 40. This is not proof of absence because the index is paginated and the tender is attributed to WAJ; check WAJ direct procurement channel and archived/current pages.
- Classification: buyer = Water Authority of Jordan (WAJ); project = National Conveyance Project Readiness; type = engineering consultancy; scope = design of primary water systems for Amman Governorate. Keep separate from construction/prequalification notice 2/SW/2026 (Bulk 1/2/6) and from any Aqaba design/supervision consultancy.
- App handling: status “deadline conflict — likely 23 Dec 2026, verify official addendum”; do not auto-label as definitely open or closed. Preserve all source dates, source names, and exact references. No source activation or production integration performed.
- Additional Aqaba lead from Tender Impulse daily listing dated 27 October: “Provision of Engineering Consultancy Services for the Design and Supervision of the Water Primary Transmission Systems for Aqaba Governorate” (TI record 15904719, indexed deadline 10 November 2026). This is a separate consultancy lead, not the Amman 6/SW/2026 scope; original WAJ notice and exact tender reference remain unverified. Source: https://tenderimpulse.com/all-tender-list-from-country/get-jordan-tenders/2026-10-27/1


## Jordan water-sector live-watch refresh and official MWI record links (20 December 2026)

### WAJ / MWI notices in nightly refreshed water-sector watch
MENA Water Review's Jordan list states it was refreshed 19 December 2026 and links each record to the originating channel. It lists the following WAJ opportunities with deadlines still upcoming as of 20 December 2026; retain as watchlist candidates and independently verify the complete tender documents before showing them as actionable:
- 44/2026 — Rehabilitation of Water Supply Networks in Al-Naseem Municipality, Jerash Governorate; WAJ buyer; listed deadline 23 December 2026. MENA links to MWI official detail URL: https://www.mwi.gov.jo/Ar/TendersDetails/Invitation_for_Bids_Rehabilitation_of_Water_Supply_Networks_in_AlNaseem_Municipality_of_Jerash_Governorate . Direct page retrieval by the research browser failed; do not claim document contents were inspected.
- 6/SW/2026 — Engineering consultancy for design of Water Primary Systems, Amman Governorate; WAJ buyer; listed deadline 23 December 2026. MENA links to MWI official detail URL: https://www.mwi.gov.jo/Ar/TendersDetails/Provision_of_Engineering_Consultancy_Services_for_the_Design_of_the_Water_Primary_Systems_for_Amman_Governorate . Newspaper reproduction dated 11 Nov confirms title and ref; complete deadline/addenda conflict remains unresolved (secondary index also reports 26 Nov). Do not treat 23 Dec as final until official notice/addendum is retrieved.
- IFB 49/2026/SW-C1 — Improved Access to Water, Water Distribution Performance and Related Sewerage Disposal in Irbid Governorate for Host Communities and Syrian Refugees; WAJ buyer; MENA list gives deadline 29 December 2026 and attributes the source to AFD/dgMarket. Prior research found older secondary record with 28 Sep 2026 deadline, so this may represent an amended/re-advertised notice or different stage. Do not merge dates or declare open until original WAJ/AFD notice and addenda confirm.
- Yarmouk Water watchlist records on same 19 Dec refresh include C-T-W-2026-095 water connections to New Deir Al-Sa'neh and Jajjin schools (23 Dec); O-T-S-2026-192 withdrawal/lowering of operating wells (23 Dec); C-T-W-2026-083 replacement Wadi Al Arab A10 well, third call (28 Dec); C-T-W-2026-092 replacement of three pumps / Hofa Pump Station rehabilitation (28 Dec). Treat MENA as discovery index and follow its source links to Yarmouk originals. Some other listed Yarmouk notices show 21 Dec and need immediate date/addendum checks.
- UNDP/UNGM EOI UNDP-JOR-00765 for construction of corrugated galvanized steel rainwater harvesting tanks appears with 23 Dec deadline. It is an EOI/prequalification, not a final works award or necessarily a priced bid.
- JVA individual expert prequalifications remain distinct: JO-JVA-113-CS-INDV (Dam Safety Expert, 11 Jan 2027) and JO-JVA-114-CS-INDV (Hydrologist, 18 Jan 2027). The source list did not show JO-JVA-115 in this refresh; do not assume it is open.

### Aqaba and northern transmission consultancy distinction
- Aqaba primary transmission systems design and supervision consultancy appears in secondary indexes with conflicting deadlines: Tender Impulse reports 8 Oct 2026, while TenderTiger's transcription of the procurement notice reports 11 Nov 2026. Both are past by 20 Dec; keep the discrepancy and retrieve official WAJ notice/addenda before deciding whether it was extended/re-advertised. Tender Impulse lead: https://tenderimpulse.com/government-tenders/jordan/request-for-proposals-for-provision-of-engineering-consultancy-services-for-the-14961397 ; TenderTiger transcription: https://jordan.tendertiger.com/Tenderdetailbrief.aspx?SrNo=103317114
- An official MWI tender-detail page was discovered for “Design and Supervision of the Water Transmission Systems for the Northern Governorates”: https://mwi.gov.jo/Ar/TendersDetails/National_Conveyance_Project_NCP_Readiness__REQUEST_FOR_PROPOSALS_forProvision_of_Engineering_Consultancy_Services_for_the_Design_and_Supervision_of_the_Water_Transmission_Systems_for_the_Northern_Governorates . The page could not be opened by the research browser, so exact reference, deadline, attachments and status remain unverified. It is a different geographic scope from Amman and Aqaba.
- EIB's official project sheet says the EIB-financed readiness components are Bulks 4, 5.1, 5.2, 10 and 11; do not infer EIB finance for Bulks 1, 2 or 6. The readiness programme overall comprises 11 bulk packages, with WAJ expected to implement and MWI as line ministry.

### App ingestion rules
- Save exact source URL, buyer, notice reference, publication date, deadline, last-updated time, document links, addenda and source confidence.
- Use status values such as “secondary watch — official document pending”, “official page discovered — retrieval failed”, “deadline conflict”, “EOI/prequalification”, and “deadline passed”. Never label a notice “open” based only on an index label.
- Keep separate procurements/stages separate even if the project and scope overlap. A later deadline is not automatically an extension.
- No source activated, no production integration/deployment/merge performed.

### Sources
- MENA Water Review Jordan list, refreshed 19 December 2026: https://menawaterreview.com/data/tenders/jordan
- Official MWI detail URL for 44/2026 (retrieval failed): https://www.mwi.gov.jo/Ar/TendersDetails/Invitation_for_Bids_Rehabilitation_of_Water_Supply_Networks_in_AlNaseem_Municipality_of_Jerash_Governorate
- Official MWI detail URL for 6/SW/2026 (retrieval failed): https://www.mwi.gov.jo/Ar/TendersDetails/Provision_of_Engineering_Consultancy_Services_for_the_Design_of_the_Water_Primary_Systems_for_Amman_Governorate
- Official MWI northern governorates consultancy page (retrieval failed): https://mwi.gov.jo/Ar/TendersDetails/National_Conveyance_Project_NCP_Readiness__REQUEST_FOR_PROPOSALS_forProvision_of_Engineering_Consultancy_Services_for_the_Design_and_Supervision_of_the_Water_Transmission_Systems_for_the_Northern_Governorates
- Aqaba consultancy secondary deadline records: https://tenderimpulse.com/government-tenders/jordan/request-for-proposals-for-provision-of-engineering-consultancy-services-for-the-14961397 ; https://jordan.tendertiger.com/Tenderdetailbrief.aspx?SrNo=103317114
- EIB readiness programme: https://www.eib.org/en/projects/all/20240850


## Jordan official-source cross-check: Yarmouk live page and WAJ notice date conflicts (20 December 2026)

### Yarmouk Water — official live tender page cross-check
- Official Yarmouk tenders page https://www.yw.com.jo/Tenders.aspx currently indexes C-T-W-2026-092, “Replacement of Three Pumps and Rehabilitation of Hofa Pump Station”: documents sale ends 21 Dec 2026; bid deposit deadline 28 Dec 2026; document fee JOD 125. The official page is the primary source for reference/title/date. The current browser search snapshot exposed the row, although opening the Arabic index returned an internal retrieval error. MENA's 19 Dec list independently repeats the 28 Dec deadline.
- The same official page lists O-T-S-2026-179 “Maintenance and rehabilitation of Hakama Well 9” with last deposit 21 Dec 2026 and document sale ending 20 Dec 2026. This is an immediate deadline watch item as of 20 Dec; check any same-day official addendum before displaying as open.
- Official Yarmouk page lists C-T-W-2026-083 replacement well Wadi Al Arab A10 with last deposit 9 Dec 2026 (past). A third-party refreshed list had incorrectly suggested 28 Dec for this reference. Do not use the later date unless a formal Yarmouk addendum/re-advertisement is located.
- The official Yarmouk “Tenders Under Assignment” page is a separate awards/assignment listing and includes older records. Do not mistake it for current open tenders. Its page also shows that Yarmouk's procurement process moves through bid receipt, technical/financial review, award and notice to proceed; tender, award and contract commencement are separate lifecycle events.
- Official sources: https://www.yw.com.jo/Tenders.aspx and https://www.yw.com.jo/en/Tenders.aspx/ContactUs.aspx

### WAJ 44/2026 — Al-Naseem, Jerash
- TenderTiger's detailed record confirms the exact WAJ tender reference 44/2026, KOICA grant contribution up to USD 7,558,653 and WAJ contribution USD 1,452,000, overall ceiling USD 9,010,653; scope is rehabilitation/upgrading/restructuring of Al-Naseem Municipality water distribution network.
- The same record states document purchase deadline 30 Nov 2026, mandatory site visit 1 Dec 2026, but bid closing 23 Dec 2026. This is a secondary transcription of the tender notice, not the original signed WAJ document. The earlier MENA watch item is consistent on 23 Dec. Preserve as “secondary notice transcription — close date 23 Dec; original WAJ PDF/addenda still required.” Do not infer extension from document purchase/site visit dates.
- Source: https://jordan.tendertiger.com/Tenderdetailbrief.aspx?SrNo=105484143&tenders=Pipeline+Project+tenders
- Official MWI detail page previously identified: https://www.mwi.gov.jo/Ar/TendersDetails/Invitation_for_Bids_Rehabilitation_of_Water_Supply_Networks_in_AlNaseem_Municipality_of_Jerash_Governorate ; browser retrieval failed, so attachments and any amendments are not yet inspected.

### WAJ 49/2026/SW-C1 — Irbid networks: material date conflict
- EU Delegation's official notice dated 5 Aug 2026 gives the deadline as 28 Sep 2026 at 12:00 Jordan time, with physical submission and bid opening at 13:00. Buyer WAJ; Lot C1; funding AFD, KfW and EU. Source: https://www.eeas.europa.eu/delegations/jordan/invitation-bids_en
- A DGMarket notice record created 26 Nov 2026 lists the same IFB reference and buyer but a 29 Dec 2026 deadline at 12:00, status Published, and describes eligibility for first-grade water/wastewater contractors. Source: https://www.hr.dgmarketbd.com/Notice/112563388
- These are incompatible dates for the same IFB reference. Possible re-advertisement, changed stage, or aggregator record reuse; no evidence yet that 29 Dec is a formal extension. Do not label open. Obtain official WAJ re-invitation/addendum and check if Lot C1 contract is still under procurement or was already opened/awarded.
- Do not conflate this WAJ IFB with the separate EBRD Shallala WWTP PQQ or other Irbid water projects.

### Current application data quality actions
- C-T-W-2026-092: “official buyer page; deadline 28 Dec 2026”; candidate open, subject to latest attachments.
- O-T-S-2026-179: “official buyer page; deadline 21 Dec 2026”; urgent check, not guaranteed open.
- C-T-W-2026-083: “official buyer page; deadline 9 Dec 2026”; deadline passed.
- WAJ 44/2026: “secondary notice transcription; deadline 23 Dec 2026; official original pending.”
- WAJ 49/2026/SW-C1: “conflicting official/secondary timeline; do not show as open until reconciled.”
- No production source activated, no code integration/deployment/merge performed.


## Jordan Yarmouk and Aqaba official notice audit — 20 December 2026

### Yarmouk Water — newly visible late-December records
- Search-indexed official Yarmouk page (English “Tenders Under Assignment” page) exposes a current table snapshot with rows O-T-S-2026-179 (Hakama Well 9; last deposit 21 Dec 2026) and C-T-W-2026-092 (three pumps / Hofa Pump Station; last deposit 28 Dec 2026). It also lists many August records on the page, so the opened page content is stale/chronologically mixed and must not be treated as a complete live feed without checking Arabic page pagination and attached addenda. Source: https://www.yw.com.jo/en/Tenders.aspx
- Yarmouk procedure text on that page explicitly separates bid receipt, technical/financial review, award decision and notice to commence. Preserve lifecycle states; “under assignment” is not synonymous with “newly open.”
- Secondary nightly index (19 Dec 2026) lists C-T-G-2026-176 / C-T-G-2026-50 as chlorine dioxide injectors and lab chemicals, and YWC-FARA-IV-2.3.1/2026 as polyethylene pipes, each with 21 Dec 2026 deadline. These reference pairs / scope aggregation need original YWC notices; do not merge two IDs as aliases unless original notices show they are one combined procurement. Source: https://menawaterreview.com/data/tenders/jordan
- C-T-W-2026-092 is separately described by MunaqasatAI as replacement of three pumps and rehabilitation of Hofa Pump Station, closing 28 Dec 2026; it remains secondary detail pending original YWC PDF/addenda. Source: https://munaqasatai.com/en/tender/YWC-C-T-W-2026-092
- YWC-FARA-IV-2.3.1/2026 and C-T-G-2026-176/50: “secondary watch — official document/closing verification pending.” Do not mark as verified open.
- O-T-S-2026-179: official page row shows last deposit 21 Dec; because sale documents end 20 Dec, label “official-page urgent deadline watch; check addendum/status” rather than guaranteed open.
- C-T-W-2026-092: official page row shows 28 Dec; status “official-page listed deadline; original attachment and addenda check pending.”

### Aqaba Water — primary notice attachments inspected
- Official Aqaba Water tender index: https://aw.jo/category/العطاءات/ . It lists 2026 tender notices including 50/A/2026 re-tender (22 Sep), 53/A/2026 re-tender (22 Sep), 64/A/2026 re-tender (28 Oct), 66/4/2026 (18 Oct), 64/4/2026 (18 Oct), and earlier 63/4/2026, 61/4/2026, 60/4/2026. An index entry alone does not prove an opportunity remains open.
- Tender 50/A/2026: official one-page PDF says re-tender for supply of SCADA Firewall and Wireless Controller. Last purchase 28 Sep 2026; inquiries 29 Sep; replies 30 Sep; bid submission 11 Oct 2026 at noon. Bid bond JOD 1,500 valid 120 days; document fee JOD 50. Deadline passed. Official PDF: https://aw.jo/wp-content/uploads/2026/09/مياه-العقبة-عطاء-50-ع-2026-10-3.pdf
- Tender 64/A/2026: official one-page PDF says re-tender for civil works and miscellaneous maintenance of wastewater networks in Aqaba city, restricted to Grade 4 or 5 contractors in water/sewerage. Last purchase 5 Nov 2026; inquiry deadline 8 Nov; reply 9 Nov; bid submission 16 Nov 2026 at noon. Bid bond JOD 6,000 valid 120 days; document fee JOD 125. Deadline passed. Official PDF: https://aw.jo/wp-content/uploads/2026/10/اعلان-العطاء-11.pdf
- Tender 53/A/2026: official PDF inspected in earlier search shows maintenance of Mujib Dam water pumping stations / installation of ANDRITZ pumps; last purchase 27 Sep; site visit 28 Sep; inquiry 29 Sep; submission 11 Oct 2026 at noon. Bid bond JOD 4,000. Deadline passed. Official PDF: https://aw.jo/wp-content/uploads/2026/09/مياه-العقبة-عطاء-53-ع-2026-10-3.pdf
- Aqaba's index snapshot retrieved most recently still shows newest tender posts dated 2 Nov 2026 (extension of booklet sale for 27/A/2026) and 28 Oct 2026. The 27/A/2026 post is an extension of document-sale period, not automatically an extension of bid-submission deadline. Its attachment must be checked before changing status.
- Third-party aggregator currently presents some Aqaba references (50/2026, 53/2026, 66/4/2026, 64/A/2026 and management/operation contracts for Ma'an and Tafileh) as open with late-December deadlines. Official Aqaba index/PDFs retrieved here do not corroborate those dates; treat these as unverified secondary leads, not active tenders. Source: https://munaqasatai.com/en/tenders/water-wastewater-dams-jordan
- Official Aqaba pages: https://aw.jo/العطاءات/ ; 50/A/2026 page https://aw.jo/تعلن-شركة-مياه-العقبة-للشركات-أصحاب-الاختصاص-عن-إعادة-طرح-العطاء-رقم-٥٠-ع-٢٠٢٦/ ; 64/A/2026 page https://aw.jo/تعلن-شركة-مياه-العقبة-للشركات-المصنفة-4/

### Data-quality conclusion
- The water-sector aggregator's “open” label is not reliable enough on its own: some Aqaba items it marks open have official bid dates in October/November already passed.
- Keep separate fields: notice publication date, document-sale end, inquiry deadline, bid submission deadline, opening date, addendum date, and lifecycle status. Never substitute document-sale extension for bid-deadline extension.
- No Aqaba or Yarmouk source activated in TenderHub. No production integration, deployment, merge or release performed.


## Yarmouk Water original PDF cross-check and late-December deadline corrections (20 December 2026)

### Official Yarmouk page and attachments — important date conflicts
- Official Yarmouk current tender table https://yw.com.jo/Tenders.aspx displays O-T-S-2026-179 “Maintenance and treatment of Hakama Well 9” with sale ending 20 Dec 2026 and bid deposit deadline 21 Dec 2026. However the linked official PDF labelled “amended 1 (10-11-2026)” states last sale 29 Nov and bid submission 30 Nov 2026. This is a direct primary-source conflict between live table and attached official PDF. Do not claim it is open or that the 21 Dec date is valid until a newer signed addendum/revised PDF is retrieved. Keep status “official page/PDF conflict — urgent manual verification.”
- Official Yarmouk table and English “Tenders Under Assignment” table both show C-T-W-2026-092, “Replacement of Three Pumps and Rehabilitation of Hofa Pump Station”: document sale ends 21 Dec and last deposit/bid submission 28 Dec 2026; document fee JOD 125. This is the strongest current WAJ/YWC candidate in this batch, but inspect linked invitation/addenda for conditions and any change before showing as open. Sources: https://yw.com.jo/Tenders.aspx and https://www.yw.com.jo/en/Tenders.aspx/ContactUs.aspx
- Official linked PDF for YWC-FARA-IV-2.3.1/2026 “Supply of HDBE Pipes” states document purchase deadline 29 Nov 2026 and bid submission deadline 7 Dec 2026. This contradicts MENA Water Review's 21 Dec listing; classify as deadline passed based on the original official PDF unless a later signed addendum/re-advertisement is found. Official PDF: https://yw.com.jo/ImageUpload/Invitation%20for%20Bid.pdf
- Official Yarmouk table lists C-T-W-2026-090 (water line extension in Al-Adasiyah, Northern Jordan Valley) with document sale ending 10 Dec and bid deadline 16 Dec 2026. Official invitation PDF confirms those dates; this opportunity is closed as of 20 Dec. PDF: https://yw.com.jo/ImageUpload/C-T-W-2026-090%20%281%29.pdf
- Official table lists C-T-W-2026-093 (manhole raising and cover replacement in Mafraq) with deadline 16 Dec, and C-T-G-2026-151 (UV treatment lamps for Jerash stations) with deadline 14 Dec; both are past as of 20 Dec. Do not include them in open list.
- Official Yarmouk page search snapshot does not show C-T-W-2026-095, O-T-S-2026-192, or a third re-tender of C-T-W-2026-083 with 28 Dec deadline. Those appear only in third-party refreshed list at this time. Keep as “secondary lead — original notice missing”; do not publish as confirmed open.
- MENA Water Review combines “C-T-G-2026-176 / C-T-G-2026-50” for chlorine dioxide injectors / lab chemicals and gives 21 Dec deadline. The official Yarmouk page snapshot does not show either row. Treat as a discovery lead only; retrieve the official notice and determine whether these are one or two procurements before storing as a single tender.
- The Yarmouk page explicitly exposes document-sale end and last deposit as different fields. Keep both, alongside any inquiry deadline and formal amendment dates. A table refresh alone must not overwrite an attached signed notice where the dates conflict; preserve both versions and flag review.
- No Yarmouk source activated in TenderHub; no production integration, deployment, merge or release performed.

### Current verified status as of 20 December 2026
1. C-T-W-2026-092: official buyer table shows 28 Dec 2026 bid deadline; candidate current opportunity, inspect linked documents/addenda.
2. O-T-S-2026-179: official table says 21 Dec but linked official PDF says 30 Nov; unresolved official conflict, do not label open.
3. YWC-FARA-IV-2.3.1/2026 HDBE pipes: official PDF says 7 Dec; closed unless a newer signed addendum exists.
4. C-T-W-2026-090, C-T-W-2026-093, C-T-G-2026-151: official dates passed.
5. C-T-W-2026-095, O-T-S-2026-192, third call C-T-W-2026-083, C-T-G-2026-176/50: secondary leads only; official notices not retrieved.


## Miyahuna December 2026 procurement leads — secondary-only watch and deadline controls

### Newly identified Miyahuna records (secondary index; original notice files not retrieved)
- C-T-26-0093-FARA/2026 — programmed field survey and water-leak detection services in Amman. Secondary listing reports document sale 6–16 Dec, inquiries by 13 Dec, bid deadline 21 Dec 2026, document fee JOD 500. As of 20 Dec, it is a next-day deadline watch, but source documents and any amendments have not been inspected. Do not mark as officially verified/open. Secondary record: https://munaqasatai.com/ar/tender/MIYAH-2026-75939
- C-T-26-0094-A/2026 — supply and extension of wastewater pipelines for parcel 1381, basin 4, Al-Mustanadat and Umm Za'roura. Secondary listing reports document sale 6–17 Dec, inquiries by 13 Dec, bid deadline 22 Dec 2026, document fee JOD 75. Official Miyahuna tender PDF/addenda not retrieved. Secondary record: https://munaqasatai.com/en/tender/MIYAH-2026-48675
- C-T-26-0098-A/2026 — extension of water pipelines and new household subscriber connections across Amman. Secondary category index lists deadline 22 Dec 2026 and document sale 6–17 Dec; full notice transcription/official document not retrieved. Treat 22 Dec as unverified lead only. Source: https://munaqasatai.com/entity/miyahuna-water-amman?flt=all&lang=en
- Additional Miyahuna records in same secondary hub include O-T-26-0085-A/2026 wastewater treatment plant equipment maintenance (28 Dec); C-T-26-0099-A/2026 exploratory well at Shafa Badran (29 Dec); C-T-26-0101-A/2026 electromagnetic flow meters (28 Dec); O-T-26-0086-A/2026 liquid chlorine/fuels/lubricants/chemicals (28 Dec); C-T-26-0102-A/2026 surface pump for Zara-Ma'in station (28 Dec). These are discovery leads only; exact official notice details and attachments not inspected. Source: https://munaqasatai.com/entity/miyahuna-water-amman?flt=all&lang=en
- C-T-26-0026-Z/2026 — installation, testing and commissioning of pumping unit at Khaw Pumping Station; secondary index lists 22 Dec 2026. No official document retrieved; preserve as lead only.
- Miyahuna buyer contact shown by secondary index: tenders@miyahuna.com.jo, +962 6 566 6111, Jabal Al-Hussein, Amman. Do not infer email/phone validation from aggregator listing; verify on company official site before contact.

### Cross-source and lifecycle cautions
- The secondary index labels C-T-26-0093-FARA/2026 as open for bid submission with deadline 21 Dec, while document sale ended 16 Dec. This is not inherently contradictory: purchase-of-documents cutoff and bid-submission deadline are different events.
- Do not conflate tender reference C-T-26-0093-FARA/2026 with the aggregator's internal ID MIYAH-2026-75939.
- The aggregator's Miyahuna hub shows “11 open” and late-December deadlines, but this is not a substitute for Miyahuna's original e-procurement notice or signed amendments.
- Searches for exact references on Miyahuna's public domain and JONEPS did not retrieve matching primary documents in this pass. This is a retrieval gap, not proof that no official notice exists.
- Recommended ingestion status for these records: “secondary-source lead — official notice pending”; 0093 and 0094 receive urgent date watch only, not verified-open status.
- No source activated in TenderHub; no production integration, deployment, merge or release performed.


## 2026-12-20 — Jordan follow-up: Miyahuna evidence gap and Yarmouk Hofa notice

### Yarmouk Water — C-T-W-2026-092
- Official Yarmouk tender index currently lists “Replacement of Three Pumps and Rehabilitation of Hofa Pump Station”, document-sale cutoff 21 Dec 2026, final deposit/bid deadline 28 Dec 2026, document fee JOD 125.
- Official English tender page reproduces the same entry and describes the company's procurement lifecycle.
- Status: **official index listing found; original notice/BOQ and addenda still require direct inspection**. Do not mark fully verified until those attachments are fetched and checked.
- Sources: https://www.yw.com.jo/Tenders.aspx ; https://www.yw.com.jo/en/Tenders.aspx/ContactUs.aspx
- Third-party scope detail says three pumps are to be replaced and Hofa station rehabilitated; keep this as secondary description until confirmed against the official BOQ: https://munaqasatai.com/tender/YWC-C-T-W-2026-092?lang=en

### Miyahuna — C-T-26-0093-FARA/2026, C-T-26-0094-A/2026, C-T-26-0098-A/2026
- Latest search still did not retrieve the primary Miyahuna/JONEPS notice PDFs or signed addenda for these three references.
- Secondary listing reports 0093 (field survey/leak detection in Amman), deadline 21 Dec 2026; document sale ended 16 Dec.
- Secondary listing reports 0094 (sewer pipeline extension around Al-Mustanadat/Umm Za'roura), deadline 22 Dec 2026; document sale ended 17 Dec.
- Secondary listing reports 0098 (water pipeline extensions and new household connections across Amman), deadline 22 Dec 2026; document sale reportedly ended 17 Dec.
- These are **secondary-source leads only; not verified official open tenders**. Preserve document-sale cutoff separately from bid-submission deadline. Do not mark open/active in product or feed without primary notice/addendum.
- Sources: https://munaqasatai.com/ar/tender/MIYAH-2026-75939 ; https://munaqasatai.com/ar/tender/MIYAH-2026-48675 ; https://munaqasatai.com/en/tender/MIYAH-2026-85489
- JONEPS public invitation search page was located, but this pass did not establish a matching primary record for the three Miyahuna references: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do

### Integration decision
- No source activated, no production status changed, and no deployment performed.
- Next verification target: inspect official Yarmouk 092 declaration/annex links and obtain primary Miyahuna/JONEPS records or document the portal-access limitation precisely.


## 2026-12-20 — Yarmouk Hofa tender official listing recheck and Miyahuna primary-source gap

### Yarmouk Water Company — C-T-W-2026-092
- Official Yarmouk English tender-under-assignment listing currently displays C-T-W-2026-092, “Replacement of Three Pumps and Rehabilitation of Hofa Pump Station”.
- Official listing fields: document-sale start 6 Dec 2026; last date for sale 21 Dec 2026; last date for deposit/submission 28 Dec 2026; advertisement-copy price JOD 125. The Arabic tender listing independently shows the same bid deadline and sale cutoff.
- Official listing exposes separate links for the advertisement and appendices, but this research pass could not retrieve or inspect the linked attachment contents. Therefore the listing dates are official-page evidence; detailed scope/BOQ, bond, eligibility and any addendum terms remain unverified from original documents.
- MunaqasatAI secondary record describes dismantling three existing pumps and supplying/installing/testing/commissioning three new pumping units, with electromechanical, control-panel, suction/discharge piping, valves and support-platform works. Treat this as secondary descriptive text only, not a substitute for the official BOQ.
- Classification: official tender listing confirmed; original notice/appendix content not yet inspected; do not mark source technically integrated or production-active.
- Official URLs: https://www.yw.com.jo/en/Tenders.aspx/ContactUs.aspx and https://www.yw.com.jo/Tenders.aspx
- Secondary lead: https://munaqasatai.com/en/tender/YWC-C-T-W-2026-092

### Miyahuna — C-T-26-0094-A/2026 and C-T-26-0098-A/2026
- Search pass did not retrieve matching primary notices or signed addenda from Miyahuna's official domain or JONEPS.
- MunaqasatAI continues to list C-T-26-0094-A/2026 (wastewater pipeline extension, parcel 1381, basin 4, Al-Mustanadat and Umm Za'roura) and C-T-26-0098-A/2026 (water-pipeline extension and new household connections across Amman), both with 22 Dec 2026 bid deadlines.
- Keep both as secondary-source leads pending original documents. Their document-sale cutoff is listed as 17 Dec 2026; preserve that separately from the bid deadline. Do not infer that the bid deadline is extended merely because an aggregator continues to show the record.
- Secondary URLs: https://munaqasatai.com/en/tender/MIYAH-2026-48675 and https://munaqasatai.com/en/tender/MIYAH-2026-85489
- No source activated, merged or deployed.


## 2026-12-20 — Jordan tender document-access and deadline-conflict audit

### Yarmouk Water — C-T-W-2026-092 (Hofa Pump Station)
- Rechecked the official Yarmouk tender-under-assignment page. It lists the tender, title, document-sale period ending 21 Dec 2026, bid-deposit deadline 28 Dec 2026, and JOD 125 advertisement-copy fee.
- The official page exposes separate “Copy of the Declaration” and “Appendices” links for the row, but the page extraction available in this pass did not expose the target attachment URLs or their contents. Do not fabricate attachment links or infer BOQ details from the table.
- Secondary MunaqasatAI description says three existing pumps are to be dismantled and three new high-efficiency pump units supplied, installed, tested and commissioned, with electrical/control, suction/discharge piping, valves and structural support works. This is secondary scope text only; official BOQ and eligibility clauses remain to be checked.
- Status: official listing confirmed; original notice and appendices not inspected; listing is not proof of technical source integration or production activation.
- Official page: https://www.yw.com.jo/en/Tenders.aspx/ContactUs.aspx
- Secondary record: https://munaqasatai.com/en/tender/YWC-C-T-W-2026-092

### WAJ — IFB 49/2026/SW-C1, Greater Irbid water network
- EEAS / EU Delegation Jordan notice dated 5 Aug 2026 identifies WAJ as the procuring entity, AFD/KfW/EU as funders, and gives the original bid deadline as 28 Sep 2026 at 12:00 Jordan time. It specifies physical submission.
- AFD/dgMarket record crawled in this pass displays a later publication date of 26 Nov 2026 and a 29 Dec 2026 deadline, but the reproduced original invitation text within that same record still states the earlier 28 Sep 2026 deadline. Its attachments include later-dated files (through 26 Nov), but their contents and any signed extension could not be inspected here.
- This is a material internal deadline conflict, not a confirmed extension. Do not classify as open or use 29 Dec as authoritative until the later official addendum/notice is retrieved and checked.
- Original EU notice: https://www.eeas.europa.eu/delegations/jordan/invitation-bids_en
- AFD/dgMarket record: https://afd.dgmarket.com/tender/112563388
- Classification: conflicting deadline evidence; original 28 Sep deadline established; possible later amendment unresolved.

### Yarmouk page data-quality observation
- The same official table snapshot contains other rows with dates that appear chronologically inconsistent with their listed start dates (for example C-T-G-2026-189 shows a December 2026 start but February 2026 sale/deposit dates). Preserve raw source fields and flag for manual review; do not silently normalize dates or infer a correction.
- No source activated, merged or deployed.


## 2026-12-20 — Jordan-wide source checks: JONEPS, UNDP and WAJ notices

### JONEPS official discovery endpoints
- Search results confirm the public JONEPS tender-invitation list exposes filters for tender number, tender title, buyer, requesting entity, funding source, status, tender stage, publication date and bid-submission deadline.
- A separate official JONEPS endpoint lists prequalification invitations. These endpoints are useful as discovery/index sources; each tender still requires its own notice and attachment retrieval, and search-engine snapshots do not establish that a particular tender is currently open.
- Official endpoints: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?searchTendStatusCd=Opened and https://www.joneps.gov.jo/ep/invt/selectListPQAL.do?menuId=EP03000000

### UNDP Jordan — UNDP-JOR-00765
- MENA Water Review currently indexes an UNDP EOI for construction of corrugated galvanized steel rainwater-harvesting tanks, reference UNDP-JOR-00765, with a 23 Dec 2026 deadline and UNGM as the stated source.
- This pass did not retrieve the original UNGM notice or attachments. Keep as a secondary discovery lead only; do not mark confirmed/open until the UNGM original is retrieved and checked.
- Secondary discovery page: https://menawaterreview.com/data/tenders/jordan
- Category: EOI / prequalification-style opportunity; do not mix with an invitation for priced bids.

### WAJ — 72/2026, KfW sludge mono-landfill clusters
- A reproduced WAJ advertisement in Al-Ghad newspaper dated 9 Nov 2026 identifies Tender 72/2026 / KfW Procurement 514007, for prequalification to construct five semi-regional sludge mono-landfill clusters (Al Ekaider, East Amman/Gabawi, Lajoun, Ma'an and Aqaba).
- The reproduced notice states a hard-copy prequalification submission deadline of 16 Dec 2026 at 12:00 Jordan time, and a clarification-question deadline of 3 Dec 2026. As of this research date, the submission deadline has passed.
- Preserve as a prequalification notice, not a construction bid award or active tender. Original WAJ document should still be retrieved for a primary-source record.
- Newspaper reproduction: https://legacy.alghad.com/static/newspaper/2026/2026-11/2026-11-09.pdf#page=13

### WAJ — IFB 49/2026/SW-C1 deadline discrepancy remains unresolved
- Official EEAS notice dated 5 Aug 2026 explicitly states 28 Sep 2026 at 12:00 Jordan time. AFD/dgMarket's later listing displays 29 Dec 2026 but reproduces original invitation text with the 28 Sep deadline.
- No signed WAJ addendum or official re-invitation establishing 29 Dec was retrieved in this pass. Keep status as deadline conflict / possible amendment unresolved; do not surface as confirmed open.
- Official EEAS notice: https://www.eeas.europa.eu/delegations/jordan/invitation-bids_en
- Secondary AFD/dgMarket listing: https://afd.dgmarket.com/tender/112563388

### Operational rule
- JONEPS index, newspaper reproductions and aggregators are discovery aids. Store source provenance, publication timestamp, original document URL, amendments, document-sale cutoff, clarification cutoff, bid deadline and procurement stage as separate fields. Never promote a secondary-only record to verified-open without the official notice/addendum.
- No source activated, merged or deployed.


## 2026-12-20 — JONEPS official live-list snapshot and new Jordan opportunities

### Official JONEPS list snapshot
- Official JONEPS tender-invitation search page was directly retrieved. Its result table provides tender number, title, purchasing entity, procurement type, publication date, bid deadline and lifecycle/status columns. The page snapshot showed 776 results across 78 pages; this is a point-in-time listing, not a complete export.
- Official JONEPS page: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- The public page exposes filters for tender number/title, local/international type, funding source, status, fiscal year, purchasing/requesting entity, publication date, bid deadline and tender stage.
- Search-index snapshot of the official JONEPS list surfaced the following candidate records (each requires opening its official detail page and original attachments before a full record is accepted):
  - 2026005156-00 — “13/2026 تنفيذ قاعة متعددة الاغراض بلدة عين / بلدية رحاب / للمرة الثانية”; buyer New Rehab Municipality; published 9 Dec 2026; bid deadline 30 Dec 2026.
  - 2026005084-00 — dental specialist centre at Al-Tawal Al-Janoubi health centre, Balqa; buyer Ministry of Health; published 9 Dec 2026; deadline 22 Dec 2026.
  - 2026005120-00 — supply, installation, operation and maintenance of medical equipment for the Anesthesia and Intensive Care Department at University of Jordan Hospital; buyer University of Jordan; published 9 Dec 2026; deadline 4 Jan 2027.
  - 2026005146-00 — cardiac electrophysiology/ablation, pacemaker and pediatric interventional catheterization consumables for Prince Hamza Government Hospital; buyer Government Procurement Department; published 9 Dec 2026; deadline 3 Jan 2027.
- The first three deadline fields are transcribed from the official JONEPS search result snapshot. The exact detail pages, notice PDFs and attachments were not inspected in this pass. Treat as official-index leads, not fully validated opportunity dossiers.
- Official JONEPS result snapshot: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do

### Cross-source date warning
- A JONEPS search result snapshot also showed record 2026004623-00 with a displayed deadline of 17/11/2026 despite a 9 Dec 2026 publication date, and status “ملغي” (cancelled). This reinforces the need to preserve raw date fields and lifecycle status separately and flag impossible chronology rather than correcting it automatically.

### Other sources and records
- A current third-party index surfaced Yarmouk Water chemical-supply lead “Supply of Chlorine Dioxide Injectors for Wadi Al-Arab 2 Project and Chemical Materials for Laboratories Directorate”, with a 21 Dec 2026 deadline. It is not yet corroborated by a Yarmouk original notice; keep secondary-only and deadline-imminent.
- The same aggregator surfaced Miyahuna O-T-26-0085-A/2026, maintenance contract for wastewater-treatment-plant equipment, with a 28 Dec 2026 deadline and inquiry cutoff 20 Dec. Original Miyahuna notice and attachments not retrieved; secondary-only.
- Secondary source: https://munaqasatai.com/en/
- No source activated, merged or deployed.


## 2026-12-20 — NEPCO official tender-board audit and JONEPS deadline cross-check

### National Electric Power Company (NEPCO) — official tender board
- NEPCO's official tenders page currently lists the following records and closing dates:
  - 88/2026, General Safety Materials, JONEPS ID 2026005116, closing 28 Dec 2026, document fee JOD 50. The notice explicitly says the procurement is through JONEPS and document payment through eFAWATEERcom.
  - 87/2026, computer consumables (toners), closing 20 Dec 2026, document fee JOD 25. Deadline is today in the 20 Dec snapshot; treat as closing-day, not safely open without portal status/time.
  - 86/2026, transformer-oil testing equipment, closing 31 Jan 2027, document fee JOD 50.
  - 84/2026, engineering/design/supply/installation/commissioning modifications to existing OHTL routes at crossings with the new phosphate railway and Ma'an dry port, closing 13 Jan 2027, document fee JOD 1,080.
  - 83/2026, supply of filters for central air-conditioning and ventilation equipment, JONEPS ID 2026005108, closing 28 Dec 2026, document fee JOD 25.
  - 82/2026, power inverters, JONEPS ID 2026005180, closing 31 Jan 2027, document fee JOD 125.
  - 72/2026, replacement/addition of 132 kV busbar disconnectors at Ishtafina substation, closing 20 Dec 2026, document fee JOD 125; closing-day status requires portal confirmation.
  - 60/2026, design/supply/installation/testing/commissioning of Marka Al-Jadida and Abu Nseir 132/33 kV substations, closing 1 Feb 2027, document fee JOD 5,000.
- NEPCO official list: https://nepco.com.jo/tenders.aspx
- The “Details” page reached from the 88/2026 row resolved to unrelated legacy tender text in this retrieval pass. Treat this as a broken/mismatched detail-page issue; do not attach that detail content to 88/2026. The listing row remains direct official index evidence; original JONEPS record and attachments still need separate verification.
- Status: official index listing confirmed; attachment/BOQ inspection pending; no technical integration or production activation.

### JONEPS cross-check
- Official JONEPS search result snapshot includes:
  - 2026005156-00, New Rehab Municipality, multi-purpose hall in Ain village, published 9 Dec 2026, bid deadline 30 Dec 2026.
  - 2026005084-00, Ministry of Health, dental specialty centre at Al-Tawal Al-Janoubi health centre, published 9 Dec 2026, deadline 22 Dec 2026.
  - 2026005120-00, University of Jordan Hospital, medical equipment for anaesthesia and intensive care, published 9 Dec 2026, deadline 4 Jan 2027.
  - 2026005146-00, Government Procurement Department, cardiac electrophysiology/ablation, pacemaker and paediatric interventional catheterisation consumables for Prince Hamza Hospital, published 9 Dec 2026, deadline 3 Jan 2027.
- Official JONEPS list: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- A separate JONEPS result snapshot shows 2026004728-02 (file-store maintenance at Companies Control Department/Zarqa) deadline 21 Dec 2026; and 2026004572-02 (Oracle database technical-support renewal) deadline 23 Dec 2026. Both require official detail/attachments before full validation.
- Preserve all listing deadlines as raw source fields; inspect amendments and current portal status before promoting records to verified-open.
- No source activated, merged or deployed.


## 2026-12-20 — Primary-document verification: NEPCO 88/2026 and Arab Potash official tender board

### NEPCO — 88/2026 General Safety Materials
- Retrieved the original official NEPCO PDF invitation, not merely the tender index.
- The invitation identifies National Electric Power Company, tender 88/2026, and instructs bidders to complete and sign the tender forms and schedules and submit electronically through JONEPS.
- Original PDF states a final submission deadline of Monday 28 Dec 2026 at 14:00 (Jordan time).
- NEPCO official index gives JONEPS reference 2026005116 and document fee JOD 50.
- Primary PDF: https://www.nepco.com.jo/store/DOCS/finance/عطاء%2088-2026%20مواد%20سلامة.pdf
- Official index: https://nepco.com.jo/tenders.aspx
- Status: original invitation inspected; attachment schedules/BOQ not yet parsed; preserve the deadline and submission channel as confirmed, but do not infer item quantities or technical requirements.

### Arab Potash Company — IFB 202603609/NA
- Official Arab Potash tender detail page identifies a two-calendar-year blanket purchase agreement for ready-mixed concrete grades C30 and C40.
- Official page fields: purchase date 9 Dec 2026; closing date 20 Dec 2026; document fee JOD 116; bid bond JOD 6,300; vendor qualifications shown as specialist companies.
- As the current date is 20 Dec and the official page provides no closing time in the extracted content, classify as closing-date-today / exact cutoff time not established. Do not call it open without checking the portal's current status.
- Official detail: https://www.arabpotash.com/En/TendersDetails?PID=2314
- Official active tenders index also shows a forthcoming IFB 202604166/EB, Consultancy Services for Digital Twin Framework & Deployment Enablement Project, purchase date 21 Dec 2026, closing 10 Jan 2027, fee JOD 116 and bid bond JOD 5,500. Because the stated purchase date is tomorrow relative to this snapshot, treat as upcoming official listing and recheck after publication/documents become available.
- Official index: https://arabpotash.com/EN/Modules/Tenders
- Secondary MunaqasatAI record for 202603609/NA shows a conflicting 13 Dec deadline; do not use that date over the company's official detail page.
- No source activated, merged or deployed.


## 2026-12-20 — NEPCO original-document review: tenders 83, 84, 86 and 82/2026

### Tender 83/2026 — central HVAC and ventilation filters
- Retrieved original official NEPCO PDF: https://www.nepco.com.jo/store/DOCS/finance/عطاء%2083-2026فلاتر%20التكييف.pdf
- Original document identifies Tender 2026/83, supply of filters for central air-conditioning and ventilation units, supervised by Civil and Electromechanical Maintenance.
- Original PDF states offers are submitted electronically through JONEPS; bid security is delivered in a sealed envelope to NEPCO's tender secretary at Zahran Street / Sweifieh; clarification requests must be submitted at least five days before closing.
- Official index lists closing 28 Dec 2026 and document price JOD 25; JONEPS reference 2026005108.
- The official PDF was inspected for process instructions, but full BOQ/specification and all addenda were not audited in this pass. Secondary index gives a JOD 370 bid bond and 900 total units; do not elevate these values to primary-confirmed until checked directly against the relevant PDF pages.
- Status: primary invitation inspected; official index deadline confirmed; detailed technical schedule and security amount still need primary page-level verification.

### Tender 84/2026 — OHTL route modifications at phosphate railway crossings and Ma'an dry port
- Retrieved original official NEPCO tender PDF: https://www.nepco.com.jo/store/DOCS/finance/Tender%2084-2026%20.pdf
- Official tender-detail page states document availability announced 25 Nov 2026, non-refundable document fee JOD 1,080, tender security JOD 158,000 as bank guarantee, and submission deadline 13 Jan 2027 at 14:00 Jordan time.
- Original PDF identifies works including modifications to existing 132 kV overhead lines: Sheydia–Disi and Disi–Qweira single circuits; Aqaba Thermal–Qweira and Aqaba Thermal–Aqaba A2 double circuits. Full 277-page specification remains to be audited.
- Official detail: https://www.nepco.com.jo/en/TenderPage.aspx?q=9fvGIowQKT4MVm1SvmlI7LptOwMg8oinmea2hCy6OIVK3qXXk4JYJTyH3hkou1rVOMHQ0jSSSCodRXHsbstqgg%3D%3D&sig=Jy5biomo7AvFtBa7%2FyaWvZMFsJY7c7i3fGzFj6c86Go%3D
- Status: original tender document and official detail inspected; deadline and bond confirmed from official detail; technical requirements need deeper review.

### Tender 86/2026 — transformer-oil testing equipment
- Official NEPCO detail page states document availability announced 30 Nov 2026; document fee JOD 50; tender security JOD 1,500 as bank guarantee; submission deadline 31 Jan 2027 at 14:00 Jordan time.
- Official detail: https://www.nepco.com.jo/en/TenderPage.aspx?q=dPgMqnXTqw%2B7Wo1Y%2FaRVfaVxpO3h15Sjwpi1og6gH5McitUtE7KqigKGtC5fRFlxyCaDIgB%2F00R%2FhD5%2FMm%2FAjg%3D%3D&sig=a3Sg0ySQQgg0KBUwg3EtrelK0UjIf1VdzwNcKq8hGQ%3D
- Official index lists the tender title and closing date; the technical specification/attachment content has not yet been inspected.
- Status: official detail confirmed; attachment review pending.

### Tender 82/2026 — power inverters
- Official NEPCO detail page states document availability announced 13 Dec 2026; document fee JOD 125; tender security JOD 3,300 as bank guarantee; submission deadline 31 Jan 2027 at 14:00 Jordan time.
- Official detail: https://www.nepco.com.jo/en/TenderPage.aspx?q=pHgqYiXeufsib0v4FNekRdwbVjTjj8d2x%2F1Mq4lowSSPkd8fB1IjkFImVh5F1Vtqwaip6jB0gQSowmIKaiW6hA%3D%3D&sig=c9O6%2FLNCspB%2B1F0kQrPifV5WnIwowV5mEejmrcMLkf0
- Technical specification/attachment content has not yet been inspected.
- Status: official detail confirmed; attachment review pending.

### Data-quality and implementation notes
- NEPCO's current index and detail pages are stronger evidence than aggregator summaries. Store exact source URL, date/time/timezone, document price, bond amount/type, submission channel and attachment inspection state independently.
- Do not infer technical scope from a title, or copy security values from aggregators when the official source has not been checked.
- No source activated, merged or deployed.


## 2026-12-20 — Critical deadline discrepancy on NEPCO 84/2026 and new official-index leads

### NEPCO 84/2026 — preserve both original and currently listed deadlines
- The original 277-page invitation PDF, page 30, states submission by 23 Dec 2026 at 14:00 Amman local time.
- NEPCO's current official tender-detail page separately states last submission at 14:00 on 13 Jan 2027 and gives the document fee JOD 1,080 and bank-guarantee security JOD 158,000.
- The current official tender index also displays 13 Jan 2027.
- No signed addendum/extension document was retrieved in this pass. The discrepancy is therefore documented as: original PDF deadline 23 Dec; current official detail/index deadline 13 Jan; extension/addendum evidence pending. Do not discard either value or mark 13 Jan as backed by an inspected signed addendum.
- Original PDF page 30: https://nepco.com.jo/store/DOCS/finance/Tender%2084-2026%20.pdf#page=30
- Current official detail: https://nepco.com.jo/en/TenderPage.aspx?q=vj7Fey3%2FTncz19VKcrHa9q%2FXtdtdJy33J%2BA5HFDlFuoitp%2B%2FbP2WdK00CTWgitdXcCv%2B7yFoCvKBeHjVVLuDsQ%3D%3D&sig=HOx9lyLNKQbjZFXbM7dUQ8DpuH4DI4MqTIuQWFqe8yA%3D
- Classification: official current listing says 13 Jan; original invitation says 23 Dec; formal extension document not yet inspected.

### JONEPS official index — additional current and upcoming leads
- Official JONEPS list snapshot includes:
  - 2026005156-00 — New Rehab Municipality, multi-purpose hall in Ain village; publication 9 Dec 2026; deadline 30 Dec 2026.
  - 2026005084-00 — Ministry of Health, dental specialty centre at Al-Tawal Al-Janoubi health centre; publication 9 Dec 2026; deadline 22 Dec 2026.
  - 2026005120-00 — University of Jordan Hospital, medical equipment for anaesthesia and intensive care; publication 9 Dec 2026; deadline 4 Jan 2027.
  - 2026005146-00 — Government Procurement Department, cardiac electrophysiology/ablation, pacemaker and paediatric interventional catheterisation consumables; deadline 3 Jan 2027.
- JONEPS official list also displays expired/cancelled records and date anomalies. Example: 2026004623-00 has publication date 9 Dec 2026, deadline 17 Nov 2026 and status cancelled. Keep lifecycle/status and raw dates separate.
- Official list: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=EP03000000&subMenuId=EP03020100&upperMenuId=EP03020000
- Status: official index-level evidence only; detail pages and attachments still need inspection.

### Additional JONEPS / international-financier discovery leads
- Third-party indexes identify possible near-term records:
  - JONEPS 2026005149-00, Greater Jerash Municipality, rainwater drainage lines, culverts/grates and retaining wall; secondary listing deadline 23 Dec 2026 at 12:30 Amman.
  - World Bank project JO-SRSSP-GO-RFQ-005, supply and installation of meeting-room furniture at Ministry of Social Development; secondary index deadline 21 Dec 2026.
  - World Bank project JO-SRSSP-GO-RFQ-006, supply and installation of IT equipment at Ministry of Social Development; secondary index deadline 21 Dec 2026.
  - EBRD / WAJ Shallala wastewater treatment plant rehabilitation and expansion works including O&M; prequalification deadline 12 Jan 2027.
  - TED 877189-2026, General Procurement Department, purchase of equipped ambulances; deadline 16 Feb 2027.
- These are discovery leads only until the buyer/funder original notice and attachments are fetched and checked. Distinguish World Bank RFQs, EBRD prequalification, and TED contract notices from ordinary JONEPS tenders.
- Secondary discovery pages: https://trinta.ai/tenders-open-today/jordan and https://freetender.net/tender/24-2026-jo-2026005149-00
- EBRD project notice details should be checked directly on ECEPP; no original ECEPP attachment inspected in this pass.

### NEPCO closing-day records
- Official NEPCO index snapshot lists tender 72/2026 (132 kV busbar disconnectors at Ishtafina substation) with close date 20 Dec 2026. Because no closing time/current portal status was confirmed, classify as closing-date-today / exact cutoff unknown, not verified-open.
- Official NEPCO list: https://nepco.com.jo/tenders.aspx
- No source activated, merged or deployed.


## 2026-12-20 — Primary-source verification: World Bank-funded MoPIC RFQs and EBRD Shallala PQQ

### MoPIC / World Bank project — JO-SRSSP-GO-RFQ-005 (meeting-room furniture)
- World Bank procurement notice OP00486196, project P512635, is published and identifies procurement method as Request for Quotations.
- Procuring entity: Ministry of Planning and International Cooperation (MoPIC); beneficiary: Ministry of Social Development / Support to Resilient and Sustainable Social Protection Program; financing: World Bank.
- Requirement: supply, installation and furnishing of custom office furniture for a meeting room.
- Official notice deadline: 21 Dec 2026 at 11:00 (notice does not explicitly state timezone in the retrieved page; retain as stated, do not convert).
- Bid submission: signed/stamped sealed envelope delivered to MoPIC, Amman, 3rd Circle, Building 4, 1st Floor, Office 129.
- Bid security: 3% of total bid value, bank guarantee or certified cheque issued by a local Jordanian bank.
- Documents are stated to be free via the MoPIC official download link. Notice lists general conditions, technical specifications/BoQ, special conditions, drawings, pricing schedule, bidder info, World Bank anti-corruption annex, environmental/social requirements and forms.
- Official World Bank notice: https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00486196?lang=en
- Status: primary procurement notice inspected; attachment files themselves not downloaded/parsed in this pass. Deadline is imminent (21 Dec); do not claim still open after cutoff.

### MoPIC / World Bank project — JO-SRSSP-GO-RFQ-006 (meeting-room IT equipment)
- Official MoPIC Arabic tender page identifies Invitation JO-SRSSP-GO-RFQ-006.
- Procuring entity: MoPIC; beneficiary: Ministry of Social Development / Support to Resilient and Sustainable Social Protection Program; financing: World Bank.
- Requirement: supply and installation of IT equipment for a meeting room.
- Official notice deadline: Monday 21 Dec 2026 at 11:00; sealed signed/stamped envelope delivered to MoPIC, Amman, 3rd Circle, Building 4, 1st Floor, Office 129.
- Bid security: 3% of total bid value, bank guarantee or certified cheque from a local Jordanian bank.
- Tender documents are free via official MoPIC download link. Listed attachments include general conditions, technical specifications/special conditions, BoQ, drawings, pricing schedule, bidder information, World Bank anti-corruption annex, environmental/social annex and forms.
- Official MoPIC page: https://www.mop.gov.jo/Ar/TendersDetails/دعوة_مناقصة_رقم_JOSRSSPGORFQ006
- Status: primary notice inspected; attachment files not downloaded/parsed in this pass. Deadline is imminent (21 Dec); do not claim still open after cutoff.

### EBRD / WAJ — Shallala Wastewater Treatment Plant PQQ, ECEPP 45743808
- Official EBRD ECEPP notice identifies Water Authority of Jordan (WAJ) as client and Invitation for Prequalification for design-build rehabilitation and expansion works including operation and maintenance.
- ECEPP project ID 56399; notice ID 45743808; publication 28 Sep 2026; issue 28 Sep 2026 at 15:00; closing 12 Jan 2027 at 10:00 UK time (as displayed by ECEPP search results). Preserve the portal's stated timezone rather than converting silently.
- Contract scope described by ECEPP as design-and-build works for a new treatment train plus rehabilitation/expansion and O&M. EBRD project summary says loan up to USD 55m to Government of Jordan for WAJ beneficiary; do not treat loan amount as contract value.
- Official ECEPP notice: https://ecepp.ebrd.com/delta/viewNotice.html?accessCode=NDE97GG5HH&locale=fr
- Official EBRD project summary: https://www.ebrd.com/home/work-with-us/projects/psd/56399.project-summary-document.html
- A MEED report previously cited a 16 Nov 2026 deadline, conflicting with current ECEPP notice's 12 Jan 2027 deadline. The current ECEPP notice is the authoritative portal record retrieved in this pass, but any formal extension/addendum should still be retained if available.
- Status: official ECEPP notice inspected; prequalification document package and amendments not yet audited.

### NEPCO 84/2026 — deadline conflict remains open
- Original invitation PDF page 30 states 23 Dec 2026 at 14:00 Amman local time.
- Current NEPCO official tender list displays 13 Jan 2027. No signed extension/addendum was retrieved in this pass.
- Preserve both dates and flag deadline conflict; do not describe the 13 Jan date as supported by a signed addendum.
- Original PDF: https://www.nepco.com.jo/store/DOCS/finance/Tender%2084-2026%20.pdf#page=30
- Current official index: https://www.nepco.com.jo/en/Tenders.aspx

### Data model notes
- Separate procuring entity, beneficiary, funder, portal, notice type, procurement method, submission channel, timezone, bid security basis/type, and attachment-verification status.
- Distinguish RFQ from open tender and prequalification; do not merge these into one undifferentiated “tender” category.
- No source activated, merged or deployed.


## 2026-12-20 — JONEPS latest snapshot: additional Jordan leads and status controls

### Official JONEPS page recheck
- Direct search snapshot of the official JONEPS invitation list shows 776 results across 78 pages and current first-page records. The list exposes buyer, tender type, publication date, bid deadline and lifecycle stages (inquiry, deposit, open, preliminary award, final award).
- Official page: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- Reconfirmed index-level records:
  - 2026005156-00 — New Rehab Municipality, multi-purpose hall in Ain village, deadline 30 Dec 2026.
  - 2026005084-00 — Ministry of Health, dental specialist centre at Al-Tawal Al-Janoubi Health Centre, deadline 22 Dec 2026.
  - 2026005120-00 — University of Jordan Hospital, anaesthesia and intensive-care medical equipment, deadline 4 Jan 2027.
  - 2026005146-00 — Government Procurement Department, cardiac electrophysiology/ablation, pacemaker and paediatric interventional catheterisation consumables for Prince Hamza Hospital, deadline 3 Jan 2027.
- Search snapshot also shows several expired records and one cancelled record with a deadline earlier than its publication date (2026004623-00: published 9 Dec 2026, deadline 17 Nov 2026, status cancelled). Keep raw dates and lifecycle state; flag impossible chronology and never normalize silently.

### New JONEPS index-level leads (detail and attachments not yet inspected)
- 2026004818-00 — Ministry of Transport, preparation and equipping of a studio at the Department of Meteorology / South Marka; deadline shown 21 Dec 2026.
- 2026005015-00 — Government Tenders Department, studies/designs and tender documents for a health centre in Al-Hussein district / governorate; deadline shown 21 Dec 2026.
- 2026004817-02 — Aqaba Governorate Public Works Directorate, construction of Shah Bridges in Aqaba Governorate, reference SG/2027/03; deadline shown 21 Dec 2026.
- 2026005105-00 — Ministry of Health, MDA grant-related MDA machines; deadline shown 21 Dec 2026.
- 2026004993-00 — University of Jordan, gas chromatograph / GC system for scientific research at the Faculty of Science; deadline shown 21 Dec 2026.
- 2026004137-02 — University of Jordan, cleaning services for a building at the University Academy; deadline shown 21 Dec 2026.
- 2026004825-00 — University of Jordan Hospital, 2027 packaging materials; deadline shown 21 Dec 2026.
- 2026004859-00 — Government Tenders Department, Central Tender 120/2026 for maintenance/rehabilitation of Desert Road from Union area to Al-Tum customs and fragmented sections; deadline shown 21 Dec 2026.
- 2026004883-00 — Government Tenders Department, Central Tender 121/2026, completion of part of Tiba/Aghwar road; deadline shown 21 Dec 2026.
- 2026005077-00 — Government Tenders Department, Central Tender 130/2026, studies/designs for expansion building of Integrity and Anti-Corruption Commission; deadline shown 21 Dec 2026.
- These are official index snapshot leads only. Given 21 Dec deadlines, exact submission times, current status, and any amendments must be verified from each JONEPS detail record and its documents before marking open.

### World Bank RFQ-005 recheck
- World Bank procurement notice OP00486196 / JO-SRSSP-GO-RFQ-005 still states deadline 21 Dec 2026 at 11:00 and identifies MoPIC as procuring entity, Ministry of Social Development as beneficiary, free tender documents, 3% bid security and sealed-envelope submission at MoPIC.
- Primary notice: https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00486196?lang=en
- Attachments are listed in the notice (technical specifications/BoQ, special conditions, drawings/layouts, pricing schedule and forms) but were not downloaded/parsed in this pass. Deadline imminent; do not show as open after cutoff without a fresh status check.

### Discovery-only leads from third-party indexes
- A UNDP EOI for corrugated galvanized steel rainwater-harvesting tanks, reference UNDP-JOR-00765, is indexed with a 23 Dec 2026 deadline; original UNGM notice still not retrieved.
- UNRWA copier/printer maintenance and spare-parts service is indexed with 21 Dec 2026 deadline; original UNRWA procurement notice not retrieved.
- ILO cooperative finance facility implementing partner is indexed with 21 Dec 2026 deadline; original notice not retrieved.
- UNICEF LITB 9207825 for printers/desktops is indexed with 20 Dec 2026 deadline; original UNICEF notice not retrieved.
- Keep these as third-party discovery leads only; do not promote to verified opportunities without the issuing agency's notice.

### Implementation rules reinforced
- Keep index snapshot time, detail-page fetch time, source document publication date, document sale cutoff, clarification cutoff, bid deadline/timezone, lifecycle status and attachment checks as separate fields.
- 21 Dec 2026 records require a same-day status refresh; the existence of an index row is not enough to establish still-open.
- No source activated, merged or deployed.


## 2026-12-20 — Jordan generation-company ownership and procurement discovery (East Amman / Amman Asia / AES-Nebras)

### Official sector classification
- NEPCO's official sector-structure page identifies East Amman Generating Company, Qatrana Generating Company, Amman Asia Power Company (IPP3), and AES Levant Holding/B.V. Jordan (IPP4) among Jordan's generation-sector companies. This is a sector classification, not proof that any of these companies currently has an open tender. Source: https://www.nepco.com.jo/en/SectorStructure.aspx
- The same NEPCO page describes NEPCO as the state-owned transmission/offtake company; do not conflate NEPCO procurement with procurement by an independent power producer.

### East Amman / AES Jordan / Nebras Power Jordan
- Nebras Power Jordan's official About Us page states that it is a joint venture owned by Qatar Electricity and Water Company, Mitsui & Co., and The AES Corporation, and describes operation of a 693 MW dual-fuel and solar portfolio east of Amman. Source: https://nebras-power.com.jo/en/about-us
- Nebras Power's portfolio page describes Amman East IPP as a 381 MW gas-fired facility, with Nebras Power holding a 23.4% equity stake and AES Corp and Mitsui as other partners; electricity is purchased by NEPCO under a long-term PPA until 2034. Source: https://nebras-power.com/assets/listing/amman-east
- Record legacy name AES Jordan / Amman East as an alias/history field, not as a separate duplicate buyer without evidence. Current company/portfolio naming should be checked against each notice issuer.

### Amman Asia Power Company (IPP3)
- Wärtsilä's project reference identifies Amman Asia Electric Power Company as customer for a 572 MW power plant at Al Manakher, and describes its consortium ownership as KEPCO, Mitsubishi Corporation, and Wärtsilä. Source: https://www.wartsila.com/energy/learn-more/references/ipps/ipp3-power-plant
- Treat this as company/project identity evidence only; no current official procurement notice or tender document was verified in this research pass.

### Qatrana
- NEPCO's sector-structure page confirms Qatrana Generating Company as part of the generation sector. No current official Qatrana tender portal or open notice was verified in this pass. Keep as a source-discovery target, not an active source.

### Procurement classification and status
- NEPCO's current official tender page lists NEPCO tenders including 84/2026 (current listed close date 13 Jan 2027), 83/2026, 82/2026 and others. These belong to NEPCO, not automatically to East Amman/Nebras, Amman Asia, or Qatrana. Source: https://www.nepco.com.jo/en/Tenders.aspx
- This pass verified company identities, ownership/portfolio context, and sector classification only. It did not verify a current open tender issued by East Amman/Nebras, Amman Asia, or Qatrana. No source is activated or integrated by this research note.


## 2026-12-20 — Jordan renewable energy, storage and petroleum procurement checks

### Al-Mujib pumped hydro energy storage PPP — official RFQ
- Issuer / procuring authority: Ministry of Investment / Public-Private Partnership Unit, Hashemite Kingdom of Jordan.
- Official RFQ announcement dated 15 Oct 2026 for Al-Mujib Pumped Hydro Energy Storage Project, 450 MW, adjacent to Al-Mujib Dam; BOOT / PPP model; planned seven hours of full-load storage.
- Process: stage 1 RFQ for shortlisting; stage 2 RFP restricted to shortlisted applicants. Classify as a PPP qualification opportunity, not a conventional goods tender and not a construction contract award.
- Qualification application deadline: 18 Jan 2027 at 12:00 PM Jordan local time.
- RFQ documents requested by email to PHES.PPP@moin.gov.jo; announcement states a non-refundable fee of JOD 1,000 (or USD 1,410 equivalent), with company registration certificate and bank transfer receipt. Preserve this cost prominently; do not imply free documents.
- Official announcement: https://www.pppu.gov.jo/En/NewsDetails/Request_for_Qualification_RFQ_Announcement
- Ministry of Investment mirror: https://www.moin.gov.jo/EN//NewsDetails/Request_for_Qualification_RFQ_Announcement__AlMujib_Pumped_Hydro_Energy_Storage_Project_%E2%80%93_PPP_Project
- The announcement is verified from the official PPPU search result; the page could not be opened in the web reader during this pass. RFQ package/addenda not downloaded or inspected.

### Jordan Petroleum Refinery Company (JPRC / JoPetrol) — official tender portal status
- Official page “Currently Offered Tenders” was opened and explicitly displays “There are no current tenders” at the time of this check.
- Portal: https://www.jopetrol.jo/En/Modules/Tenders
- Supplier portal is separately linked from the company e-services; do not treat supplier registration as a tender notice.
- Company purchasing contact shown on official contact page: Purchasing department, purchasing@jopetrol.com.jo, phone +962 6 4630151 ext. 3206 / 3354. Contact details are for verification only, not a published procurement opportunity.
- Contact page: https://www.jopetrol.jo/En/Pages/Contact_Information
- Historical press coverage of August/September 2026 bids is not evidence of current availability; current official portal takes precedence for present status.

### NEPCO Northern Green Substation — EBRD general procurement notice (pipeline only)
- EBRD ECEPP notice identifies NEPCO as client and the Northern Green Substation project in Jordan; general procurement notice published 12 Feb 2025.
- Scope forecast includes a 400/132/33 kV substation, civil works/switchgear, transformers/reactors, construction supervision and environmental/social support consultancy.
- Financing indicated in notice: USD 28.25m EBRD loan plus USD 6.75m EU NIP grant; estimated project value USD 38m. Keep estimated project value separate from any contract or lot value.
- The notice explicitly says it is for information only and cannot be responded to directly; procurement was to be conducted through ECEPP. This is a pipeline/monitoring record, not an open tender.
- Official ECEPP notice: https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=33129793

### Renewable-energy tender pipeline — not yet a live tender confirmation
- Official Ministry of Energy and Mineral Resources announcement confirms an agreement signed 11 Dec 2025 between NEPCO and Al-Shams Specialized Company for a 100 MW industrial solar project and grid connection works. This is a signed project agreement, not an open procurement notice.
- Official MEMR source: https://www.memr.gov.jo/En/NewsDetails/En2025121101
- A separate EBRD-supported pipeline has been described for 200 MW solar PV, 100 MW wind and 100 MW / four-hour battery storage projects, using two-stage BOO procurement. The available search result is not an official live solicitation; do not classify these as open until MEMR's official REOI/RFQ and deadlines are retrieved.

### Status and ingestion rules
- Current verified open qualification opportunity in this pass: Al-Mujib PHES RFQ (deadline 18 Jan 2027; paid RFQ documents).
- JPRC current tender portal: no current tenders displayed.
- Northern Green Substation: general procurement notice / pipeline only, not directly actionable.
- Al-Shams 100 MW: signed project agreement, not an open tender.
- No renewable developer/company source is activated or integrated by this research note. Continue monitoring MEMR, PPPU, JPRC and ECEPP for original solicitations and addenda.


## 2026-12-20 — Jordan water infrastructure pipeline and procurement validation

### National Water Carrier readiness — official programme pipeline
- Petra reported on 15 Dec 2026 that Jordan launched an infrastructure investment programme exceeding USD 1.5bn covering 26 projects to prepare water networks for National Water Carrier supplies, wastewater collection/treatment and treated-water reuse.
- Drinking-water package estimated at approximately USD 850m, comprising transmission pipelines, reservoirs and pumping stations. Construction expected to begin in 2027 after final designs; this programme announcement is not itself a tender notice.
- National Water Carrier readiness unit under the Ministry of Water and Irrigation is to coordinate implementation with water companies and financing partners.
- Official news agency source: https://petra.gov.jo/dlg/cent/index.php/en/news/jordan-launches-15-billion-plus-investment-program-for-national-water-carrier
- Separate Petra report (26 Nov 2026) says WAJ has an 11-project infrastructure portfolio; designs/tender documents at different completion stages and tendering expected during 2026–2027. Keep this as pipeline intelligence only; do not infer that each package is already advertised.
- Source: https://petra.gov.jo/zabbix/index.php/en/news/jordan-cuts-water-energy-costs-expands-rainwater-harvesting-national-carrier-prep-over-two-years

### Water Authority procurement leads — secondary index only, primary documents pending
- A third-party tender index currently lists the following WAJ/MWI records with 28 Dec 2026 as the displayed closing date: Tender M-60-2026 (Hakama exploratory well 10); FARA-10-2026 (Jordan Valley water systems master plan/investment roadmap); FARA-8-2026 (new deep well at Mukheiba); 30/Supplies/2026 (air compressors); 27/Supplies/2026 (analytical instruments); 26/Supplies/2026 (operation and maintenance of Al-Jafr well water treatment plant); and JO-JVA-064-CS-QCBS (dam-safety archiving/information-management/decision-support consultancy).
- Secondary index page: https://munaqasatai.com/entity/ministry-of-water-irrigation-mwi?flt=all&lang=ar
- These are discovery leads only. Original WAJ/JVA notices, closing-time details, amendments, fees, bid securities and attachment packages have not yet been retrieved. Do not label them primary-verified or active in production. In particular, aggregator display date may reflect document-sale or listing metadata rather than bid closing; verify against original notice.

### National Water Carrier procurement lifecycle distinction
- The National Water Carrier BOT procurement itself is not a new open tender: Petra reported on 11 Jun 2026 that the Meridiam–Suez consortium was the sole consortium to submit a final bid after qualification; later reporting says financial close was reached and implementation is expected to start in early 2027.
- Keep the main carrier concession as awarded/financial-close implementation, and track the separate WAJ network-readiness packages as future/ongoing procurement opportunities.
- Source: https://www.petra.gov.jo/GetSimple/index.php/en/news/water-ministry-meridiam-suez-sole-bidder-for-national-water-carrier-project

### Current JONEPS cross-check — snapshot limitations
- Official JONEPS list page exposes buyer/requesting entity, funding source, status, stage, publication date and bid-deadline filters. Source: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- Snapshot includes 2026005084-00 (Ministry of Health dental specialty centre; deadline shown 22 Dec 2026), 2026005120-00 (University of Jordan Hospital anaesthesia/recovery medical equipment; deadline 4 Jan 2027), 2026005146-00 (cardiac electrophysiology/ablation and related consumables; deadline 3 Jan 2027), and 2026005156-00 (New Rehab Municipality multipurpose hall; deadline 30 Dec 2026).
- Preserve these as list-level records until each detail page and original documents are checked; no inference about open status beyond the portal snapshot.

### Classification / integration status
- New verified official information in this pass is programme/pipeline context, not a new original water-sector solicitation.
- Third-party WAJ listing entries remain unverified leads pending original documents.
- No new source activated, integrated, merged or deployed. Continue prioritizing official WAJ/JVA/Ministry pages and original tender PDFs/addenda.


## 2026-12-20 — WAJ/JVA official portal cross-check and new dam-safety consultant leads

### Critical correction: WAJ portal “currently offered” page is not proof that every listed notice remains open
- Official Ministry of Water and Irrigation tender index currently labels its page “Currently Offered Tenders” and lists legacy records including FARA-10-2026, FARA-8-2026, M-60-2026, 26/27/30 Supplies 2026 and JO-JVA-064-CS-QCBS, with original listing/publication dates in Sep 2026. Source: https://www.mwi.gov.jo/ar/modules/tenders
- The official index's label conflicts with evidence that at least some listed items have already progressed beyond submission: official MWI-hosted PDF for FARA-10-2026 is an announcement of technical bid-opening results and lists three bidders. Source: https://mwi.gov.jo/EBV4.0/Root_Storage/AR/FARA-10-2026.pdf#page=1
- A MWI-hosted FARA-8 document search extract includes an offer-opening date of 16 Sep 2026 and text referring to FARA/6/2026 in its bid-security clause, so the PDF/code metadata needs manual reconciliation; do not rely on the aggregator's 28 Dec 2026 date as a verified extension. Source: https://mwi.gov.jo/EBV4.0/Root_Storage/AR/%D8%AF%D8%B9%D9%88%D8%A9_%D8%B9%D8%B7%D8%A7%D8%A1_%D8%B1%D9%82%D9%85_%28fara-8-2026%29_%D8%AD%D9%81%D8%B1_%D8%A8%D8%A6%D8%B1_%D9%81%D9%8A_%D8%A7%D9%84%D9%85%D8%AE%D9%8A%D8%A8%D8%A9.pdf#page=2
- Secondary MunaqasatAI currently shows 28 Dec 2026 as a closing date for multiple Sep 2026 WAJ/JVA records (M-60-2026, FARA-10-2026, FARA-8-2026, 26/27/30 Supplies, JO-JVA-064-CS-QCBS). These dates conflict with original/official evidence for at least FARA-10 and likely reflect erroneous metadata or stale portal indexing. Treat all such 28 Dec dates as UNVERIFIED, not live deadlines. Secondary source: https://munaqasatai.com/ar/entity/ministry-of-water-irrigation-mwi
- JO-JVA-064-CS-QCBS has secondary evidence of a 19 Oct 2026 EOI deadline; it should be classified closed unless a formal extension is found. Source: https://freetender.net/tender/consultancy-services-for-dam-safety-archiving-information-management-and-decision-support--op00468620

### New JVA dam-safety individual consultant notices — secondary lead records
- JO-JVA-113-CS-INDV / World Bank notice OP00486260: individual Dam Safety Expert / Chair of Panel of Experts for Nukheila and Tlal Al-Dahab dams; published 8 Dec 2026; deadline reported as 11 Jan 2027 at 12:00 Jordan time by secondary notice indexes. Individual consultant selection; not a company tender. Primary MWI-hosted notice/official World Bank record still needs direct retrieval. Secondary sources: https://guncelihale.com/en/notice/op00486260-individual-technical-support-for-jva-dam-safety-expert and https://freetender.net/tender/individual-technical-support-for-jva-dam-safety-expert-op00486260
- JO-JVA-115-CS-INDV / World Bank notice OP00486266: individual Geologist/Geotechnical Expert for Panel of Experts, Nukheila and Tlal Al-Dahab dams; published 8 Dec 2026; deadline reported 25 Jan 2027 at 12:00 Jordan time. Individual consultant selection; not a company tender. The notice text reproduced by Tenqual points to the MWI tenders page and gives the submission address/email; original primary notice remains to be retrieved. Secondary sources: https://tenqual.com/tenders/8b1be52c-60f5-468e-bfa2-de5ce1f8675c/individual-technical-support-for-jva-geotechnical-expert and https://guncelihale.com/en/notice/op00486266-individual-technical-support-for-jva-geotechnical-expert
- A third listing indicates a JVA Hydrologist individual-consultant assignment with 18 Jan 2027 deadline, but no reference number or primary notice has yet been verified. Do not create a tender record until the original notice is located. Source lead: https://guncelihale.com/en/notice/op00486260-individual-technical-support-for-jva-dam-safety-expert

### JVA recent JONEPS leads — detail verification pending
- Secondary JVA index lists recent JONEPS records: 2026004874-01 sediment removal at Al-Wala Dam; 2026004941-01 road paving inside Wadi Al-Arab Dam; 2026004815-01 bridge over King Abdullah Canal at Al-Mashare; 2026004994-00 production water well in Wadi Araba; 2026004763-01 supply/install gabions; 2026004952-00 asphalt inside Al-Kafrayn Dam; 2026004957-00 road over Wadi Shuaib Dam. The dates shown beside these entries appear to be publication/listing dates, not verified closing dates. Source: https://munaqasatai.com/en/entity/jordan-valley-authority-jva
- The same secondary JVA page reports zero currently open notices in its snapshot. Obtain JONEPS official detail pages and original documents before asserting any of these are open.

### Source status
- Official MWI portal page located; individual detail links and attachment packages still need systematic inspection.
- Official FARA-10 bid-opening-results PDF demonstrates that the official index label can be stale/misleading.
- The 28 Dec 2026 dates repeated by the aggregator are explicitly flagged as unverified and must not be ingested as confirmed deadlines.
- New JVA-113 and JVA-115 records are discovery leads only pending direct primary notice verification. No source activated, integrated, merged or deployed.


## 2026-12-20 — Primary-document verification: MEMR solar tender and JVA individual-consultant references

### MEMR Tender 1/م/أشغال/2026 — 500 solar systems for families of martyrs (closed)
- Issuer: Jordan Ministry of Energy and Mineral Resources (MEMR).
- Official re-tender notice dated 22 Oct 2026 for design, supply, installation, commissioning, operation and maintenance of grid-connected solar systems and associated inverters for 500 homes of families of martyrs across Jordan.
- Document fee: JOD 250. Eligibility: Government Tenders Department electromechanical/renewable-energy classification category 1 or 2; or EMRC renewable-energy systems licence category A or B; or specified eligible consortium.
- Document-sale window: 25–29 Oct 2026 at 14:00. Clarification cutoff 1 Nov 2026. Bid deadline 5 Nov 2026 at 12:00. Bank guarantee required, valid 120 days; no bank cheques accepted. This is CLOSED and must not be shown as a current opportunity.
- Original official PDF: https://www.memr.gov.jo/EBV4.0/Root_Storage/AR/EB_Tenders/TN1-M-Works-2026-EA.pdf

### JVA individual consultant notice references reconciled
- JO-JVA-113-CS-INDV / World Bank OP00486260: Dam Safety Expert / Chair of Panel of Experts for Nukheila and Tlal Al-Dahab dams. Official-notice text reproduced by independent notice index states hard-copy and/or email EOI deadline 11 Jan 2027 at 12:00 Jordan time; minimum Master's in Civil/Hydraulic Engineering or related and 20 years relevant experience. Primary notice/TOR is said to be on MWI portal, but a standalone primary notice PDF was not downloaded in this pass. Secondary evidence: https://www.humanitariantenders.org/en/notice/individual-technical-support-for-jva-dam-safety-expert-326f3e8/
- JO-JVA-114-CS-INDV / World Bank OP00486262: Hydrology and Hydraulic Expert for Panel of Experts, deadline 18 Jan 2027; minimum Master's in Hydrology/Hydraulic/Water Resources/Civil Engineering or related; 20 years relevant experience. Secondary notice record: https://www.tenderhive.com/tenders/WB-OP00486262
- JO-JVA-115-CS-INDV / World Bank OP00486266: Geologist / Geotechnical Expert for Panel of Experts, deadline 25 Jan 2027 at 12:00 Jordan time; individual consultant selection. Secondary notice record: https://www.guncelihale.com/en/notice/op00486266-individual-technical-support-for-jva-geotechnical-expert
- Classification: all three are individual consultant expressions of interest, not company tenders. Preserve exact references and do not collapse them into one combined opportunity.

### MWI official tender index freshness warning
- MWI page is labelled “Currently Offered Tenders”, but the accessible English-rendered page shows entries dated Jan/Feb 2026 and a last-modified stamp of 12 Feb 2026; Arabic search indexing separately surfaced Sep/Oct 2026 entries. This demonstrates inconsistent page rendering/index freshness. Do not use the page title or a cached search snippet alone to infer current status; inspect the individual official notice and its date/attachments.
- English-rendered page: https://mwi.gov.jo/AR/Modules/tenders
- Arabic index surfaced in search: https://www.mwi.gov.jo/Ar/Modules/tenders

### Status
- MEMR 500-solar-system tender is documented from original official PDF and marked closed.
- JVA-113/114/115 are separately identified and their deadlines captured, but the original official notice/TOR packages still require direct download and inspection.
- No source activated, integrated, merged or deployed.


## 2026-12-20 — Fresh JONEPS/NEPCO snapshot and official-document deadline corrections

### JONEPS official list snapshot (crawled week of 20 Dec 2026)
- 2026005156-00 — New Rehab Municipality, second invitation for construction of multipurpose hall in Ain village; list deadline 30 Dec 2026. Official list-level record only; inspect detail and attachments before confirming conditions/status.
- 2026005084-00 — Ministry of Health, establishment of dental specialty centre at Al-Tawal Al-Janoubi health centre, Balqa; list deadline 22 Dec 2026. Urgent list-level lead; original detail/attachments still need inspection.
- 2026005120-00 — University of Jordan Hospital, supply/install/operate/maintain anaesthesia and recovery medical equipment; list deadline 4 Jan 2027. List-level lead only.
- 2026005146-00 — Government Procurement Department for Prince Hamza Government Hospital: cardiac electrophysiology/ablation consumables, pacemakers and pediatric interventional catheterization supplies; list deadline 3 Jan 2027. List-level lead only.
- Official JONEPS list: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- JONEPS snapshot also shows 2026005164-00 (Al-Basaliyah Municipality road works) deadline 17 Dec and 2026005147-00 (Hosha Municipality computers) deadline 15 Dec; these are past at the 20 Dec snapshot and must not be surfaced as open.
- A cancelled record 2026004623-00 shows a deadline earlier than publication; preserve raw date and cancellation status rather than “repairing” the data.

### Jordan Valley Authority — Wadi Shu'ayb Dam road tender original PDF (closed)
- Official JONEPS attachment PDF confirms tender 2026/37 for construction and paving of the road over Wadi Shu'ayb Dam body, benefiting Jordan Valley Authority.
- Eligibility: contractors classified by Government Tenders Department in roads construction/maintenance category 4 or 5.
- Document fee JOD 75; last document purchase 29 Nov 2026 at 16:00; clarification deadline 1 Dec 2026 at 16:00; site visit 30 Nov 2026; electronic submission deadline 13 Dec 2026 at 14:30.
- This is CLOSED as of 20 Dec 2026. It is an original-document verification, not a live opportunity.
- Official attachment: https://www.joneps.gov.jo/um/attachment/1dc484d3-dff0-4af0-a8b0-2faf52c22c27/download

### NEPCO official tender list — closing-day status correction
- Official NEPCO current list shows 88/2026 general safety materials, JONEPS 2026005116, close 28 Dec 2026, copy price JOD 50.
- 86/2026 transformer-oil testing equipment, close 31 Jan 2027, copy price JOD 50.
- 84/2026 OHTL route modifications at phosphate railway crossings and Ma'an dry port, current NEPCO list close 13 Jan 2027, copy price JOD 1,080. The earlier original-PDF discrepancy remains unresolved until signed extension/addendum is retrieved; preserve both dates.
- 83/2026 central HVAC/ventilation filters, JONEPS 2026005108, close 28 Dec 2026, copy price JOD 25.
- 82/2026 power inverters, JONEPS 2026005180, close 31 Jan 2027, copy price JOD 125.
- 60/2026 new Marka and Abu Nseir 132/33 kV substations, close 1 Feb 2027, copy price JOD 5,000.
- 87/2026 computer consumables/toners and 72/2026 132 kV busbar disconnectors at Ishtafina show close date 20 Dec 2026; as of this 20 Dec evening snapshot, treat as closing-day / likely closed, not as safely open. Exact cutoff times not verified here.
- Official NEPCO list: https://www.nepco.com.jo/en/Tenders.aspx

### Other JONEPS/municipal lead — not primary-confirmed from tender dossier
- 2026005149-00, Greater Jerash Municipality, rainwater drainage lines/culverts/grates and retaining wall; third-party index reports submission 23 Dec 2026 at 12:30 Amman and clarification cutoff 14 Dec. Official JONEPS detail and attachment still need retrieval. Discovery lead only; do not show as verified deadline until primary document inspected.
- 2026005103-00, Sahab Municipality lighting-line maintenance and floodlight installation at Sahab municipal stadium; third-party index reports 20 Dec 2026 at 10:30 Amman. Closing date has passed by the current 20 Dec evening check; primary attachment not inspected.
- A Jordan Ministry of Public Works/ Balqa directorate re-tender notice in a 15 Dec 2026 official gazette PDF announces tender 2/2027 for secondary/rural/agricultural roads, JONEPS ref 2026-5204-00, available from 16 Dec. The retrieved extract does not include its bid deadline; add as a discovery lead only until the complete official notice is inspected.
- Gazette PDF page: https://96dc09d9641a6c61b3e059656053b51a.r2.cloudflarestorage.com/omamjo-media/assets/9ddb1d96-b584-4a3c-b729-43ed4daf3f09/9ddb1d96-b584-4a3c-b729-43ed4daf3f09.pdf#page=7

### Status / data-quality rules reinforced
- JONEPS list is an official index, but list-level rows are not equivalent to full tender-document verification.
- Preserve original bid deadlines, document-sale cutoffs, clarification deadlines and opening times as separate fields.
- Use explicit status labels: index-only, original notice inspected, attachment package inspected, deadline passed, cancelled, awarded, or conflict pending.
- No source activated, integrated, merged or deployed.


## 2026-12-20 — JONEPS deadline-priority check and new MPWH/GTD records

### Official JONEPS index re-check
- Official JONEPS list page currently exposes 774 results / 78 pages in the retrieved snapshot and shows: 2026005156-00 (New Rehab Municipality, multipurpose hall in Ain village) deadline 30 Dec 2026; 2026005084-00 (Ministry of Health, specialized dental center at Al-Twal Al-Janoubi Health Center) deadline 22 Dec 2026; 2026005120-00 (University of Jordan Hospital anaesthesia/recovery medical equipment) deadline 4 Jan 2027; 2026005146-00 (GPD for Prince Hamza Hospital cardiac electrophysiology/ablation and related consumables) deadline 3 Jan 2027; 2026004729-01 University of Jordan food-service supplies deadline 28 Dec 2026; 2026004728-02 Companies Control Department file-store maintenance deadline 21 Dec 2026.
- Official index: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=EP03000000&noneMn=Y
- These are list-level official records; no full dossier verification in this pass. At 20 Dec 2026 evening, 2026005084 and 2026004728-02 are urgent next-day deadlines. Preserve exact cutoff times as unknown until original notice is inspected.

### Ministry of Health S/2026/88 — dossier metadata from indexed attachment listing
- Ref 2026005084-00; specialized dental center at Al-Twal Al-Janoubi Health Center, Balqa; deadline 22 Dec 2026 per official JONEPS index.
- Secondary dossier page reports booklet fee JOD 50, fixed bid bond JOD 600 valid 90 days, and eligibility as GTD Buildings Construction or Buildings Maintenance category 4 or 5 with active JCCA/tax/social-security status. Original attachment is listed as “وثيقة نهائية 88-signed.pdf”.
- Treat fee/bond/eligibility as secondary extracted fields until the PDF itself is downloaded and parsed; deadline is official index-level only.
- Secondary dossier: https://munaqasatai.com/en/tender/2026005084-00

### GTD Central Tender 127/2026 — asphalt and road works South Region (deadline conflict)
- Ref 2026004955-00; scope described as asphalt mix rehabilitation, road maintenance, traffic safety and water-structure protection works in South Region; procuring authority Government Tenders Department; secondary dossier lists JOD 500 booklet fee, JOD 65,000 bid bond, roads classification grade 1 or 2.
- Conflicting closing dates: one current MunaqasatAI tender dossier says 21 Dec 2026; TenderDaleel indexed feed lists 30 Dec 2026. No original signed notice/extension was inspected in this pass. Preserve both values as a deadline conflict; do not state 30 Dec as a confirmed extension or claim the tender remains open.
- MunaqasatAI dossier: https://munaqasatai.com/en/tender/2026004955-00
- TenderDaleel feed: https://www.tenderdaleel.com/app?active=1&country=JO&lang=en&page=9&sort=deadline_asc&source=joneps

### MPWH / Balqa rural roads — official gazette re-tender
- Tender Sh B/2/2027, JONEPS reference printed in official gazette as 2026-5204-00 (note formatting differs from JONEPS standard padded references); beneficiary: MPWH / Balqa Public Works Directorate.
- Scope: realignment of three rural roads, milling and hot asphalt maintenance of a secondary road, construction/realignment of agricultural roads, road markings and delineators in Balqa.
- Eligibility: Jordanian contractors with valid GTD classification in roads construction/maintenance category 3 or 4.
- The official gazette announcement says documents are available via JONEPS from 16 Dec 2026, but the retrieved notice excerpt does not show a bid deadline. A secondary portal reports a 6 Jan 2027 date; do not treat this as primary-confirmed until the JONEPS dossier is checked.
- Official gazette page: https://96dc09d9641a6c61b3e059656053b51a.r2.cloudflarestorage.com/omamjo-media/assets/9ddb1d96-b584-4a3c-b729-43ed4daf3f09/9ddb1d96-b584-4a3c-b729-43ed4daf3f09.pdf#page=7
- Secondary portal: https://munaqasatai.com/en/portals/mpwh-public-works-housing-jordan-tenders

### MPWH / GTD new index leads (secondary discovery only)
- Secondary MPWH portal lists refs 2026005208-00 (Ma'an general maintenance, second call; displayed 28 Dec 2026), 2026005210-00 (Petra region maintenance, lighting and stormwater drainage; 28 Dec), 2026005214-00 (Al-Dulaylah/American University road reconstruction phase 2; 30 Dec), and 2026004407-01 (governorate road traffic safety; 29 Dec). Primary JONEPS records and attachments not inspected; keep as leads only.
- Secondary MPWH portal: https://munaqasatai.com/en/portals/mpwh-public-works-housing-jordan-tenders

### Classification and action status
- Do not auto-promote a secondary dossier deadline when sources conflict. Store source-specific dates and evidence timestamps; mark conflict_pending.
- Official JONEPS list fields may establish indexed reference/title/deadline, but do not establish detailed bid security, fees, technical scope, cutoff time or addendum history.
- No source activated, integrated, merged or deployed.


## 2026-12-20 — Amendment evidence for GTD 127/2026 and fresh MPWH feed

### GTD Central Tender 127/2026 — material amendment evidence, official confirmation still required
- Ref 2026004955-00, amended notice wording appears in FreeTender as “دعوة معدلة”. Its current detail reports two changes: submission deadline moved from 21 Dec 2026 12:00 Amman to 30 Dec 2026 12:00 Amman; bid opening moved from 21 Dec 13:00 to 30 Dec 13:00. It also reports clarification cutoff 16 Dec 15:30 and publication/update on 2 Dec.
- This is stronger amendment evidence than the older MunaqasatAI and TenderDaleel records that still display 21 Dec, but FreeTender is not the contracting authority. Until the signed JONEPS corrigendum/addendum is inspected, store both deadline versions and set status=amendment_reported_primary_confirmation_pending. Do not state 30 Dec as officially confirmed.
- FreeTender detail: https://freetender.net/tender/tender-jo-2026004955-00
- Older conflicting records: https://munaqasatai.com/en/tender/2026004955-00 and https://www.tenderdaleel.com/tender/18223?lang=en

### MPWH / Directorate of Public Works feed — new secondary leads
- Portal snapshot reports refs 2026004901-02 and 2026004899-02 for purchase of one 11–14-seat minibus each for Ministry headquarters; 2026004898-03 for a similar minibus for permanent technical committees at the National Building Council. Feed displays 20 Dec 2026, which may be publication/index date rather than bid deadline; do not infer a closing date.
- Ref 2026004407-01: traffic safety works in Mafraq governorate, displayed deadline 29 Dec 2026.
- Ref 2026005208-00: second call for general maintenance in Ma'an, displayed 28 Dec 2026.
- Ref 2026005210-00: second call for maintenance, lighting and stormwater drainage in Petra region, displayed 28 Dec 2026.
- Ref 2026005214-00: reconstruction of Al-Dulaylah / American University road, phase 2 and related works, displayed 30 Dec 2026.
- These remain secondary discovery leads until each matching JONEPS record and its original notice/attachments are inspected.
- Portal snapshot: https://munaqasatai.com/ar/portals/mpwh-public-works-housing-jordan-tenders

### JONEPS primary list confirmation — currently indexed records
- Official JONEPS list confirms 2026005084-00 Ministry of Health dental centre deadline 22 Dec 2026; 2026005156-00 New Rehab Municipality multipurpose hall deadline 30 Dec 2026; 2026005120-00 University of Jordan Hospital anaesthesia/recovery equipment deadline 4 Jan 2027; 2026005146-00 Prince Hamza Hospital cardiac electrophysiology/ablation and related supplies deadline 3 Jan 2027; 2026004729-01 University of Jordan food-service supplies deadline 28 Dec 2026; and 2026004728-02 Companies Control Department file-store maintenance deadline 21 Dec 2026.
- Official index: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=EP03000000&noneMn=Y
- These are list-level values only. Fees, guarantees, cutoff times, eligibility and addenda require the actual procurement documents.

### Ministry of Health S/2026/88 — document metadata still not primary-verified
- Secondary dossier lists PDF “وثيقة نهائية 88-signed.pdf” (4,846 KB), scope including specialized dental center fit-out and related electromechanical / dental services, JOD50 booklet fee and JOD600 fixed guarantee valid 90 days; reported GTD building construction or maintenance grade 4/5 eligibility and active JCCA/tax/social-security status.
- Do not ingest fee, bond, classification or technical scope as verified fields until the signed PDF is fetched from the official portal and checked. Keep source provenance secondary.
- Dossier page: https://munaqasatai.com/ar/tender/2026005084-00

### Data-quality rule
- Store original deadline, revised deadline, source, observation time, timezone and amendment evidence as separate immutable events. A portal aggregator's “amended” label is not enough to overwrite the primary record. Promote revised deadline only after a primary signed corrigendum or current official JONEPS dossier confirms it.
- No source activated, integrated, merged or deployed.


## 2026-12-20 — Official JONEPS index refresh and closing-date reconciliation

### Official JONEPS live-list snapshot
- JONEPS official invitation list currently reports 776 records / 78 pages in the captured snapshot. Page 1 shows: 2026005156-00 New Rehab Municipality multipurpose hall, deadline 30/12/2026; 2026005084-00 Ministry of Health dental-specialty-centre works, deadline 22/12/2026; 2026005120-00 University of Jordan Hospital anaesthesia/recovery medical equipment, deadline 04/01/2027; 2026005146-00 GPD supplies for Prince Hamza Hospital cardiac electrophysiology/ablation, pacemakers and pediatric interventional catheterization, deadline 03/01/2027. It also shows closed records 2026005164-00 (17/12/2026), 2026005147-00 (15/12/2026), 2026004658-01 (13/12/2026), and cancelled 2026004623-00.
- Official JONEPS page: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- Important: this page-1 snapshot does not include 2026004955-00; the list's visible 776-result count and pagination are not evidence that every third-party record or amendment is present on page 1. Search by exact reference inside JONEPS before treating a record as currently open.

### Central tender 127/2026 — amended deadline still unresolved at primary-source level
- Reference 2026004955-00. FreeTender shows a “دعوة معدلة” and states submission moved from 21/12/2026 12:00 to 30/12/2026 12:00 Amman, bid opening moved from 21/12/2026 13:00 to 30/12/2026 13:00, and clarification cutoff 16/12/2026 15:30. This supports an amendment report but remains a third-party transcription; the original signed JONEPS corrigendum was not retrieved.
- TenderDaleel and MunaqasatAI still show 21/12/2026, illustrating stale/conflicting feeds. Keep both versions and source timestamps; set amendment_reported_primary_confirmation_pending. Do not silently overwrite the original deadline or assert final status.
- FreeTender: https://freetender.net/tender/tender-jo-2026004955-00
- Conflicting older feeds: https://www.tenderdaleel.com/tender/18223?lang=en and https://munaqasatai.com/en/reports/jordan-tenders-november-2026

### Additional near-term GTD/road procurement leads — secondary only
- 2026005025-00 Central tender 128/2026, part of Rally-Army/Directory Road, displayed deadline 23/12/2026.
- 2026004886-00 Central tender 116/2026, asphalt/road maintenance in Central Region, displayed deadline 23/12/2026.
- 2026004858-00 Central tender 118/2026, asphalt/concrete maintenance and traffic safety on Azraq-Jafr-Ain road, displayed deadline 23/12/2026.
- 2026004859-01 Central tender 120/2026, desert road maintenance/rehabilitation, displayed deadline 27/12/2026.
- 2026004853-00 Central tender 117/2026, asphalt maintenance on main roads in North Region, displayed deadline 28/12/2026.
- These dates and titles come from TenderDaleel's buyer-filtered feed, not yet checked against individual JONEPS original notices. Treat as discovery leads only.
- Feed: https://www.tenderdaleel.com/app?buyer=%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9+%D8%A7%D9%84%D8%B9%D8%B7%D8%A7%D8%A1%D8%A7%D8%AA+%D8%A7%D9%84%D8%AD%D9%83%D9%88%D9%85%D9%8A%D8%A9&country=JO&lang=en

### Other indexed pipeline leads
- 2026005096-00 University of Jordan food-service / manufactured meat needs, displayed 28/12/2026.
- 2026005107-00 German Jordanian University simulation devices and nursing-school nursery lab training requirements, displayed 29/12/2026.
- 2026005121-00 Wadi Araba Municipality street reconstruction/asphalt, displayed 29/12/2026.
- 2026005061-00 Sharah Municipality street opening/paving/asphalt works, displayed 31/12/2026.
- 2026005131-00 Ministry of Health ultrasonic aspirator for Prince Hamza Hospital, displayed 07/01/2027.
- 2026005125-00 and 2026005137-00 dialysis equipment (Yarmouk Hospital and Bashir Hospital respectively), displayed 07/01/2027.
- 2026005139-00 Ministry of Health general observation equipment/Bashir Hospital, displayed 07/01/2027.
- These were discovered through TenderDaleel's secondary active-tender feed; original JONEPS records and attachments still need inspection. Feed snapshot: https://www.tenderdaleel.com/app?active=1&country=JO&lang=en&page=9&sort=deadline_asc&source=joneps

### Platform ingestion rules reaffirmed
- Maintain separate fields for official_index_deadline, aggregator_deadline, amendment_claim, primary_addendum_url, and verification_state. Do not merge aggregator dates into official deadline without the official notice/addendum.
- Preserve status stages (open for inquiry, submission open, preliminary award, final award, cancelled) separately from a generic “active” label; JONEPS exposes these as distinct states.
- No source activated, integrated, merged or deployed.


## 2026-12-20 — Jordan electricity distribution companies: official portal verification

### IDECO — official source verified
- Official tenders page: https://ideco.com.jo/ideconewsite/Tenders?type=1
- The official page labels itself “العطاءات والمناقصات”, says it lists currently available IDECO tenders, and shows 10 results across two pages in the captured snapshot. It instructs bidders to buy the non-refundable tender copy at the company's tender department in Irbid, submit sealed technical and financial offers, include the required bank guarantee/certified cheque, and deliver before 14:00 on the stated closing date.
- Page 1 records:
  - 104/2026 — supply of 36kV, 630A, 3-phase pole-mounted automatic sectionlizer (remote operation); portal closing 13/01/2027.
  - 105/2026 — supply of 33kV:220–230V outdoor voltage transformers; portal closing 13/01/2027.
  - Call-off 94/2026 — low-voltage copper cables; portal closing 30/12/2026.
  - Call-off 90/2026 — low-voltage aluminum cables; portal closing 30/12/2026.
  - 103/2026 — 36kV, 630A overhead-line air-break switch; portal closing 06/01/2027.
  - Call-off 97/2026 — 36kV, 630A, 3-phase pole-mounted automatic circuit reclosers; portal closing 06/01/2027.
- Official detail/download links exposed on the page: https://ideco.com.jo/ideconewsite/Tenders/Details/3764?type=1 ; /3763?type=1 ; /3762?type=1 ; /3761?type=1 ; /3759?type=1 ; /3758?type=1 (full base URL is https://ideco.com.jo/ideconewsite/Tenders/Details/).
- Page 2 should be separately inspected before claiming a complete snapshot. Do not infer attachment contents from “تحميل نسخة عطاء” links until downloaded and parsed.

### EDCO — secondary tender leads only; official primary verification pending
- Secondary listing reports 124/2026 — automation of main distribution stations (supply and installation), publication 08/12/2026, closing 30/12/2026, document cost JOD100. No official EDCO tender notice or original document has yet been inspected; do not promote to verified/open in the platform.
- Secondary listing also reports 123/2026 — supply of annular cutters, closing 13/01/2027, document cost JOD250. Primary confirmation pending.
- Secondary listing reports 119/2026 overhead networks/trench excavations/underground MV/LV cables in Al-Thaniyah and Al-Qasr, Karak, closing 16/12/2026 (past as of 20/12/2026); retain as historical lead only.
- EDCO coverage/ownership background: KEC page states EDCO serves southern/eastern areas and Jordan Valley; it also says EDCO took over 55.4% of IDECO shares in 2009. This is organizational context, not tender evidence.

### JEPCO — official portal discovery, current notice evidence not yet confirmed
- A secondary buyer page points to JEPCO's corporate tenders portal and reports two notices with 30/12/2026 dates, but it does not expose a reliable original tender reference/document in the accessible excerpt. Do not treat these as verified opportunities until the JEPCO official portal is inspected directly.
- Official contact lead shown by the secondary page: tenders@jepco.com.jo; verify on JEPCO's own site before operational use.

### Data-quality and product rule
- Keep each distributor distinct (JEPCO central; EDCO south/east; IDECO north) and do not conflate distribution procurement with NEPCO transmission/system procurement or generation-company tenders.
- For IDECO, preserve the portal's own tender number, title, official page URL, published closing date, download/detail URL, and the bidder instructions as separately sourced fields.
- State “official portal listing verified” only for IDECO records above; original PDF terms, fees, guarantees, and full attachment contents remain unverified until downloads are inspected.
- No source activated, integrated, merged or deployed.


### IDECO official portal — page 2 inspected (supplement)
- Official page 2: https://ideco.com.jo/ideconewsite/Tenders?page=2&sort=latest&status=all&type=1
- Additional visible entries:
  - RFI 107/2026 — supply, implementation and enablement of a sovereign enterprise AI platform; portal closing 07/01/2027. This is an RFI, not necessarily a purchase tender; classify separately.
  - Two-year call-off 88/2026 — low-voltage aluminum cables; portal closing 23/12/2026.
  - Tender 96/2026 — galvanized steel bolts with nuts and washers, plus shield anchor studs; portal closing 23/12/2026.
  - Tender 110/2026 — supply, implementation and operation of an integrated Governance, Risk and Compliance (GRC) platform; portal closing 23/12/2026.
- The page reports “10 results” while only four records are rendered in the accessible page-2 text. Do not claim the ten records were all individually inspected.
- Detail page inspected for Call-off 94/2026: https://ideco.com.jo/ideconewsite/Tenders/Details/3762?type=1 . It confirms reference/title, status “open”, and closing date 30/12/2026, but requires supplier registration and a verification code to retrieve the tender file. Therefore PDF specifications, fees and guarantees remain uninspected.
- Official portal general bidder notice states deadline submission before 14:00, physical sealed technical and financial envelopes, purchase of non-refundable tender copy, valid commercial registration, and bank guarantee/certified cheque as specified in the tender copy.


## 2026-12-20 — JEPCO and EDCO distributor procurement follow-up

### JEPCO — buyer portal leads found; official notice details not yet verified
- Secondary buyer profile identifies JEPCO's corporate “Current Tenders & Electronic Specifications” portal and reports two records with 30/12/2026 dates:
  - aggregator ID JEPCO-2026-35206 — portal notice / current tenders and electronic specifications page; no specific tender number/title verified.
  - aggregator ID JEPCO-2026-36347 — “Executive Senior Management Corporate Supplies and Support Requirements”; no original notice or tender dossier inspected.
- The same profile lists contact lead tenders@jepco.com.jo and Mecca Street, Amman; verify contact details against JEPCO's own site before operational use.
- Do not ingest either as a confirmed tender. These may include portal notices or broad corporate headings, not necessarily individual procurement notices.
- Secondary references: https://munaqasatai.com/ar/entity/jepco-jordan-electric-power and https://munaqasatai.com/entity/jepco-jordan-electric-power?flt=all&lang=en

### EDCO — conflicting feeds demonstrate need for source-state reconciliation
- Secondary DGMarket notice for 124/2026 says automation of main distribution stations (supply and installation), publication 08/12/2026, deadline 30/12/2026, document cost JOD100, buyer EDCO. Treat as a lead only until official EDCO/JONEPS original dossier is inspected.
- Another secondary platform's detailed page for a similarly titled automation notice reports reference 124/2026 but deadline 06/12/2026 and stage “technical and financial evaluation”, which conflicts with the 30/12 record. It may be a separate record, an amendment issue, or a bad aggregator mapping; do not combine these records or assume 30/12 is valid.
- EDCO buyer profile currently says “Open Now 0” on one snapshot, while another language version shows one open notice; it indexes multiple historic notices. This is a status conflict, not evidence of a confirmed open opportunity.
- Additional EDCO secondary leads:
  - 123/2026 — annular cutters, secondary deadline 13/01/2027; primary source pending.
  - 119/2026 — overhead network / trench excavation / underground MV/LV cables at Al-Thaniyah and Al-Qasr, secondary deadline 16/12/2026 (past on snapshot date).
- References: https://www.hr.dgmarketbd.com/Notice/118938503 ; https://munaqasatai.com/tender/EDCO-2026-6E998C5?lang=ar ; https://munaqasatai.com/entity/edco-electricity-distribution?lang=en ; https://munaqasatai.com/entity/edco-electricity-distribution

### Official NEPCO cross-check — transmission company, not a distributor
- NEPCO's own current tender page still lists 84/2026 with closing date 13/01/2027 and price JOD1080; however its original 277-page invitation PDF page 30 states 23/12/2026 at 14:00 Amman. The current page and original invitation conflict; no signed extension/addendum was retrieved in this check. Preserve both values and flag primary-document conflict.
- Official list: https://nepco.com.jo/en/Tenders.aspx
- Original invitation PDF: https://nepco.com.jo/store/DOCS/finance/Tender%2084-2026%20.pdf#page=30
- NEPCO is a transmission/system procurement entity and must remain separate from JEPCO, EDCO and IDECO distribution-company records.

### Platform decision
- Current evidence is sufficient to register JEPCO and EDCO as monitored buyer/source candidates, but not to mark their listed opportunities as officially verified or active.
- For any date conflict, store each source's raw deadline and observed timestamp; do not overwrite official dates without a signed amendment or official portal detail.
- No source activated, integrated, merged or deployed.


## 2026-12-20 — Fresh distributor and NEPCO status check

### JEPCO — still not primary-verified
- Current secondary buyer profile reports two JEPCO entries both dated 30/12/2026:
  - JEPCO-2026-35206 is a generic “Current Tenders & Electronic Specifications Portal” notice, not a distinct procurement title/reference.
  - JEPCO-2026-36347 is “Executive Senior Management Corporate Supplies and Support Requirements”.
- The page links to the official JEPCO buyer portal and lists tenders@jepco.com.jo / +962 6 550 3600, but the original official portal records and tender documents were not independently retrieved in this check. Retain as unverified discovery records only.
- Secondary profile: https://munaqasatai.com/ar/entity/jepco-jordan-electric-power

### EDCO — conflicting status persists
- DGMarket still lists 124/2026, automation of main distribution stations (supply and installation), deadline 30/12/2026, document cost JOD100.
- Another aggregator's record for the same reference/title reports deadline 06/12/2026 and stage “technical and financial evaluation”. This discrepancy is unresolved; neither aggregator record substitutes for the signed EDCO/JONEPS notice.
- EDCO buyer page currently reports one open record 2026-856216 closing 28/12/2026, but accessible excerpt does not expose a reliable original notice number/title. Do not import as a confirmed tender.
- References: https://www.hr.dgmarketbd.com/Notice/118938503 ; https://munaqasatai.com/tender/EDCO-2026-6E998C5?lang=ar ; https://munaqasatai.com/entity/edco-electricity-distribution?flt=all&lang=ar

### IDECO — official page 2 / 4 cross-check
- Search-indexed official page 4 repeats the IDECO portal's standard bidder instructions and renders four page-2 records: RFI 107/2026 (07/01/2027), call-off 88/2026 (23/12/2026), tender 96/2026 (23/12/2026), tender 110/2026 (23/12/2026). Page says 10 results total; accessible rendering exposes only four records on this page. Do not infer remaining rows.
- Official portal: https://ideco.com.jo/ideconewsite/Tenders?page=4&sort=latest&status=all&type=1

### NEPCO 84/2026 — deadline conflict remains live
- Official NEPCO current tender list now displays 13/01/2027 for tender 84/2026.
- The original official 277-page invitation document, clause 17.1 on PDF page 30, explicitly states 23/12/2026 at 14:00 Amman local time and says the employer may extend only by amending the tender documents under clause 8.
- No signed extension/addendum was retrieved in this check. Keep both values, source timestamps and status “official portal vs original dossier conflict”; do not label 13 January as a verified extension.
- Official list: https://nepco.com.jo/en/tenders.aspx
- Original PDF page 30: https://nepco.com.jo/store/DOCS/finance/Tender%2084-2026%20.pdf#page=30

### Ingestion safeguards
- Do not use aggregator's “open” badge as proof of live status.
- A generic buyer-portal notice must not be converted into a tender record without an identifiable procurement reference and original notice.
- A portal list deadline and the invitation's original deadline must remain separate immutable observations until a signed amendment is located.
- No source activated, integrated, merged or deployed.


## 2026-12-20 — Jordan renewable energy and grid investment pipeline refresh

### Four announced competitive investment opportunities — pipeline, not yet four open tenders
- Petra report dated 06/12/2026 and Jordan Times report dated 07/12/2026 quote the Energy and Mineral Resources Minister announcing four upcoming open competitive opportunities:
  - 200 MW solar PV plant.
  - 100 MW wind project.
  - 100 MW battery energy storage system with four-hour duration (400 MWh is a simple capacity-duration calculation, not an official stated capacity unless the source explicitly says so).
  - 450 MW / seven-hour pumped-storage hydropower project.
- The announcement says these will be offered through competitive tenders, but the announcement itself is not an invitation and provides no submission deadlines. Register as pipeline/announced, not as open tenders.
- Petra: https://petra.gov.jo/s40/index.php/en/news/energy-minister-pushes-local-energy-growth-green-hydrogen-in-talks-with-norway
- Jordan Times: https://jordantimes.com/jordantimes/uploads/pdf/2026/12/07/-20261207-1.pdf#page=3

### Al-Mujib 450 MW pumped-storage project — live RFQ, official primary notice
- Ministry of Investment / PPP Unit official RFQ notice dated 15/10/2026 confirms the Al-Mujib 450 MW pumped hydro energy storage project, seven hours at full load, adjacent to Al-Mujib Dam, under BOOT / PPP.
- Qualification application deadline: 18/01/2027 at 12:00 noon Jordan local time.
- RFQ documents require a non-refundable fee JOD1,000 (or USD1,410) by bank transfer and email request to PHES.PPP@moin.gov.jo with applicant/company registration certificate and transfer receipt.
- This is a project-finance / PPP prequalification opportunity for eligible applicants, not an ordinary goods/works tender. Preserve type PPP_RFQ and stage qualification.
- Official notice: https://www.pppu.gov.jo/En/NewsDetails/Request_for_Qualification_RFQ_Announcement

### Ministry of Energy solar procurement — closed notices, not active
- Re-tender 1/م/أشغال/2026: design, supply, installation, operation and maintenance of grid-connected solar systems and inverters for 500 homes of families of martyrs across Jordan, within the licenses of the three distribution companies. Official MEMR PDF dated 22/10/2026 states online document purchase 25–29/10/2026 at 14:00; earlier research verified bid deadline 05/11/2026. Mark closed, not open.
- Official PDF: https://www.memr.gov.jo/EBV4.0/Root_Storage/AR/EB_Tenders/TN1-M-Works-2026-EA.pdf
- 250 kW solar PV project for Jabal Bani Hamida Municipality, Madaba: secondary report states bid deadline 10/12/2026, document purchase 22–26/11/2026 and JOD125 fee / JOD4,000 bid bond. As of 20/12/2026, this is past deadline; original MEMR notice/PDF still needs primary retrieval, so record as secondary historical lead only.
- Secondary report: https://cleantech.media/jordans-ministry-of-energy-tenders-250-kw-solar-power-system-in-madaba/

### NEPCO grid infrastructure — current official list snapshot
- Official NEPCO list currently shows:
  - 60/2026 — design, manufacture, supply, installation, testing and commissioning of new Marka and Abu Nseir 132/33 kV substations; close 01/02/2027; copy price JOD5,000.
  - 88/2026 — general safety materials, JONEPS ref 2026005116; close 28/12/2026; copy price JOD50.
  - 83/2026 — central HVAC/ventilation filters, JONEPS ref 2026005108; close 28/12/2026; copy price JOD25.
  - 86/2026 — transformer-oil testing equipment; close 31/01/2027; copy price JOD50.
  - 82/2026 — power inverters, JONEPS ref 2026005180; close 31/01/2027; copy price JOD125; security JOD3,300 per official detail page.
  - 84/2026 — NEPCO list close 13/01/2027; original invitation clause still says 23/12/2026 14:00. No signed extension retrieved; preserve conflict.
- Official list: https://nepco.jo/en/Tenders.aspx
- Official 82/2026 detail: https://www.nepco.com.jo/en/TenderPage.aspx?q=FOK7eeYTThMjrPvXyQQtkoA9QN9ze2bFRCI4mK%2B3HvGHFq9%2Bp4DnFfsrQCeR77ZzIvP6SRpHWGof2UpiK5fjKg%3D%3D&sig=s0Fl%2FJSd%2FvR0brmKVPs9laBaP4nZBnkfo5ikGgLovrQ%3D
- Treat NEPCO procurement as transmission/grid buyer, separate from distribution utilities and private generation IPPs.

### Ingestion classification
- Announced four-project pipeline: pipeline/announced, not open.
- Al-Mujib: PPP_RFQ/qualification, official and open per notice.
- Solar notices with past deadlines: closed.
- NEPCO list entries: official_portal_listed; inspect original dossier/addenda before marking fully verified.
- No source activated, integrated, merged or deployed.


## 2026-12-20 — Jordan gas infrastructure and IPP8 status correction

### IPP8 — official NEPCO RFQ inspected; prequalification is closed
- Official NEPCO RFQ PDF: https://www.nepco.com.jo/assets/doc/2025Nov_IPP8%20Pre_Qualification%20Document.pdf
- The document is dated November 2025 and invites qualification submissions for an approximately 700 MW CCGT power project in Jordan on a Build-Own-Operate (BOO) basis, with an initial 25-year PPA to NEPCO.
- Official deadline was 22 December 2025 at 14:00 Amman time. Therefore, as of 20 December 2026, this RFQ is closed and must not be described as a current open opportunity.
- Only prequalified sponsors were to be invited to the subsequent RFP stage. No public evidence of an open RFP for unrestricted bidders was confirmed in this check.
- Qualification thresholds are substantial: sponsor net worth at least USD100m over the prior three years and demonstrated large-project development, financing and operating experience. This is not a small-supplier tender.
- Preserve as closed prequalification / restricted follow-on expected, not open.
- NEPCO official PDF source: https://www.nepco.com.jo/assets/doc/2025Nov_IPP8%20Pre_Qualification%20Document.pdf

### Natural gas distribution network — Amman and Zarqa
- Ministry of Energy investment announcement dated 19 November 2026 describes a BOO project to develop natural-gas distribution networks in Amman and Zarqa, estimated investment USD500–600m, with staged implementation over six years.
- The ministry says the project remains in investment structuring and that the tender is expected after the necessary arrangements; the Petra announcement itself does not provide an application deadline or confirm an open RFQ.
- A secondary report dated 27 November 2026 says a prequalification/EOI was issued with a 21 December 2026 deadline and a 1 December inquiry deadline. As the primary EOI document was not retrieved in this check, treat the deadline as a secondary lead requiring primary-document confirmation before alerting users as verified.
- Applicants reportedly need relevant gas-distribution/pipeline infrastructure experience and may apply individually or in consortium; this is a large BOO infrastructure concession, not a routine supply tender.
- Primary investment announcement: https://petra.gov.jo/service/index.php/ar/news/وزارة-الطاقة-تطرح-حزمة-من-الفرص-الاستثمارية-في-قطاع-الطاقة-خلال-مؤتمر-الاستثمار-الأردني-الأوروبي
- Secondary lead only: https://www.jordannews.jo/Section-113/All/Jordan-Opens-Prequalification-for-Natural-Gas-Network-Project-59425

### Risha–Khansari gas pipeline and processing facility
- Ministry of Energy 2025 REOI document describes a roughly 300 km gas pipeline from Risha field to Valve Station 15 at Al-Khansari, plus gas-processing facilities, under a BOOT framework. This older REOI is a prior stage, not proof of a currently open call.
- Ministry of Energy's 19 November 2026 investment announcement provides a more current status: an RFP for the design-build-operate contract was issued to prequalified competitors on 25 October 2026; award is targeted in Q1 2027. This is restricted competition among prequalified bidders, not open to all vendors.
- The same announcement describes a 277 km, 36-inch pipeline, design capacity 1,100 MMSCFD, and a processing plant up to 500 MMSCFD. Keep these as project design figures, not actual current gas throughput.
- Ministry of Energy 2025 REOI PDF: https://memr.gov.jo/EBV4.0/Root_Storage/EN/EB_Tenders/EOI_Risha_14-10-2025.pdf
- Ministry of Energy/Petra investment update: https://petra.gov.jo/service/index.php/ar/news/وزارة-الطاقة-تطرح-حزمة-من-الفرص-الاستثمارية-في-قطاع-الطاقة-خلال-مؤتمر-الاستثمار-الأردني-الأوروبي

### Risha field development — separate from pipeline procurement
- Petra reported on 27 July 2026 that the National Petroleum Company was preparing Risha field development with estimated investment USD550–750m; the report does not announce an open tender or provide a bidder deadline.
- Ministry of Energy confirmed a gas-sale/supply agreement on 6 January 2026 involving NPC, JOTC, NEPCO, Jordan LNG, SEPCO and National Advanced Natural Gas Company. This is an executed sector supply arrangement, not a new tender.
- Classify field development as investment/project pipeline and the gas-sale agreement as signed/operational arrangement, not open procurement.
- Petra report: https://petra.gov.jo/grades/index.php/en/news/npc-signs-agreement-for-central-gas-terminal-advances-al-risha-development-plans
- MEMR agreement announcement: https://www.memr.gov.jo/EN//NewsDetails/2026010601

### Upcoming energy project pipeline — official Ministry of Energy announcement
- 200 MW solar PV BOO project: prequalification expected February 2027.
- 100 MW wind BOO project: prequalification expected March 2028 (not March 2027).
- 100 MW / 400 MWh battery storage BOO project: prequalification expected March 2027.
- Al-Mujib 450 MW / 3,150 MWh pumped-storage project: PPP/BOOT, 30-year proposed operating term; RFQ is already open with deadline 18 January 2027 at 12:00 Jordan time (see the preceding Al-Mujib entry in this research file).
- Hydrogen/ammonia shared infrastructure, estimated USD4.5bn through 2030, is in investment structuring; not an open tender.
- Amman/Zarqa gas distribution network is in investment structuring; tender expected after arrangements.
- Source: Petra / Ministry of Energy announcement, 19 November 2026: https://petra.gov.jo/service/index.php/ar/news/وزارة-الطاقة-تطرح-حزمة-من-الفرص-الاستثمارية-في-قطاع-الطاقة-خلال-مؤتمر-الاستثمار-الأردني-الأوروبي

### Classification and monitoring rules
- Distinguish public RFQ/EOI from restricted RFP invitations to prequalified firms.
- Keep expected future prequalification dates as pipeline milestones, not active tenders.
- Keep signed gas-supply agreements and field-development investment plans separate from procurement notices.
- When a secondary source gives a closing date but the primary EOI is unavailable, show primary-document-unverified and do not promote to verified-open.


## 2026-12-20 — Generation-company portals and NEPCO deadline verification

### NEPCO — 72/2026: Ishtafina 132 kV busbar isolators
- Official NEPCO listing: replace and add 132 kV busbar isolators at Ishtafina substation; tender 72/2026; listing closing date 20 December 2026; document price JOD125.
- Official tender detail page says notice dated 8 October 2026; physical submission deadline 20 December 2026 at 14:00; bid security JOD6,300; purchase/submission at NEPCO procurement department, Zahran Street, Sweifieh.
- As of 20 December 2026, this is a same-day deadline, not a future alert. Current live status after 14:00 was not independently verified.
- Official listing: https://www.nepco.com.jo/Tenders.aspx
- Official detail: https://www.nepco.com.jo/TenderPage.aspx?q=Uq5RvX%2FN%2BhnEBllAO1rfe3FHskZ7c8U66GKDjwE2puujSmZx2TKMH%2FttwU%2Fq0LGIurz2p%2BlhQuqs2AhfXToc8w%3D%3D&sig=1miBmr3AgccbjjgJm8iLWv2HY0uZK%2FJjl4VJAC9dclE%3D

### NEPCO — 87/2026 computer consumables (printer toner)
- Official listing shows closing date 20 December 2026 and document price JOD25. It states bidding is through JONEPS, with bid security delivered at NEPCO premises.
- Detail page was not inspected in this pass; deadline time, security value and any amendments remain unverified. Treat as official listed tender, not a fully inspected dossier.
- Official listing: https://www.nepco.com.jo/Tenders.aspx

### NEPCO — 84/2026 OHTL rerouting for phosphate railway / Ma'an dry port
- Current NEPCO listing displays 13 January 2027 as closing date and JOD1,080 document price.
- Earlier inspection of the original invitation PDF found clause 17.1 stating 23 December 2026 at 14:00. No signed addendum confirming the later date was retrieved in this pass.
- Keep both raw values, flag deadline_conflict, and do not mark extension verified.
- Official listing: https://www.nepco.com.jo/Tenders.aspx
- Original invitation PDF: https://nepco.jo/store/DOCS/finance/Tender%2084-2026%20.pdf#page=30

### NEPCO — current Risha gas-line milestone update
- NEPCO's current official website ticker states that the Prime Minister announced selection of the implementing companies for the Risha gas pipeline project will take place during April 2027.
- This is a newer official milestone than the earlier Q1 2027 award target recorded in the Ministry/Petra announcement. Preserve both with source dates and treat April 2027 as the newer NEPCO/Prime Minister update; do not infer that a new public tender is open.
- NEPCO official site: https://www.nepco.com.jo/Tenders.aspx

### SEPCO — Samra official open-tender page is stale relative to its tender-news register
- Official Open Tenders page currently renders only 71/2026 (PH 3&4 system parts) and 49/2026 (electrical control/monitoring components), both with publication 19 July 2026, purchase deadline 6 August and closing 9 August 2026. Both are closed.
- Official tender-news register shows newer notices including 77/2026 atomizing-air cooler, 76/2026 local maintenance labor, 75/2026 heat/fire detector, 74/2026 VFD, 73/2026 industrial gases, 60/2026 centralized data storage and other notices. The register is not a deadline/status table; its “Tender has been published” wording does not establish that a notice remains open.
- Sampled detail link for 77/2026 returned an inaccessible page in this check. No deadline or current status should be inferred from the news register alone.
- Open Tenders: https://www.sepco.com.jo/en/tenders/1
- Tender News: https://sepco.com.jo/ar/tenders-news
- Supplier registration is a separate official menu workflow; do not treat registration as tender publication.

### CEGCO — advertised tenders portal currently exposes only old records
- Official Advertised Tenders page exposes four entries in its first accessible page, with latest visible record a sale tender dated 22 May 2023; other visible records date 2021. The Arabic view's visible first page shows 2024 and 2023 sale notices. No currently open 2026 procurement was visible on the official advertised-tenders page in this check.
- A secondary aggregator reported a CEGCO sale notice published 28 October 2026 and closed 9 November 2026; this is a historical secondary lead and not a current opportunity.
- Store CEGCO portal as official source but mark its accessible listing freshness as poor; crawl pagination and date filters carefully, and do not infer there are no tenders solely from a stale first page.
- Official page: https://cegco.com.jo/View_Article.aspx?type=1&ID=287&ttype=0&Ic=0&name=Advertised%20Tenders
- Secondary historical lead: https://www.tendersontime.com/tenders-details/invitation-tender-sale-equipment-including-computers-and-machines-photography-and-printers-908cd5a/

### Natural-gas distribution network — notice number and deadline are not fully primary-verified
- Secondary procurement listings identify MEMR notice 22/m/woks/2026, EOI/prequalification for Amman and Zarqa natural-gas distribution network, published 22 November 2026, deadline 21 December 2026. A Jordan News report reproduces project requirements and says the shortlist proceeds to a later technical/financial proposal stage.
- MEMR's official investment-opportunity PDF confirms the project is BOO (design, build, finance, operate and maintain), but it is an investment-opportunity brochure, not the 2026 EOI notice itself.
- A separate secondary listing (EGTenders) shows a later-looking notice for the same broad project with deadline 17 January 2027. It may represent a different phase or an inconsistent repost; no official primary notice was retrieved to reconcile it.
- Therefore keep 21 December 2026 as a secondary-reported EOI deadline, primary_notice_document_not_retrieved; do not treat 17 January as a verified extension or new official deadline.
- Official MEMR investment PDF: https://www.memr.gov.jo/EBV4.0/Root_Storage/AR/EB_Tenders/NGDN2025.pdf
- Secondary 21 December report: https://www.jordannews.jo/Section-113/All/Jordan-Opens-Prequalification-for-Natural-Gas-Network-Project-59425
- Secondary listing with notice number: https://ar.dgmarket.com/tender/118253734
- Conflicting secondary listing: https://www.egtenders.com/tender/1438756/development-of-natural-gas-distribution-network-in-amman-and-zarqa-including-city-gate-stations-and

### Generation-sector source registry update
- NEPCO's official generation-sector structure lists CEGCO, Samra Electric Power Company (SEPCO), East Amman Generating Company, Qatrana Generating Company, Amman Asia Power Company (IPP3), and AES Levant (IPP4). Keep each buyer/operator as a distinct source entity; do not assume all use JONEPS.
- Official structure: https://nepco.com.jo/en/SectorStructure.aspx
- For each company, separately track advertised/open tenders, tender-news/awards, supplier registration, and project-finance/PPP procurement. A stale or empty portal is a source-quality finding, not proof that the company has no procurement activity.


## 2026-12-20 — NEPCO 84/2026 deadline resolved and private IPP procurement-channel review

### NEPCO — 84/2026 deadline conflict resolved by official detail notice
- The earlier discrepancy between the NEPCO listing and the original invitation clause is now resolved: NEPCO's official English tender-detail page explicitly gives the submission deadline as 14:00 on Wednesday 13 January 2027.
- The same official detail notice confirms publication on 25 November 2026, non-refundable document fee JOD1,080, and tender security JOD158,000 in bank-guarantee form.
- The work concerns design, engineering, supply, installation and commissioning of modifications to existing overhead transmission-line routes where they cross the new phosphate railway and Ma'an dry port project.
- Replace the earlier unresolved deadline-conflict status with official_detail_confirms_2027-01-13; retain the original PDF's earlier clause date as source history, not the operative deadline.
- Official detail: https://www.nepco.com.jo/en/TenderPage.aspx?q=JWSZLdEZ%2Bl6VLKpBsDmTq1mvL3JDAiFtLFBM%2Buj52NcMser2cr1qHd2NpCCEJ8Xc2H%2B3PdnMI5TY5qGeg6ncGA%3D%3D&sig=T5hvVRsIosAg8axQGcH8AkZZTaug5yniwtG026xz%2FSE%3D
- Original 277-page invitation: https://www.nepco.com.jo/store/DOCS/finance/Tender%2084-2026%20.pdf

### NEPCO — 83/2026 central HVAC and ventilation filters
- Official listing identifies tender 83/2026, supply of filters for central air-conditioning and ventilation equipment, JONEPS reference 2026005108, close date 28 December 2026, document fee JOD25.
- This is an official listed opportunity with a future date at the 20 December 2026 research cutoff. The detailed JONEPS record and any security/addenda were not independently inspected here.
- Official listing: https://www.nepco.com.jo/en/Tenders.aspx

### NEPCO — 72/2026 Ishtafina substation busbar disconnectors
- Official NEPCO listing gives close date 20 December 2026 and document fee JOD125. Official detail notice states submission by 14:00 on 20 December 2026 and security JOD6,300.
- At the research cutoff, this is a same-day deadline. Do not carry it forward as an upcoming tender; actual post-deadline status was not checked.
- Official listing: https://www.nepco.com.jo/en/Tenders.aspx

### Private generation IPPs — procurement channel findings
- NEPCO's official generation-sector list includes CEGCO, Samra Electric Power Company, East Amman Generating Company, Qatrana Generating Company, Amman Asia Power Company (IPP3), and AES Levant (IPP4). These are separate legal buyer/operator records, not one procurement buyer.
- Nebras Power Jordan's official company site now identifies the Amman East IPP1 (formerly AES Jordan) and IPP4 (formerly AES Levant) under the Nebras Power Jordan umbrella. It describes IPP1 as 400 MW CCGT and IPP4 as 241 MW tri-fuel; it also lists the 51.95 MW AM Solar project. Do not treat historical AES labels as proof that AES is the current procurement contact.
- Nebras official overview: https://nebras-power.com.jo/en/about-us
- Nebras projects: https://nebras-power.com.jo/en/projects
- EBRD's IPP4 project page explicitly directs business opportunities/procurement enquiries to the client company and points users to the EBRD Procurement Portal for selected notices. This supports a company/EBRD-channel model, not an assumed public tender board.
- EBRD IPP4 project: https://www.ebrd.com/home/work-with-us/projects/psd/44284.html
- No public, current supplier-tender portal for East Amman/IPP1, IPP4, Qatrana, or Amman Asia Power was verified in this search. Mark procurement endpoint not_found_in_public_search, not no_tenders.
- Qatrana company background source (Xenel): https://xenelgroup.com/companies/qatrana-electric-power-company-qepc/
- Amman Asia East Generation company reference: https://grc-jordan.org/info_card/amman-asia-east-generation-company/

### Samra / SEPCO — avoid treating news archive as live open list
- Official Samra Tender News search result currently surfaces older archive records (including 6/2023, 3/2023 and 78/2022), while another crawl of the same official site previously surfaced 2026 news items. This inconsistency suggests dynamic rendering, pagination or index freshness problems.
- Keep the official Tender News page as a monitored source, but require direct detail-page retrieval and an explicit current deadline/status before classifying any item as open.
- Official Tender News: https://www.sepco.com.jo/en/tenders-news
- Official Open Tenders: https://www.sepco.com.jo/en/tenders/1

### Source ingestion implications
- For NEPCO, the official tender list plus individual detail page can establish tender dates, document price and security; use the detail page as the primary status record when it is available.
- For private IPPs, create a company procurement contact/source record and monitor company notices plus EBRD/IFC procurement disclosures where relevant. Do not invent supplier registration links or assume a public procurement API exists.
- Preserve crawler observation timestamps and rendered-page freshness; a search-index snapshot and a live page may disagree.


## 2026-12-20 — Jordan water and municipal procurement refresh

### Water Authority of Jordan — Al-Naseem water networks, Tender 44/2026
- Notice: Rehabilitation of Water Supply Networks in Al-Naseem Municipality, Jerash Governorate.
- Employer: Water Authority of Jordan (WAJ); KOICA grant financing up to USD 7,558,653 and WAJ contribution USD 1,452,000; stated project ceiling USD 9,010,653.
- Scope: rehabilitation, upgrading and restructuring of the water distribution network, including supply, installation, testing, commissioning and training.
- Bid submission deadline stated in the invitation: 23 December 2026 at 12:00 Jordan local time.
- Bid-document purchase window ended 30 November 2026; non-refundable fee JOD 700. Site visit was scheduled 1 December 2026; questions deadline 8 December 2026.
- Bid security stated as JOD 160,000.
- Evidence level: full invitation reproduced in Al-Ghad newspaper PDF, not the complete original WAJ bidding dossier. Treat the closing date and conditions as advertised; verify any subsequent addendum directly with WAJ before operational reliance.
- Source: https://legacy.alghad.com/static/newspaper/2026/2026-11/2026-11-23.pdf#page=11
- Official WAJ tender portal referenced by the notice: https://www.mwi.gov.jo/AR/Modules/tenders

### Greater Amman Municipality — Smart traffic monitoring, Tender 1/1/2027
- Official GAM tenders portal lists supply, installation and operation of smart cameras and traffic platform (Traffic Management and Monitoring, Smart Violation).
- Tender number 1/1/2027; portal shows bid bond JOD 150,000 and document fee JOD 800.
- Official portal page states the last date for purchasing tender documents was 7 December 2026. A Jordan Times invitation states proposal submission deadline 1 February 2027 at 12:00 noon Amman time.
- Important: documents displayed on the GAM portal are for inspection only; the portal instructs bidders to obtain the official tender copy from the Tendering Department even if free.
- Evidence level: official GAM listing plus published invitation; full RFP not inspected.
- Official portal: https://www.gamtenders.gov.jo/adlocalentenders.aspx
- International tenders page: https://www.gamtenders.gov.jo/internationaltenders.aspx
- Published invitation: https://jordantimes.com/jordantimes/uploads/pdf/2026/12/03/-20261203-1.pdf#page=4

### New Rehab Municipality — multipurpose hall, JONEPS 2026005156-00
- Official JONEPS listing: Tender 13/2026, construction of a multipurpose hall in Ain locality, New Rehab Municipality, re-tendered for the second time.
- Last bid date shown: 30 December 2026.
- Evidence level: official JONEPS list row only; detail page, BOQ, guarantee and amendments not inspected.
- Official list: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=EP03000000&noneMn=Y

### Miyahuna — water tanker rental for Salt District, O-P-26-332-B/2026
- Secondary aggregator reports a contract to rent tankers for drinking-water distribution under Salt District Water Directorate.
- Reported document-sale window: 15–23 December 2026; inquiry cutoff 20 December; reported bid deadline 27 December 2026.
- Evidence level: secondary lead only. No official Miyahuna/JONEPS tender detail or original document inspected. Do not label verified/open until the official record is retrieved.
- Secondary lead: https://munaqasatai.com/en/tender/MIYAH-2026-37723
- Reported buyer contact: tenders@miyahuna.com.jo — verify independently on official Miyahuna channels before use.

### Jordan Valley Authority — dam-safety expert EOI, JO-JVA-113-CS-INDV
- Secondary listing reproduces a World Bank-funded individual-consultant EOI for a Dam Safety Expert under the Jordan Water Sector Efficiency Project.
- Reported publication date 8 December 2026; deadline 11 January 2027 at 12:00 Jordan time; hard-copy and/or email submission is described.
- Evidence level: secondary reproduction referencing the World Bank Projects & Operations notice; original notice/TOR still needs retrieval. Classify as individual consultancy EOI, not a works tender.
- Lead: https://go.laise.app/tenders/jo/consulting/individual-technical-support-for-jva-dam-safety-expert-b7dfbd2/

### JONEPS municipal monitoring observations
- Official JONEPS list shows 2026005156-00 (New Rehab Municipality multipurpose hall) with deadline 30 December 2026.
- The same official list includes other municipal rows with deadlines already past or cancelled; do not infer open status from the page's generic status controls.
- A third-party municipal portal aggregator reports additional records, including Sahab lighting, Muath Bin Jabal IT, Naour waste containers, and other municipalities; these remain discovery leads until matched to official JONEPS records and original documents.
- Official JONEPS listing: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=EP03000000&subMenuId=EP03020100&upperMenuId=EP03020000
- Secondary discovery page: https://munaqasatai.com/en/portals/municipalities-mola-irbid-zarqa-salt-tenders

### Classification and integration decision
- Keep WAJ 44/2026, GAM 1/1/2027, and JONEPS 2026005156-00 as verified published notices/listings with the evidence limitations above.
- Keep Miyahuna O-P-26-332-B/2026 and JVA JO-JVA-113-CS-INDV as leads pending primary notice/document retrieval.
- Preserve original buyer, issuer, financing source, notice type, reference, source URL, publication date, document-sale cutoff, inquiry deadline, bid deadline and timezone as separate fields.
- No source activated, integrated, merged or deployed. Research documentation only.


## 2026-12-20 — Jordan water-sector and municipal notices: second pass

### Greater Jerash Municipality — stormwater hot spots, JONEPS 2026005149-00
- Secondary index reproduces official JONEPS notice: “إنشاء خطوط وعبارات وجريلات تصريف مياه أمطار وجدار استنادي” (construction of stormwater drainage lines, culverts, grates and a retaining wall).
- Tender reference 2026005149-00; tender no. 24/2026; published 9 December 2026.
- Reported submission deadline 23 December 2026 at 12:30 Amman time; clarification cutoff 14 December 2026 at 14:00; bid validity 90 days.
- Evidence level: secondary mirror of JONEPS notice; official detail page and BOQ/corrigenda not inspected. Do not mark verified at document level.
- Discovery page: https://freetender.net/tender/24-2026-jo-2026005149-00
- Official JONEPS portal: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do

### Yarmouk Water — near-term opportunities (secondary index snapshot)
A third-party water-sector tracker refreshed 19 December 2026 lists the following notices. These are leads pending direct confirmation against Yarmouk Water's official tender portal and original documents:
- C-T-G-2026-176 / C-T-G-2026-50 — supply of chlorine dioxide injectors for Wadi Al Arab 2 and chemicals for laboratory directorate; reported deadline 21 December 2026.
- YWC-FARA-IV-2.3.1/2026 — polyethylene pipes of various sizes; reported deadline 21 December 2026.
- O-T-S-2026-179 — maintenance and treatment of Hakama Well 9; reported deadline 21 December 2026.
- C-T-W-2026-095 — water connection to New Deir Al-Sa'neh School and Jajjin Mixed Basic School, Irbid; reported deadline 23 December 2026.
- O-T-S-2026-192 — withdrawal and lowering of operating wells; reported deadline 23 December 2026.
- C-T-W-2026-083 — replacement water well Wadi Al Arab A10, third re-tender; reported deadline 28 December 2026.
- C-T-W-2026-092 — replacement of three pumps and rehabilitation of Hofa Pump Station; reported deadline 28 December 2026.
- Tracker page: https://menawaterreview.com/data/tenders/jordan

### UNDP — rainwater harvesting tanks EOI, UNDP-JOR-00765
- Secondary tracker identifies an Expression of Interest for construction of corrugated galvanized-steel rainwater-harvesting tanks.
- Reported deadline 23 December 2026; notice source is UNGM.
- Evidence level: discovery lead only; retrieve the UNGM notice and its EOI documents before recording requirements or calling it open.
- Tracker: https://menawaterreview.com/data/tenders/jordan

### Water Authority of Jordan — Amman primary water systems consultancy, 6/SW/2026
- Secondary tracker lists “Provision of Engineering Consultancy Services for the Design of the Water Primary Systems for Amman Governorate”.
- Reported deadline 23 December 2026; notice attributed to WAJ, published 11 November 2026.
- Evidence level: secondary index only; original WAJ notice and TOR not retrieved.
- Tracker: https://menawaterreview.com/data/tenders/jordan

### AFD-funded Irbid water access programme, IFB 49/2026/SW-C1
- Secondary tracker lists “Improved Access to Water, Water Distribution Performance and Related Sewerage Disposal in Irbid Governorate for Host Communities and Syrian Refugees”.
- Reported deadline 29 December 2026; financing attributed to AFD.
- Evidence level: secondary notice attributed to AFD/dgMarket; original invitation, financing agreement and procurement documents not inspected.
- Tracker: https://menawaterreview.com/data/tenders/jordan

### Miyahuna — additional Amman/Balqa network notices
- Secondary records published 16 December 2026 report:
  - O-T-26-0081-A — extension of new home water connections, Amman area 5; reported deadline 29 December 2026.
  - O-T-26-0082-A — extension of new home water connections, Amman area 4; reported deadline 29 December 2026.
  - O-T-26-008? (exact reference not independently visible) — replacement of water lines in Allan Downtown, Balqa; reported deadline 29 December 2026.
- A separate Miyahuna notice O-P-26-332-B/2026 for rental of drinking-water tankers in Salt District is reported with a 27 December 2026 bid deadline; document sale closes 23 December and clarification cutoff was 20 December.
- Evidence level: all secondary aggregator leads; obtain matching Miyahuna/JONEPS official records and original BOQs before treating details as verified.
- Sources: https://www.dgmarket.co.za/Notice/119278837 ; https://hr.dgmarketbd.com/Notice/119278836 ; https://munaqasatai.com/en/tender/MIYAH-2026-37723

### Date/status safeguards
- All dates above are as reported in the cited index snapshots as of 19–20 December 2026. The current date is 20 December 2026; deadlines on 21–23 December are imminent and require immediate primary-source recheck.
- Do not treat a third-party “open” label as proof that a bidder can still purchase documents or submit. Distinguish document-sale deadline, clarification deadline, and bid-submission deadline.
- Do not promote secondary leads to verified notices without the official JONEPS/agency/UNGM/AFD source and any addenda.
- No source activated, integrated, merged or deployed. Research documentation only.


## 2026-12-20 — Primary-source verification: Yarmouk Water live tender register

### Official publication channel and monitoring rule
- Yarmouk Water's official notice dated 21 June 2026 states that it has stopped publishing tender announcements in local newspapers; all tender announcements and related correspondence are to be published on the company's website and the Tenders & Procurement Directorate notice board.
- This supersedes any assumption that newspaper monitoring is sufficient for Yarmouk Water. The official tender register is the primary monitoring endpoint.
- Official notice: https://www.yw.com.jo/News.aspx?ID_Contant=6303
- Official tender register: https://yw.com.jo/Tenders.aspx

### Officially listed: O-T-S-2026-179 — Hakama Well 9 maintenance and treatment
- Official Yarmouk Water tender register displays: document-sale start 8 December 2026; document-sale end 20 December 2026; bid submission deadline 21 December 2026; notice copy fee JOD 25.
- As of 20 December 2026, document sale is at its final stated day; do not describe this as safely accessible to a new bidder without confirming office/online purchase cutoff and any extension.
- Evidence level: official tender-register row verified; linked notice and full technical dossier not inspected.

### Officially listed: C-T-W-2026-092 — Hofa Pump Station
- Scope: replacement of three pumps and rehabilitation of Hofa Pump Station.
- Official register displays document-sale period 6–21 December 2026, bid submission deadline 28 December 2026, notice copy fee JOD 125.
- As of 20 December, document purchase remains within the displayed period, subject to the official purchasing instructions and any updates.
- Evidence level: official tender-register row verified; linked notice and full technical dossier not inspected.

### Official register cross-checks — expired Yarmouk Water notices
- C-T-W-2026-090 — water pipeline extension in Al-Adasiyah / Northern Jordan Valley: official PDF confirms document-sale cutoff 10 December and bid deadline 16 December 2026; closed by 20 December.
- C-T-W-2026-093 — lifting sewer manholes and replacing covers in Mafraq: official register shows bid deadline 16 December; closed.
- C-T-G-2026-168 — critical well spare materials (submersible pumps, motors, cables): official register shows bid deadline 14 December; closed.
- These examples demonstrate that the official register includes expired rows; always use the individual deadline, not presence in the list, to decide current status.
- Official C-T-W-2026-090 notice PDF: https://yw.com.jo/ImageUpload/C-T-W-2026-090%20%281%29.pdf#page=3
- Official register: https://yw.com.jo/Tenders.aspx

### Secondary-only leads retained, not promoted
- C-T-W-2026-095 (water connection to New Deir Al-Sa'neh and Jajjin schools), O-T-S-2026-192 (withdrawal/lowering of operating wells), and YWC-FARA-IV-2.3.1/2026 (PE pipes) appeared in third-party trackers, but were not located in the captured official-register rows during this check. Retain as leads pending official detail retrieval.
- The third-party index also contains conflicting or malformed dates (for example a February 2026 date on a row otherwise labelled 2026); never normalize such dates silently.
- Secondary index: https://menawaterreview.com/data/tenders/jordan

### TenderHub evidence-state update
- Yarmouk Water official register and the June 2026 publication-channel notice qualify as primary-source evidence for listing and monitoring policy.
- Individual technical requirements, bid securities, eligibility, and amendments remain unverified until linked tender notices and complete dossiers are inspected.
- No source activated, integrated, merged or deployed. Research documentation only.


## 2026-12-20 — Official Ministry of Water portal and Miyahuna cross-check

### Ministry of Water and Irrigation — current-list page is stale for operational status
- Official MWI page titled “العطاءات المطروحة حاليا” was checked on 20 December 2026. Its first page still displays entries dated 9–16 September 2026 and a fuel tender dated 25 October 2026, alongside a pagination indicator of 40 pages.
- The label “currently offered” is therefore not sufficient evidence that an individual item remains open. Each notice must be opened and its purchase/submission dates checked; archive page must also be checked for closure/award.
- The same page lists:
  - JO-JVA-064-CS-QCBS — consultancy for Dam Safety Archiving, Information Management and Decision Support System (listing date 16 September 2026).
  - FARA-10-2026 — Engineering Services for the Master Plan for Water Systems in the Jordan Valley Including an Investment Roadmap (listing date 14 September 2026).
  - FARA-8-2026 — drilling a new deep well in Al-Mukhayba (listing date 14 September 2026).
  - WAJ Tender 37-Supplies-2026 — fuel supply (listing date 25 October 2026).
- These are historical list entries until their detailed notice confirms otherwise; do not classify as currently open based on the page heading.
- Official live-list page: https://www.mwi.gov.jo/AR/Modules/tenders
- Official archived-tenders page: https://mwi.gov.jo/Ar/Modules/ArchivedTenders

### WAJ exploratory Hakama well 12 — Tender M/60/2026
- Original official invitation PDF confirms drilling of exploratory water well Hakama 12, Irbid Governorate.
- Eligibility restricted to contractors classified in well-drilling category 1 or 2; tender-document fee JOD 200.
- Document purchase window was 13–16 September 2026; clarification cutoff 17 September; bid submission deadline 28 September 2026 at 12:00 noon.
- Status: closed by 20 December 2026. This illustrates why a current-list page must not override dates in the original invitation.
- Original official PDF: https://mwi.gov.jo/EBV4.0/Root_Storage/AR/حكما.pdf

### Miyahuna — C-T-26-0098-A/2026, new home water connections
- Secondary tender index reports extension of water mains and new household connections across Amman.
- Reported document-sale window: 6–17 December 2026; inquiry cutoff 13 December; bid-submission deadline 22 December 2026; document fee JOD 200.
- As of 20 December, document sale is already closed. Do not present as an accessible opportunity for a new bidder absent a formal extension/reopening.
- Evidence level: secondary listing only; official Miyahuna notice and any addendum not retrieved.
- Secondary record: https://munaqasatai.com/ar/tender/MIYAH-2026-85489

### Miyahuna monitoring note
- Secondary aggregator pages identify additional references (including O-T-26-0081-A and O-T-26-0082-A) but these have not been matched to official Miyahuna tender detail pages or full documents.
- Keep them as leads only; do not infer their exact scope or status from truncated references.
- Official corporate portal to use for subsequent primary-source checks: https://www.miyahuna.com.jo/

### Source-quality and status decision
- Official MWI list and archive are authoritative discovery/monitoring pages, but the first-page snapshot contains old entries; detailed original invitation controls deadline and eligibility.
- M/60/2026 is verified at original-PDF level and closed.
- C-T-26-0098-A/2026 is a secondary lead with a reported closed document-sale window; do not mark fully verified.
- No new Miyahuna/WAJ item in this pass qualifies as a confirmed, safely accessible open opportunity.
- No source activated, integrated, merged or deployed. Research documentation only.


## 2026-12-20 — Government Tenders Department and JONEPS municipal/health snapshot

### JONEPS official list — selected rows and deadline controls
- Official JONEPS listing snapshot exposes 776 results over 78 pages; this is a paginated search result, not a complete verified tender inventory.
- Selected rows visible in the official listing:
  - 2026005156-00 — New Rehab Municipality, Tender 13/2026, construction of a multipurpose hall in Ain locality (second re-tender); listed deadline 30 December 2026.
  - 2026005084-00 — Ministry of Health, works for establishing a specialist dental centre at Al-Tawal Al-Janoubi Health Centre, Balqa; listed deadline 22 December 2026.
  - 2026005120-00 — University of Jordan, supply, installation, operation and maintenance of medical equipment for the Anaesthesia and Recovery Department at University Hospital; listed deadline 4 January 2027.
  - 2026005146-00 — Government Procurement Department, cardiac electrophysiology/ablation consumables, pacemakers and paediatric interventional catheterization supplies for Prince Hamzah Hospital; listed deadline 3 January 2027.
- The same listing contains expired municipal/agency records and a cancelled Al-Husseiniyeh Municipality roads tender (2026004623-00). Presence in the result set does not mean open.
- Evidence level: official JONEPS list rows only; detail pages, BOQs, bid securities and addenda not inspected for the selected records.
- Official list: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do
- Filtered official listing: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=EP03000000&subMenuId=EP03020100&upperMenuId=EP03020000

### Government Tenders Department — Central Tender 123/2026, Wadi Mukhayris
- Official invitation dated 18 November 2026, central tender 123/2026, JONEPS reference 2026004888-00.
- Scope: engineering studies and design for repairs to concrete protection structures and failures along Wadi Mukhayris channel, for the Ministry of Public Works and Housing.
- Eligibility: engineering offices/consultants classified by GTD in roads category Grade 1(A).
- Non-refundable document fee: JOD 125. Document purchase payment cutoff: 3 December 2026 at 23:59; clarification cutoff: 6 December 2026 at 15:30.
- Official PDF specifies electronic bid submission only through JONEPS; physical paper bids are not accepted. Original bid security had to be delivered before bid deadline.
- Official PDF states original bid-security delivery and technical bid opening by 16 December 2026 at 12:00 noon. Closed by 20 December 2026.
- Evidence level: original Government Tenders Department invitation PDF inspected; page 3 confirms electronic-only submission and bid-security delivery instructions.
- Official invitation PDF: https://www.joneps.gov.jo/um/attachment/e4b60867-a4c1-405d-a8e7-bd6c440c683f/download

### Near-term municipal and central tender leads — secondary discovery only
- A third-party JONEPS tracker snapshot lists multiple deadlines on 20–21 December 2026, including Irbid/Jerash/Sahab municipal procurement, central road tenders 120/2026 and 121/2026, and central tenders 130/2026 and 131/2026.
- These records are urgent discovery leads only. Their official JONEPS detail pages and original invitations/addenda must be opened before asserting exact scopes, deadlines, document-sale status or eligibility.
- The tracker itself reports that JONEPS was not readable at its latest crawl, so its “open today” page is not proof of current status.
- Secondary index: https://tenderdaleel.com/app?lang=en&source=joneps
- Separate daily tracker: https://trinta.ai/tenders-open-today/jordan

### Operational safeguards
- Treat JONEPS list rows as primary evidence only for the fields actually displayed (reference, buyer, type, publication date, listed bid deadline and visible status).
- Treat the signed/official tender invitation and amendments as controlling for purchase windows, eligibility, bid securities, submission method, technical scope and revised deadlines.
- Record cancellation status explicitly; never leave cancelled tenders in the open feed.
- No source activated, integrated, merged or deployed. Research documentation only.


## 2026-12-20 — Central road tenders: deadline-conflict and original-document review

### Central Tender 115/2026 — Irbid Ring Road, Phase 1, Part 3
- Official Government Tenders Department invitation PDF identifies JONEPS reference 2026004880-00.
- Scope: construction of Irbid Ring Road from station 14+000 to 19+200, including earthworks, pavement layers, lighting and hydrological protection.
- Eligible bidders: Jordanian road contractors classified Grade 1 in construction and maintenance of roads.
- Non-refundable document fee: JOD 1,140.
- Document-purchase payment cutoff: 30 November 2026 at 23:59; site visit 1 December 2026; clarification cutoff 2 December 2026 at 15:30.
- Status: closed for new document purchase by 20 December; original invitation inspected.
- Official PDF: https://www.joneps.gov.jo/um/attachment/5207c301-62d5-4b9b-ae97-a7015c8a961c/download

### Central Tender 116/2026 — Central Region asphalt maintenance
- JONEPS reference: 2026004886-00.
- Scope in published notice: asphalt maintenance on roads in Central Region, including Al-Areen–Al-Muhammadiyah connection, water-structure protection, rainwater drainage and road-safety works.
- A third-party mirror reports two amendments and a revised bid deadline of 23 December 2026 at 12:00 Amman time, with bid opening at 13:00; it also exposes an earlier original deadline of 21 December 2026 at 12:00.
- The official invitation/corrigendum establishing the revised date was not retrieved in this pass. Therefore record both dates and flag the 23 December date as secondary-reported amendment pending primary confirmation; do not overwrite the original date.
- Secondary detail: https://freetender.net/tender/1162026-jo-2026004886-00

### Central Tender 127/2026 — South Region asphalt maintenance
- JONEPS reference: 2026004955-00.
- Scope: asphalt maintenance in the South Region, water-structure protection, rainwater drainage and road-safety works.
- Third-party mirror reports two amendments and a revised bid deadline of 30 December 2026 at 12:00 Amman time, opening 13:00; it exposes an earlier original deadline of 21 December 2026 at 12:00.
- Official signed corrigendum was not retrieved in this pass. Preserve original and reported revised values separately; revised date remains unconfirmed at primary-document level.
- Secondary detail: https://freetender.net/tender/tender-jo-2026004955-00

### Other central-road references requiring primary retrieval
- 117/2026 — JONEPS 2026004853-00; secondary mirror reports revised bid deadline 28 December 2026 at 12:00 for North Region road/asphalt maintenance.
- 118/2026 — secondary indexes report deadline 23 December 2026 for rehabilitation/maintenance of asphalt mixtures on Azraq–Jafr–Ma'an road; original notice/corrigendum not inspected.
- 120/2026 — JONEPS 2026004859-00; secondary index reports deadline 27 December 2026 for Desert Road maintenance from Al-Ittihad area toward Wadi Al-Yutum customs and sections/back roads; official detail and amendments not inspected.
- 121/2026 — JONEPS 2026004883-00; secondary index lists completion of part of the Tayyiba/Aghwar road; exact deadline and original notice not verified.
- Keep these as leads until each official invitation and amendment is retrieved.

### JONEPS list snapshot — current visible sample
- Official JONEPS first-page snapshot includes 2026005156-00 (New Rehab Municipality multipurpose hall, deadline 30 December), 2026005084-00 (Ministry of Health dental centre, 22 December), 2026005120-00 (University of Jordan Hospital medical equipment, 4 January 2027), and 2026005146-00 (Prince Hamzah Hospital cardiac supplies, 3 January 2027).
- The same page includes already expired entries and a cancelled tender, confirming that status/deadline must be evaluated per record.
- Official list: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do

### Research integrity
- Official invitation PDF inspected for Tender 115/2026 and Tender 123/2026; the latter was documented in the previous section.
- For Tenders 116/2026 and 127/2026, the reported extensions remain secondary-only until official corrigenda are obtained.
- No source activated, integrated, merged or deployed. Research documentation only.


## 2026-12-20 — Recheck of amended central road tender dates (secondary confirmation only)

### Central Tender 116/2026 — JONEPS 2026004886-00
- FreeTender's current mirrored notice labels the record “دعوة معدلة” and reports two amendments.
- Reported revised bid-submission deadline: 23 December 2026 at 12:00 noon Amman time; bid opening 13:00.
- The mirror records the previous deadline as 21 December 2026 at 12:00 noon and revised clarification deadline as 15 December 2026 at 15:30.
- Evidence level: secondary mirror inspected on 20 December; no signed JONEPS corrigendum or original amended invitation independently retrieved. Keep 23 December as secondary-reported revised deadline, not primary-confirmed.

### Central Tender 117/2026 — JONEPS 2026004853-00
- FreeTender's current mirrored notice labels the record “دعوة معدلة” and reports two amendments.
- Reported revised bid-submission deadline: 28 December 2026 at 12:00 noon Amman time; bid opening 13:00.
- Previous deadline reported as 21 December 2026 at 12:00 noon; clarification deadline shown as 15 December 2026 at 15:30.
- Scope summary: asphalt maintenance on main roads in the North Region, road widening on part of Mafraq/Manشية بني حسن route, water-structure protection, rainwater drainage, road safety and lighting.
- Evidence level: secondary mirror inspected; no signed JONEPS corrigendum or original amended invitation independently retrieved. Keep revised date as secondary-reported only.

### Central Tender 127/2026 — JONEPS 2026004955-00
- FreeTender's current mirrored notice labels the record “دعوة معدلة” and reports two amendments.
- Reported revised bid-submission deadline: 30 December 2026 at 12:00 noon Amman time; bid opening 13:00.
- Previous deadline reported as 21 December 2026 at 12:00 noon; clarification deadline shown as 16 December 2026 at 15:30.
- Scope: asphalt rehabilitation/maintenance in the South Region, water-structure protection, rainwater drainage and road safety.
- Evidence level: secondary mirror inspected; no signed JONEPS corrigendum or original amended invitation independently retrieved. Keep revised date as secondary-reported only.

### JONEPS amendment-monitoring rule
- The official JONEPS user manual explains that tender clarification is performed after supplier login and through the tender invitation's clarification area. A public search listing may not expose every amendment or clarification.
- The official tender invitation PDF for a separate GTD notice instructs bidders to monitor JONEPS for appendices. Therefore the platform's authenticated tender record and its attachments/corrigenda remain the controlling source.
- Official JONEPS manual: https://www.joneps.gov.jo/cm/manual/userManual.do?subMenuId=CM10210003&upperMenuId=CM10200001
- Official JONEPS tender-list/search page: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?menuId=0000000000
- Secondary mirrors: https://freetender.net/tender/1162026-jo-2026004886-00 ; https://freetender.net/tender/tender-jo-2026004853-00 ; https://freetender.net/tender/tender-jo-2026004955-00

### Decision for TenderHub data quality
- Store both original and revised deadline values, with separate provenance and confidence.
- Never promote an amended date to “officially confirmed” unless the actual JONEPS amendment/official addendum is captured and linked.
- UI should show a clear “موعد معدل — يحتاج مطابقة مع وثيقة JONEPS” state when only secondary mirrors support the change.
- No source activated, integrated, merged or deployed. Research documentation only.


## 2026-12-20 — Official JONEPS list snapshot: Irbid maintenance buildings and municipal works

### Official JONEPS public list snapshot
- Retrieved the official JONEPS invitation-list page, first page, showing a mixed set of notices published 7–9 December 2026. This is a dated page snapshot, not a complete or continuously current national inventory.
- Official list URL: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?currentPageNo=1&recordCountPerPage=50
- The list displays tender number, title, buying entity, tender type, publication date, last bid-submission date and status indicators. It visibly includes cancelled and already-past-deadline entries; a visible row alone is not enough to declare an opportunity open.

### Irbid maintenance station buildings — A/2027/4
- JONEPS reference: 2026005148-00.
- Official JONEPS list shows: Directorate of Irbid Public Works; works; published 8 December 2026; last submission date 22 December 2026.
- Secondary notice gives further scope: maintenance of maintenance-station buildings in Irbid governorate, including metal fences/gates, floor tiles, wall/paint works, doors/windows and electrical/mechanical works. It reports submission at 13:00 Amman time and clarification cutoff 16 December 15:00.
- Evidence level: tender identity, buyer, category, publication date and listed deadline are visible in official JONEPS list; detailed scope and exact time currently supported by secondary mirror only. Original invitation, BOQ, eligibility, security and amendments not inspected.
- Secondary detail: https://freetender.net/tender/20274-jo-2026005148-00

### Additional official-list leads (not yet individually inspected)
- 2026005149-00 — Greater Jerash Municipality, “hot spots” / tender 24-2026; works; official list deadline 23 December 2026.
- 2026005106-00 — Greater Ma'an Municipality, street opening; works; official list deadline 23 December 2026.
- 2026005156-00 — New Rehab Municipality, tender 13/2026, multipurpose hall in Ain; second re-tender; works; official list deadline 30 December 2026.
- 2026005084-00 — Ministry of Health, specialist dental centre at Al-Tawal Al-Janoubi Health Centre; works; official list deadline 22 December 2026.
- 2026005121-00 — Wadi Araba Municipality street reconstruction/paving/asphalt tender (ش/2026/8); works; official list deadline 29 December 2026.
- 2026004728-02 — Companies Control Department file warehouse maintenance in Zarqa; works; official list deadline 21 December 2026.
- These are official-list leads only; no invitation PDFs/BOQs/corrigenda inspected in this research pass. Verify exact details and current status inside JONEPS before any bidding decision.

### JONEPS access limitation and amendment verification
- Official JONEPS manual states that searching tender invitations through the supplier bidding menu requires login, then users can search and open tender names to view invitation details.
- Therefore public listing rows may expose basic metadata but not all documents, clarifications or amendments. TenderHub should preserve “official list record” as a separate evidence tier from “official invitation/document inspected”.
- Manual: https://www.joneps.gov.jo/cm/manual/userManual.do?subMenuId=CM10210002
- Official list snapshot: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?currentPageNo=1&recordCountPerPage=50

### Central tenders 118, 120 and 121 — no primary document retrieved in this pass
- Searches for official indexed invitation PDFs for 2026004858-00 (118/2026), 2026004859-00 (120/2026) and 2026004883-00 (121/2026) did not surface a verifiable original JONEPS/GTD invitation document in this pass.
- Third-party indexes list these as central road tenders, generally with 21 December 2026 dates; that is not sufficient to confirm current status, amendments or full scope.
- Keep all three as unresolved secondary leads; do not create an “open/confirmed” status from aggregator listings alone.

### Data-quality note: aggregator headline versus embedded original notice
- Some third-party tender pages show a revised headline date while their embedded Arabic “original notice” text still contains the initial deadline. Example: FreeTender's 127/2026 page headlines 30 December 2026 but its reproduced original notice text still states 21 December 2026. The page also says amendments occurred twice.
- This is a direct reason for storing separate original_deadline, reported_revised_deadline, officially_verified_deadline, source URL, retrieval time and evidence tier. Never overwrite the original value with an unverified mirror update.
- Source example: https://freetender.net/tender/tender-jo-2026004955-00

- No source activated, integrated, merged or deployed. Research documentation only.


## 2026-12-20 — Document-level review: Irbid addendum identity conflict; Jerash and Ma'an works

### Irbid maintenance station buildings — JONEPS 2026005148-00
- Official JONEPS public list independently confirms the second/reissued notice identity, buyer Directorate of Irbid Public Works, works category, publication 8 December 2026 and listed deadline 22 December 2026.
- Official list snapshot: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?currentPageNo=1&recordCountPerPage=50
- Secondary notice gives submission time 13:00 Amman, document fee JOD50, bid security JOD1,300, validity 120 days, and contractor classification Buildings Construction or Buildings Maintenance Grade 4 or 5, with JCCA registration and Social Security clearance. These commercial/eligibility terms are not independently confirmed from the current notice's JONEPS original invitation.
- Secondary detail page: https://munaqasatai.com/ar/tender/2026005148-00
- Crucial attachment identity mismatch: the secondary page associates a PDF labelled “Addendum No. 1” with this current record, but the scanned addendum's own page 2 explicitly identifies JONEPS invitation number 2026004630 (not 2026005148-00). The earlier 2026004630-01 listing is a prior/first issue of the same titled works. The scanned addendum contains technical clarifications about fence-post embedment, mesh height/thickness, gate details and cable dimensions; it is signed/stamped by Irbid Public Works.
- PDF inspected (3 pages): https://pdfs.munaqasatai.com/boq/2026005148-00/4.pdf
- Official JONEPS links displayed for the current invitation, BOQ and re-tender invitation could not be opened by the web retrieval tool; the addendum PDF inspected is hosted by a secondary platform. Therefore do NOT attach this addendum as a verified amendment to current JONEPS reference 2026005148-00 until the reference discrepancy is resolved against the supplier portal or buyer.
- The current tender page separately lists the BOQ and second-invitation PDF links, but those documents were not independently inspected in this pass.

### Jerash Municipality — “Hot spots” 24/2026, JONEPS 2026005149-00
- Official JONEPS public list confirms buyer Greater Jerash Municipality, works, publication 9 December 2026 and listed deadline 23 December 2026.
- Secondary page gives exact submission 23 December 12:30 Amman, opening 12:31; clarification cutoff 14 December 14:00; bid validity 90 days; copy fee JOD125; bid security 3% of offer valid 120 days. Treat detailed terms as secondary until matched against the official dossier.
- Scope in secondary Arabic: rainwater drainage lines, culverts/grates and retaining wall. Another secondary record describes works in Wadi al-Souf and nearby municipal areas, including road/culvert/retaining-wall construction and rainwater/sewer network rehabilitation. This expanded scope requires BOQ/drawing verification.
- Secondary page lists official-hosted attachment links for 1994 rural/secondary road specifications, BOQ/additional special conditions, retaining-wall drawings A/B and Wadi al-Souf culvert drawing. JONEPS attachment links were surfaced but inaccessible to this retrieval tool; no PDF contents inspected.
- Official JONEPS list: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?currentPageNo=1&recordCountPerPage=50
- Secondary detail: https://munaqasatai.com/ar/tender/2026005149-00
- Secondary date/time cross-check: https://freetender.net/tender/24-2026-jo-2026005149-00

### Ma'an Greater Municipality — street opening and paving, JONEPS 2026005106-00
- Official JONEPS list confirms buyer Greater Ma'an Municipality, works category, publication 9 December 2026 and listed deadline 23 December 2026.
- Secondary record describes earthworks/opening, grading, base layers, hot asphalt and pipe culverts under plan 9/2026; reported submission 23 December 13:00 Amman, clarification cutoff 17 December 15:00.
- Secondary record reports document fee JOD200, purchase cutoff 14 December, road-contractor classification Grade 3 or 4, bid security 3% valid 120 days, performance security 10% and maintenance security 5%. These terms have not been checked against the original JONEPS invitation.
- Secondary pages: https://munaqasatai.com/ar/tender/2026005106-00 ; https://freetender.net/tender/opening-and-paving-streets-jo-2026005106-00
- No original invitation/BOQ or official corrigendum inspected in this pass.

### Evidence and data handling decisions
- JONEPS public list is primary evidence for basic record identity and listed deadline; it does not establish the full technical or commercial terms.
- Secondary-hosted copies of signed documents may be useful leads, but retain hosting provenance and compare the internal JONEPS invitation number, tender title, re-tender sequence and signature/date before linking them to a specific notice.
- For Irbid, record the addendum as “document found — reference mismatch (2026004630 vs 2026005148-00)”, not as a confirmed amendment to the second issue.
- For Jerash and Ma'an, record “official list verified; technical/commercial dossier not yet inspected”.
- No source activated, integrated, merged or deployed. Research documentation only.


## 2026-12-20 — Ministry of Health and hospital procurement: public-list review

### Official JONEPS records identified
The public JONEPS list snapshot (crawled during this research pass) confirms the following record identities, buyer labels and listed bid deadlines. These are list-level observations only; the detailed invitation PDFs, BOQs and corrigenda were not retrieved for these records in this pass.

- `2026005084-00` — Ministry of Health, works: Tender `S/2026/88`, establishment of a specialized dental centre at Al-Twal Al-Janoubi Health Centre, Balqa. Listed deadline: 22 December 2026. A secondary procurement page describes construction and specialist fit-out, but the primary dossier was not inspected.
- `2026005120-00` — University of Jordan, supplies: supply, installation, commissioning and maintenance of medical equipment for the Anaesthesia and Recovery Department at University of Jordan Hospital. Listed deadline: 4 January 2027. No original technical schedule inspected.
- `2026005146-00` — Government Procurement Department, supplies for Prince Hamzah Government Hospital: cardiac electrophysiology consumables, radiofrequency ablation, pacemakers and paediatric interventional catheterization supplies. Listed deadline: 3 January 2027. Secondary procurement intelligence page confirms the broad scope; official dossier not inspected.
- `2026005139-00` — Ministry of Health, supplies: general monitoring equipment for Al-Bashir Hospitals. Listed deadline: 7 January 2027. Detail/BOQ not inspected.
- `2026005137-00` — Ministry of Health, supplies: haemodialysis equipment for Al-Bashir Hospitals. Listed deadline: 7 January 2027. Detail/BOQ not inspected.
- `2026005131-00` — Ministry of Health, supplies: Ultrasonic Aspirator for Prince Hamzah Government Hospital. Listed deadline: 7 January 2027. Detail/BOQ not inspected.
- `2026005132-00` — Ministry of Health, supplies: intermittent pneumatic compression device. Listed deadline: 21 December 2026. Detail/BOQ not inspected.
- `2026005134-00` — Ministry of Health, supplies: anaesthesia tools and instruments. Official public list shows deadline 21 December 2026. A secondary FreeTender page reports 21 December 2026 at 10:59 Amman, opening 11:00, clarification cutoff 10 December 12:00, document fee JOD75 and bid validity 120 days. These exact terms remain secondary and must not be treated as confirmed without the JONEPS invitation/corrigendum.
- `2026005133` and related medical items were not included unless independently visible in the public list snapshot; do not infer missing records.

### Official source access and workflow implications
- JONEPS public tender list: https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?currentPageNo=1&recordCountPerPage=50
- JONEPS user manual states that searching/viewing full tender-invitation details requires supplier login. This is an access limitation for automated public discovery and should be represented explicitly in TenderHub rather than filled with guessed details: https://www.joneps.gov.jo/cm/manual/userManual.do?subMenuId=CM10210002
- Government Procurement Department's public website says its displayed bids information is previous/archived and directs users to JONEPS for current bid information: https://www.gpd.gov.jo/Default/EN/
- Secondary lead for the Hamzah cardiac supplies record: https://munaqasatai.com/?lang=en&q=Jordan+Atomic+Energy+Commission+%28JAEC%29
- Secondary lead for anaesthesia instruments `2026005134-00`: https://freetender.net/tender/tender-jo-2026005134-00

### TenderHub classification decisions
- Keep JONEPS list fields as primary-source facts: tender ID, buyer, category, publication date and listed deadline.
- Keep all detailed scope, document fee, bid security, eligibility, clarification cutoffs and opening times as “not verified” until the original invitation or signed corrigendum is inspected.
- Distinguish medical equipment, hospital supplies, medicines and building works; `2026005084-00` is a works tender for establishing a dental centre, not a medical-device supply tender.
- Flag `2026005132-00` and `2026005134-00` as near-deadline records based on the public list snapshot; recheck live JONEPS status before presenting them as still open.
- No source activated, integrated, merged or deployed. Research documentation only.


## 2026-12-20 — Jordan health tenders: secondary dossier leads and reference-conflict flags

### Newly surfaced detailed leads (not yet primary-document verified)
- `2026005137-00` — Ministry of Health, Al-Bashir Hospital haemodialysis machines and patient chairs. Secondary procurement pages describe 40 haemodialysis units, 40 specialist patient chairs and 2 chair scales; booklet fee JOD250; bid security 3% valid 180 days; listed deadline 7 January 2027. These detailed terms are secondary summaries; original JONEPS invitation, technical specification and BOQ were not opened and checked in this pass.
- `2026005139-00` — Ministry of Health, Al-Bashir general monitoring equipment. Secondary pages describe 2 emergency defibrillator cases, 1 ultrasound/Doppler probe and 10 multi-parameter patient monitors with accessories; booklet fee JOD75; bid security 3% valid 180 days; listed deadline 7 January 2027. Treat all scope and commercial details as secondary pending primary dossier inspection.
- `2026005131-00` — Ministry of Health, Ultrasonic Aspirator for Prince Hamzah Public Hospital. Secondary index confirms the title and 7 January 2027 deadline; detailed specifications and commercial terms not verified.
- `2026005132-00` — Ministry of Health, intermittent pneumatic compression device. Public list snapshot previously showed 21 December 2026; recheck current JONEPS status immediately because deadline is imminent. No original dossier verified.
- `2026005134-00` — Ministry of Health, procurement of anaesthesia tools and medical masks. Secondary page reports deadline 21 December 2026 and exact timing/fee details, but primary invitation/corrigendum was not inspected. Treat as urgent recheck, not confirmed live availability.
- Reference collision warning: a secondary aggregator also displays `2026005137-01` as a separate pharmaceuticals/lab-consumables notice. Do not merge this suffix record with `2026005137-00`; preserve distinct IDs and verify each on JONEPS.

### Primary-source and policy notes
- An official JONEPS-hosted procurement document explains that the buyer may issue a revised invitation or addendum, that addenda form part of the tender documents, and that deadline extensions should be announced through the portal/advertising channels. This supports a strict TenderHub rule: a secondary deadline change is not authoritative without the buyer's published amendment or updated official record.
- Official JONEPS-hosted reference document: https://www.joneps.gov.jo/um/attachment/3e2d0e05-6bb4-4ff7-a25f-076baac670fd/download#page=38
- Secondary detail pages:
  - https://munaqasatai.com/en/tender/2026005137-00
  - https://munaqasatai.com/en/tender/2026005139-00
  - https://www.tenderdaleel.com/tender/18604
  - https://www.tenderdaleel.com/tender/18603
  - https://freetender.net/tender/tender-jo-2026005137-00
  - https://munaqasatai.com/?lang=en&q=Jordan+Atomic+Energy+Commission+%28JAEC%29

### TenderHub handling
- Keep the official JONEPS reference and deadline as list-level fields only until the original invitation is inspected.
- Label equipment counts, technical scope, document fees, bid security and eligibility from aggregators as secondary/unverified.
- Maintain separate records for `2026005137-00` and `2026005137-01`; never deduplicate on a truncated numeric prefix.
- Flag `2026005132-00` and `2026005134-00` for immediate live-status verification because their list-level deadline is 21 December 2026.
- No source activated, integrated, merged or deployed. Research documentation only.


## 2026-12-20 — Jordan medicines, disinfectants and laboratory consumables: JONEPS list cross-check

### Primary JONEPS public-list records
The JONEPS public tender list snapshot confirms these record IDs, buyers, categories and listed deadlines. Since the research date is 20 December 2026, entries with 13–14 December deadlines are historical/closed by date unless a later official extension or reissue is found.

- `2026004704-02` — Government Procurement Department, supplies: disinfectants (المعقمات). Listed deadline 13 December 2026. Historical/closed by listed date; no current extension confirmed.
- `2026005157-00` — Ministry of Health, medicines: RIVAROXABAN TAB 20 MG. Listed deadline 14 December 2026; historical/closed by listed date.
- `2026005155-00` — Ministry of Health, medicines: FLUOXETINE TABS/CAPS 20 MG. Listed deadline 14 December 2026; historical/closed by listed date.
- `2026005056-02` — Ministry of Health, medicines: DIAZEPAM TABS 5 MG. Listed deadline 14 December 2026; historical/closed by listed date.
- `2026005059-02` — Ministry of Health, medicines: AZATHIOPRINE SODIUM TABS 50 MG. Listed deadline 14 December 2026; historical/closed by listed date.
- `2026005070-02` — Ministry of Health, medicines: CINACALCET TAB 30 MG. Listed deadline 14 December 2026; historical/closed by listed date.
- `2026005145-00` — Ministry of Health, medicines: AMIODARONE INJ 150 MG. Listed deadline 14 December 2026; historical/closed by listed date.
- `2026005093-01` — Ministry of Health, supplies: defibrinated sheep blood. Listed deadline 14 December 2026; historical/closed by listed date.
- `2026003555-10` — Ministry of Health, supplies: plain male latex condom. Listed deadline 14 December 2026; historical/closed by listed date.
- `2026004209-01` — Ministry of Health, supplies: disposable syringe with needle, 10 ml. Listed deadline 14 December 2026; historical/closed by listed date.

### Further leads requiring primary-list confirmation
- `2026005033-00` — Secondary MunaqasatAI listing describes an RFQ for diagnostic reagents and laboratory consumables associated with original tender `2026002374`, with a reported deadline of 23 December 2026. A search of indexed JONEPS results in this pass did not independently surface the exact record. Keep as secondary-only until found on JONEPS and its official RFQ documents are inspected. Secondary page: https://munaqasatai.com/en/tender/2026005033-00
- `2026005179-00` — Secondary listing describes an item related to spinal curvature operations (Ultrasonic knife), reported deadline 21 December 2026. Exact record and deadline were not independently matched to the JONEPS public list in this pass. Secondary page: https://munaqasatai.com/tender/2026005179-00?lang=en
- `2026004266-00` — JONEPS awarded-results snapshot lists blood analysis materials and reagents, Ministry of Health, original listed deadline 26 October 2026. This is historical procurement intelligence, not an open opportunity.
- `2026004061-01` — JONEPS awarded-results snapshot lists glassware and laboratory consumables, Ministry of Health, original listed deadline 26 October 2026. Historical, not open.

### Primary references and classification
- JONEPS public invitation list (primary): https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?currentPageNo=1&recordCountPerPage=50
- JONEPS results/awarded list (primary): https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do?searchTendStatusCd=Final_Awarded
- Government Procurement Department overview: https://www.gpd.gov.jo/Default/EN/
- JONEPS list results show the medicines above as category “أدوية” and laboratory/clinical supplies as “اللوازم”; retain these separate classifications. Do not infer the detailed dosage pack size, manufacturer, shelf life, registration, quantities or delivery terms from item title alone.
- Treat all 13–14 December records as closed by date unless an official JONEPS extension, cancellation/reissue, or revised record is verified. Do not present them as currently open.
- No source activated, integrated, merged or deployed. Research documentation only.


## 2026-12-20 — Jordan clinical reagents and near-deadline medical opportunities: follow-up scan

### Diagnostic reagents RFQ `2026005033-00`
- Secondary FreeTender record gives deadline 23 December 2026 at 10:59 Amman and opening at 11:00; clarification cutoff 3 December; bid validity 180 days. It explicitly says bids go through JONEPS and that its own page is not the submission channel.
- Secondary MunaqasatAI record describes diagnostic reagents/laboratory consumables under original tender `2026002374`, JFDA registration/authorized-agent eligibility, free booklet and no bid bond. Treat these details as secondary until matched to the official attachments.
- Official primary invitation and listed attachments were not opened in this pass; exact line items, quantities, expiry rules and registration documents remain unverified.
- Secondary sources: https://freetender.net/tender/2026002374-jo-2026005033-00 ; https://munaqasatai.com/en/tender/2026005033-00

### Other medical leads from secondary category index
All entries below are discovery leads only; they have not been independently matched to official JONEPS records or original documents in this pass. Deadlines are reported by the aggregator as 20–21 December 2026 and must be treated as urgent status checks, not verified open opportunities:
- `2026004478-03` — free 64-slice CT scanner offered against a five-year comprehensive maintenance service contract for Zarqa Government Hospital, GPD; listed 20 December.
- `2026005022-00` — CBC analyser for a University of Jordan scientific research project; listed 20 December.
- `2026004893-03` — replacement of HEPA filters at New Zarqa Government Hospital; listed 21 December.
- `2026004819-03` — paediatric video rhino-laryngoscope system for Al-Bashir Hospitals; listed 21 December.
- `2026005200-00` — general surgery consumable, bone wax; listed 21 December.
- `2026005198-00` — transobturator tape (TOT) sets for Prince Hamzah Hospital; listed 21 December.
- `2026005195-00` — decentralized laboratory tube shaker; listed 21 December.
- `2026005105-01` — mammography units funded by an MDA grant; listed 21 December.
- `2026005117-00` — serology/viral diagnostic reagents and ELISA kits for Prince Hamzah Hospital; listed 21 December.
- `2026005179-00` — ultrasonic knife for spinal-curvature surgery, on-sale basis; listed 21 December. Secondary MunaqasatAI page claims 3% bid security and 10% performance security, but the original notice was not inspected.
- `2026005132-00` — intermittent pneumatic compression device; listed 21 December.
- `2026005134-00` — anaesthesia tools and medical masks; listed 21 December.
- Category index: https://munaqasatai.com/tenders/medical-devices-hospitals-jordan

### Primary source hierarchy
- Government Procurement Department's official site explicitly says its bids information is previous/archived and directs users to JONEPS for current bid information: https://www.gpd.gov.jo/Default/EN/
- Do not promote secondary index entries to “officially verified” without the matching JONEPS record and original invitation/corrigendum.
- No source activated, integrated, merged or deployed. Research documentation only.
