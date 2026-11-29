# Using Veylor with agents

Give an agent Veylor’s documentation before asking it to build a wallet integration or fetch a quote. The public API runs on Zcash testnet and Ethereum Sepolia. The public mainnet API is coming soon.

## Load the documentation

[API index for agents](https://docs.veylor.cash/llms.txt) · [Complete handbook](https://docs.veylor.cash/llm.txt)

The file includes the wallet guides, swap protocol, fees, refund rules, testnet quickstart and API reference. Give a web-enabled agent the URL, or save the file and attach it to your coding assistant. For client generation or JSON validation, use the OpenAPI document that defines each endpoint page. [OpenAPI 3.1 file](https://docs.veylor.cash/openapi.yaml) · [Endpoints and JSON types](../api-types.md)

```bash title="Save the guide"
curl -fsSL https://docs.veylor.cash/llm.txt -o veylor-docs.md
```

## Ask for a quote first

This is a first task you can paste into an agent with HTTP access. It reads deployment data and requests a disposable quote. It requires no wallet or test funds.

```text title="Example prompt"
Read https://docs.veylor.cash/llm.txt. On Veylor testnet, preview one
forward quote with units=5000000 (5 tUSD), as in the quickstart. I want to swap
TAZ for shielded Sepolia tUSD.
Verify the network, contract and token against the quickstart.
If the maker rejects the size, report its current range in units and tUSD.
If it is temporarily unavailable, report that separately.
Report the TAZ deposit, any separate nonrefundable open fee, the gross tUSD,
the relayer fee, the tUSD left for shielding, and when the quote and fee expire.
Explain which costs could still change the final balance.
Stop after the quote. Do not accept it, sign anything or send funds.
```

Check that the answer identifies **TAZ**, **Sepolia tUSD** and the quote expiry. The deposit and opening fee are separate amounts in zatoshis. A relayer quote is in token base units. The amount left for shielding can still be reduced by Railgun’s fee. [Read a quote](../quickstart.md#preview-a-quote)

## Move from a quote to an integration

Decide whether the user wants a Railgun payout or tokens at a public Ethereum address before requesting an executable quote. Have the wallet verify the escrow itself, enforce the user’s fee and spend limits, and persist state before broadcasting each payment. A funded run requires authorization to spend test assets. Keep seed phrases and signing keys in the local wallet, outside prompts and API requests. [API reference](../api.md) · [Recovery after an interruption](../bridge/recovery.md)

For a testnet round trip, use the shielded forward payout and fund the return from that same Railgun balance. Use the current quickstart’s sizes and explicit spending caps with the pinned CLI. Ask the agent to report the forward payout, the spendable tUSD and the confirmed return sweep into its own Zcash wallet. If it needs funding, have it give the network, asset, receiving address and amount. [Round-trip sizes and commands](../quickstart.md#use-the-payout-for-a-return-swap) · [Return swap integration](../api.md#spend-the-forward-payout)

## Check an interrupted swap

Give the agent the direction and the existing local wallet directory. Ask it to identify the escrow stage, who can act next and how it will confirm that the funds reached the wallet. [Deadlines and refunds](../bridge/recovery.md)

- **TAZ sent.** Only the maker can refund the forward escrow. The original forward command resumes a saved, unfinished swap and sweeps the deposit after a refund. Check the saved run before restarting it. `zecswap-cli --network testnet status` shows the Zcash balance.
- **Railgun tUSD sent.** Use `"$REVERSE_BIN" status` to inspect the return escrow. If a refund is authorized and eligible, use the companion’s `refund` command with the agreed fee cap. Verify the separate Railgun payout and its spendability. For a claimed escrow, resume `settle` and report the mined TAZ sweep. [Return-swap recovery commands](../bridge/recovery.md#refund-a-testnet-return-swap)
