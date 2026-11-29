# Common questions

## Which address should I share for USDC?

For payment from an exchange or Ethereum wallet, open **Receive → USDC** and share the displayed Ethereum deposit address. For payment from another Railgun wallet, open **Receive → 0zkUSDC** and share the `0zk` address. Tell the sender which network you expect. [Receiving addresses](wallet/transfers.md#choose-a-receiving-address)

## Why is a fee due before I send the swap deposit?

Opening and later cancelling an unused Ethereum escrow costs the maker gas. A forward quote may include a small, nonrefundable opening fee to cover that cost and discourage abandoned requests. Your wallet checks the escrow before sending the much larger swap deposit. [Prices and fees](bridge/fees.md)

## Why does the Ethereum payout differ from the quote?

The quote shows the gross token amount. On a shielded forward swap, the authorized relayer fee comes out before shielding and Railgun’s fee can further reduce the private balance. The direct public route uses the signing account’s ETH for gas. [Read the net amount](bridge/fees.md#read-the-net-amount)

## My swap stopped updating. Should I start over?

Reopen the existing swap and let the wallet sync. A request can time out after a transaction has already been broadcast. The wallet checks whether it can finish the claim, complete a pending payout, or recover the ZEC after a refund. [Deadlines and refunds](bridge/recovery.md)

## Can an agent get a price without wallet keys?

Yes. An agent can check the testnet deployment and request a disposable quote before it accepts anything or pays a fee. The public mainnet API is coming soon. [Quote-only agent prompt](ai/index.md#ask-for-a-quote-first)

## Where can I ask for help?

Email Veylor for support, or find the community on Telegram and X. For a wallet problem, include your platform, app version and the step where it stopped. Keep your recovery phrase and signing keys private. [Email Veylor](mailto:hello@veylor.cash) · [Telegram](https://t.me/veylorwallet) · [X](https://x.com/veylorwallet)
