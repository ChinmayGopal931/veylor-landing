# Receive, send and withdraw

Open **Receive** from your ZEC balance for Zcash payments or from your 0zkUSDC balance for Ethereum payments. Match the address you share to the asset and network the sender will use.

## Choose a receiving address

| What the sender has | What to share | What arrives |
| --- | --- | --- |
| ZEC | Your Zcash receiving address for a shielded payment | ZEC in your Zcash wallet once the payment confirms and the wallet syncs. |
| 0zkUSDC in another Railgun wallet | Choose **0zkUSDC** under **Receive** and share your `0zk` address. | A private USDC transfer within Railgun. |
| USDC on Ethereum | Choose **USDC** under **Receive** and share the displayed Ethereum `0x` deposit address. | A public deposit first. Veylor then shields eligible funds into your 0zkUSDC balance. |

For a public USDC deposit, select **Ethereum** on the sending wallet or exchange. Check the minimum and fee shown in Veylor, then keep Veylor open and unlocked while it shields the deposit. The deposit address rotates after use. Get the current address from **Receive** for your next payment. [Receiving USDC in Veylor](https://veylor.cash/#paid)

## Pay another Railgun wallet <span class="docs-icon icon-0zkusdc" aria-hidden="true"></span>

Choose **Send** from your 0zkUSDC balance, enter the recipient’s `0zk` address, then review the amount and fee. The payment stays inside Railgun. If you just shielded a USDC deposit, wait for it to appear under **Available**. [Railgun screening times](../concepts/screening.md#when-can-i-spend-my-funds)

<a id="withdraw-regular-usdc"></a>

## Withdraw USDC <span class="docs-icon icon-usdc" aria-hidden="true"></span>

Choose **Withdraw**, enter the recipient’s Ethereum `0x` address, and review the amount, network and fees. The recipient receives USDC. The address and amount are visible on Ethereum. To receive ZEC instead, use the bridge. [Swap 0zkUSDC for ZEC](swaps.md#from-0zkusdc-to-zec)

![Veylor’s 0zkUSDC balance screen with Send, Withdraw, Receive and Bridge actions](https://veylor.cash/art/app-0zkusdc.webp)
