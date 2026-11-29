# Railgun screening

When USDC enters Railgun, its **Private Proofs of Innocence (PPOI)** system checks the public shielding transaction and its source address against lists of flagged activity. This applies to USDC deposits and to ZEC swaps that pay out in 0zkUSDC. Each new shield goes through screening, even if you have used the same wallet before. The proof keeps your receiving `0zk` address, private balance and payment history private. [How Railgun’s private proofs work](https://docs.railgun.org/wiki/assurance/private-proofs-of-innocence)

## When can I spend my funds?

Allow **about one hour on Ethereum mainnet** or **about one minute on Sepolia** after the shield confirms. Veylor shows newly shielded funds under **Arriving**. Keep the wallet open so it can sync and check with Railgun’s proof service. Once the amount moves to **Available**, you can send it, withdraw it or swap it back to ZEC. [Veylor’s network timing estimates](https://github.com/ChinmayGopal931/vizor-fork/blob/d2a6430e9cfac488dc685c4b13cd62a591908ad9/rust/src/wallet/private_usd/deployment.rs)

If you see **Processing · screening delayed**, Veylor is still waiting for Railgun’s proof service. Leave the original deposit or swap in place. If you see **Screening refused** on a bridge payout, contact Veylor support with the Ethereum transaction hash. [Contact Veylor](../contact.md)
