# What stays private?

A Veylor swap touches two chains. The ZEC stays in Zcash’s shielded pool. Ethereum records the escrow and the token movements into or out of Railgun. The privacy of the final payment depends on its destination.

| Activity | What an observer can see |
| --- | --- |
| Shielded ZEC deposit | The public Zcash chain records a shielded transaction. The maker has viewing information for the joint address so it can confirm that the agreed ZEC arrived. |
| Ethereum escrow | The swap contract, token, escrow amount, timing and claim or refund activity are public. |
| USDC into Railgun | The transfer into the pool is public. Inside Railgun, your private balance and transfers between `0zk` addresses are shielded. |
| Public USDC payout or withdrawal | Ethereum records the destination `0x` address and amount. For a direct public bridge payout the signing account also appears on-chain. |

## What self-custody covers

Your recovery phrase controls your wallet. The maker can verify a joint ZEC deposit and the relayer can submit the actions you sign. Neither needs your long-term spending keys. The swap still depends on timely chain confirmations and on the wallet following its claim or refund window.

Public amounts and timing can allow an observer to correlate activity. Choosing a shielded payout changes what is visible after settlement. It cannot erase the Ethereum escrow history. [Wallet privacy policy](https://veylor.cash/privacy/) · [How atomic swaps work](../protocol.md)
