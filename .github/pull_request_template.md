## Problem

<!-- What is wrong or missing, and who notices it? Fixes #123 -->

## Solution

<!-- What changes, in two or three sentences? -->

## Tested by hand

<!-- By a human, in the running program. Only documentation or tests changed: write "not needed". -->

- Version (`teddycloud` / `teddycloud_web` commit):
- Toniebox (model, or none):
- Steps and result:
- Not tested:

## Server and web UI

<!-- No request reaches the changed code: write "not needed". Otherwise one line for every endpoint, "all callers" is not enough:
  - `GET /api/example?name=value`: 200 before, 200 after
  - `POST /api/other`: not used by the web UI
-->

- Every endpoint that uses the changed code, with the complete request `teddycloud_web` (`develop`) sends:

## Checklist

- [ ] One topic, no unrelated changes
- [ ] I have read the whole diff and can explain it
- [ ] New or changed tests cover it
- [ ] `make test` passes without sanitizer reports
- [ ] No new warnings or errors in the server log
