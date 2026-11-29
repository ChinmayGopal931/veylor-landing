# Choose your network endpoints

Veylor connects to a Zcash server to sync and send ZEC, and to an Ethereum RPC provider to read chain data for 0zkUSDC and the bridge. You can change either connection in **Settings**.

## Zcash

Open **Settings → Endpoint**. Select a listed server, or choose **Custom endpoint**, enter the HTTPS address of a `lightwalletd` server for your wallet’s network, and select **Update endpoint**. A custom endpoint stays selected if the server goes offline. Choose **Automatic** to let Veylor select a server again. [Zcash endpoint settings](https://github.com/ChinmayGopal931/vizor-fork/blob/d2a6430e9cfac488dc685c4b13cd62a591908ad9/lib/src/core/config/rpc_endpoint_config.dart)

## Ethereum

We recommend **Infura** if you want a dedicated Ethereum RPC. Copy your HTTPS endpoint from the Infura dashboard, open **Settings → Ethereum RPC**, paste the URL and select **Check and save**. Use `https://mainnet.infura.io/v3/YOUR_API_KEY` for Ethereum mainnet or `https://sepolia.infura.io/v3/YOUR_API_KEY` for Sepolia. Keep the full URL private because it contains your provider key. [Infura dashboard](https://developer.metamask.com/) · [Infura endpoint examples](https://docs.metamask.io/metamask-connect/evm/guides/interact-with-contracts/)

Veylor checks the network and tests the RPC before saving. The default configuration can fall back to PublicNode when the built-in keyed endpoint is unavailable. With a custom RPC selected, Veylor uses only that URL for Ethereum RPC requests. Choose **Use the default** to restore automatic fallback. The Railgun indexer and screening service are separate connections. [How Railgun sync works](../concepts/recovery.md#where-railgun-history-comes-from) · [Railgun screening](../concepts/screening.md)
