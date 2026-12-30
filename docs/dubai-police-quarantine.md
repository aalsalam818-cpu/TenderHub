# Dubai Police discovery leads — quarantine only

This register is intentionally separate from `data.json` and the tender ingestion pipeline.

- The indexes below are commercial aggregators, not the issuing authority.
- Matching references across different indexes improves discovery confidence only; the indexes may share upstream information and do not prove the original notice, current status, or deadline.
- Every row remains `unverified_quarantine`.
- Do not publish, alert on, or treat these as verified opportunities until an accessible Dubai Police original notice or official tender document is captured and checked.
- Conflicting versions for the same external reference must be retained for human review, not silently overwritten.
- No login, supplier credentials, WAF bypass, or access-control circumvention is used.

Discovery indexes:
- https://www.uaetenders.com/authority/dubai-police-tenders-48/
- https://www.tendersontime.com/uae/authority/dubai-police-tenders-48/

Run offline validation:
`python scripts/validate_dubai_police_candidates.py`
`python -m unittest scripts/test_dubai_police_quarantine.py`

This is a safe discovery/review stage, not closure of Dubai Police coverage.
