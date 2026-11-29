# Railgun screening

An Ethereum confirmation tells you that a shield landed. Veylor shows the funds as **Available** once it finds the note and Railgun’s screening system accepts it. This applies both to USDC you deposit from a public address and to a bridge swap that pays you in 0zkUSDC.

**Private Proofs of Innocence (PPOI)** let a wallet show that the shields behind a payment passed checks against a provider’s list of flagged addresses or transactions, while keeping the payment history private. List providers use public data. The proof carries that result forward when someone spends the funds privately. Its scope is the provider’s dataset. An exchange can still apply its own policies. [Railgun’s PPOI protocol](https://docs.railgun.org/wiki/assurance/private-proofs-of-innocence) · [Anon on compliance and POI](https://docs.anon.inc/security/compliance)

## When can I spend my funds?

For a **new shield**, Veylor estimates **about one hour on Ethereum mainnet** or **about one minute on Sepolia** from confirmation. The percentage beside **Arriving** measures how much of that usual wait has elapsed. The screening service still has to accept the shield and the wallet has to learn the result. [Veylor’s network timing estimates](https://github.com/ChinmayGopal931/vizor-fork/blob/d2a6430e9cfac488dc685c4b13cd62a591908ad9/rust/src/wallet/private_usd/deployment.rs)

| Balance row | What it means | What you can do |
| --- | --- | --- |
| **Arriving** | The wallet found a new shield that is still in its screening period or awaiting acceptance. | Let Veylor sync again. **Taking longer than usual** means the expected time has elapsed. |
| **Processing** | A private payment you received, or change from your own send, still needs a proof or is waiting for that proof to be accepted. | The sending wallet supplies the proof. For your own change, keep Veylor open and unlocked so it can finish. |
| **Processing · screening delayed** | Screening checks or proof submission have run into a delay. | Veylor retries while open. Leave the original payment in place. |
| **Available** | The wallet recognizes the unspent notes and their screening has cleared. | You can send, withdraw or swap this amount. |
| **Screening refused** | The screening system has refused the shield. The funds can only return to the original shielding address, which can be a Veylor contract vault. | For a bridge payout, contact support with the Ethereum transaction hash. If a public USDC deposit has already returned to its vault and appears under **Refunds**, open **Recover deposit** to review the fee and shield it again. |

## Why does my change need a proof?

A private send can spend a note worth more than the payment and fee. The transaction creates new notes for the recipient and for your change. Your wallet catches up on the Railgun transaction list, downloads proving files if needed, then builds and submits proofs for the outputs. The recipient can see the payment before that work finishes. This step has no fixed one-hour countdown. Other funds already marked **Available** can still be used. [Veylor’s balance states](https://github.com/ChinmayGopal931/vizor-fork/blob/d2a6430e9cfac488dc685c4b13cd62a591908ad9/lib/src/features/private_usd/models/private_usd_balances.dart) · [Where screening requests go](proof-service.md) · [Contact Veylor](../contact.md)
