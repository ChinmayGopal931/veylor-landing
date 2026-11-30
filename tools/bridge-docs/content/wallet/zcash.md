# Shield and send ZEC <span class="docs-icon icon-zec" aria-hidden="true"></span>

Shielding moves ZEC from a transparent Zcash balance into a shielded pool on the same chain. The asset stays ZEC. Use the bridge when you want to exchange that ZEC for USDC on Ethereum.

## Shield a transparent balance

1. Sync Veylor after receiving ZEC at your transparent address.
2. Choose **Shield** on mobile or **Shield now** on desktop when the transparent balance is spendable and covers the Zcash network fee. Review the amount and authorize the transaction with your wallet.
3. Follow the transaction in wallet activity. Once it confirms and the wallet syncs, the ZEC becomes available in your shielded balance.

The transparent side of the shielding transaction remains visible on Zcash. Future shielded payments use the shielded pool. You can also receive directly at a shielded Zcash address.

## Pay a Zcash address

From the ZEC balance, choose **Send**, enter the recipient’s Zcash address, then review the amount, fee and privacy information. A shielded recipient can receive privately. Sending to a transparent recipient makes the destination and amount public on Zcash. Both actions are signed by your wallet and require no bridge quote.

## Exchange ZEC for USDC

Swap shielded ZEC for 0zkUSDC in your Railgun wallet. To pay an Ethereum `0x` address from that balance, choose **Withdraw**. API clients can also request a direct USDC payout. [Make a swap in Veylor](swaps.md) · [Direct USDC payout](../protocol.md#direct-usdc-payout)
