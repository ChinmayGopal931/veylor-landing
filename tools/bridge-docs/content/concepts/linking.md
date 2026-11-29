# How transactions can be linked

Suppose an exchange sends USDC to your Veylor deposit address. Someone watching Ethereum can follow that payment into Railgun. If you later withdraw to another Ethereum address, the chain records the withdrawal too. The proof lets you spend without identifying which deposit funded it. An observer can still compare the public events and make an inference. [What each payment reveals](privacy.md) · [Anon’s guide to transaction linking](https://docs.anon.inc/concepts/linking)

| Public clue | What an observer can infer |
| --- | --- |
| Amount and timing | A withdrawal close in value and time to a distinctive shield may have few plausible sources. An observer can account for known fees when comparing amounts. |
| Activity in the same pool | Other USDC deposits on Ethereum can also explain a USDC withdrawal. Deposits of another token or on another chain do not add to that set of candidates. |
| Reuse of a public address | Withdrawals to the same `0x` address have a common destination. An exchange that issued that address may also know the account holder. |
| A Veylor bridge swap | The public Ethereum escrow records the token amount and when it moves. The maker also knows the quote and can verify the ZEC deposit at the joint address. |

A payment from one `0zk` address to another stays inside Railgun. Ethereum shows the Railgun transaction and the relayer that submitted it. A recipient still knows what they received, and someone who learns a public address or a quote from you may be able to associate it with other activity. [Bridge privacy](../bridge/privacy.md) · [Anon’s privacy overview](https://docs.anon.inc/concepts/privacy)
