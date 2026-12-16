# Arabic public tender source register

Status: initial research inventory; not an integration claim.
Branch: tenderhub-arab-sources-20261216

## Scope
First phase covers Arab League countries except Saudi Arabia, as previously requested. Keep the existing TED (Europe) and World Bank feeds intact.

## Candidate official portals found

| Country | Portal | Access status |
|---|---|---|
| Jordan | https://www.joneps.gov.jo/ | Official portal identified; public-listing/API access still needs testing |
| Bahrain | https://etendering.tenderboard.gov.bh/ | Official Tender Board portal identified; access method still needs testing |
| Oman | https://etendering.tenderboard.gov.om/ | Official eTendering portal identified; access method still needs testing |
| Morocco | https://www.marchespublics.gov.ma/ | Official public procurement portal identified; access method still needs testing |
| Tunisia | https://www.tuneps.tn/ | Official e-procurement portal identified; access method still needs testing |
| Qatar | https://monaqasat.mof.gov.qa/ | Official state procurement portal identified; access method still needs testing |
| Kuwait | https://capt.gov.kw/ | Central Agency for Public Tenders portal identified; access method still needs testing |
| Iraq | https://itp.iq/ | Unified government tender portal identified; access method still needs testing |
| Lebanon | https://www.ppa.gov.lb/ | Public Procurement Authority portal identified; access method still needs testing |
| UAE (federal) | https://mof.gov.ae/ | Ministry of Finance identified; exact public tender listing endpoint still needs confirmation |
| Egypt | https://etenders.gov.eg/ | Candidate government tender portal; current endpoint and public access need re-verification |
| Algeria | https://marches-publics.gov.dz/ | Candidate national portal; current availability and access need re-verification |

## Countries still requiring official-source verification
Syria, Palestine, Yemen, Libya, Sudan, Mauritania, Somalia, Djibouti, Comoros. Do not invent a portal or scrape an unofficial aggregator as if it were a government source.

## Integration rules
1. Preserve source URL, source identifier, original title and original text.
2. Store publication date, deadline, buyer, country, category, attachments and last-checked time when available.
3. Deduplicate using source + source identifier; use a secondary fingerprint only when no stable identifier exists.
4. Never invent missing fields. Mark missing/uncertain values explicitly.
5. Prefer official APIs, RSS, downloadable public datasets or documented public pages. Respect robots.txt, terms, rate limits, authentication and access controls.
6. Each source must pass a repeatable test: fetch succeeds, records parse, official notice links open, duplicate handling works, and failures do not erase the last good data.
7. Do not change main until a source adapter passes tests on this branch and is reviewed.

## Evidence consulted
- GCC portal guide (checked 9 Dec 2026): https://www.gcctenderalerts.com/guides/gcc-tender-portals
- Iraqi Unified Portal referenced by the Italian Embassy in Baghdad: https://ambbaghdad.esteri.it/en/news/dall_ambasciata/2025/06/new-opportunities-for-italian-businesses-in-iraq-explore-the-iraqi-unified-portal-for-tenders/
- Turkish Public Procurement Authority international links, including Lebanon PPA: https://www.ihale.gov.tr/uluslararasi_baglantilar-87-1.html
- Additional portal candidates: https://www.menawaterreview.com/data/tenders
