# Lab 6 - HTTP contract (reconstructed from the assignment)

The original Lab 2 spec.md was not supplied. The following is the Lab 6 scope, not a replacement for the earlier full specification. The function uses the Lambda HTTP payload v2 format.

| Request | Status | JSON response |
|---|---|---|
| GET /time | 200 | {"time": "YYYY-MM-DD HH:MM:SS"} (UTC) |
| POST /echo with a string message | 200 | {"reply": "original message"} |
| POST /echo with malformed JSON, no message, or non-string message | 400 | {"error": "..."} |
| Unmatched method/path | 404 | {"error": "not found"} |

Empty strings, whitespace and Unicode are valid string messages and are preserved. All responses use Content-Type: application/json. The Lab 6 starter time format is retained; no persistent state or database is needed. Check this contract against the original Lab 2 spec.md before submission, if available.
