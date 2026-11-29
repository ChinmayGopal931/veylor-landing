# Bridge API reference

The public testnet gateway is `https://api-testnet.veylor.cash`. It serves the maker and relayer routes below. An HTTP quote is enough to preview a price. A wallet is needed to authorize a swap, verify escrow on Ethereum, create a shielded Zcash payment and recover it if the swap refunds.

The public mainnet API is coming soon. Look up the request fields, response types and errors for each endpoint, or start with a testnet quote. [Endpoints and JSON types](api-types.md) · [Download OpenAPI](https://docs.veylor.cash/openapi.yaml) · [Testnet quickstart](quickstart.md)

## Forward API reference

Use these routes for shielded TAZ to Sepolia tUSD. Append each path to the gateway URL. POST requests use JSON. For a custom wallet, use the public Rust client to construct proofs, check the contract and determine when to reveal the user share.

| Method and path | Purpose |
| --- | --- |
| `GET /maker/v1/info` | Read the Zcash network, chain ID, swap contract and token. |
| `GET /relayer/v1/terms` | Read the relayer address, fee and expiry for this deployment. |
| `POST /maker/v1/quote` | Send `units` and a nonzero Ethereum `payout`. A shielded payout also binds the wallet-generated `payoutNote`. |
| `POST /maker/v1/quote/{quoteId}/accept` | Send the wallet’s `userShare`, `userProof` and `viewingKeys`. Save the returned `swapId`, deadlines and `ticket` before depositing. |
| `POST /relayer/v1/claim` | Submit the claim prepared by the client when the contract permits it. Send the accepted swap’s `ZecSwap-Ticket` header. |
| `POST /relayer/v1/payout` | Submit the client’s signed payout and shield data for a claimed swap, with the same ticket. |

Choose the payout route **before requesting the quote**. For shielded tUSD, use `Route::Railgun` with the wallet-generated note and a relayer fee limit. To receive tUSD at a public address, use `Route::Account` with a signing Ethereum connection. Set `payout` to that signer’s address and omit `payoutNote`. The signer pays Sepolia ETH for the on-chain claim and withdrawal. The two relayer POST endpoints in the table apply only to the shielded route. [Reference CLI route selection](https://github.com/ChinmayGopal931/zecSwap/blob/2470b7cf535185e837bfe5af5e641ea2c964a23f/crates/zecswap-cli/src/swap.rs#L115-L132)

On `402 feeRequired` after broadcasting the open fee, wait for the existing payment to be mined and retry the same acceptance after `Retry-After`. On `503`, respect `Retry-After` when supplied. Keep the original state across retries so a timeout cannot trigger a second payment.

## Reverse API reference

For Sepolia tUSD to shielded TAZ, check `reverseEnabled` in maker info. A wallet with a funded Railgun balance authorizes escrow first, then authorizes settlement after observing the Zcash deposit. The quickstart CLI’s `swap` command runs the forward direction. For reverse swaps use a wallet integration with the public reverse client. [Reverse client](https://github.com/ChinmayGopal931/zecSwap/blob/2470b7cf535185e837bfe5af5e641ea2c964a23f/crates/zecswap-client/src/reverse.rs)

| Method and path | Purpose |
| --- | --- |
| `POST /maker/v1/reverse/quote` | Request terms with `units`, the wallet’s swap authorization address (`user`) and its committed `refundNote`. |
| `POST /maker/v1/reverse/quote/{quoteId}/accept` | Accept the checked quote. Persist the swap and set up the local Zcash account that will watch for the joint deposit before funding. |
| `POST /relayer/v1/reverse/fund` | When reverse funding is offered in relayer terms, submit the wallet’s prepared Railgun funding transaction. Confirm escrow on Sepolia. |
| `GET /maker/v1/reverse/swaps/{swapId}` | Read progress. The wallet independently scans Zcash for the full spendable deposit. |
| `POST /relayer/v1/reverse/ready` | Submit the wallet’s second authorization after it has verified that deposit. Follow the maker’s claim, then sweep the ZEC home. |
| `POST /relayer/v1/reverse/refund` and `POST /relayer/v1/reverse/refund-payout` | Recover eligible escrow and return tokens to the committed Railgun refund note. Use the client to check the contract state and deadlines first. |

To refund a funded return swap, use the original wallet and check the current escrow stage. The client checks the deadline and pending authorizations, then submits the refund or retries an outstanding payout. [Refund eligibility and CLI commands](bridge/recovery.md#refund-a-testnet-return-swap) · [Refund request fields](api-types.md#reverserefund)

### Spend the forward payout

The runnable testnet example pairs the reference wallet with a Rust return-swap CLI and a local Railgun prover. It uses Node.js 22 and npm. In the example checkout, `node examples/testnet-roundtrip/fund.cjs fund 1000000` funds a one-tUSD return and `veylor-reverse settle` follows it through the mined Zcash sweep. [Build and run the round-trip CLI](https://github.com/ChinmayGopal931/zecSwap/tree/2d88c3ca9f1bbc9188e3e94bf8c055434ad37caa/examples/testnet-roundtrip)

1. **Find the spendable tUSD.** Sync the wallet for the same `0zk` address the forward CLI printed. Check the spendable balance of the [Sepolia bridge token](networks.md#tokens-and-railgun-pools). The CLI derives Railgun account zero from its raw 32-byte seed. A spending integration must reopen that same account and match its `0zk` address. The repository includes a read-only balance example for that derivation. [Sepolia balance reader](https://github.com/ChinmayGopal931/zecSwap/blob/2470b7cf535185e837bfe5af5e641ea2c964a23f/crates/zecswap-railgun/engine/balance.cjs)
2. **Build the funding proof locally.** Reserve a fresh index from the forward CLI’s `next-swap-index.json` counter. Use `ReverseUser::quote`, `accept` and `watch_deposit` before funding. `funding_calls` supplies the token approval and signed escrow call. Add a token transfer paying `reverseFunding.fee` to the relayer and a shield for any remaining change. Prove the four calls together in a Railgun V2 Relay Adapt transaction and submit the calldata. Budget the quoted escrow plus `reverseFunding.fee` and Railgun’s unshield fee. Veylor’s wallet source shows how to construct the fee and change outputs and generate this proof. [Working wallet implementation](https://github.com/ChinmayGopal931/vizor-fork/blob/d2a6430e9cfac488dc685c4b13cd62a591908ad9/android/railgun-web/src/reverse.js) · [Sponsored funding request](https://github.com/ChinmayGopal931/zecSwap/blob/2470b7cf535185e837bfe5af5e641ea2c964a23f/docs/reverse-flow.md#sponsored-initial-funding)
3. **Confirm both transfers.** Save the prepared funding transaction before submission. On a timeout, reconcile the escrow and retry only the identical proof. Once the full quoted Zcash deposit is spendable, call `ReverseUser::ready`. After the maker claims on Ethereum, `receive_key` lets the wallet sweep the joint account to a fresh shielded address. Confirm the sweep and record the net TAZ received after its Zcash fee. [Settlement and recovery](https://github.com/ChinmayGopal931/zecSwap/blob/2470b7cf535185e837bfe5af5e641ea2c964a23f/docs/reverse-flow.md#waiting-cancellation-and-recovery)

To inspect the first payout locally, run the balance reader from the quickstart’s bridge checkout with Node.js and npm. Use the same absolute `ZECSWAP_CLI_DIR` and Sepolia RPC as the forward swap. The script reads the seed file locally, opens a view-only wallet and prints balances by token and spendability. A confirmed payout can appear in `ShieldPending` while the Railgun SDK checks its PPOI status. Wait for `Spendable` before accepting a reverse quote so its funding deadline stays available for proving and submission. [Screening times](concepts/screening.md) · [Railgun SDK balance states](https://docs.railgun.org/developer-guide/wallet/private-balances/balance-and-sync-callbacks)

```bash
(
  cd crates/zecswap-railgun/engine
  npm ci
  RAILGUN_NETWORK=testnet ETH_SEPOLIA_RPC_URL="$EVM_RPC_URL" \
    node balance.cjs "$ZECSWAP_CLI_DIR/seed"
)
```

## Build a wallet integration

A quote-only tool needs the discovery, terms and quote endpoints above. For an agent that spends TAZ, run the CLI with a persistent wallet directory or integrate the Rust client into your wallet. The gateway handles quoting and relaying. Your wallet holds the keys, builds the proofs, broadcasts the Zcash payments and follows the swap on Sepolia.

| Integration step | Reference client behavior |
| --- | --- |
| Configure a wallet for a shielded payout | Construct `User` with `Network::Testnet`, `Settlement::read_only`, the pinned token, and `Route::Railgun` with your relayer fee cap. Set the maker fee cap with `with_max_open_fee`. |
| Quote and budget | Reserve a fresh wallet swap index. `User::quote(index, units)` checks the deployment and maker proof and binds the payout to the wallet. Apply your spend limit to this quote’s `depositZat` and fees before paying. Parse token amounts and fees as integer base units. |
| Open the swap | Persist the index and `Quoted` together. If `Quoted::fee_due` returns a fee, save the prepared payment’s transaction ID before broadcasting and wait for it to be mined. Call `User::accept` and persist the returned `UserSwap`. |
| Fund and settle | `User::verify` checks the opened swap and returns the joint account. Save the deposit transaction ID before broadcasting. Follow `User::state` on Sepolia. Use `User::claim` for settlement and `User::refund_key` to recover a deposited balance after an on-chain refund. |

- The CLI’s working implementation covers swap-index allocation, payment persistence, resuming and sweeping a refund. [Forward swap driver](https://github.com/ChinmayGopal931/zecSwap/blob/2470b7cf535185e837bfe5af5e641ea2c964a23f/crates/zecswap-cli/src/swap.rs)
- The Rust client implements the wallet checks, proof construction, claim windows and payout confirmation. [Wallet client](https://github.com/ChinmayGopal931/zecSwap/blob/2470b7cf535185e837bfe5af5e641ea2c964a23f/crates/zecswap-client/src/user.rs)
- The wire types define the JSON field names, integer encodings, proofs and payout signatures. [Maker types](https://github.com/ChinmayGopal931/zecSwap/blob/2470b7cf535185e837bfe5af5e641ea2c964a23f/crates/zecswap-api/src/lib.rs) · [Relayer types](https://github.com/ChinmayGopal931/zecSwap/blob/2470b7cf535185e837bfe5af5e641ea2c964a23f/crates/zecswap-api/src/relayer.rs)
- The protocol describes fee address validation, quote expiry and retrying an acceptance after payment. [Open fee protocol](https://github.com/ChinmayGopal931/zecSwap/blob/2470b7cf535185e837bfe5af5e641ea2c964a23f/docs/open-fee.md)
