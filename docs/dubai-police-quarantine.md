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
