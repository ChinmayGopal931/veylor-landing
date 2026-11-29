# Endpoints and JSON types

Use the endpoint index to look up a request, its response and possible errors. The type definitions below describe the JSON exchanged by the public testnet API. [API overview](api.md) · [OpenAPI 3.1 file](https://docs.veylor.cash/openapi.yaml)

## Request a quote

Start with a forward quote to see the price of exchanging TAZ for tUSD. Its `amount` is a decimal *string* in token base units. Its `depositZat` is an *integer* in zatoshis. [Request, field types and example response](api/endpoints/quote-forward.md)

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

| HTTP | Meaning and next step |
| --- | --- |
| 400, 413, 415, 422 | Check the reason, body size, content type and field encodings. A malformed body or path uses `invalidRequest`. A valid request that fails a swap check can return `rejected`. |
| 402 | `feeRequired` on forward acceptance. If the open fee was already sent, wait for it to be mined and retry the same acceptance after `Retry-After`. |
| 404, 405 | Check the HTTP method, path and ID. An expired quote can return `unknownQuote`. |
| 409 | A private transfer or deposit conflicts with a previous transaction. Inspect the returned `transactions` hashes before retrying. [Conflict response](api-types.md#relayerconflict) |
| 500, 503 | Check whether the previous operation landed. For an unavailable or busy service, respect `Retry-After` when present and resume with the saved swap. |
