# How wallet syncing works

When someone pays your shielded address, the chain records an encrypted payment called a *note*. Only a wallet with the right viewing key can recognize it and read its value. Veylor scans two independent histories. Your ZEC balance can be up to date while the 0zkUSDC screen is still syncing.

| Balance | What Veylor downloads | What your device does |
| --- | --- | --- |
| Shielded ZEC | Compact blocks from your selected Zcash server. These contain enough encrypted data to scan many payments together. | Tries its viewing keys on the notes, records payments it recognizes and tracks which notes have been spent. Some transaction details need a separate lookup. |
| 0zkUSDC | Public Railgun pool history on Ethereum, including new notes and records of spends. | Finds your notes locally, checks which are unspent, then asks the screening service which funds are available. |

The bulk history requests identify a range of blocks or pool records. Your viewing keys and the results of trial decryption stay on your device. The amount downloaded depends on how far behind the wallet is. [Zcash sync in Veylor](https://github.com/ChinmayGopal931/vizor-fork/blob/d2a6430e9cfac488dc685c4b13cd62a591908ad9/docs/sync.md) · [Anon’s explanation of local note discovery](https://docs.anon.inc/concepts/wallet-syncing)

## First sync and restore

For ZEC, the *wallet birthday* is the date or block height from which Veylor should look for payments. When restoring a wallet, use a birthday at or before its first payment so that the scan includes it. Some details, such as transparent address history, can fill in after the shielded scan finishes. [Private queries on Zcash](private-queries.md)

Opening the 0zkUSDC balance on a fresh installation builds a local history of the Railgun pool. Later refreshes can resume from the records already stored. On Ethereum mainnet, if Veylor generated your seed, it can skip trying to decrypt notes older than the seed. A restored seed may have received payments before this installation, so Veylor checks the earlier notes too. This changes the work done on the device. The archive still serves the same public files. [How Veylor chooses the starting block](https://github.com/ChinmayGopal931/vizor-fork/blob/d2a6430e9cfac488dc685c4b13cd62a591908ad9/android/railgun-web/src/creation-block.js) · [Digest sync](digest-sync.md)

## What the Railgun sync line means

| What you see | What is happening | What to do |
| --- | --- | --- |
| **Railgun sync** with a percentage | The wallet reads pool history, scans notes and refreshes their screening status. | Keep Veylor open and unlocked during a large catch-up. |
| **Still syncing Railgun’s transaction list** | The wallet can already show the notes it found. It is catching up on the transaction records needed to prove the outputs of its own sends. | You can use funds marked **Available**. Leave Veylor open if change from a send is still processing. |
| **Railgun synced** with funds under **Arriving** | The wallet found a new shield. That shield has its own screening period. | Check the **Arriving** row for the deposit’s progress. |
| **Railgun sync failed** | The wallet could not finish a refresh. A previously displayed balance may be stale. | Check the connection and refresh. If Veylor reports an Ethereum RPC error, check the provider in Settings. |

For a payment that already appears in the balance, the individual balance row explains when you can use it. [Screening and balance states](screening.md) · [Network endpoint settings](../wallet/endpoints.md) · [Veylor’s refresh logic](https://github.com/ChinmayGopal931/vizor-fork/blob/d2a6430e9cfac488dc685c4b13cd62a591908ad9/android/railgun-web/src/wallet.js)
