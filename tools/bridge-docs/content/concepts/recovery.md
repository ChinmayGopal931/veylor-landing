# Keys, recovery and sync

For a software account, your original Zcash recovery phrase backs up both wallets. Keep the phrase and any BIP-39 passphrase you used when creating the account. Anyone with that backup can spend from both balances.

## How Veylor derives the Railgun wallet

Veylor uses **BIP-85** to derive a separate 24-word Railgun phrase from the Zcash seed. It uses the Zcash account number (the ZIP-32 index) to give each account its own Railgun wallet. Restoring the same account in Veylor recreates its keys and `0zk` address. Hardware wallet accounts in Veylor can hold ZEC. The Railgun balance requires a software account. [Veylor’s key derivation](https://github.com/ChinmayGopal931/vizor-fork/blob/d2a6430e9cfac488dc685c4b13cd62a591908ad9/rust/src/wallet/private_usd/railgun_keys.rs) · [BIP-85 specification](https://bips.dev/85/)

## Why a restored balance takes time to appear

Each wallet scans its chain for payments it can decrypt. Your device uses its viewing key to find your notes in that history. A completed scan tells you what you received. Newly shielded USDC becomes spendable after Railgun screening. [Railgun screening](screening.md)

## Where Railgun history comes from

On Ethereum mainnet, **Sync history from Anon’s archive** is on by default where the setting is available. For a large catch-up, Veylor reads older notes from Anon’s digest archive. It uses Railgun’s public **rail-squid** indexer for recent history, spends and withdrawals. If the archive is unavailable or fails a check, Veylor continues from the last verified block using rail-squid. On Sepolia, Veylor uses its testnet indexer. [Anon’s digest sync](https://docs.anon.inc/advanced/digest-sync) · [Veylor’s archive and fallback logic](https://github.com/ChinmayGopal931/vizor-fork/blob/d2a6430e9cfac488dc685c4b13cd62a591908ad9/android/railgun-web/src/archive-sync.js)

Your Ethereum RPC supplies current chain data. You can choose it independently of the history indexer. [Choose your network endpoints](../wallet/endpoints.md)

## If you have a swap in progress

Keep the original wallet and its data until settlement or refund is complete. Recovery of an unfinished swap also depends on the swap record saved on that device. Reopen the existing swap to continue. [Deadlines and refunds](../bridge/recovery.md)
