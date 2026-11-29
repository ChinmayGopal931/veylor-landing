# How the shielded bridge works

Veylor lets you exchange shielded ZEC on Zcash for USDC on Ethereum and swap back. The wallet calls USDC held in Railgun **0zkUSDC**. You can receive it at your own Railgun `0zk` address, send it to another Railgun wallet, or withdraw regular USDC to an Ethereum address. On testnet the two assets are **TAZ** on Zcash testnet and **tUSD** on Ethereum Sepolia. Both are test assets. [Veylor wallet](https://veylor.cash/)

## Where the funds and keys live

The **maker** quotes an exchange rate and supplies the asset you want to receive. Each swap uses a public Ethereum contract to hold the tokens under agreed terms. On Zcash, the ZEC moves to a fresh shielded Orchard address. Its spending key has two shares. Your wallet holds one, the maker holds the other, and spending from this joint address requires both.

The contract can verify a revealed share against its public counterpart. To claim the tokens, one side reveals the share the other side needs to spend the ZEC. On refund, whoever supplied the tokens reveals their share so the original ZEC sender can recover the deposit. This is what makes the exchange **atomic** across two chains. The transactions still happen at different times, and the wallet follows them through to the final payout or refund. [Protocol overview](https://github.com/ChinmayGopal931/zecSwap/blob/2470b7cf535185e837bfe5af5e641ea2c964a23f/README.md)

Your wallet keeps its recovery phrase and long-term spending keys locally. The maker can view the joint Zcash account to verify payment. A **relayer** submits signed actions on Ethereum, so a relayed payout can reach your private balance even if you hold no ETH. Railgun shields balances and transfers inside its pool. The Ethereum escrow amount, its timing, and token movements into or out of Railgun are public. The services you contact also see the requests they handle. [Wallet privacy policy](https://veylor.cash/privacy/)

## From shielded ZEC to 0zkUSDC

The Veylor wallet uses this route for swaps. For regular USDC, you can withdraw from your resulting Railgun balance to an Ethereum address. A client integrating the protocol can also choose a public payout when requesting the quote.

1. **Get a quote.** The wallet creates a fresh Railgun payout note so only its keys can spend the tokens it receives. The maker quotes a ZEC deposit and a gross token amount and proves it knows its share. The wallet checks the network, contract, token and proof. If the quote asks for an open fee, the wallet checks and pays it before accepting.
2. **Open and check the escrow.** The wallet accepts with proof of its own share. The maker locks the quoted tokens on Ethereum. Before sending the ZEC deposit, the wallet reads the confirmed contract state itself. It checks the amount, parties, public shares, deadlines and commitment to its chosen payout note.
3. **Deposit the ZEC.** The wallet sends the quoted amount to the joint shielded address. After the deposit confirms on Zcash, the maker marks the swap **ready** on Ethereum. This gives up its right to cancel early.
4. **Claim and receive.** In the claim window the relayer submits the wallet’s claim, revealing its per-swap share. The maker can now combine both shares and move the ZEC to its own shielded wallet. A separate payout sends the tokens through the swap’s vault into the committed Railgun note, after deducting the authorized relayer fee. The wallet can follow the payout even if the claim has already settled. [Forward wallet client](https://github.com/ChinmayGopal931/zecSwap/blob/2470b7cf535185e837bfe5af5e641ea2c964a23f/crates/zecswap-client/src/user.rs)

## Direct payout in regular USDC

A forward swap can pay regular USDC directly to the Ethereum account that signs the claim and withdrawal. The client quotes using that account’s `0x` address and omits `payoutNote`. It checks that the escrow matches the quote before sending ZEC. When the claim settles, the contract credits the account. The client then withdraws the tokens to that account. The address and amount are public. The account needs ETH for gas on both transactions. This route skips Railgun shielding and the relayer fee. [Reference client for account payouts](https://github.com/ChinmayGopal931/zecSwap/blob/2470b7cf535185e837bfe5af5e641ea2c964a23f/crates/zecswap-client/src/user.rs#L267-L292)

## From 0zkUSDC to shielded ZEC

1. **Quote and prepare to receive.** The maker quotes the ZEC it will send for a specific token amount. The wallet checks the deployment, maker proof, amounts, funding deadline, settlement deadlines and its Railgun refund note. It accepts the quote and starts watching the joint Zcash account before funding.
2. **Authorize funding.** The first authorization moves tokens from the wallet’s Railgun balance into the Ethereum escrow. Unshielding and opening the agreed escrow succeed together. The maker independently verifies the funded contract and waits for confirmations before sending ZEC to the joint address.
3. **Check the ZEC and authorize settlement.** The wallet scans Zcash until the **full quoted deposit is confirmed and spendable** in the joint account. A maker status message or transaction ID alone is insufficient. Only then does the wallet give its second authorization, **ready**, through the relayer. It must land before the ready deadline.
4. **Collect the ZEC.** After ready confirms, the maker claims the tokens before the claim deadline and reveals its per-swap share. The wallet verifies the revealed share on Ethereum, combines it with its own and moves the ZEC into a fresh shielded address it alone controls. This final Zcash transaction is called a **sweep**. Its fee comes out of the gross ZEC deposited by the maker. [Reverse protocol](https://github.com/ChinmayGopal931/zecSwap/blob/2470b7cf535185e837bfe5af5e641ea2c964a23f/docs/reverse-flow.md)

## Reading the price and fees

Compare the amount leaving your spendable balance with the amount arriving in the destination wallet. `amount` is the gross token amount locked on Ethereum. `depositZat` is the ZEC or TAZ going into the joint address. One ZEC or TAZ has 100,000,000 zatoshis, and one USDC or tUSD has 1,000,000 token base units.

| Cost | When and how you pay |
| --- | --- |
| Maker’s quoted price | The two quoted amounts give the exchange rate. When the quote includes `networkCost`, it identifies the maker’s own gas and Zcash transaction costs already reflected in that price, expressed in token base units. You pay the quoted deposit once. |
| Maker’s open fee | On the forward route only, `openFee.zat` is a separate shielded payment directly to the maker. Opening an escrow costs Ethereum gas before the maker receives ZEC. An abandoned open can also cost gas to cancel. Charging up front deters requests that impose those costs without a deposit. The fee is optional per quote and nonrefundable once paid, even if the quote expires or the maker never opens. Review its cap before paying. On the reverse route the user funds first. |
| Relayer’s fee | On the shielded forward route, the relayer pays Ethereum gas to submit the claim and payout. The wallet authorizes its fee in token units, deducted from escrow before shielding. On a sponsored reverse route, `reverseFunding.fee` is a separate token payment for broadcasting the initial funding. The relayer sponsors reverse ready, and a reverse refund payout carries the authorized payout fee. |
| Railgun fees | A shielded forward payout or reverse refund enters Railgun. Its shield fee can reduce the private balance below the amount sent to shield. Reverse funding leaves Railgun, so the wallet must also cover the unshield fee. |
| Your Zcash transaction fees | Budget for the forward ZEC deposit and, if required, the separate open-fee payment. A reverse receive sweep or forward refund sweep also uses a Zcash transaction and pays a network fee. |

The open fee is the amount you entrust to the maker before seeing the forward escrow. Set a limit on it separately from the relayer fee. For current amounts, use the quote, the relayer’s terms and the wallet’s own transaction estimate. [Wallet quote fields](https://github.com/ChinmayGopal931/vizor-fork/blob/d2a6430e9cfac488dc685c4b13cd62a591908ad9/rust/src/wallet/private_usd/models.rs#L195-L221) · [Open fee protocol](https://github.com/ChinmayGopal931/zecSwap/blob/2470b7cf535185e837bfe5af5e641ea2c964a23f/docs/open-fee.md) · [Railgun payout vault](https://github.com/ChinmayGopal931/zecSwap/blob/2470b7cf535185e837bfe5af5e641ea2c964a23f/contracts/src/ShieldVault.sol)

## Deadlines, refunds and interrupted swaps

The contract uses Ethereum block time. **`t0`** is the deadline for marking a swap ready. **`t1`** is the end of the ordinary claim window. The quote’s expiry and the reverse funding deadline come earlier in the process. Use the deadlines and late-window length for the deployment that holds your swap. The table applies while the escrow is unsettled. [Settlement contract](https://github.com/ChinmayGopal931/zecSwap/blob/2470b7cf535185e837bfe5af5e641ea2c964a23f/contracts/src/ZecSwap.sol#L504-L524)

| If a swap stalls | What the wallet can do |
| --- | --- |
| Forward, before `t0` | If ready, the user can claim. If the deposit is missing or short and the swap is still unready, the maker can cancel. Cancellation reveals the maker’s share, so the wallet can sweep back any ZEC it sent. |
| Forward, from `t0` until `t1` | The user can claim even if the maker went offline before marking ready. |
| Forward, from `t1` | Only the maker can refund during the contract’s late window. A refund releases its share for the wallet to recover the ZEC. If the window ends with the escrow still open or ready, the user can claim again. |
| Reverse, still unready | The user can refund. An unready reverse escrow stays refundable even after `t0`. If the wallet already signed ready, it waits until that authorization can no longer land, then checks the chain before requesting a refund. |
| Reverse, already ready | The maker has until `t1` to claim. From `t1` onward the user can refund an unclaimed escrow. The refund reveals the user’s share so the maker can recover any ZEC it deposited. A separate payout shields the tokens into the user’s committed refund note. |

If the app closes or a request times out, resume with the same wallet and saved swap. Check the recorded transactions and current chain state before retrying a payment. A submitted transaction can still confirm after a timeout. If a claim or refund settled but shielding failed, retry the payout. If Railgun returned the tokens to the swap’s vault, the wallet can authorize a rescue to shield them again. [Recovery and persistence](https://github.com/ChinmayGopal931/zecSwap/blob/2470b7cf535185e837bfe5af5e641ea2c964a23f/docs/reverse-flow.md#waiting-cancellation-and-recovery)
