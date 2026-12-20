# International official procurement sources — TenderHub

Research branch: feature/jordan-joneps-source
Research snapshot: 20 December 2026

## United Arab Emirates

### Federal Ministry of Finance — Digital Procurement Platform
- Official platform overview: https://mof.gov.ae/en/public-finance/government-procurement/digital-procurement-platform/
- Current federal opportunities: https://mof.gov.ae/en/public-finance/government-procurement/current-business-opportunities/
- The Ministry of Finance describes the Digital Procurement Platform as the federal entities' electronic procurement channel, covering tender announcements, bid submission, tender progress, awards, purchase orders and supplier invoicing.
- The current opportunities page lists open RFQs with RFQ number, entity, title, open date and close date. Snapshot examples:
  - RFQ 13450 — Ministry of Health and Prevention, Social media and Creative Services RFP; closes 8 Jan 2027, 11:00.
  - RFQ 13426 — Ministry of Justice, maintenance of Jupiter archiving system; closes 6 Jan 2027, 15:30.
  - RFQ 13439 — Ministry of Energy and Infrastructure, Post Quantum Cryptography; closes 6 Jan 2027, 11:00.
  - RFQ 13403 — Emirates Drug Establishment, communications/marketing campaign; closes 31 Dec 2026, 10:00.
  - RFQ 13335 — Federal Authority for Identity, Citizenship, Customs & Port Security; closes 29 Dec 2026, 09:00.
  - RFQ 13323 — Federal Tax Authority HQ design and engineering consultancy; closes 28 Dec 2026, 17:00.
  - RFQ 13429 — Ministry of Economy building maintenance; closes 25 Dec 2026, 13:30.
- Dates above are from the 20 Dec 2026 page snapshot and must be refreshed against the live detail page before display. Preserve UAE local time and original time zone where the notice specifies it.
- The Ministry's supplier registration page states that foreign suppliers may register, subject to the applicable documentation and qualification process; it also states no service fee for registration. This is supplier onboarding information, not a tender condition.
- Official registration page: https://mof.gov.ae/en/services/register-suppliers-in-the-federal-supplier-register/

### Dubai Government — eSupply
- Official portal: https://esupply.dubai.gov.ae/esupply/web/index.html
- The portal describes itself as the official procurement portal for Dubai Government tenders/RFXs and says it serves more than 40 major Dubai government entities.
- Listed entities include Roads and Transport Authority, Dubai Customs, Dubai Municipality, Dubai Health Authority, Department of Economy and Tourism, Dubai Civil Aviation Authority and others.
- Treat eSupply as a separate Dubai-government procurement source, not as a duplicate of the federal Ministry of Finance platform. Deduplicate by buyer/entity and exact reference while preserving all source URLs.
- The landing page showed zero current opportunities in the captured page snapshot; do not interpret that as proof that Dubai has no opportunities without querying the portal's live search.

### UAE source classification and cautions
- Federal DPP = primary federal procurement platform.
- Dubai eSupply = primary Dubai-government procurement platform.
- Individual entity procurement pages may redirect suppliers to one of these platforms; use them as discovery/authority-confirmation pages, not duplicate tender feeds.
- Keep RFQ number, purchasing entity, opening/closing timestamps, original title, source detail URL, attachments, amendments and lifecycle stage.
- Supplier registration requirements and qualification rules vary by supplier type; never state that a user is eligible to bid solely because foreign suppliers are accepted in principle.

## Saudi Arabia

### Etimad — national government procurement platform
- Official public tender portal: https://tenders.etimad.sa/
- Public visitor tender list: https://tenders.etimad.sa/Tender/AllTendersForVisitor
- Official national portal overview of tenders and procurement: https://my.gov.sa/en/content/e-procurement
- Official Ministry of Finance procurement page: https://www.mof.gov.sa/en/tenders-and-procurement
- Etimad is the unified electronic platform for government tenders across Saudi government entities. Official descriptions include tender publication, RFP purchase, bid submission, evaluation, electronic award and tracking.
- Official national portal describes browse-available-tenders and future-tender services; keep active invitations, qualification invitations, announcements, planned tenders and supplier-list announcements as separate notice types.
- Etimad public platform snapshot (1 Dec 2026) displayed approximately 53K active tenders and 2K awarded tenders in its “Discover Etimad” statistics. These are platform snapshot statistics, not a stable count or an independently verified count of open opportunities; refresh before any display.
- The Etimad Developer Portal advertises a live Tenders Inquiry API and Detailed Tenders Inquiry API. It explicitly states that free public viewing is available through the Etimad portal, while API inquiry is chargeable based on output volume; the captured price for Detailed Tenders Inquiry is SAR 4.50 per output. Do not design production ingestion around the paid API until fees, terms, eligibility, rate limits and licensing are reviewed and approved.
- Developer portal API product: https://apiportal.etimad.sa/en/api_products/Detailed%20Tenders%20Inquiry%20Service
- National portal browse service: https://my.gov.sa/en/services/22691
- Future tenders service: https://my.gov.sa/en/services/22313

### Saudi government entity routing examples
- Ministry of Justice official procurement page says its tenders are managed through Etimad and directs users to browse current, completed and planned tenders: https://moj.gov.sa/english/Ministry/Pages/tenders.aspx
- Ministry of Commerce official competitions page gives instructions to filter Etimad by the ministry as the government entity: https://mc.gov.sa/en/About/Competitions/pages/default.aspx
- Zakat, Tax and Customs Authority (ZATCA) official procurement page routes current, future and completed tenders through Etimad and separately points to investment opportunities at customs ports: https://zatca.gov.sa/en/AboutUs/Pages/Procurement-and-Tenders.aspx
- Ministry of Health official procurement page explains filtering Etimad by the Ministry of Health and viewing planned, current and completed notices and awards: https://www.moh.gov.sa/en/ministry/about/pages/tenders-and-procurement.aspx
- These entity pages are routing and policy evidence; Etimad remains the primary tender record source for notices published there.

### Saudi source governance / limitations
- Keep invitation, qualification, general announcement, future project/pre-plan, supplier-list notice, direct purchase and award/result as separate record types.
- Public visitor summaries expose key tender fields; full competition details/documents may require sign-in. Do not infer technical scope, bid bond, eligibility or attachment contents from a summary row.
- Store publication date, enquiry deadline, bid submission deadline, opening date/time, buyer, buyer branch, tender type, reference number, competition number, document price, status, award information and original URLs separately.
- The Etimad API is a paid integration option. No paid API subscription or API calls have been authorized.
- Third-party aggregators may be used only as discovery leads. Verify every record against Etimad or the issuing entity's official page.

## Cross-country architecture notes
- Do not merge UAE federal DPP, Dubai eSupply, Saudi Etimad or Jordan JONEPS into one presumed universal feed; each is a distinct source with its own coverage and access rules.
- Preserve original-language title and notice content, and store machine translation separately.
- Normalize dates only after retaining the exact source timestamp and source time zone.
- A source being official does not automatically grant permission to scrape, cache, republish attachments or use a paid API. Review terms and access policy before production integration.
- Research only. No source activated in production, no deployment, no merge, and no paid API subscription.
