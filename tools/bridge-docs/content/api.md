# Bridge API reference

Use the bridge API to quote a swap, settle it on Ethereum or recover an eligible refund. The public API connects Zcash testnet (TAZ) and Ethereum Sepolia (tUSD). Mainnet API access is coming soon.

```text title="Testnet base URL"
https://api-testnet.veylor.cash
```

## Your first request

Read the maker’s network, escrow contract and token. You can open this endpoint in a browser or copy the command below. [Open maker info](https://api-testnet.veylor.cash/maker/v1/info)

```bash title="cURL"
curl -fsS https://api-testnet.veylor.cash/maker/v1/info
```

Maker info identifies the deployment. To check the price and whether the maker can fill your size, request a quote. On the public testnet, 5,000,000 units is 5 tUSD. An out-of-range request reports the maker’s current limits. Previewing a quote requires no wallet or funds. [Discover the current limits](quickstart.md#discover-the-current-swap-limits) · [Request a forward quote](api/endpoints/quote-forward.md) · [Download OpenAPI](https://docs.veylor.cash/openapi.yaml)

## Authentication and tickets

Discovery and quotes are public. Send POST bodies as `application/json`. When the maker accepts a quote, save the returned `swapId`, deadlines and `ticket` before funding.

For relayer operations tied to that swap, send the ticket in the `ZecSwap-Ticket` header for its rate allowance. The wallet separately signs or proves each operation that can move funds. [Relayer terms](api/endpoints/get-relayer-terms.md) · [JSON types and errors](api-types.md)

## Forward API reference

A *forward swap* exchanges shielded TAZ for Sepolia tUSD. Choose where to receive the tokens before requesting a quote.

1. **Get a quote.** For a Railgun payout, the wallet supplies a `payoutNote` and sets a maximum relayer fee. For a public Ethereum payout, use the signer’s address as `payout` and omit `payoutNote`. That signer pays Sepolia gas for the claim and withdrawal. [Request a forward quote](api/endpoints/quote-forward.md)
2. **Accept the quote.** The wallet sends its swap share, proof and viewing keys. If the quote includes `openFee`, verify its address and amount, pay it once and wait for it to be mined. If acceptance returns `402 feeRequired`, retry the same acceptance after `Retry-After` while the quote is valid. [Accept a forward quote](api/endpoints/accept-forward.md)
3. **Claim and receive tUSD.** Verify escrow before sending the Zcash deposit. Check the on-chain claim window before releasing the user’s share. Delegate a claim only after the maker’s ready transaction is confirmed. If the claim already settled, the wallet can retry the outstanding payout. [Submit a claim](api/endpoints/claim-forward.md) · [Submit a payout](api/endpoints/pay-forward.md)

## Reverse API reference

A *reverse swap* exchanges public or Railgun tUSD for shielded TAZ. Check that maker info reports `reverseEnabled: true` before requesting a reverse quote.

1. **Quote and accept.** The wallet commits its refund note and accepts using `terms.quoteId` from the reverse quote. Save the returned `swapId` for status and start watching the joint Zcash account before funding. [Request a reverse quote](api/endpoints/quote-reverse.md) · [Accept a reverse quote](api/endpoints/accept-reverse.md)
2. **Fund escrow.** For public tUSD, approve the quoted amount and call `openReverse` from the funding account with the swap authorization key’s signature. For 0zkUSDC, submit the wallet’s prepared Railgun transaction through the funding relayer. Check its confirmation on Sepolia and follow the maker’s progress. [Fund reverse escrow](api/endpoints/fund-reverse.md) · [Get swap status](api/endpoints/get-reverse-status.md)
3. **Receive TAZ or recover a refund.** Once the wallet independently verifies the full, spendable Zcash deposit, it can authorize settlement. After the maker claims, the wallet sweeps the TAZ. For an interrupted swap, check the escrow stage and refund deadline before taking action. [Mark escrow ready](api/endpoints/ready-reverse.md) · [Refund eligibility and CLI commands](bridge/recovery.md#refund-a-testnet-return-swap)

The public funding account pays Sepolia gas. Both routes send a refund to the Railgun wallet that owns the committed note. [USDC → ZEC in the CLI guide](quickstart.md#swap-public-usdc-for-zec)

### Spend the forward payout

The round-trip example uses the forward wallet’s Railgun balance to fund a return swap. Use the pinned Rust client and local prover with the sizes and spending caps in the current quickstart. [Testnet return commands](quickstart.md#use-the-payout-for-a-return-swap) · [Pinned example source](https://github.com/ChinmayGopal931/zecSwap/tree/5cfa7de7828005711dec2bdb127ab1e9fa819bb3/examples/testnet-roundtrip)

1. **Wait for spendable tUSD.** Reopen the same Railgun account and match its `0zk` address to the forward payout. A confirmed payout may show `ShieldPending` during screening. Wait for `Spendable` before accepting a reverse quote. Budget for the escrow, `reverseFunding.fee` and Railgun’s unshield fee. [Railgun screening](concepts/screening.md) · [Sepolia balance reader](https://github.com/ChinmayGopal931/zecSwap/blob/5cfa7de7828005711dec2bdb127ab1e9fa819bb3/crates/zecswap-railgun/engine/balance.cjs)
2. **Prepare funding locally.** Reserve a fresh swap index, accept the quote and start watching for the Zcash deposit. Prove the token approval, signed escrow call, relayer fee and shielded change together in a Railgun V2 Relay Adapt transaction. Save the prepared transaction before submitting it. If the request times out, check escrow before retrying the same proof. [Funding request and fields](api/endpoints/fund-reverse.md) · [Wallet implementation](https://github.com/ChinmayGopal931/vizor-fork/blob/d2a6430e9cfac488dc685c4b13cd62a591908ad9/android/railgun-web/src/reverse.js)
3. **Confirm settlement.** After the full Zcash deposit becomes spendable, call `ReverseUser::ready`. The maker’s Ethereum claim reveals the share that `receive_key` needs to sweep the joint account. The return is complete when that sweep is mined. [Settlement and recovery](https://github.com/ChinmayGopal931/zecSwap/blob/5cfa7de7828005711dec2bdb127ab1e9fa819bb3/docs/reverse-flow.md#waiting-cancellation-and-recovery)

## Build a wallet integration

A quote-only tool needs the discovery, terms and quote endpoints above. For a funded swap, use the CLI with a persistent wallet directory or integrate the Rust client. The gateway handles quoting and relaying. Your wallet holds the keys, builds the proofs, broadcasts the Zcash payments and follows the swap on Sepolia.

| Integration step | Reference client behavior |
| --- | --- |
| Configure a wallet for a shielded payout | Construct `User` with `Network::Testnet`, `Settlement::read_only`, the pinned token, and `Route::Railgun` with your relayer fee cap. Set the maker fee cap with `with_max_open_fee`. |
| Quote and budget | Reserve a fresh wallet swap index. `User::quote(index, units)` checks the deployment and maker proof and binds the payout to the wallet. Apply your spend limit to this quote’s `depositZat` and fees before paying. Parse token amounts and fees as integer base units. |
| Open the swap | Persist the index and `Quoted` together. If `Quoted::fee_due` returns a fee, save the prepared payment’s transaction ID before broadcasting and wait for it to be mined. Call `User::accept` and persist the returned `UserSwap`. |
| Fund and settle | `User::verify` checks the opened swap and returns the joint account. Save the deposit transaction ID before broadcasting. Follow `User::state` on Sepolia. Use `User::claim` for settlement and `User::refund_key` to recover a deposited balance after an on-chain refund. |

- The CLI’s working implementation covers swap-index allocation, payment persistence, resuming and sweeping a refund. [Forward swap driver](https://github.com/ChinmayGopal931/zecSwap/blob/2b8b84cbe46ee09bd9d3fc990de543afd474479d/crates/zecswap-cli/src/swap.rs)
- The Rust client implements the wallet checks, proof construction, claim windows and payout confirmation. [Wallet client](https://github.com/ChinmayGopal931/zecSwap/blob/2b8b84cbe46ee09bd9d3fc990de543afd474479d/crates/zecswap-client/src/user.rs)
- The wire types define the JSON field names, integer encodings, proofs and payout signatures. [Maker types](https://github.com/ChinmayGopal931/zecSwap/blob/2b8b84cbe46ee09bd9d3fc990de543afd474479d/crates/zecswap-api/src/lib.rs) · [Relayer types](https://github.com/ChinmayGopal931/zecSwap/blob/2b8b84cbe46ee09bd9d3fc990de543afd474479d/crates/zecswap-api/src/relayer.rs)
- The protocol describes fee address validation, quote expiry and retrying an acceptance after payment. [Open fee protocol](https://github.com/ChinmayGopal931/zecSwap/blob/2b8b84cbe46ee09bd9d3fc990de543afd474479d/docs/open-fee.md)
