# Endpoints and JSON types

Use the endpoint index to look up a request, its response and possible errors. The type definitions below describe the JSON exchanged by the public testnet API. [API overview](api.md) · [OpenAPI 3.1 file](https://docs.veylor.cash/openapi.yaml)

## Request a quote

Start with a forward quote to see the price of exchanging TAZ for tUSD. Its `amount` is a decimal *string* in token base units. Its `depositZat` is an *integer* in zatoshis. [Request, field types and example response](api/endpoints/quote-forward.md)

## Encode requests

Use camelCase field names and send POST bodies with `Content-Type: application/json`. Token amounts and fees typed as `DecimalUint128` are quoted decimal strings. Check that the parsed integer fits in 128 bits. Send `units`, zatoshi amounts, chain IDs, nonces and Unix timestamps as JSON integers. A JavaScript client needs a lossless JSON parser for integer values above `Number.MAX_SAFE_INTEGER`.

Use `0x`-prefixed, even-length hex for Ethereum addresses, hashes and binary fields. The reverse status field `depositTxid` uses 64 hex digits without a prefix. Keep omitted optional response fields distinct from fields that the service explicitly returns as `null`.

## Read a swap response

Use the reverse status endpoint to follow an accepted return swap. The maker always includes `depositTxid`. Its value is `null` until the maker records the Zcash deposit. [Status fields, success and error responses](api/endpoints/get-reverse-status.md)

## Error responses

Service errors include a machine-readable `code` and a human-readable `error`. Use `code` to decide what the client should do. For example, a lookup for an unknown reverse swap returns the following body.

```json title="404 · Unknown swap"
{
  "code": "unknownSwap",
  "error": "swap is unknown"
}
```

Passing `"5000000"` as `units` in a quote request produces this response. Send `5000000` as a JSON integer.

```json title="422 · Incorrect field type"
{
  "code": "invalidRequest",
  "error": "Failed to deserialize the JSON body into the target type: units: invalid type: string \"5000000\", expected u32 at line 1 column 19"
}
```

| HTTP | JSON code | What the client should do |
| --- | --- | --- |
| 400 | `invalidRequest` or `rejected` | Fix malformed JSON or a malformed path ID. For a valid request the maker or relayer refused, read the reason and recheck its terms. |
| 402 | `feeRequired` | On forward acceptance, check the opening fee transaction. Once paid, retry the same acceptance after `Retry-After` while the quote is valid. |
| 404 | `unknownQuote`, `unknownSwap` or `notFound` | Check the quote ID and direction on acceptance, the swap ID on reverse status, or the service prefix and route for `notFound`. |
| 405 | `methodNotAllowed` | Use the HTTP method listed for the route. |
| 409 | `alreadySpent` or `conflict` | A private send or withdrawal can return `alreadySpent`. A deposit shield or rescue can return `conflict`. Both include `transactions`, possibly an empty array. Reconcile the hashes and on-chain state before taking further action. |
| 413 | `invalidRequest` if JSON | The gateway can return HTML. Its body limit is 16 KiB, or 132 KiB for reverse funding and Railgun transfers. The separate `maxCalldataBytes` limit counts decoded bytes. |
| 415 | `invalidRequest` | Set the JSON content type. |
| 422 | `invalidRequest` | Check required fields, integer versus string encoding, byte lengths and nested objects. |
| 500 | `internal` | Check whether the transaction landed before retrying. |
| 503 | `unavailable` or `watchtowerUnavailable` | Wait for the service or watchtower to recover. Honor `Retry-After` in seconds when present. Resume from the saved operation. |

Check the HTTP status and the response’s `Content-Type` before decoding JSON. The healthy maker returns an empty `204`. A proxy error or timeout can leave the result of a submission unknown. The shared Rust enum retains `tokenRequired` for compatibility. Current public endpoints use the opening-fee and swap-ticket flows described in the API reference. [Authentication and tickets](api.md#authentication-and-tickets)
