# Prices and fees

The quote gives two amounts. `depositZat` is the ZEC sent to the joint shielded address, in zatoshis (100,000,000 per ZEC). `amount` is the USDC locked on Ethereum, in base units (1,000,000 per USDC). On testnet, TAZ and tUSD use the same units.

## Swap size limits

Veylor is introducing a **5–50 USDC** range per mainnet bridge swap, in either direction. Both endpoints are inclusive. The limit applies to the **gross USDC amount in escrow**. For a ZEC-to-USDC swap, the amount you receive can be smaller after fees. For a USDC-to-ZEC swap, your wallet needs enough USDC to cover the escrow and funding fees. The ZEC equivalent moves with the quote.

The public testnet maker currently quotes **5–50 tUSD**. Makers can change their limits. Before funding, request a fresh quote on the network you intend to use and check its amount, fees and expiry. [Discover the current testnet range](../quickstart.md#discover-the-current-swap-limits)

## What you pay on each route

| Cost | ZEC to 0zkUSDC | 0zkUSDC to ZEC |
| --- | --- | --- |
| Maker’s price | The two quoted amounts set the rate. Any `networkCost` is already included. | The same pricing rule applies. |
| Opening fee | If the quote includes `openFee.zat`, you pay it separately in ZEC before the maker opens escrow. | No opening fee. You fund escrow first. |
| Relayer | The relayer pays Ethereum gas. Its authorized fee comes out of the USDC payout. | Sponsored funding costs the quoted `reverseFunding.fee`. The relayer covers the ready transaction. A refund payout carries its own authorized fee. |
| Railgun | The shield fee applies when USDC enters Railgun. | You pay to unshield USDC to fund escrow. A refund entering Railgun incurs a shield fee. |
| Zcash | You pay a transaction fee on the ZEC deposit, any separate opening fee payment and any refund sweep. | The final transfer to your wallet deducts a Zcash fee from the maker’s deposit. |

## Read the net amount

For a forward swap, add the ZEC deposit, any opening fee and the Zcash transaction fees to get the total spend. For example, a testnet quote for **5 tUSD** with a **0.1 tUSD** relayer fee sends **4.9 tUSD** into Railgun before its shield fee. [Preview a testnet quote](../quickstart.md#preview-a-quote)

An API client using a direct public payout pays Ethereum gas from its signing account and skips the relayer and shielding fees. [Direct USDC payout](../protocol.md#direct-usdc-payout)

## If the swap expires or refunds

A forward opening fee pays for the maker’s gas and stays with the maker even if the swap expires, refunds or never opens. Review it separately from the deposit, which the wallet sends only after it verifies the escrow. [Deadlines and refunds](recovery.md)
