# What stays private?

The Zcash side of a Veylor swap stays shielded from deposit to settlement or recovery. The Ethereum side settles in unshielded USDC. Anyone can see how much USDC the escrow holds and when it moves. Railgun keeps the balances and transfers inside its pool private.

| Activity | Who can see what |
| --- | --- |
| Shielded ZEC deposit | The public chain records a shielded transaction. The maker can view the joint address and verify the deposit amount. |
| Ethereum escrow | Anyone can see the token, amount, timing and whether the swap was claimed or refunded. |
| Railgun payout | Anyone can see USDC enter Railgun. The recipient’s `0zk` address and balance stay private. |
| Direct USDC payout or withdrawal | Anyone can see the receiving Ethereum address and amount. A direct bridge payout also identifies the signing Ethereum account. |

Veylor signs each swap with a fresh Ethereum key, so successive swaps have different signing addresses. The maker still sees its quotes and the relayer sees the requests it handles. Public amounts and timing can help observers link the escrow to activity outside the pools. [Wallet privacy](../concepts/privacy.md) · [Veylor privacy policy](https://veylor.cash/privacy/)
