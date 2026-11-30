# Swap ZEC and 0zkUSDC <span class="docs-icon-pair" aria-hidden="true"><span class="docs-icon icon-zec" aria-hidden="true"></span><span class="docs-icon icon-0zkusdc" aria-hidden="true"></span></span>

From Home, open your 0zkUSDC balance and choose **Bridge**. Select the direction, then review the amounts, fees and expiry before authorizing the swap.

Veylor is introducing a **5–50 USDC** range for the mainnet beta. It applies to the USDC exchanged in one swap, in either direction. The wallet’s current quote gives the corresponding ZEC amount and fees. [Swap size limits](../bridge/fees.md#swap-size-limits)

## From ZEC to 0zkUSDC

1. Select **ZEC to 0zkUSDC**. If the quote includes an opening fee, that separate ZEC payment is nonrefundable.
2. Authorize the swap. The maker locks the tokens on Ethereum. Your wallet checks the confirmed escrow before sending your shielded ZEC deposit.
3. Keep Veylor open and unlocked until it tells you that you can leave. The default setting, **Let the relayer claim for me**, hands the relayer your claim once the wallet confirms the swap is ready. If you turn it off before starting the swap, keep Veylor open and unlocked for the claim. [How the bridge protects the deposit](../protocol.md)
4. After the claim settles, the payout arrives as 0zkUSDC, less the relayer and shielding fees. When the balance moves from **Arriving** to **Available**, you can send it, withdraw it or swap it back to ZEC. [Railgun screening times](../concepts/screening.md#when-can-i-spend-my-funds) · [Withdraw USDC](transfers.md#withdraw-usdc)

## From 0zkUSDC to ZEC

1. Select **0zkUSDC to ZEC** and review the maker’s quote.
2. The first authorization funds the Ethereum escrow from your Railgun balance. The maker then deposits shielded ZEC at the joint address.
3. Your wallet checks that the full quoted ZEC is confirmed and spendable. The second authorization marks the swap ready. Return to the wallet in time to complete it.
4. When the maker claims the tokens, your wallet obtains the remaining key share and moves the ZEC to a fresh shielded address you control. The Zcash transaction fee comes out of the amount swept home.

## Resume a swap

If a connection drops, reopen the existing swap so the wallet can check both chains. A pending payout and a pending claim are different stages. Check the current stage before retrying a payment or starting another swap. [Deadlines and refunds](../bridge/recovery.md) · [Prices and fees](../bridge/fees.md)
