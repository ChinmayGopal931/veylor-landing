# How atomic swaps work

Veylor’s bridge exchanges shielded ZEC on Zcash for USDC held in Railgun on Ethereum (0zkUSDC), in either direction. The **maker** quotes a price and supplies the asset you want. [Shielded ZEC and 0zkUSDC](concepts/index.md)

## What makes the swap atomic?

An Ethereum contract holds the USDC in escrow. On Zcash, your wallet and the maker each generate a secret key share. They prove they know their shares and combine the public keys to derive a fresh shielded address. Spending its ZEC takes both secrets.

Claiming the USDC reveals the share the other party needs to collect the ZEC. Refunding the USDC reveals the share the original ZEC sender needs to recover it. The contract checks each revealed share against its public key on the Pallas curve and accepts only one outcome. That ties settlement of both assets to the same reveal, which makes the swap **atomic**. The final transfer into your wallet can confirm later. [Protocol source on GitHub](https://github.com/ChinmayGopal931/zecSwap) · [Veylor’s protocol walkthrough on the Zcash forum](https://forum.zcashcommunity.com/t/veylor-a-new-zcash-wallet-with-a-shielded-atomic-bridge/59040)

## From shielded ZEC to 0zkUSDC

1. The maker quotes the swap and may charge a separate, nonrefundable opening fee. Once the maker locks the USDC, your wallet checks the amount, deadlines and Railgun payout note against the quote. Only then does it send ZEC to the joint address. [Prices and fees](bridge/fees.md)
2. Once the ZEC confirms, the maker marks the swap **ready** and gives up its right to cancel early. Your claim reveals your share, giving the maker access to the ZEC.
3. A **relayer** submits the Ethereum payout. The contract sends USDC to the Railgun note your wallet chose, less the relayer fee you authorized.

## Watch a forward swap

Choose the settlement or refund path to follow the same deposit through both chains.

[Open the interactive swap walkthrough](https://veylor.cash/how-it-works/#how)

## From 0zkUSDC to shielded ZEC

1. You authorize funding. Your wallet moves USDC out of Railgun and into the agreed escrow in one Ethereum transaction. The maker checks the escrow and sends ZEC to the joint address.
2. Your wallet scans Zcash until the **full quoted deposit is confirmed and spendable**. Only then can you authorize settlement. Until you do, the maker has no claim on your USDC.
3. The maker claims the USDC and reveals its share. Your wallet combines the two shares and moves the ZEC to a fresh shielded address you control. This final transfer pays a Zcash network fee. [Wallet swap guide](wallet/swaps.md)

## How claims and refunds avoid a race

Ethereum block time and the swap’s state determine which side may reveal a share. Claim and refund windows never overlap. Your wallet checks the latest block before it submits a reveal. On mainnet, services send reveals privately to keep shares out of the public mempool while a transaction is pending. [Deadlines and refunds](bridge/recovery.md)

## When you rely on a service

The escrow is **trustless** with respect to the maker. Your wallet can check the locked funds on-chain, and the contract enforces the agreed claim and refund terms. The mainnet beta relies on one maker for quotes and liquidity. The protocol assumes the relayer acts independently of that maker. [Deployed bridge contracts](networks.md#bridge-contracts)

For ZEC to 0zkUSDC, **Let the relayer claim for me** is on by default. After the maker’s ready transaction confirms, the wallet gives the relayer your share so it can claim while you’re offline. You trust it to submit in time. If it holds your share through a maker refund, it can gain access to the deposited ZEC. Turning this setting off keeps the share with your wallet until it submits its claim.

<a id="direct-payout-in-regular-usdc"></a>

## Direct USDC payout

A bridge API client can request a public payout to its signing Ethereum account by omitting `payoutNote`. The direct-payout CLI uses this account to pay gas for `claim` and then `payoutTo` on the swap contract. The second transaction transfers the tokens to the account. The address and amount are public. In Veylor, the bridge pays 0zkUSDC into Railgun, where you can choose **Withdraw** to send USDC to an Ethereum address. [Receive, send and withdraw](wallet/transfers.md)
