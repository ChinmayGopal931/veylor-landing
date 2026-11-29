# Common questions

## How does Veylor’s bridge compare with NEAR Intents?

NEAR Intents supports many assets and chains. Its Zcash route uses transparent addresses. If you pay from shielded ZEC, the transfer to the deposit address exposes that address and the amount on Zcash. In the other direction, NEAR Intents pays ZEC to a transparent address. [NEAR Intents supported addresses](https://docs.near-intents.org/resources/chain-support)

Veylor’s **Bridge** is specifically for shielded ZEC and 0zkUSDC. It spends and receives ZEC inside the shielded pool, so the Zcash chain keeps the addresses and amount private in both directions. The USDC leg settles in public escrow on Ethereum, where the amount and timing are visible. [Bridge privacy](bridge/privacy.md) · [Compare the swap routes](https://veylor.cash/how-it-works/#compare)

## Which address should I share for USDC?

For payment from an exchange or Ethereum wallet, open **Receive → USDC** and share the displayed Ethereum deposit address. For payment from another Railgun wallet, open **Receive → 0zkUSDC** and share the `0zk` address. Tell the sender which network you expect. [Receiving addresses](wallet/transfers.md#choose-a-receiving-address)

## Why can I see my USDC before I can spend it?

Veylor has found your note. **Arriving** means a new shield is awaiting Railgun screening. **Processing** can mean the sending wallet is preparing a proof or the screening node is validating it. You can spend the amount marked **Available**. [Read the balance rows](concepts/screening.md#when-can-i-spend-my-funds) · [Read the sync progress](concepts/wallet-sync.md#what-the-railgun-sync-line-means)

## Why is a fee due before I send the swap deposit?

Opening and later cancelling an unused Ethereum escrow costs the maker gas. A forward quote may include a small, nonrefundable opening fee to cover that cost and discourage abandoned requests. Your wallet checks the escrow before sending the much larger swap deposit. [Prices and fees](bridge/fees.md)

## Why does the Ethereum payout differ from the quote?

The quote shows the gross token amount. On a shielded forward swap, the authorized relayer fee comes out before shielding and Railgun’s fee can further reduce the private balance. The direct public route uses the signing account’s ETH for gas. [Read the net amount](bridge/fees.md#read-the-net-amount)

## My swap stopped updating. Should I start over?

Reopen the existing swap and let the wallet sync. A request can time out after a transaction has already been broadcast. The wallet checks whether it can finish the claim, complete a pending payout, or recover the ZEC after a refund. [Deadlines and refunds](bridge/recovery.md)

## Can an agent get a price without wallet keys?

Yes. An agent can check the testnet deployment and request a disposable quote before it accepts anything or pays a fee. The public mainnet API is coming soon. [Quote-only agent prompt](ai/index.md#ask-for-a-quote-first)

## Where can I ask for help?

Contact Veylor for help with a wallet, swap or download. Include your platform, app version and the last step you completed. [Contact Veylor](contact.md)
