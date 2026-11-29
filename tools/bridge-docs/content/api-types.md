# Endpoints and JSON types

Use `https://api-testnet.veylor.cash` as the base URL. Each endpoint below links to its JSON request and success response. The same definitions are available as an OpenAPI 3.1 file for client generation and validation. [Download openapi.yaml](https://docs.veylor.cash/openapi.yaml)

Send POST bodies as `application/json`. Replace `{quoteId}` or `{swapId}` with the corresponding 32-byte hex ID, including the `0x` prefix. On relayer requests for an accepted swap, send its ticket in the `ZecSwap-Ticket` header for that swap’s rate allowance. The wallet signs the operation separately.

## Request a quote

This requests a disposable forward quote with a public payout address. The response is a [ForwardQuote](api-types.md#forwardquote). Its `amount` is a **decimal string** in token base units. Its `depositZat` is a **JSON integer** in zatoshis. Use the wallet-generated payout when requesting a quote you intend to accept. [Shielded payout setup](quickstart.md)

```bash
curl -fsS https://api-testnet.veylor.cash/maker/v1/quote \
  -H 'Content-Type: application/json' \
  --data '{"units":1000000,"payout":"0x0000000000000000000000000000000000000001"}'
```

## Read a swap response

For example, `GET /maker/v1/reverse/swaps/{swapId}` can return the following while the maker waits for funding. The deadlines are Unix timestamps in seconds. The response always includes `depositTxid`. Its value is `null` until the maker records the Zcash deposit. [ReverseStatus](api-types.md#reversestatus)

```json
{
  "swapId": "0x0000000000000000000000000000000000000000000000000000000000000001",
  "phase": "awaitingFunding",
  "depositTxid": null,
  "readyDeadline": 1900000000,
  "refundAfter": 1900003600
}
```

For a delegated claim, `POST /relayer/v1/claim/hold` can return `{"held":true}` while the relayer holds the claim, or a `transactions` array if the claim already settled. An empty array means this request submitted no new transaction. Check the escrow and wallet to confirm the payout.

## Error responses

Service errors include a machine-readable `code` and a human-readable `error`. For example, an unknown accepted reverse swap returns HTTP 404 with `{"code":"unknownSwap","error":"swap is unknown"}`. Branch on the code. Diagnostic text can change.

| HTTP | Meaning and next step |
| --- | --- |
| 400, 413, 415, 422 | Check the reason, body size, content type and field encodings. A malformed body or path uses `invalidRequest`. A valid request that fails a swap check can return `rejected`. |
| 402 | `feeRequired` on forward acceptance. If the open fee was already sent, wait for it to be mined and retry the same acceptance after `Retry-After`. |
| 404, 405 | Check the HTTP method, path and ID. An expired quote can return `unknownQuote`. |
| 409 | A private transfer or deposit conflicts with a previous transaction. Inspect the returned `transactions` hashes before retrying. [Conflict response](api-types.md#relayerconflict) |
| 500, 503 | Check whether the previous operation landed. For an unavailable or busy service, respect `Retry-After` when present and resume with the saved swap. |
