# Testnet quickstart

Swap testnet ZEC (**TAZ**) for Sepolia **tUSD**, or swap back. Choose **USDC** for a public Ethereum account or **0zkUSDC** for a private Railgun balance. [Preview a price](#preview-a-quote) before funding a wallet.

??? example "First time? Set up the testnet CLI"

    **1. Build the CLI.** On Linux or macOS, install Git, rustup and a C/C++ toolchain. On Debian, also install `make`, `g++`, `pkg-config` and `libssl-dev`. Run the following commands in one terminal. The checkout includes the public Railgun balance reader and return-swap example. It builds Zcash transactions for NU8, which Zcash testnet activated at block 4,726,000. Builds of earlier revisions can't send TAZ. If you set up before December 16, run `git fetch` in your checkout, check out this revision and build the CLI and the return-swap client again.

    ```bash title="Download and build"
    git clone https://github.com/ChinmayGopal931/zecSwap.git
    cd zecSwap
    git checkout --detach 0bfb52f5f964b417ffff10726cc25dc6d28cd120
    rustup toolchain install 1.92.0 --profile minimal
    cargo +1.92.0 build --locked --target-dir target -p zecswap-cli
    ```

    <a id="connect-to-testnet"></a>

    **2. Connect to testnet.** Copy these settings into the same terminal. Check both discovery responses before proceeding. The maker and relayer must report chain ID `11155111` and the swap contract below. The maker also reports the token address. [Maker info](https://api-testnet.veylor.cash/maker/v1/info) · [Relayer terms](https://api-testnet.veylor.cash/relayer/v1/terms) · [Network details](networks.md)

    ```bash title="Sepolia settings"
    export ZECSWAP_MAKER_URL=https://api-testnet.veylor.cash/maker
    export ZECSWAP_RELAYER_URL=https://api-testnet.veylor.cash/relayer
    export EVM_RPC_URL=https://ethereum-sepolia-rpc.publicnode.com
    export ZECSWAP_CONTRACT=0x62ce626c5a30528b8ee33145d491785082a6cf8a
    export ZECSWAP_TOKEN=0x64c4a5cb09fe0b706d4cf24dc0a45fff275d727c
    export ZECSWAP_CLI_DIR="$HOME/.veylor/bridge-testnet"
    ```

    With `curl` and `jq` installed, both checks below should print `true`. If either fails, stop and check the deployment before funding.

    ```bash title="Verify the deployment"
    curl -fsS "$ZECSWAP_MAKER_URL/v1/info" | jq -se --arg contract "$ZECSWAP_CONTRACT" --arg token "$ZECSWAP_TOKEN" '
      length == 1 and (.[0] | .zcashNetwork == "testnet" and .chainId == 11155111 and
      .contract == $contract and .token == $token and .contractKind == "windows" and
      .minWindow == 1800 and .lateWindow == 3600 and .reverseEnabled == true)'
    curl -fsS "$ZECSWAP_RELAYER_URL/v1/terms" | jq -se --arg contract "$ZECSWAP_CONTRACT" '
      length == 1 and (.[0] | .chainId == 11155111 and .contract == $contract and
      .contractKind == "windows" and .minWindow == 1800 and .lateWindow == 3600)'
    ```

    <a id="fund-a-test-wallet"></a>

    **3. Create your test wallet.** Create the wallet folder with owner-only access. Run `init` once and back up that folder privately. Its seed controls both your Zcash and Railgun balances. If you already have a test wallet, set `ZECSWAP_CLI_DIR` to its folder and continue with `status`.

    ```bash title="Create a wallet"
    mkdir -p -m 700 "$ZECSWAP_CLI_DIR"
    ./target/debug/zecswap-cli --network testnet init
    ```

    To swap TAZ, send test coins to the printed `utest1…` address. Check that your **spendable** balance covers the quoted deposit, opening fee and Zcash transaction fees. [Where to get TAZ](https://zcash.readthedocs.io/en/latest/rtd_pages/testnet_guide.html#using)

    ```bash title="Check your TAZ balance"
    ./target/debug/zecswap-cli --network testnet status
    ```

??? example "Using Railgun? Open your 0zk wallet"

    <a id="set-up-your-railgun-wallet"></a>

    **1. Install the balance reader.** From the `zecSwap` folder, use Node.js 22 and npm to install the packages from the public checkout. The reader opens the Railgun wallet belonging to your CLI seed.

    ```bash title="Install the reader"
    npm ci --prefix crates/zecswap-railgun/engine
    export RAILGUN_ARTIFACTS="$ZECSWAP_CLI_DIR/railgun-artifacts"
    ```

    **2. Pick the first block to scan.** For a new wallet, open [Sepolia’s latest blocks](https://eth-sepolia.blockscout.com/blocks) **before your first payout**. Copy the newest block number. Replace the example number below with yours, without commas, and keep it with your wallet backup. For an existing wallet, use its saved number or a block from before its first payout.

    ```bash title="Example starting block"
    export RAILGUN_CREATION_BLOCK=12240000
    ```

    **3. Show your receiving address.** Run the reader in the same terminal. Look for `address` starting with `0zk`. A fresh wallet shows `"spendable":"0"`. When you reopen the terminal, use the same wallet folder, settings and block number. [Reader source](https://github.com/ChinmayGopal931/zecSwap/blob/0bfb52f5f964b417ffff10726cc25dc6d28cd120/examples/testnet-roundtrip/fund.cjs)

    ```bash title="Show your Railgun address and balance"
    node examples/testnet-roundtrip/fund.cjs balance
    ```

## Choose a swap

=== "ZEC → 0zkUSDC"

    Send **TAZ** and receive **shielded tUSD** at your CLI wallet’s `0zk` address. The relayer pays the Sepolia gas.

    **1. Check the price.** [Preview a quote](#preview-a-quote) and check the [relayer’s fee](https://api-testnet.veylor.cash/relayer/v1/terms). The example swaps for 5 tUSD before fees. To try the return trip too, use `10000000` (10 tUSD) in both the quote and swap commands so you have enough left to send 5 tUSD back.

    <a id="run-a-shielded-swap"></a>

    **2. Run the swap.** This authorizes spending. The CLI gets a fresh quote and may pay the opening fee immediately. The two fee caps below allow up to 20,000 zatoshis to open the swap and 0.1 tUSD for the relayer. The CLI verifies escrow before paying the TAZ deposit. [Prices and fees](bridge/fees.md)

    ```bash title="Swap TAZ for shielded tUSD"
    ./target/debug/zecswap-cli --network testnet swap --units 5000000 \
      --relayer "$ZECSWAP_RELAYER_URL" --max-open-fee 20000 --max-fee 100000
    ```

    <a id="check-the-shielded-payout"></a>

    **3. Check what arrived.** The claim prints the `0zk` destination. Compare it with the address in the balance reader. A payment may appear in `held` during screening. Once it clears, `spendable` includes it. The reader uses 1,000,000 base units per tUSD. [Railgun screening](concepts/screening.md)

    ```bash title="Check your shielded balance"
    node examples/testnet-roundtrip/fund.cjs balance
    ```

=== "0zkUSDC → ZEC"

    <a id="use-the-payout-for-a-return-swap"></a>

    Send **shielded tUSD** from your Railgun wallet and receive **shielded TAZ**. Use the same wallet, terminal settings and starting block as the forward swap.

    **1. Check what you can spend.** For a 5 tUSD return, your `spendable` balance must cover 5 tUSD plus the funding and Railgun unshield fees. A 5 tUSD forward swap alone leaves too little after fees. [Live funding terms](https://api-testnet.veylor.cash/relayer/v1/terms)

    ```bash title="Read your spendable tUSD"
    node examples/testnet-roundtrip/fund.cjs balance
    ```

    **2. Build the return-swap CLI.** Run this once from the `zecSwap` folder. [Public return-swap example](https://github.com/ChinmayGopal931/zecSwap/tree/0bfb52f5f964b417ffff10726cc25dc6d28cd120/examples/testnet-roundtrip)

    ```bash title="Build the return client"
    cargo +1.92.0 build --locked --target-dir target --manifest-path examples/testnet-roundtrip/Cargo.toml
    export REVERSE_BIN="$PWD/target/debug/veylor-reverse"
    ```

    **3. Fund the swap.** This command authorizes a 5 tUSD swap. It caps the total debit at 5.30 tUSD and the funding fee at 0.25 tUSD.

    ```bash title="Fund a 5 tUSD return"
    MAX_REVERSE_DEBIT=5300000 MAX_FUNDING_FEE=250000 \
      node examples/testnet-roundtrip/fund.cjs fund 5000000
    ```

    **4. Receive your TAZ.** Run `status` to see the escrow. Run `settle` to authorize settlement once the full deposit is spendable. Look for `received; sweep … mined` to confirm the TAZ reached your wallet. [Return-swap recovery](bridge/recovery.md#refund-a-testnet-return-swap)

    ```bash title="Check and settle"
    ./target/debug/veylor-reverse status
    ./target/debug/veylor-reverse settle
    ```

=== "ZEC → USDC"

    <a id="receive-public-tusd"></a>

    Send **TAZ** and receive **public tUSD** in your signing Ethereum account. Its address and payout amount are visible on Sepolia. This route only needs the Zcash wallet and a Sepolia account.

    **1. Install the direct-payout CLI.** This public revision supports the Sepolia contract’s `payoutTo` function. It installs alongside the shielded-swap tools.

    ```bash title="Install the direct-payout client"
    cargo +1.92.0 install --locked --git https://github.com/ChinmayGopal931/zecSwap.git \
      --rev 2b8b84cbe46ee09bd9d3fc990de543afd474479d \
      --root "$ZECSWAP_CLI_DIR/public-cli" zecswap-cli
    ```

    **2. Prepare the receiving account.** Set `USER_PRIVATE_KEY` locally to the key for your test-only Sepolia account. Fund that account with Sepolia ETH for gas. Use a Sepolia RPC you trust with the claim.

    **3. Run the swap.** [Preview the price](#preview-a-quote) first. The command below turns off the relayer for this swap and authorizes a fresh 5 tUSD swap with an opening fee up to 20,000 zatoshis.

    ```bash title="Swap TAZ for public tUSD"
    env -u ZECSWAP_RELAYER_URL "$ZECSWAP_CLI_DIR/public-cli/bin/zecswap-cli" \
      --network testnet swap --units 5000000 --max-open-fee 20000
    ```

    Check the tUSD balance of your signing account on Sepolia after the claim. [How direct payouts work](protocol.md#direct-usdc-payout)

=== "USDC → ZEC"

    <a id="swap-public-usdc-for-zec"></a>

    Pay **public tUSD** from a Sepolia account and receive **shielded TAZ** in your CLI wallet. Your Ethereum address and the amount you pay are public. Your account pays gas in Sepolia ETH.

    **1. Prepare both wallets.** Complete **Set up the testnet CLI** above. Use a test-only Ethereum account holding at least 5 tUSD and some Sepolia ETH. You can receive public tUSD with [ZEC → USDC](#receive-public-tusd). Keep a [Sepolia block number](https://eth-sepolia.blockscout.com/blocks) from before funding. If you need a refund, it goes to the CLI wallet’s **0zkUSDC** balance. You can then use **Open your 0zk wallet** above to find it.

    Use one return swap per CLI wallet folder. If you already used this folder for a return swap, keep it for recovery and create a fresh test wallet in a different folder.

    **2. Build the return client.** Run this from the public `zecSwap` checkout.

    ```bash title="Build the return client"
    cargo +1.92.0 build --locked --target-dir target --manifest-path examples/testnet-roundtrip/Cargo.toml
    ```

    **3. Fund the swap.** In Bash or Zsh, run `read -rs USER_PRIVATE_KEY`, paste your test account’s private key into the hidden input, then press Enter. Run the commands below. The CLI shows your funding address, the TAZ quote before the sweep fee, and your refund address. Type `fund` to continue. It approves 5 tUSD if needed, then transfers 5 tUSD into escrow.

    ```bash title="Fund from your Sepolia account"
    export USER_PRIVATE_KEY
    ./target/debug/veylor-reverse fund-from-wallet --units 5000000
    unset USER_PRIVATE_KEY
    ```

    **4. Receive your TAZ.** Keep the same wallet folder. Run the command below to watch for the maker’s Zcash deposit and sweep it to your shielded address. Look for `received; sweep … mined`.

    ```bash title="Receive shielded TAZ"
    ./target/debug/veylor-reverse settle
    ```

    After an interruption, run `./target/debug/veylor-reverse status`. To resume funding, repeat step 3 with the same account and amount. Once escrow opens, continue with step 4. If the quote expires before escrow opens, check the contract’s token allowance in your Ethereum wallet and revoke any unused approval. [Deadlines and refunds](bridge/recovery.md#refund-a-testnet-return-swap)

If a swap stops, keep its wallet folder and check the saved run before repeating a command. Running a forward swap command after completion starts a new swap. [Recover an interrupted swap](bridge/recovery.md)

## Quotes and limits

??? example "Preview a quote for 5 tUSD"

    <a id="preview-a-quote"></a>

    You only need `curl`. This placeholder address lets you check the price without signing or sending funds. Leave the preview to expire. The CLI requests its own quote when you run a swap.

    ```bash title="Request a testnet quote"
    curl -sS --fail-with-body https://api-testnet.veylor.cash/maker/v1/quote \
      -H 'Content-Type: application/json' \
      --data '{"units":5000000,"payout":"0x0000000000000000000000000000000000000001"}'
    ```

    ```json title="Example quote · selected fields"
    {
      "amount": "5000000",
      "depositZat": 696768,
      "openFee": {
        "zat": 20000,
        "address": "utest1hly5nu0c9jq5gwrrthaflv3e2wvkh784ztf2u367uzddpjwytusuw30dx4r0thpyclr6es4tv376wvev4fgdx6ahz074lt2wegna2s7l"
      },
      "expiresAt": 1795996377
    }
    ```

    This quote has expired. Pay an opening fee only to the address in your own fresh quote. In this example, the deposit is **0.00696768 TAZ** and the opening fee is **0.0002 TAZ**. Any `networkCost` is already in the price. A relayer fee of 0.1 tUSD leaves 4.9 tUSD to shield before Railgun’s fee. Check the live quote and fee expiry before spending. The CLI caps fees. For a hard cap on total TAZ or a minimum payout, validate the executable quote in your integration. [Quote fields](api/endpoints/quote-forward.md) · [Wallet integration](api.md)

??? example "Check the maker’s current swap limits"

    <a id="discover-the-current-swap-limits"></a>

    Requesting a single base unit shows the maker’s current range. It needs no funds.

    ```bash title="Request the range"
    curl -sS https://api-testnet.veylor.cash/maker/v1/quote \
      -H 'Content-Type: application/json' \
      --data '{"units":1,"payout":"0x0000000000000000000000000000000000000001"}'
    ```

    An observed HTTP `400` response was `{"code":"rejected","error":"1 units is outside the quotable range, 5000000 to 50000000"}`. That means **5–50 tUSD**, inclusive. Both directions share this size policy. An HTTP `200` quote has a price and expiry. HTTP `503` can also mean stale prices, service throttling or a delayed watchtower. Read the error code and honor `Retry-After` when supplied. Size limits are reported in the human-readable message and can change. [Forward quote](api/endpoints/quote-forward.md) · [Reverse quote](api/endpoints/quote-reverse.md)
