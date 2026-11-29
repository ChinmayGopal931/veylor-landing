# Where Railgun screening requests go

Veylor downloads pool history from Anon’s archive and sends screening requests to Railgun’s node at `ppoi.fdi.network`. For example, after finding a new note on your device, Veylor asks the node for that note’s screening status. Those two services receive different information. [Veylor’s configured endpoints](https://github.com/ChinmayGopal931/vizor-fork/blob/d2a6430e9cfac488dc685c4b13cd62a591908ad9/rust/src/wallet/private_usd/deployment.rs)

| Request from Veylor | What the destination receives |
| --- | --- |
| Read a chunk from Anon’s archive | A public filename identifying a portion of pool history. The archive receives neither your viewing key nor a list of the notes you found. |
| Check whether the screening node has caught up | A network and a request for shared state, such as the latest validated Railgun transaction ID. Other wallets can ask the same question. |
| Check the status of notes | The screening node receives *blinded commitments*, identifiers the wallet derives from note data. The node can recognize a repeated identifier and see identifiers queried together. Your viewing key, private address and decrypted balances stay on your device. |
| Submit a screening proof | The node receives the proof and the public inputs it needs to verify it, including blinded output identifiers. The wallet builds the proof locally. |

## Does Veylor use Anon’s PPOI proxy?

Veylor connects to the screening node itself. On a direct connection the node sees your IP, the request time and the request contents. With Tor enabled for the Railgun connection, the node sees a Tor exit IP alongside those same identifiers or proofs. [Veylor’s Railgun network routing](https://github.com/ChinmayGopal931/vizor-fork/blob/d2a6430e9cfac488dc685c4b13cd62a591908ad9/rust/src/railgun_bridge.rs) · [Screening and spendability](screening.md)

Anon Wallet takes a different route. With its default **Private proofs** setting, an intermediary relay receives encrypted wallet-specific requests. The relay sees the connecting IP, the proxy decrypts the request, and the upstream screening node receives the forwarded request from the proxy. Anon Wallet sends some shared network checks directly. These are Anon Wallet’s connection settings. [Anon’s PPOI proxy and relay](https://docs.anon.inc/advanced/ppoi-proxy)
