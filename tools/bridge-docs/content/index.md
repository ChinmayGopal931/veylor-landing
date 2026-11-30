# What is Veylor?

Veylor is a self-custodial wallet for shielded ZEC and shielded USDC. Its built-in atomic bridge lets you enter and leave Zcash without sending your ZEC through a transparent address.

You can hedge against a drop in ZEC’s price by swapping part of your balance for **0zkUSDC**, USDC shielded in Railgun on Ethereum. Hold it, pay another Railgun address privately, or swap back and receive shielded ZEC. [Shielded ZEC and 0zkUSDC](concepts/index.md)

## How the bridge settles a swap

The bridge uses **trustless escrow**. Your wallet verifies the terms on-chain. To collect the USDC on Ethereum, one party must reveal the key share the other needs to spend the ZEC on Zcash. That makes the exchange atomic. [How atomic swaps work](protocol.md)

With a transparent Zcash deposit, the destination and ZEC amount are public. Veylor keeps both shielded. During the swap, the USDC is **unshielded in a public Ethereum contract**, where anyone can see its amount and timing. Railgun keeps your resulting 0zkUSDC balance private. [What stays private?](bridge/privacy.md)

## Get started

- **[Use the wallet](wallet/index.md)**
  Install Veylor, back up your recovery phrase and receive your first payment.
- **[Integrate the bridge into your wallet](api.md#build-a-wallet-integration)**
  Use the public testnet API to quote and settle swaps from your own wallet. To try the CLI, [set up a Railgun wallet on Sepolia](quickstart.md#set-up-your-railgun-wallet).
- **[Understand the bridge](protocol.md#watch-a-forward-swap)**
  Follow a swap from the first quote to settlement or refund.
- **[Build with an AI agent](ai/index.md)**
  Load the Markdown guide and ask for a testnet quote.

## Where the funds go

| What you want to do | How to do it |
| --- | --- |
| Exchange shielded ZEC for 0zkUSDC, or swap back | Open your 0zkUSDC balance, choose **Bridge** and select the direction. |
| Pay an Ethereum address with ZEC | Swap ZEC for 0zkUSDC, then choose **Withdraw**. API clients can also request a direct USDC payout. |
| Buy shielded ZEC with USDC from an exchange | Send USDC on Ethereum to your Veylor deposit address. Once it shields, swap the 0zkUSDC for ZEC. |

## Availability

The wallet bridge runs on **mainnet** in a capped beta. Veylor is introducing a range of **5–50 USDC per swap**. Developers can request a quote and check current limits on the **public testnet API**. The public mainnet API is coming soon. [Swap size limits](bridge/fees.md#swap-size-limits) · [Testnet quickstart](quickstart.md) · [Networks and availability](networks.md) · [Wallet releases](releases.md)
