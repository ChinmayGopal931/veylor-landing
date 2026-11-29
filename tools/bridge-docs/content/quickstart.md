# Testnet quickstart

Get a quote for exchanging Zcash testnet ZEC (**TAZ**) for **tUSD** on Ethereum Sepolia. You only need `curl` to see the price. To make the swap and receive tUSD in Railgun, continue to the wallet setup.

## Preview a quote

Request a price for **5 tUSD**. On this deployment, `units: 5000000` means 5 tUSD in escrow. The placeholder Ethereum address is for this preview only. Leave this quote to expire. When you run a swap, the wallet requests its own quote with your payout details.

```bash title="Request"
curl -sS --fail-with-body https://api-testnet.veylor.cash/maker/v1/quote \
  -H 'Content-Type: application/json' \
  --data '{
    "units": 5000000,
    "payout": "0x0000000000000000000000000000000000000001"
  }'
```

Prices and expiry change with each quote. If the maker returns `503 unavailable`, it cannot fill that amount right now. Try again later.

```json title="Example response · selected fields"
{
  "amount": "5000000",
  "depositZat": 696768,
  "openFee": { "zat": 20000 },
  "expiresAt": 1795996377
}
```

In this example, the maker offers **5 tUSD** for a **0.00696768 TAZ** deposit. The separate opening fee is **0.0002 TAZ**, nonrefundable once paid. Budget for Zcash transaction fees as well. If the relayer charges 0.1 tUSD, 4.9 tUSD enters Railgun before its shield fee. The quote’s optional `networkCost` is already included in the price. [Quote fields](api/endpoints/quote-forward.md) · [Prices and fees](bridge/fees.md)

## Discover the current swap limits

Ask the maker for the size you want. HTTP `200` gives you a price and an expiry. A size outside the configured range returns HTTP `400` with `code: "rejected"` and the range in the human-readable `error`. To see the range on the public testnet, this example requests one token base unit (0.000001 tUSD). It needs no keys and moves no funds.

```bash title="Check the maker’s range"
curl -sS -w '\nHTTP %{http_code}\n' https://api-testnet.veylor.cash/maker/v1/quote \
  -H 'Content-Type: application/json' \
  --data '{"units":1,"payout":"0x0000000000000000000000000000000000000001"}'
```

```json title="Observed testnet response · HTTP 400"
{"code":"rejected","error":"1 units is outside the quotable range, 5000000 to 50000000"}
```

Here the endpoints mean **5 and 50 tUSD**, inclusive. The forward and reverse routes share this size policy. Being inside the range still requires a live quote the maker can fill. Use the machine-readable code for error handling and show the reason to the caller. Other rejections can have the same code, and the message wording can change. [Forward quote](api/endpoints/quote-forward.md) · [Reverse quote](api/endpoints/quote-reverse.md)

## Connect to testnet

Continue here to make a funded test swap. Open the maker info and relayer terms in your browser and compare their fields with this deployment. [Live maker info](https://api-testnet.veylor.cash/maker/v1/info) · [Live relayer terms](https://api-testnet.veylor.cash/relayer/v1/terms)

| Check | Expected value |
| --- | --- |
| Maker’s `apiVersion` and `zcashNetwork` | `1` and `"testnet"` |
| Both services’ `chainId` | `11155111` (Ethereum Sepolia) |
| Both services’ `contract` | [`0x62ce626c5a30528b8ee33145d491785082a6cf8a`](https://sepolia.etherscan.io/address/0x62ce626c5a30528b8ee33145d491785082a6cf8a) |
| Maker’s `token` | [`0x64c4a5cb09fe0b706d4cf24dc0a45fff275d727c`](https://sepolia.etherscan.io/token/0x64c4a5cb09fe0b706d4cf24dc0a45fff275d727c) (tUSD) |

If a value differs, check the deployment before sending funds. [Networks and contracts](networks.md#bridge-contracts)

??? example "Set up your terminal for a funded swap"

    Copy these settings into the terminal you’ll use for the wallet. When resuming a swap, set `ZECSWAP_CLI_DIR` to the original wallet directory.

    ```bash title="Testnet wallet settings"
    export ZECSWAP_MAKER_URL=https://api-testnet.veylor.cash/maker
    export ZECSWAP_RELAYER_URL=https://api-testnet.veylor.cash/relayer
    export EVM_RPC_URL=https://ethereum-sepolia-rpc.publicnode.com
    export ZECSWAP_CONTRACT=0x62ce626c5a30528b8ee33145d491785082a6cf8a
    export ZECSWAP_TOKEN=0x64c4a5cb09fe0b706d4cf24dc0a45fff275d727c
    export ZECSWAP_CLI_DIR="$HOME/.veylor/bridge-testnet"
    ```

## Fund a test wallet

On Linux or macOS, install Git, rustup and a native C/C++ toolchain. Debian builds also use `make`, `g++`, `pkg-config` and `libssl-dev`. In the terminal with your testnet settings, build the pinned client and create a fresh test wallet. Run `init` once. Keep this directory for both directions and for recovery.

```bash title="Build and initialize a test wallet"
git clone https://github.com/ChinmayGopal931/zecSwap.git
cd zecSwap
git checkout --detach 2d88c3ca9f1bbc9188e3e94bf8c055434ad37caa
rustup toolchain install 1.92.0 --profile minimal --no-self-update
cargo +1.92.0 build --locked --target-dir target -p zecswap-cli

umask 077
./target/debug/zecswap-cli --network testnet init
```

Send TAZ to the printed `utest1…` receiving address from a wallet that supports Orchard. Check that the **spendable** balance covers the deposit, any opening fee and transaction fees.

```bash title="Check the TAZ balance"
./target/debug/zecswap-cli --network testnet status
```

For a round trip, use `10000000` (10 tUSD) in both the preview request and the forward command. A 5 tUSD forward swap leaves less than the 5 tUSD return minimum after fees. [Return swap](#use-the-payout-for-a-return-swap)

## Run a shielded swap

Refresh the preview and relayer terms before spending. Check that `expiresAt` and `feeExpiresAt` are still in the future (Unix seconds). The example allows an opening fee up to **20,000 zatoshis** and a relayer fee up to **100,000 tUSD base units**. The relayer fee must also be below the quoted `amount`. [Live relayer terms](https://api-testnet.veylor.cash/relayer/v1/terms)

This command authorizes spending. It takes a fresh quote and may pay the opening fee immediately. The flags cap those fees. If you need a hard limit on total TAZ spent or a minimum net payout, check the executable quote in your own integration before accepting. [Wallet integration](api.md)

```bash title="Authorize a forward swap"
./target/debug/zecswap-cli --network testnet swap --units 5000000 \
  --relayer "$ZECSWAP_RELAYER_URL" --max-open-fee 20000 --max-fee 100000
```

The CLI verifies the confirmed escrow on Sepolia before sending the TAZ deposit. A successful claim prints `claimed; shielded … into …` with the amount and destination. If the swap stops, keep the wallet directory and check the saved run before restarting. Running `swap` after completion starts a new swap. [Recover an interrupted swap](bridge/recovery.md)

## Use the payout for a return swap

The round-trip example uses Node.js 22 and a companion CLI to spend the forward payout from the same Railgun wallet. Follow its setup before the forward swap so the scanner starts before the first payout. Check that spendable tUSD covers the return escrow, the quoted funding fee and Railgun’s unshield fee. [Build and run the pinned round-trip example](https://github.com/ChinmayGopal931/zecSwap/tree/2d88c3ca9f1bbc9188e3e94bf8c055434ad37caa/examples/testnet-roundtrip)

Use the sizes above in place of the pinned README’s older trial sizes. After the 10 tUSD forward payout becomes spendable, the following command authorizes a **5 tUSD return**, capped at a **5.30 tUSD total debit** and a **0.25 tUSD funding fee**. Review the live terms before running it.

```bash title="Authorize a testnet return swap"
MAX_REVERSE_DEBIT=5300000 MAX_FUNDING_FEE=250000 \
  node examples/testnet-roundtrip/fund.cjs fund 5000000
```

After funding, use the companion’s `status` command to inspect the escrow. Run `settle` to authorize settlement once the full Zcash deposit is spendable. The `received; sweep … mined` message confirms the TAZ reached your wallet. [Return API](api.md#spend-the-forward-payout) · [Return-swap recovery](bridge/recovery.md#refund-a-testnet-return-swap)
