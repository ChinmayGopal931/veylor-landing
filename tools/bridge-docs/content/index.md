# What is Veylor?

Veylor is an open-source, self-custodial Zcash wallet with an atomic bridge to Ethereum. You can swap shielded ZEC for USDC in Railgun’s shielded pool and back. Veylor calls that private USDC balance **0zkUSDC**.

## Get started

- **[Use the wallet](wallet/index.md)**
  Install Veylor, back up your recovery phrase and receive your first payment.
- **[Build with the API](quickstart.md)**
  Get a testnet quote for TAZ to Sepolia tUSD before funding a wallet.
- **[Understand the bridge](protocol.md#watch-a-forward-swap)**
  Follow a swap from the first quote to settlement or refund.
- **[Build with an AI agent](ai/index.md)**
  Load the Markdown guide and ask for a testnet quote.

## Where the funds go

| You start with | You want to receive | How to get there |
| --- | --- | --- |
| Shielded ZEC | **0zkUSDC** in Railgun | Swap in Veylor. The payout goes into your wallet’s shielded Ethereum balance. |
| Shielded ZEC | **Regular USDC** at a public Ethereum address | In Veylor, swap and then choose **Withdraw**. An API client can also choose a direct payout to its signing Ethereum account. |
| **0zkUSDC** in Railgun | **Shielded ZEC** | Start a reverse swap. Your wallet verifies the Zcash deposit before authorizing settlement. |
| **Regular USDC** in an Ethereum wallet or exchange | **Shielded ZEC** | Send USDC on Ethereum to your Veylor deposit address. Once it shields, swap the resulting 0zkUSDC for ZEC. |

ZEC stays in Zcash’s shielded pool throughout a bridge swap. On Ethereum, the escrow amount and timing are public. A public USDC withdrawal also exposes its destination and amount. [What stays private?](bridge/privacy.md)

## Availability

The wallet and its bridge run on mainnet in a capped beta. The public developer API is available on **testnet**. The public **mainnet API is coming soon**. [Downloads and release notes](releases.md) · [Networks and availability](networks.md) · [Common questions](faq.md)
