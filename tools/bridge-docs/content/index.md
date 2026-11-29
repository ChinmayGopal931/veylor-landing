# Veylor bridge

Veylor is a self-custodial wallet and a bridge between Zcash and Ethereum. You can swap shielded ZEC for USDC on Ethereum, or swap USDC held in Railgun back to shielded ZEC.

## Where the funds go

| You start with | You receive | How |
| --- | --- | --- |
| Shielded ZEC | **0zkUSDC** in your Railgun balance | The Veylor wallet’s swap shields the payout to your `0zk` address. |
| Shielded ZEC | **Regular USDC** at a public Ethereum `0x` address | In Veylor, complete the shielded swap, then choose **Withdraw**. The bridge API also supports a direct payout to the signing Ethereum account. |
| **0zkUSDC** in Railgun | **Shielded ZEC** in your Zcash wallet | Start a reverse swap using your Railgun balance. |

**0zkUSDC** is Veylor’s name for USDC held in Railgun’s shielded pool on Ethereum. A regular USDC payout or withdrawal makes the recipient address and amount visible on Ethereum. The ZEC side stays in Zcash’s shielded pool. Ethereum escrow activity is public for both payout routes. [How Veylor bridges the two chains](https://veylor.cash/how-it-works/)

## Use the wallet

Veylor is self-custodial. Your wallet holds the keys that authorize Zcash payments and access your Railgun balance. One recovery phrase restores both balances. The maker supplies the other side of a trade, and the relayer submits authorized Ethereum transactions. Neither needs your recovery phrase. [Get the Veylor wallet](https://veylor.cash/releases/)

The wallet’s **Receive** screen also accepts both forms of USDC without a bridge swap. Choose **0zkUSDC** for a transfer from another Railgun wallet and share your `0zk` address. Choose **USDC** for a transfer from an exchange or Ethereum wallet and share your Veylor `0x` deposit address. Veylor shields eligible deposits into your Railgun balance for a fee. You can then use that balance to buy shielded ZEC. [Receiving USDC in Veylor](https://veylor.cash/#paid)

## Try the bridge on testnet

The quickstart uses **TAZ** on Zcash testnet and **tUSD** on Ethereum Sepolia. Start by asking the maker for a quote. You can inspect the deposit, fees, expiry and expected payout before funding a test wallet. [Open the testnet quickstart](quickstart.md)

For a first agent task, ask it to **fetch one testnet quote, report the TAZ deposit, any nonrefundable fee, the tUSD available for shielding after the relayer’s fee, and the expiry, then stop before spending**. Agents can read the complete introduction, protocol, quickstart and API reference in one request. [Full guide for agents](https://docs.veylor.cash/llm.txt)

## Understand a swap before building

A forward swap can involve two distinct payments on Zcash. The maker may ask for a small fee to cover the cost of opening escrow. The wallet sends the principal only after verifying that the promised tokens are locked. In the reverse direction, the wallet funds Ethereum escrow first and approves settlement only after it can see the ZEC on Zcash. [Follow both directions and their refund paths](protocol.md)

Use the API reference when implementing a wallet. It maps the HTTP requests to the client checks and saved state needed to finish or recover a swap. [Wallet integration and API reference](api.md)
