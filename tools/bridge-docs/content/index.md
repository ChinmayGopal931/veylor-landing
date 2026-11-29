# Veylor bridge

Veylor lets you swap **shielded ZEC on Zcash** for **USDC shielded on Ethereum**, in either direction. Use the Veylor wallet to make a swap, or integrate the protocol into your own wallet.

## Where the funds go

| You start with | You receive |
| --- | --- |
| Shielded ZEC in your Zcash wallet | **0zkUSDC** at your Railgun address on Ethereum. |
| 0zkUSDC in your Railgun wallet | Shielded ZEC in your own Zcash wallet. |

Railgun is the shielded pool on the Ethereum side. **0zkUSDC** is Veylor’s name for USDC held there. During a swap the ZEC stays in Zcash’s shielded pool. Ethereum records the swap contract and escrow activity publicly. [How Veylor bridges the two chains](https://veylor.cash/how-it-works/)

## Use the wallet

Veylor is self-custodial. Your wallet holds the keys that authorize Zcash payments and access your Railgun balance. One recovery phrase restores both balances. The maker supplies the other side of a trade, and the relayer submits authorized Ethereum transactions. Neither needs your recovery phrase. [Get the Veylor wallet](https://veylor.cash/releases/)

## Try the bridge on testnet

The quickstart uses **TAZ** on Zcash testnet and **tUSD** on Ethereum Sepolia. Start by asking the maker for a quote. You can inspect the deposit, fees, expiry and expected payout before funding a test wallet. [Open the testnet quickstart](quickstart.md)

For a first agent task, ask it to **fetch one testnet quote, report the TAZ deposit, any nonrefundable fee, the tUSD available for shielding after the relayer’s fee, and the expiry, then stop before spending**. Agents can read the complete introduction, protocol, quickstart and API reference in one request. [Full guide for agents](https://docs.veylor.cash/llms.txt)

## Understand a swap before building

A forward swap can involve two distinct payments on Zcash. The maker may ask for a small fee to cover the cost of opening escrow. The wallet sends the principal only after verifying that the promised tokens are locked. In the reverse direction, the wallet funds Ethereum escrow first and approves settlement only after it can see the ZEC on Zcash. [Follow both directions and their refund paths](protocol.md)

Use the API reference when implementing a wallet. It maps the HTTP requests to the client checks and saved state needed to finish or recover a swap. [Wallet integration and API reference](api.md)
