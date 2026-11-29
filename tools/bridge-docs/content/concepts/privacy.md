# How shielded payments work

Zcash and Railgun record shielded payments as encrypted records called *notes*. Your wallet uses its viewing keys to recognize your notes. To spend one, the wallet uses a zero-knowledge proof so the network can verify the payment while keeping the note’s owner and value private. [Railgun privacy system](https://docs.railgun.org/wiki/learn/privacy-system)

## What shows up on Ethereum?

| Action in Veylor | What a public observer can see |
| --- | --- |
| Receive USDC from an exchange | The transfer to your `0x` deposit address and the subsequent movement into Railgun are public, including their amounts. |
| Send 0zkUSDC to another `0zk` address | Ethereum records a Railgun transaction. The sender’s and recipient’s private addresses and the payment amount stay hidden. |
| Withdraw USDC | The receiving `0x` address and amount are public. |

A distinctive amount withdrawn shortly after a similar deposit can suggest a link between the two. A bridge swap also leaves a public Ethereum escrow record, even when the final payout is shielded. [Bridge privacy](../bridge/privacy.md)

## Who pays for a private transfer?

For a private send or withdrawal, Veylor prepares the proof on your device. A relayer submits the transaction and pays the Ethereum gas. You cover the quoted fee from your shielded balance. On Ethereum, the relayer appears as the account that submitted the transaction. [Veylor’s relayed transfers](https://github.com/ChinmayGopal931/zecSwap/blob/2470b7cf535185e837bfe5af5e641ea2c964a23f/docs/railgun-sends.md)
