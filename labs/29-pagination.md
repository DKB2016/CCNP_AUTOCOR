# Lab 29: Bounded REST pagination (1.6, 3.6)

## Theory and prerequisites
Python 3.9+, repository root, no credentials or external packages. Pagination prevents oversized responses; cursor and offset schemes differ by API. Persistent authentication must never be forwarded to a different origin. HTTP 401 indicates missing/invalid authentication, 403 insufficient authorization, 429 throttling. A successful HTTP response does not guarantee a valid schema. This synthetic adapter uses results/next fields; it is not a universal Cisco controller schema.

## Guided exercise
Read labs/29/pagination.py. Trace START, the first response, relative next URL resolution, duplicate detection and page budget. Run:

```bash
python3 labs/29/pagination.py -v
```

Illustrative expected output: Ran 6 tests; OK. Capture actual output separately. The fixture does not perform network requests. Explain why a same-origin check must happen before each request, not after receiving the response.

## Break/fix
Change the second page to a different hostname; verify rejection before a second request. Return START as next to reproduce a loop. Set limit=1 for a two-page collection. Return HTTP 401; confirm the code stops instead of returning incomplete inventory. Restore source after each experiment.

## Independent challenge
Add a test for conflicting duplicate IDs and one for a next URL using a different port. Predict whether either should return partial data.

## Worked solution
Use iter([(200, fixture("?page=2")), (200, {"results":[{"id":1,"name":"changed"}],"next":None})]) and assertRaisesRegex(ValueError, "conflicting") around collect(lambda _: next(pages), START). For the port case use fixture("https://controller.example:8443/api/devices") and assertRaisesRegex(ValueError, "unsafe"). Neither should return partial inventory.

## Live extension and verification
Select a documented controller endpoint and map its actual response fields to this adapter. For requests.Session set explicit connect/read timeouts, verify the CA and disable automatic redirects; reject redirects or validate each destination before sending credentials. Use read-only tokens and never log them. For 429 use bounded Retry-After handling; for expired credentials refresh at most once according to controller documentation. Do not retry writes blindly. These extensions are not implemented or validated here. Compare collected IDs with an authorized inventory export and test a simulated hostile next URL.

## Cleanup
No device state changes. Restore edited files using git diff and git restore only after preserving your own work. Save sanitized test output in a local evidence file. Status: authored; execution pending.
